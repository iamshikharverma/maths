# -*- coding: utf-8 -*-
"""Reusable Anki 2.1 .apkg deck builder and JSON preview exporter."""
import hashlib
import html
import json
import os
import re
import sqlite3
import tempfile
import time
import zipfile
from typing import Callable, Optional

FORBIDDEN_CONTROL_CHARS = {
    "\n": r"\n",
    "\r": r"\r",
    "\t": r"\t",
    "\x07": r"\a (check \approx, \alpha, \arc)",
    "\x08": r"\b (check \beta, \binom, \bar)",
    "\x0c": r"\f (check \frac, \forall)",
    "\x0b": r"\v (check \vec, \varphi)",
}

ANKI_CSS = """
.card, .card.nightMode, .card.night_mode {
  background-color: #080c17 !important;
  color: #f1f5f9 !important;
  font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif !important;
  font-size: 15px !important;
  line-height: 1.6 !important;
  margin: 0 !important;
  padding: 16px 12px !important;
  text-align: left !important;
}
.de-card {
  display: block !important;
  width: 100% !important;
  max-width: 740px !important;
  margin: 0 auto !important;
  box-sizing: border-box !important;
}
.de-math-scroll {
  overflow-x: auto !important;
  overflow-y: hidden !important;
  -webkit-overflow-scrolling: touch !important;
  max-width: 100% !important;
}
.de-math-scroll mjx-container,
.de-math-scroll .MathJax,
.de-math-scroll .MathJax_Display {
  margin: 0.35em 0 !important;
  color: #f8fafc !important;
  overflow-x: auto !important;
  overflow-y: hidden !important;
  max-width: 100% !important;
}
mjx-container {
  color: inherit !important;
}
.de-card a {
  color: #7dd3fc !important;
}
""".strip()


def stable_id(name: str) -> int:
    digest = hashlib.sha256(name.encode("utf-8")).digest()
    return int.from_bytes(digest[:8], "big") & 0x7FFFFFFFFFFFFF


def anki_guid(deck_namespace: str, card_id: str) -> str:
    chars = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!#$%&()*+,-./:;<=>?@[]^_`{|}~"
    num = int.from_bytes(
        hashlib.sha256(f"{deck_namespace}:{card_id}".encode("utf-8")).digest()[:8], "big"
    )
    out = []
    for _ in range(10):
        num, rem = divmod(num, len(chars))
        out.append(chars[rem])
    return "".join(out)


def check_no_control_chars(text: str, label: str) -> None:
    for ch, desc in FORBIDDEN_CONTROL_CHARS.items():
        if ch in text:
            raise ValueError(
                f"Forbidden control char {desc} in {label} (use raw string r'...'): {text[:90]!r}"
            )


def strip_math_segments(text: str) -> str:
    """Return text outside \\( ... \\) and \\[ ... \\] delimiters."""
    out = []
    i = 0
    while i < len(text):
        if text[i:i + 2] == r"\(":
            end = text.find(r"\)", i + 2)
            if end == -1:
                break
            i = end + 2
        elif text[i:i + 2] == r"\[":
            end = text.find(r"\]", i + 2)
            if end == -1:
                break
            i = end + 2
        else:
            out.append(text[i])
            i += 1
    return "".join(out)


def check_balanced_math(text: str, label: str, check_plain_leaks: bool = False) -> None:
    check_no_control_chars(text, label)
    if "$" in text:
        raise ValueError(f"Forbidden '$' math delimiter in {label}: {text[:80]}")
    i = 0
    stack = []
    while i < len(text):
        if text[i:i + 2] == r"\(":
            if stack:
                raise ValueError(f"Nested math open in {label}: {text[:80]}")
            stack.append("inline")
            i += 2
        elif text[i:i + 2] == r"\)":
            if not stack or stack[-1] != "inline":
                raise ValueError(f"Unmatched \\) in {label}: {text[:80]}")
            stack.pop()
            i += 2
        elif text[i:i + 2] == r"\[":
            if stack:
                raise ValueError(f"Nested math open in {label}: {text[:80]}")
            stack.append("display")
            i += 2
        elif text[i:i + 2] == r"\]":
            if not stack or stack[-1] != "display":
                raise ValueError(f"Unmatched \\] in {label}: {text[:80]}")
            stack.pop()
            i += 2
        else:
            i += 1
    if stack:
        raise ValueError(f"Unclosed math delimiter {stack} in {label}: {text[:80]}")

    if check_plain_leaks:
        plain = strip_math_segments(text)
        if "\\" in plain:
            raise ValueError(f"Unwrapped backslash outside math in {label}: {plain[:100]!r}")
        if re.search(r"[a-zA-Z0-9\)]_[a-zA-Z0-9\{]", plain):
            raise ValueError(f"Possible unwrapped subscript outside math in {label}: {plain[:100]!r}")
        if "^" in plain:
            raise ValueError(f"Possible unwrapped caret outside math in {label}: {plain[:100]!r}")


def escape_keep_math(text: str) -> str:
    """HTML-escape text while preserving MathJax delimiters \\( \\) and \\[ \\]."""
    return html.escape(text, quote=False)


def format_recall_expr(lhs: str) -> str:
    """Format the Front 'Recall the formula' prompt without awkward double '=' signs."""
    stripped = lhs.strip()
    if stripped.endswith(r"\implies") or stripped.endswith(r"\iff"):
        return rf"\[{stripped}\ ?\]"
    if stripped.endswith("?"):
        return rf"\[{stripped}\]"
    if stripped.startswith(r"\text{Order of }"):
        return rf"\[{stripped}\ \implies \text{{Order}} = \ ?\]"
    if r"\text{I.F. when }" in stripped:
        cond = stripped.replace(r"\text{I.F. when }", "").strip()
        return rf"\[\left.\text{{I.F.}}\right|_{{{cond}}} = \ ?\]"
    if stripped.startswith(r"\left[1 +"):
        return rf"\[{stripped}\ \implies \text{{polynomial form:}}\ ?\]"
    if "=" in stripped:
        # e.g., conditional statement like "y = u(x)^{v(x)} \implies \frac{dy}{dx}"
        if r"\implies" in stripped or r"\text{ then }" in stripped or r"\text{ for }" in stripped or r"\text{ when }" in stripped:
            return rf"\[{stripped} = \ ?\]"
        # fallback for bare equations used as prompts (e.g., implicit condition)
        return rf"\[{stripped} \iff \ ?\]"
    return rf"\[{stripped} = \ ?\]"


def render_front_html(card: dict, subdeck_colors: dict[str, str]) -> str:
    accent = subdeck_colors[card["subdeck"]]
    title_html = escape_keep_math(card["title"])
    subdeck_html = html.escape(card["subdeck"])
    source_html = html.escape(card["source"])
    hint_html = escape_keep_math(card["hint"]) if card.get("hint") else ""
    question_html = escape_keep_math(card["question"])
    lhs_expr = format_recall_expr(card["lhs"])

    hint_block = (
        f'<div class="de-hint" style="color:#e2e8f0;font-size:13.5px;line-height:1.55;'
        f'margin-top:10px;padding-top:9px;border-top:1px solid #1e3a5f;">'
        f'<span style="color:#fbbf24;font-weight:700;">Condition / Hint:</span> {hint_html}</div>'
        if hint_html
        else ""
    )

    return (
        f'<div class="de-card" data-side="front" '
        f'style="background-color:#0f1629;color:#f1f5f9;border:1px solid #26324f;'
        f'border-top:4px solid {accent};border-radius:12px;padding:22px 20px;'
        f'max-width:740px;margin:0 auto;text-align:left;'
        f'font-family:-apple-system,BlinkMacSystemFont,Segoe UI,Roboto,sans-serif;'
        f'font-size:15px;line-height:1.6;box-sizing:border-box;">'
        f'<div class="de-meta" style="color:{accent};font-size:12px;font-weight:700;'
        f'letter-spacing:0.03em;margin-bottom:8px;">{subdeck_html}</div>'
        f'<div class="de-title" style="color:#f8fafc;font-size:20px;font-weight:700;'
        f'line-height:1.35;margin-bottom:18px;">{title_html}</div>'
        f'<div class="de-section" style="background-color:#0d1d35;border:1px solid #1f4b75;'
        f'border-left:4px solid #38bdf8;border-radius:10px;padding:14px 16px;margin-bottom:16px;">'
        f'<div class="de-label" style="color:#38bdf8;font-size:12px;font-weight:700;'
        f'letter-spacing:0.05em;margin-bottom:8px;">RECALL THE FORMULA</div>'
        f'<div class="de-math-scroll" style="overflow-x:auto;overflow-y:hidden;'
        f'-webkit-overflow-scrolling:touch;max-width:100%;color:#f8fafc;font-size:17px;'
        f'padding:4px 0;">{escape_keep_math(lhs_expr)}</div>'
        f'{hint_block}'
        f'</div>'
        f'<div class="de-section" style="background-color:#1b1536;border:1px solid #4f3585;'
        f'border-left:4px solid #c084fc;border-radius:10px;padding:14px 16px;">'
        f'<div class="de-label" style="color:#c084fc;font-size:12px;font-weight:700;'
        f'letter-spacing:0.05em;margin-bottom:8px;">APPLY IT &middot; '
        f'<span style="color:#e9d5ff;font-weight:600;">{source_html}</span></div>'
        f'<div class="de-question" style="color:#f8fafc;font-size:15px;line-height:1.65;">'
        f'{question_html}</div>'
        f'</div>'
        f'</div>'
    )


def render_back_html(card: dict, subdeck_colors: dict[str, str]) -> str:
    accent = subdeck_colors[card["subdeck"]]
    subdeck_html = html.escape(card["subdeck"])
    source_html = html.escape(card["source"])
    question_html = escape_keep_math(card["question"])
    formula_expr = escape_keep_math(rf"\[{card['formula']}\]")
    answer_expr = escape_keep_math(rf"\[{card['answer']}\]")

    steps_html = []
    total_steps = len(card["steps"])
    for idx, (reason, eq) in enumerate(card["steps"], start=1):
        reason_esc = escape_keep_math(reason)
        eq_esc = escape_keep_math(rf"\[{eq}\]")
        steps_html.append(
            f'<div class="de-step" style="padding:11px 0;'
            f'border-bottom:{"1px solid #2e2a3d" if idx < total_steps else "none"};">'
            f'<div style="color:#f1f5f9;font-size:14px;line-height:1.58;margin-bottom:7px;">'
            f'<span style="display:inline-block;background-color:#3a2b10;color:#fbbf24;'
            f'border:1px solid #92681a;border-radius:6px;font-size:12px;font-weight:700;'
            f'line-height:1.2;padding:2px 7px;margin-right:8px;">Step {idx}</span>'
            f'{reason_esc}</div>'
            f'<div class="de-math-scroll" style="background-color:#0b1224;'
            f'border-left:2px solid #fbbf24;border-radius:6px;padding:8px 12px;'
            f'overflow-x:auto;overflow-y:hidden;-webkit-overflow-scrolling:touch;'
            f'max-width:100%;color:#f8fafc;font-size:15.5px;">{eq_esc}</div>'
            f'</div>'
        )
    all_steps_html = "".join(steps_html)

    return (
        f'<div class="de-card" data-side="back" '
        f'style="background-color:#0f1629;color:#f1f5f9;border:1px solid #26324f;'
        f'border-top:4px solid {accent};border-radius:12px;padding:22px 20px;'
        f'max-width:740px;margin:0 auto;text-align:left;'
        f'font-family:-apple-system,BlinkMacSystemFont,Segoe UI,Roboto,sans-serif;'
        f'font-size:15px;line-height:1.6;box-sizing:border-box;">'
        f'<div class="de-meta" style="color:{accent};font-size:12px;font-weight:700;'
        f'letter-spacing:0.03em;margin-bottom:12px;">{subdeck_html} &middot; '
        f'<span style="color:#cbd5e1;font-weight:600;">{source_html}</span></div>'
        f'<div class="de-section" style="background-color:#0c1c34;border:1px solid #245785;'
        f'border-left:4px solid #38bdf8;border-radius:10px;padding:14px 16px;margin-bottom:14px;">'
        f'<div class="de-label" style="color:#38bdf8;font-size:12px;font-weight:700;'
        f'letter-spacing:0.05em;margin-bottom:6px;">COMPLETE FORMULA</div>'
        f'<div class="de-math-scroll" style="overflow-x:auto;overflow-y:hidden;'
        f'-webkit-overflow-scrolling:touch;max-width:100%;color:#f8fafc;font-size:16.5px;'
        f'padding:4px 0;">{formula_expr}</div>'
        f'</div>'
        f'<div class="de-section" style="background-color:#191432;border:1px solid #4c3582;'
        f'border-left:4px solid #c084fc;border-radius:10px;padding:12px 16px;margin-bottom:14px;">'
        f'<div class="de-label" style="color:#c084fc;font-size:12px;font-weight:700;'
        f'letter-spacing:0.05em;margin-bottom:6px;">QUESTION &middot; '
        f'<span style="color:#e9d5ff;font-weight:600;">{source_html}</span></div>'
        f'<div class="de-question" style="color:#f1f5f9;font-size:14.5px;line-height:1.6;">'
        f'{question_html}</div>'
        f'</div>'
        f'<div class="de-section" style="background-color:#181726;border:1px solid #6b4e16;'
        f'border-left:4px solid #fbbf24;border-radius:10px;padding:14px 16px;margin-bottom:14px;">'
        f'<div class="de-label" style="color:#fbbf24;font-size:12px;font-weight:700;'
        f'letter-spacing:0.05em;margin-bottom:4px;">STEP-BY-STEP SOLUTION ({total_steps} STEPS)</div>'
        f'{all_steps_html}'
        f'</div>'
        f'<div class="de-section" style="background-color:#0a241f;border:1px solid #1d6f5f;'
        f'border-left:4px solid #34d399;border-radius:10px;padding:14px 16px;">'
        f'<div class="de-label" style="color:#34d399;font-size:12px;font-weight:700;'
        f'letter-spacing:0.05em;margin-bottom:6px;">FINAL ANSWER</div>'
        f'<div class="de-math-scroll" style="overflow-x:auto;overflow-y:hidden;'
        f'-webkit-overflow-scrolling:touch;max-width:100%;color:#ffffff;font-size:16.5px;'
        f'font-weight:600;padding:4px 0;">{answer_expr}</div>'
        f'</div>'
        f'</div>'
    )


def validate_cards(
    cards: list[dict],
    subdeck_colors: dict[str, str],
    deck_label: str = "deck",
    strict_plain_leaks: bool = True,
) -> None:
    subdecks = sorted({c["subdeck"] for c in cards})
    if len(subdecks) > 6:
        raise ValueError(f"[{deck_label}] Too many subdecks: {len(subdecks)} (max 6)")

    seen_ids = set()
    for c in cards:
        if c["id"] in seen_ids:
            raise ValueError(f"[{deck_label}] Duplicate card id: {c['id']}")
        seen_ids.add(c["id"])

        if c["subdeck"] not in subdeck_colors:
            raise ValueError(f"[{deck_label}] Unknown subdeck {c['subdeck']!r} on {c['id']}")

        for field in ("title", "hint", "question"):
            check_balanced_math(
                c.get(field, ""),
                f"{deck_label}:{c['id']}.{field}",
                check_plain_leaks=strict_plain_leaks,
            )
        check_balanced_math(rf"\[{c['lhs']}\]", f"{deck_label}:{c['id']}.lhs")
        check_balanced_math(rf"\[{c['formula']}\]", f"{deck_label}:{c['id']}.formula")
        check_balanced_math(rf"\[{c['answer']}\]", f"{deck_label}:{c['id']}.answer")
        check_balanced_math(format_recall_expr(c["lhs"]), f"{deck_label}:{c['id']}.recall_expr")

        if not c["steps"]:
            raise ValueError(f"[{deck_label}] Card {c['id']} has no worked steps")
        for idx, (reason, eq) in enumerate(c["steps"], start=1):
            check_balanced_math(
                reason,
                f"{deck_label}:{c['id']}.step{idx}.reason",
                check_plain_leaks=strict_plain_leaks,
            )
            check_balanced_math(rf"\[{eq}\]", f"{deck_label}:{c['id']}.step{idx}.eq")

        front_html = render_front_html(c, subdeck_colors)
        back_html = render_back_html(c, subdeck_colors)
        if "{{FrontSide}}" in back_html:
            raise ValueError(f"[{deck_label}] Back uses FrontSide in {c['id']}")
        # Confirm formula RHS doesn't accidentally appear verbatim in front title/hint
        if "=" in c["formula"]:
            rhs = c["formula"].split("=", 1)[1].strip()
            if len(rhs) >= 8 and (rhs in c["title"] or rhs in c.get("hint", "")):
                raise ValueError(f"[{deck_label}] Possible RHS leak in {c['id']} front: {rhs}")
        if not front_html.startswith('<div class="de-card"'):
            raise ValueError(f"[{deck_label}] Front missing container div in {c['id']}")
        if not back_html.startswith('<div class="de-card"'):
            raise ValueError(f"[{deck_label}] Back missing container div in {c['id']}")

    print(f"[{deck_label}] Structure check passed: {len(cards)} cards across {len(subdecks)} subdecks.")


def build_deck_package(
    *,
    deck_id: str,
    parent_deck: str,
    deck_desc: str,
    model_name: str,
    subdeck_colors: dict[str, str],
    subdeck_descriptions: dict[str, str],
    cards: list[dict],
    out_apkg: str,
    out_json: str,
    source_pdf: str,
    verify_fn: Optional[Callable[[], None]] = None,
    strict_plain_leaks: bool = True,
) -> dict:
    validate_cards(cards, subdeck_colors, deck_label=deck_id, strict_plain_leaks=strict_plain_leaks)
    if verify_fn is not None:
        verify_fn()

    os.makedirs(os.path.dirname(out_apkg), exist_ok=True)
    os.makedirs(os.path.dirname(out_json), exist_ok=True)

    now = int(time.time())
    model_id = stable_id(f"model:{model_name}")
    parent_id = stable_id(parent_deck)

    decks = {
        "1": {
            "id": 1,
            "mod": now,
            "name": "Default",
            "usn": -1,
            "lrnToday": [0, 0],
            "revToday": [0, 0],
            "newToday": [0, 0],
            "timeToday": [0, 0],
            "collapsed": False,
            "browserCollapsed": False,
            "desc": "",
            "dyn": 0,
            "conf": 1,
            "extendNew": 10,
            "extendRev": 50,
        },
        str(parent_id): {
            "id": parent_id,
            "mod": now,
            "name": parent_deck,
            "usn": -1,
            "lrnToday": [0, 0],
            "revToday": [0, 0],
            "newToday": [0, 0],
            "timeToday": [0, 0],
            "collapsed": False,
            "browserCollapsed": False,
            "desc": deck_desc,
            "dyn": 0,
            "conf": 1,
            "extendNew": 10,
            "extendRev": 50,
        },
    }

    for sub in sorted(subdeck_colors.keys()):
        full_name = f"{parent_deck}::{sub}"
        did = stable_id(full_name)
        decks[str(did)] = {
            "id": did,
            "mod": now,
            "name": full_name,
            "usn": -1,
            "lrnToday": [0, 0],
            "revToday": [0, 0],
            "newToday": [0, 0],
            "timeToday": [0, 0],
            "collapsed": False,
            "browserCollapsed": False,
            "desc": subdeck_descriptions[sub],
            "dyn": 0,
            "conf": 1,
            "extendNew": 10,
            "extendRev": 50,
        }

    models = {
        str(model_id): {
            "id": model_id,
            "name": model_name,
            "type": 0,
            "mod": now,
            "usn": -1,
            "sortf": 0,
            "did": parent_id,
            "tmpls": [
                {
                    "name": "Card 1",
                    "ord": 0,
                    "qfmt": "{{Front}}",
                    "afmt": "{{Back}}",
                    "bqfmt": "",
                    "bafmt": "",
                    "did": None,
                    "bfont": "",
                    "bsize": 0,
                }
            ],
            "flds": [
                {
                    "name": "Front",
                    "ord": 0,
                    "sticky": False,
                    "rtl": False,
                    "font": "Arial",
                    "size": 16,
                    "media": [],
                },
                {
                    "name": "Back",
                    "ord": 1,
                    "sticky": False,
                    "rtl": False,
                    "font": "Arial",
                    "size": 16,
                    "media": [],
                },
            ],
            "css": ANKI_CSS,
            "latexPre": (
                "\\documentclass[12pt]{article}\n"
                "\\special{papersize=3in,5in}\n"
                "\\usepackage[utf8]{inputenc}\n"
                "\\usepackage{amssymb,amsmath}\n"
                "\\pagestyle{empty}\n"
                "\\setlength{\\parindent}{0in}\n"
                "\\begin{document}\n"
            ),
            "latexPost": "\\end{document}",
            "latexsvg": False,
            "req": [[0, "all", [0]]],
            "tags": [],
            "vers": [],
        }
    }

    dconf = {
        "1": {
            "id": 1,
            "mod": 0,
            "name": "Default",
            "usn": 0,
            "maxTaken": 60,
            "autoplay": True,
            "timer": 0,
            "replayq": True,
            "new": {
                "bury": False,
                "delays": [1, 10],
                "initialFactor": 2500,
                "ints": [1, 4, 0],
                "order": 1,
                "perDay": 20,
            },
            "rev": {
                "bury": False,
                "ease4": 1.3,
                "ivlFct": 1,
                "maxIvl": 36500,
                "perDay": 200,
                "hardFactor": 1.2,
            },
            "lapse": {
                "delays": [10],
                "leechAction": 1,
                "leechFails": 8,
                "minInt": 1,
                "mult": 0,
            },
            "dyn": False,
        }
    }

    conf = {
        "nextPos": len(cards) + 1,
        "estTimes": True,
        "activeDecks": [1],
        "sortType": "noteFld",
        "timeLim": 0,
        "sortBackwards": False,
        "addToCur": True,
        "curDeck": 1,
        "newBury": True,
        "newSpread": 0,
        "dueCounts": True,
        "curModel": str(model_id),
        "collapseTime": 1200,
    }

    with tempfile.TemporaryDirectory() as tmpdir:
        db_path = os.path.join(tmpdir, "collection.anki2")
        conn = sqlite3.connect(db_path)
        cur = conn.cursor()

        cur.executescript(
            """
            CREATE TABLE col (
                id integer primary key,
                crt integer not null,
                mod integer not null,
                scm integer not null,
                ver integer not null,
                dty integer not null,
                usn integer not null,
                ls integer not null,
                conf text not null,
                models text not null,
                decks text not null,
                dconf text not null,
                tags text not null
            );
            CREATE TABLE notes (
                id integer primary key,
                guid text not null,
                mid integer not null,
                mod integer not null,
                usn integer not null,
                tags text not null,
                flds text not null,
                sfld text not null,
                csum integer not null,
                flags integer not null,
                data text not null
            );
            CREATE TABLE cards (
                id integer primary key,
                nid integer not null,
                did integer not null,
                ord integer not null,
                mod integer not null,
                usn integer not null,
                type integer not null,
                queue integer not null,
                due integer not null,
                ivl integer not null,
                factor integer not null,
                reps integer not null,
                lapses integer not null,
                left integer not null,
                odue integer not null,
                odid integer not null,
                flags integer not null,
                data text not null
            );
            CREATE TABLE revlog (
                id integer primary key,
                cid integer not null,
                usn integer not null,
                ease integer not null,
                ivl integer not null,
                lastIvl integer not null,
                factor integer not null,
                time integer not null,
                type integer not null
            );
            CREATE TABLE graves (
                usn integer not null,
                oid integer not null,
                type integer not null
            );
            CREATE INDEX ix_notes_usn ON notes (usn);
            CREATE INDEX ix_cards_usn ON cards (usn);
            CREATE INDEX ix_revlog_usn ON revlog (usn);
            CREATE INDEX ix_cards_nid ON cards (nid);
            CREATE INDEX ix_cards_sched ON cards (did, queue, due);
            CREATE INDEX ix_revlog_cid ON revlog (cid);
            CREATE INDEX ix_notes_csum ON notes (csum);
            """
        )

        cur.execute(
            "INSERT INTO col VALUES (1, ?, ?, ?, 11, 0, 0, 0, ?, ?, ?, ?, '{}')",
            (
                now,
                now * 1000,
                now * 1000,
                json.dumps(conf),
                json.dumps(models),
                json.dumps(decks),
                json.dumps(dconf),
            ),
        )

        base_ms = now * 1000
        for idx, card in enumerate(cards, start=1):
            nid = base_ms + idx
            cid = base_ms + 10000 + idx
            did = stable_id(f"{parent_deck}::{card['subdeck']}")
            front = render_front_html(card, subdeck_colors)
            back = render_back_html(card, subdeck_colors)
            flds = f"{front}\x1f{back}"
            sfld = f"{card['subdeck']} — {card['title']}"
            csum = int(hashlib.sha1(sfld.encode("utf-8")).hexdigest()[:8], 16)
            tags = " " + " ".join(card.get("tags", [])) + " " if card.get("tags") else ""

            cur.execute(
                "INSERT INTO notes VALUES (?, ?, ?, ?, -1, ?, ?, ?, ?, 0, '')",
                (nid, anki_guid(deck_id, card["id"]), model_id, now, tags, flds, sfld, csum),
            )
            cur.execute(
                "INSERT INTO cards VALUES (?, ?, ?, 0, ?, -1, 0, 0, ?, 0, 0, 0, 0, 0, 0, 0, 0, '')",
                (cid, nid, did, now, idx),
            )

        conn.commit()
        conn.close()

        with zipfile.ZipFile(out_apkg, "w", compression=zipfile.ZIP_DEFLATED) as zf:
            zf.write(db_path, arcname="collection.anki2")
            zf.writestr("media", "{}")

    size_kb = os.path.getsize(out_apkg) / 1024
    download_filename = os.path.basename(out_apkg)
    subdecks = []
    for sub_name, accent in subdeck_colors.items():
        sub_cards = [c for c in cards if c["subdeck"] == sub_name]
        subdecks.append(
            {
                "name": sub_name,
                "fullName": f"{parent_deck}::{sub_name}",
                "accent": accent,
                "description": subdeck_descriptions[sub_name],
                "count": len(sub_cards),
            }
        )

    payload = {
        "parentDeck": parent_deck,
        "modelName": model_name,
        "downloadPath": f"/{download_filename}",
        "sourcePdf": source_pdf,
        "totalCards": len(cards),
        "subdecks": subdecks,
        "ankiCss": ANKI_CSS,
        "cards": [
            {
                **c,
                "accent": subdeck_colors[c["subdeck"]],
                "frontHtml": render_front_html(c, subdeck_colors),
                "backHtml": render_back_html(c, subdeck_colors),
                "steps": [{"reason": r, "equation": eq} for r, eq in c["steps"]],
            }
            for c in cards
        ],
    }

    with open(out_json, "w", encoding="utf-8") as f:
        json.dump(payload, f, ensure_ascii=False, indent=2)

    print(
        f"Built [{deck_id}]: {out_apkg} ({size_kb:.1f} KB, {len(cards)} notes) -> {out_json}"
    )
    return {
        "deckId": deck_id,
        "parentDeck": parent_deck,
        "cards": len(cards),
        "subdecks": len(subdecks),
        "sizeKb": round(size_kb, 1),
        "apkg": out_apkg,
        "json": out_json,
    }


def main():
    from cards_data_part1 import CARDS_PART_1, SUBDECK_COLORS, SUBDECK_DESCRIPTIONS
    from cards_data_part2 import CARDS_PART_2
    from verify_math import run_all_checks

    build_deck_package(
        deck_id="diffeq-ch9",
        parent_deck="Differential Equations (NCERT Ch. 9)",
        deck_desc="Class 12 CBSE / NCERT Ch. 9 Differential Equations — 100 formula flashcards with worked solutions.",
        model_name="DiffEq Dark Formula Card",
        subdeck_colors=SUBDECK_COLORS,
        subdeck_descriptions=SUBDECK_DESCRIPTIONS,
        cards=CARDS_PART_1 + CARDS_PART_2,
        out_apkg="public/differential-equations-anki.apkg",
        out_json="src/data/deck.json",
        source_pdf="/assets/aistudio/differential-equations-complete-study-material_4ffa8e63.pdf",
        verify_fn=run_all_checks,
        strict_plain_leaks=True,
    )


if __name__ == "__main__":
    main()
