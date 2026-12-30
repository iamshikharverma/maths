# -*- coding: utf-8 -*-
"""Build and verify ALL 5 Anki .apkg decks and JSON preview exports.

Aligned to MDM-MAT-751-301 (Introduction of Calculus, Units I–IV) +
Exam Paper Q1–Q26:
- Removes off-syllabus subdecks, cross-deck duplicates, and partial-fraction
  cards (in both Integrals and Differential Equations).
- Preserves ALL 26 Exam Paper questions (Q1–Q26), method-selection cards, and
  cross-chapter prerequisites.
- Assigns exactly one mutually-exclusive priority tag to every card:
    - in-syllabus: explicitly in MDM-MAT-751-301 Units I–IV (or direct prereq)
    - exam-extra: outside printed syllabus text, yet tested on Exam Paper Q1–Q26
    - optional-ncert: useful NCERT extra formula/proof not on Q1–Q26
"""
from copy import deepcopy

from build_deck import build_deck_package
from cards_data_part1 import CARDS_PART_1, SUBDECK_COLORS as DE_COLORS, SUBDECK_DESCRIPTIONS as DE_DESCS
from cards_data_part2 import CARDS_PART_2
from deck_differentiability import DIFF_CARDS, DIFF_SUBDECK_COLORS, DIFF_SUBDECK_DESCRIPTIONS
from deck_integrals import INT_CARDS, INT_SUBDECK_COLORS, INT_SUBDECK_DESCRIPTIONS
from deck_limits_derivatives import LIM_CARDS, LIM_SUBDECK_COLORS, LIM_SUBDECK_DESCRIPTIONS
from deck_vector_algebra import VEC_CARDS, VEC_SUBDECK_COLORS, VEC_SUBDECK_DESCRIPTIONS
from verify_all_decks import (
    verify_differentiability,
    verify_integrals,
    verify_limits_derivatives,
    verify_vectors,
)
from verify_math import run_all_checks as verify_diffeq
from detailed_steps import DETAILED_STEPS
from imported_de_diff_vec import (
    IMPORTED_DE_CARDS,
    IMPORTED_DIFF_CARDS,
    IMPORTED_VEC_CARDS,
)
from imported_int_lim import (
    IMPORTED_INT_CARDS,
    IMPORTED_LIM_CARDS,
)
from steps_clear_diffeq import CLEAR_STEPS_DIFFEQ
from steps_clear_diff import CLEAR_STEPS_DIFF
from steps_clear_integrals import CLEAR_STEPS_INTEGRALS
from steps_clear_limits import CLEAR_STEPS_LIMITS
from steps_clear_vectors import CLEAR_STEPS_VECTORS

CLEAR_STEPS_BY_DECK: dict[str, dict[str, list[tuple[str, str]]]] = {
    "diffeq-ch9": CLEAR_STEPS_DIFFEQ,
    "differentiability-ch5": CLEAR_STEPS_DIFF,
    "integrals-ch7": CLEAR_STEPS_INTEGRALS,
    "limits-derivatives-ch12": CLEAR_STEPS_LIMITS,
    "vector-algebra-ch10": CLEAR_STEPS_VECTORS,
}

PRIORITY_TAGS = ("in-syllabus", "exam-extra", "optional-ncert")


def assert_exclusions(cards: list[dict], forbidden_terms: list[str], deck_id: str) -> None:
    for c in cards:
        blob = " ".join([
            c["subdeck"],
            c["title"],
            c["hint"],
            c["question"],
            c["formula"],
            c["answer"],
            " ".join(r + " " + eq for r, eq in c["steps"]),
            " ".join(c.get("tags", [])),
        ]).lower()
        for term in forbidden_terms:
            if term.lower() in blob:
                raise AssertionError(
                    f"[{deck_id}] Exclusion violation ({term!r}) found in card {c['id']}: {c['title']}"
                )
    print(f"[{deck_id}] Exclusion check passed (zero matches for {forbidden_terms}).")


def prepare_cards(
    *,
    deck_id: str,
    raw_cards: list[dict],
    remove_ids: set[str],
    subdeck_remap: dict[str, str] | None = None,
    card_subdeck_override: dict[str, str] | None = None,
    priority_fn,
) -> list[dict]:
    available_ids = {c["id"] for c in raw_cards}
    missing_remove = remove_ids - available_ids
    if missing_remove:
        raise KeyError(f"[{deck_id}] remove_ids not found: {sorted(missing_remove)}")

    if card_subdeck_override:
        missing_ov = set(card_subdeck_override.keys()) - available_ids
        if missing_ov:
            raise KeyError(f"[{deck_id}] card_subdeck_override IDs not found: {sorted(missing_ov)}")

    out: list[dict] = []
    for raw in raw_cards:
        if raw["id"] in remove_ids:
            continue
        card = deepcopy(raw)

        if card_subdeck_override and card["id"] in card_subdeck_override:
            card["subdeck"] = card_subdeck_override[card["id"]]
        elif subdeck_remap and card["subdeck"] in subdeck_remap:
            card["subdeck"] = subdeck_remap[card["id"]] if card["id"] in subdeck_remap else subdeck_remap[card["subdeck"]]

        if (deck_id, card["id"]) in DETAILED_STEPS:
            card["steps"] = DETAILED_STEPS[(deck_id, card["id"])]

        clear_map = CLEAR_STEPS_BY_DECK.get(deck_id, {})
        if card["id"] in clear_map:
            card["steps"] = clear_map[card["id"]]

        if len(card["steps"]) < 3:
            raise AssertionError(
                f"[{deck_id}] Card {card['id']} has only {len(card['steps'])} steps (< 3 required)."
            )

        priority = priority_fn(card)
        if priority not in PRIORITY_TAGS:
            raise ValueError(f"[{deck_id}] Invalid priority {priority!r} on {card['id']}")
        card["priority"] = priority

        existing_tags = [t for t in card.get("tags", []) if t not in PRIORITY_TAGS]
        card["tags"] = existing_tags + [priority]
        out.append(card)

    deck_ov_keys = {cid for (did, cid) in DETAILED_STEPS if did == deck_id}
    active_ids = {c["id"] for c in out}
    unused_ov = deck_ov_keys - active_ids
    if unused_ov:
        raise KeyError(f"[{deck_id}] Unused DETAILED_STEPS overrides: {sorted(unused_ov)}")

    clear_map = CLEAR_STEPS_BY_DECK.get(deck_id)
    if clear_map is not None:
        unused_clear = set(clear_map) - active_ids
        missing_clear = active_ids - set(clear_map)
        if unused_clear:
            raise KeyError(f"[{deck_id}] Unused CLEAR_STEPS overrides: {sorted(unused_clear)}")
        if missing_clear:
            raise KeyError(f"[{deck_id}] Missing CLEAR_STEPS overrides: {sorted(missing_clear)}")

    counts = {p: sum(1 for c in out if c["priority"] == p) for p in PRIORITY_TAGS}
    step_counts = [len(c["steps"]) for c in out]
    print(
        f"[{deck_id}] Prepared {len(out)} cards (removed {len(remove_ids)}) — "
        f"steps min={min(step_counts)}, avg={sum(step_counts)/len(step_counts):.2f}, max={max(step_counts)} | "
        f"in-syllabus={counts['in-syllabus']}, exam-extra={counts['exam-extra']}, "
        f"optional-ncert={counts['optional-ncert']}"
    )
    return out


def assert_all_exam_questions(all_decks_cards: list[list[dict]]) -> None:
    import re
    seen: set[int] = set()
    for cards in all_decks_cards:
        for c in cards:
            for m in re.finditer(r"Exam Paper Q(\d+)", c.get("source", "")):
                seen.add(int(m.group(1)))
    missing = [q for q in range(1, 27) if q not in seen]
    if missing:
        raise AssertionError(f"Missing Exam Paper questions after trimming: {missing}")
    print("ALL 26 Exam Paper questions (Q1–Q26) verified present across the 5 trimmed decks.")


def main():
    results = []

    # -------------------------------------------------------------------------
    # 1. Differential Equations (Unit III + Exam Paper Q7, Q8, Q19–Q22)
    # -------------------------------------------------------------------------
    de_remove = {
        # Entire word-problem subdeck (not in Unit III or Q1–Q26)
        "app-001", "app-002", "app-003", "app-004", "app-005",
        "app-006", "app-007", "app-008", "app-009",
        # Duplicates of basic derivative rules in Limits / Differentiability
        "ode-009", "ode-010", "ode-011",
        # Partial fractions (user exclusion) + duplicates of Integrals Ch. 7
        "int-001", "int-002", "int-003", "int-004", "int-005", "int-006",
        "int-007", "int-008", "int-009", "int-010", "int-011", "int-012",
        "int-013", "int-014", "int-015", "int-016", "int-017", "int-018",
        "int-019", "int-020", "int-021", "int-022", "int-023",
        "int-025", "int-026", "int-027", "int-028", "int-029", "int-030",
        "int-031", "int-034", "int-035",
        # Extra memorized Ready I.F. lookup cards not tested on Q8/Q21
        "lin-015", "lin-016", "lin-017", "lin-018", "lin-019",
    }
    de_colors = {
        "1. Order, Degree & Solutions": DE_COLORS["1. Order, Degree & Solutions"],
        "2. Variables Separable": DE_COLORS["2. Variables Separable"],
        "3. Homogeneous Equations": DE_COLORS["4. Homogeneous Equations"],
        "4. Linear Equations & I.F.": DE_COLORS["5. Linear Equations & I.F."],
    }
    de_descs = {
        "1. Order, Degree & Solutions": DE_DESCS["1. Order, Degree & Solutions"],
        "2. Variables Separable": "Separable form, antiderivative theorem, exp/log laws, half-angle identity, and Exam Paper Q7 & Q19.",
        "3. Homogeneous Equations": "Homogeneity tests, degree-zero condition, \\(y=vx\\) and \\(x=vy\\), and Exam Paper Q20 & Q22.",
        "4. Linear Equations & I.F.": "Standard linear forms in \\(y\\) and \\(x\\), exact differentials, core I.F.s, \\(\\int te^{\\pm t}\\,dt\\), and Exam Paper Q8 & Q21.",
    }
    de_subdeck_remap = {
        "4. Homogeneous Equations": "3. Homogeneous Equations",
        "5. Linear Equations & I.F.": "4. Linear Equations & I.F.",
    }
    de_card_override = {
        "int-024": "2. Variables Separable",
        "int-032": "4. Linear Equations & I.F.",
        "int-033": "4. Linear Equations & I.F.",
    }

    def de_priority(c: dict) -> str:
        # Linear DEs & I.F. are NOT printed in Unit III, yet tested on Q8 & Q21
        if c["subdeck"] == "4. Linear Equations & I.F.":
            return "exam-extra"
        return "in-syllabus"

    de_cards = prepare_cards(
        deck_id="diffeq-ch9",
        raw_cards=CARDS_PART_1 + CARDS_PART_2 + IMPORTED_DE_CARDS,
        remove_ids=de_remove,
        subdeck_remap=de_subdeck_remap,
        card_subdeck_override=de_card_override,
        priority_fn=de_priority,
    )
    assert_exclusions(
        de_cards,
        ["partial fraction", "cover-up", "cover up"],
        "diffeq-ch9",
    )
    results.append(
        build_deck_package(
            deck_id="diffeq-ch9",
            parent_deck="Differential Equations",
            deck_desc="Introduction of Calculus Unit III (Order/Degree, Separable, Homogeneous) plus Linear DEs & I.F. for Exam Paper Q8 & Q21. Deduplicated; excludes word problems and partial fractions.",
            model_name="Differential Equations Dark Formula Card",
            subdeck_colors=de_colors,
            subdeck_descriptions=de_descs,
            cards=de_cards,
            out_apkg="public/differential-equations-anki.apkg",
            out_json="src/data/deck.json",
            source_pdf="/assets/aistudio/differential-equations-complete-study-material_4ffa8e63.pdf",
            verify_fn=verify_diffeq,
            strict_plain_leaks=False,
        )
    )

    # -------------------------------------------------------------------------
    # 2. Differentiability (Unit I exam extras: Q3, Q12–Q14)
    # -------------------------------------------------------------------------
    diff_remove = {
        # Off-syllabus corner/modulus differentiability tests (diff-001 duplicates lim-035)
        "diff-001", "diff-002", "diff-003", "diff-004",
        "diff-005", "diff-006", "diff-007", "diff-008",
        # Duplicate basic derivative rules already in Limits & Derivatives + 3x3 determinant
        "diff-010", "diff-011", "diff-012", "diff-013", "diff-014", "diff-015",
        "diff-016", "diff-017", "diff-018", "diff-020", "diff-021", "diff-022",
        # Unused niche inverse-trig identities not in Unit I or Q14
        "diff-038", "diff-042", "diff-043", "diff-044", "diff-046",
        # Off-syllabus parametric first derivatives
        "diff-061", "diff-062", "diff-063", "diff-064",
        "diff-065", "diff-066", "diff-067",
        # Excluded implicit differentiation cards
        "diff-027", "diff-028", "diff-029", "diff-030", "diff-031",
    }
    diff_colors = {
        "1. Chain Rule": DIFF_SUBDECK_COLORS["3. Chain Rule & Implicit"],
        "2. Inverse Trig Derivatives": DIFF_SUBDECK_COLORS["4. Inverse Trig Derivatives"],
        "3. Exponential & Log Differentiation": DIFF_SUBDECK_COLORS["5. Exponential & Log Differentiation"],
    }
    diff_descs = {
        "1. Chain Rule": "2-link and 3-link chain rules, composite powers/roots, and multi-layer trigonometric compositions.",
        "2. Inverse Trig Derivatives": "All six inverse-trig derivatives, Ch. 2 trig/substitution identities, and Exam Paper Q14.",
        "3. Exponential & Log Differentiation": r"\(e^x\), \(a^x\), \(\log x\), log laws, \(u^v\), \(x^x\), rule selection, and Exam Paper Q3, Q12 & Q13.",
    }
    diff_subdeck_remap = {
        "3. Chain Rule & Implicit": "1. Chain Rule",
        "4. Inverse Trig Derivatives": "2. Inverse Trig Derivatives",
        "5. Exponential & Log Differentiation": "3. Exponential & Log Differentiation",
    }
    diff_card_override = {
        "diff-068": "3. Exponential & Log Differentiation",
    }
    diff_optional = {
        "diff-035", "diff-036", "diff-037", "diff-039", "diff-040", "diff-045",
        "diff-057", "diff-060",
    }

    def diff_priority(c: dict) -> str:
        if c["id"] in diff_optional:
            return "optional-ncert"
        # Not explicitly named in Unit I text, yet tested directly on Q3, Q12–Q14
        return "exam-extra"

    diff_cards = prepare_cards(
        deck_id="differentiability-ch5",
        raw_cards=DIFF_CARDS + IMPORTED_DIFF_CARDS,
        remove_ids=diff_remove,
        subdeck_remap=diff_subdeck_remap,
        card_subdeck_override=diff_card_override,
        priority_fn=diff_priority,
    )
    assert_exclusions(
        diff_cards,
        ["continuity", "continuous", "discontinu", "second order", "second-order", "d^2y", "y''", "y_2", "f''"],
        "differentiability-ch5",
    )
    results.append(
        build_deck_package(
            deck_id="differentiability-ch5",
            parent_deck="Differentiation",
            deck_desc="Chain rule, inverse-trig, exponential & logarithmic differentiation needed for Exam Paper Q3, Q12–Q14. Excludes continuity, implicit differentiation, 2nd-order derivatives, parametric curves, and duplicates in Limits.",
            model_name="Differentiation Dark Formula Card",
            subdeck_colors=diff_colors,
            subdeck_descriptions=diff_descs,
            cards=diff_cards,
            out_apkg="public/differentiability-anki.apkg",
            out_json="src/data/deck-differentiability.json",
            source_pdf="/assets/aistudio/continuity-and-differentiability-complete-study-material_9fbdd4f8.pdf",
            verify_fn=verify_differentiability,
            strict_plain_leaks=True,
        )
    )

    # -------------------------------------------------------------------------
    # 3. Integrals (Unit II + Exam Paper Q4–Q6, Q15–Q18)
    # -------------------------------------------------------------------------
    int_remove = {
        # Case-study average value formula (not in Unit II or Q1–Q26)
        "int-058",
        # Unused special quadratic / root-quadratic templates
        "int-039", "int-041", "int-042", "int-043",
        "int-046", "int-047", "int-048",
        # Heavy unexamined classic value cards
        "int-068", "int-073",
    }
    int_descs = dict(INT_SUBDECK_DESCRIPTIONS)
    int_descs["3. Special Quadratic Integrals"] = r"Core quadratic forms: \(\frac{1}{x^2-a^2}\), \(\frac{1}{a^2-x^2}\), \(\frac{1}{x^2+a^2}\), and \(\frac{1}{\sqrt{a^2-x^2}}\)."
    int_descs["4. Integration by Parts & Roots"] = r"ILATE rule, \(e^x[f+f']\), cyclic \(e^{ax}\sin bx/\cos bx\), inverse-trig integrals, and Exam Paper Q5 & Q16."
    int_descs["5. Definite Integrals & FTC"] = r"Signed area meaning, FTC 1, FTC 2, limit-substitution rule, and Exam Paper Q17."

    int_optional = {
        "int-036", "int-037",  # useful for DE, optional for Unit II alone
        "int-053", "int-054",  # inverse trig integrals
        "int-069", "int-070", "int-072",  # classic P4 textbook proofs
    }

    def int_priority(c: dict) -> str:
        return "optional-ncert" if c["id"] in int_optional else "in-syllabus"

    int_cards = prepare_cards(
        deck_id="integrals-ch7",
        raw_cards=INT_CARDS + IMPORTED_INT_CARDS,
        remove_ids=int_remove,
        priority_fn=int_priority,
    )
    assert_exclusions(
        int_cards,
        ["partial fraction", "cover-up", "cover up", "ex 7.5", "7.5 q", "table 3"],
        "integrals-ch7",
    )
    results.append(
        build_deck_package(
            deck_id="integrals-ch7",
            parent_deck="Integration",
            deck_desc="Introduction of Calculus Unit II (Indefinite, Substitution, By Parts, Definite & Properties) plus Exam Paper Q4–Q6 & Q15–Q18. Excludes partial fractions and unused quadratic root formulas.",
            model_name="Integration Dark Formula Card",
            subdeck_colors=INT_SUBDECK_COLORS,
            subdeck_descriptions=int_descs,
            cards=int_cards,
            out_apkg="public/integrals-anki.apkg",
            out_json="src/data/deck-integrals.json",
            source_pdf="/assets/aistudio/integrals-complete-study-material_0471e0ac.pdf",
            verify_fn=verify_integrals,
            strict_plain_leaks=True,
        )
    )

    # -------------------------------------------------------------------------
    # 4. Limits and Derivatives (Unit I + Exam Paper Q1, Q2, Q11)
    # -------------------------------------------------------------------------
    lim_remove = {
        "lim-008",  # greatest integer [x] jump limit
        "lim-014",  # binomial expansion
        "lim-054",  # linear rational shortcut
        "lim-055",  # (1-cos x)/(1+cos x) shortcut
    }
    lim_descs = dict(LIM_SUBDECK_DESCRIPTIONS)
    lim_descs["1. Limit Concept & Algebra"] = r"Limit existence (LHL = RHL), algebra of limits, \(0/0\) factor/cancel, modulus jump, and method-selection map."
    lim_descs["2. Algebraic Standard Limits"] = r"\(\frac{x^n-a^n}{x-a}\), \((1+x)^n\), rational power limit ratios, square-root differences, and sum/diff of cubes."
    lim_descs["6. Derivative Rules & Trig Derivatives"] = r"Sum/difference, product, quotient, all six trigonometric derivatives, and \((\sin^n x)'\)."

    def lim_priority(c: dict) -> str:
        # Q11 one-sided oscillatory exponential limit goes beyond basic Unit I wording
        if c["id"] == "lim-058":
            return "exam-extra"
        return "in-syllabus"

    lim_cards = prepare_cards(
        deck_id="limits-derivatives-ch12",
        raw_cards=LIM_CARDS + IMPORTED_LIM_CARDS,
        remove_ids=lim_remove,
        priority_fn=lim_priority,
    )
    results.append(
        build_deck_package(
            deck_id="limits-derivatives-ch12",
            parent_deck="Limits & Derivatives",
            deck_desc="Introduction of Calculus Unit I (Limits, Rate of Change, First Principle, Trig & Rule-Based Derivatives) plus Exam Paper Q1, Q2 & Q11.",
            model_name="Limits & Derivatives Dark Formula Card",
            subdeck_colors=LIM_SUBDECK_COLORS,
            subdeck_descriptions=lim_descs,
            cards=lim_cards,
            out_apkg="public/limits-and-derivatives-anki.apkg",
            out_json="src/data/deck-limits-derivatives.json",
            source_pdf="/assets/aistudio/limits-and-derivatives-complete-study-material_f79ce2f0.pdf",
            verify_fn=verify_limits_derivatives,
            strict_plain_leaks=True,
        )
    )

    # -------------------------------------------------------------------------
    # 5. Vector Algebra (Unit IV + Exam Paper Q9, Q10, Q23–Q26)
    # -------------------------------------------------------------------------
    vec_remove = {
        # Non-midpoint section formula (not in Unit IV)
        "vec-020", "vec-021", "vec-023",
        # Off-syllabus extras
        "vec-032", "vec-033", "vec-039", "vec-040",
        # Duplicate of vec-055 (Exam Paper Q10)
        "vec-041",
    }
    vec_colors = {
        "1. Position Vectors & Direction Cosines": VEC_SUBDECK_COLORS["1. Position Vectors & Direction Cosines"],
        "2. Addition, Components & Collinearity": VEC_SUBDECK_COLORS["2. Addition, Components & Collinearity"],
        "3. Midpoint Identities": VEC_SUBDECK_COLORS["3. Section Formula"],
        "4. Dot Product & Projection": VEC_SUBDECK_COLORS["4. Dot Product & Projection"],
        "5. Dot Identities": VEC_SUBDECK_COLORS["5. Dot Identities & Inequalities"],
        "6. Cross Product, Areas & Values": VEC_SUBDECK_COLORS["6. Cross Product, Areas & Values"],
    }
    vec_descs = {
        "1. Position Vectors & Direction Cosines": VEC_SUBDECK_DESCRIPTIONS["1. Position Vectors & Direction Cosines"],
        "2. Addition, Components & Collinearity": VEC_SUBDECK_DESCRIPTIONS["2. Addition, Components & Collinearity"],
        "3. Midpoint Identities": "Midpoint formula and Exam Paper Q23 & Q24 vector midpoint proofs.",
        "4. Dot Product & Projection": r"\(\vec{a}\cdot\vec{b}\), angle, perpendicularity, component form, scalar & vector projection, and Exam Paper Q25.",
        "5. Dot Identities": r"\(|\vec{a}\pm\vec{b}|^2\), \(|\vec{a}+\vec{b}+\vec{c}|^2\), unit-vector distance, and Exam Paper Q10.",
        "6. Cross Product, Areas & Values": r"\(\vec{a}\times\vec{b}\), cyclic \(\hat{i},\hat{j},\hat{k}\), determinant, Lagrange's identity, areas, distributivity, and Exam Paper Q26.",
    }
    vec_subdeck_remap = {
        "3. Section Formula": "3. Midpoint Identities",
        "5. Dot Identities & Inequalities": "5. Dot Identities",
    }
    vec_optional = {
        "vec-052",  # parallelogram area from diagonals
        "vec-053",  # scalar triple basis cyclic identity
    }

    def vec_priority(c: dict) -> str:
        return "optional-ncert" if c["id"] in vec_optional else "in-syllabus"

    vec_cards = prepare_cards(
        deck_id="vector-algebra-ch10",
        raw_cards=VEC_CARDS + IMPORTED_VEC_CARDS,
        remove_ids=vec_remove,
        subdeck_remap=vec_subdeck_remap,
        priority_fn=vec_priority,
    )
    results.append(
        build_deck_package(
            deck_id="vector-algebra-ch10",
            parent_deck="Vector Algebra",
            deck_desc="Introduction of Calculus Unit IV (Vectors, d.c.s/d.r.s, Types, Addition, Dot & Cross Products) plus Exam Paper Q9, Q10 & Q23–Q26. Deduplicated; non-midpoint section formula and unused extras removed.",
            model_name="Vector Algebra Dark Formula Card",
            subdeck_colors=vec_colors,
            subdeck_descriptions=vec_descs,
            cards=vec_cards,
            out_apkg="public/vector-algebra-anki.apkg",
            out_json="src/data/deck-vector-algebra.json",
            source_pdf="/assets/aistudio/vector-algebra-complete-study-material_a7008c00.pdf",
            verify_fn=verify_vectors,
            strict_plain_leaks=True,
        )
    )

    assert_all_exam_questions([de_cards, diff_cards, int_cards, lim_cards, vec_cards])

    total = sum(r["cards"] for r in results)
    print(f"\nSUMMARY: Built {len(results)} Anki decks totaling {total} verified cards:")
    for r in results:
        print(f"  - {r['parentDeck']}: {r['cards']} cards, {r['subdecks']} subdecks, {r['sizeKb']} KB ({r['apkg']})")


if __name__ == "__main__":
    main()
