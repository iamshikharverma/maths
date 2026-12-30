import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';
import katex from 'katex';
import { ALL_DECKS, TOTAL_CARDS_ALL_DECKS } from '../data/decks';
import {
  computeProgressStats,
  extractAllMathExpressions,
  filterCards,
  formatRecallLatex,
  getCardPriority,
  parseMathSegments,
} from './deck';

test('all 5 decks enforce structural requirements (<= 6 subdecks, no FrontSide, unique IDs)', () => {
  assert.equal(ALL_DECKS.length, 5);
  assert.equal(TOTAL_CARDS_ALL_DECKS, 404);

  assert.deepEqual(
    ALL_DECKS.map((d) => d.title),
    ['Differential Equations', 'Differentiation', 'Integration', 'Limits & Derivatives', 'Vector Algebra'],
  );
  assert.deepEqual(
    ALL_DECKS.map((d) => d.data.parentDeck),
    ['Differential Equations', 'Differentiation', 'Integration', 'Limits & Derivatives', 'Vector Algebra'],
  );

  const expectedCounts: Record<string, { cards: number; subdecks: number }> = {
    'diffeq-ch9': { cards: 70, subdecks: 4 },
    'differentiability-ch5': { cards: 57, subdecks: 3 },
    'integrals-ch7': { cards: 122, subdecks: 6 },
    'limits-derivatives-ch12': { cards: 96, subdecks: 6 },
    'vector-algebra-ch10': { cards: 59, subdecks: 6 },
  };

  for (const entry of ALL_DECKS) {
    const deck = entry.data;
    const exp = expectedCounts[entry.id];
    assert.ok(deck.subdecks.length >= 1 && deck.subdecks.length <= 6, `${entry.id} subdeck count`);
    assert.equal(deck.subdecks.length, exp.subdecks, `${entry.id} expected ${exp.subdecks} subdecks`);
    assert.equal(deck.totalCards, exp.cards, `${entry.id} unexpected totalCards`);
    assert.equal(deck.totalCards, deck.cards.length, `${entry.id} totalCards mismatch`);

    const subdeckSet = new Set(deck.subdecks.map((s) => s.name));
    const ids = new Set<string>();
    for (const card of deck.cards) {
      assert.ok(!ids.has(card.id), `duplicate card id in ${entry.id}: ${card.id}`);
      ids.add(card.id);
      assert.ok(subdeckSet.has(card.subdeck), `unknown subdeck in ${entry.id}: ${card.subdeck}`);
      assert.ok(!card.backHtml.includes('{{FrontSide}}'), `FrontSide found in ${entry.id}:${card.id}`);
      assert.ok(card.frontHtml.startsWith('<div class="de-card"'), `front wrapper missing in ${card.id}`);
      assert.ok(card.backHtml.startsWith('<div class="de-card"'), `back wrapper missing in ${card.id}`);
      assert.ok(card.steps.length >= 3, `card ${entry.id}:${card.id} must have at least 3 worked steps (got ${card.steps.length})`);
    }
  }
});

test('explicit user exclusions hold for Differentiation, Integration, and Differential Equations decks', () => {
  const diffDeck = ALL_DECKS.find((d) => d.id === 'differentiability-ch5')!.data;
  const removedImplicitIds = new Set(['diff-027', 'diff-028', 'diff-029', 'diff-030', 'diff-031']);
  const diffForbidden = ['continuity', 'continuous', 'discontinu', 'second order', 'second-order', 'd^2y', "y''", 'y_2', "f''"];
  for (const card of diffDeck.cards) {
    assert.ok(!removedImplicitIds.has(card.id), `Removed implicit differentiation card still present: ${card.id}`);
    const text = [
      card.subdeck, card.title, card.hint, card.question, card.formula, card.answer,
      ...card.steps.flatMap((s) => [s.reason, s.equation]),
    ].join(' ').toLowerCase();
    for (const term of diffForbidden) {
      assert.ok(!text.includes(term), `Exclusion violation (${term}) in ${card.id}`);
    }
  }

  for (const id of ['integrals-ch7', 'diffeq-ch9']) {
    const deck = ALL_DECKS.find((d) => d.id === id)!.data;
    const pfForbidden = ['partial fraction', 'cover-up', 'cover up', 'ex 7.5', '7.5 q', 'table 3'];
    for (const card of deck.cards) {
      const text = [
        card.subdeck, card.title, card.hint, card.question, card.formula, card.answer,
        ...card.steps.flatMap((s) => [s.reason, s.equation]),
      ].join(' ').toLowerCase();
      for (const term of pfForbidden) {
        assert.ok(!text.includes(term), `Exclusion violation (${term}) in ${id}:${card.id}`);
      }
    }
  }
});

test('all 26 exam paper questions (Exam Paper Q1-Q26) are included across the 5 trimmed decks', () => {
  const seen = new Set<number>();
  for (const entry of ALL_DECKS) {
    for (const card of entry.data.cards) {
      const matches = card.source.matchAll(/Exam Paper Q(\d+)/g);
      for (const m of matches) {
        seen.add(Number(m[1]));
      }
    }
  }
  const missing: number[] = [];
  for (let q = 1; q <= 26; q += 1) {
    if (!seen.has(q)) missing.push(q);
  }
  assert.deepEqual(missing, [], `Missing Exam Paper questions: ${missing.join(', ')}`);
});

test('every card has exactly one syllabus priority tag matching expected totals', () => {
  const totals = { 'in-syllabus': 0, 'exam-extra': 0, 'optional-ncert': 0 };
  for (const entry of ALL_DECKS) {
    for (const card of entry.data.cards) {
      const hits = (['in-syllabus', 'exam-extra', 'optional-ncert'] as const).filter((t) =>
        card.tags.includes(t),
      );
      assert.equal(hits.length, 1, `card ${entry.id}:${card.id} must have exactly one priority tag`);
      assert.equal(getCardPriority(card), hits[0]);
      totals[hits[0]] += 1;
    }
  }
  assert.deepEqual(totals, {
    'in-syllabus': 313,
    'exam-extra': 74,
    'optional-ncert': 17,
  });
});

test('cross-chapter prerequisite and method-selection cards are preserved across all 5 decks', () => {
  const prereqCount = ALL_DECKS.flatMap((d) => d.data.cards).filter((c) => c.tags.includes('prerequisite')).length;
  const methodCount = ALL_DECKS.flatMap((d) => d.data.cards).filter((c) => c.tags.includes('method-selection')).length;
  assert.equal(prereqCount, 15, `expected 15 prerequisite cards, got ${prereqCount}`);
  assert.equal(methodCount, 14, `expected 14 method-selection cards, got ${methodCount}`);
});

test('every LaTeX expression and recall prompt across all 404 cards parses cleanly in KaTeX', () => {
  let count = 0;
  const failures: string[] = [];

  for (const entry of ALL_DECKS) {
    for (const card of entry.data.cards) {
      const expressions = [
        ...extractAllMathExpressions(card),
        { field: 'recallLatex', expr: formatRecallLatex(card.lhs), display: true },
      ];
      for (const item of expressions) {
        count += 1;
        try {
          katex.renderToString(item.expr, {
            displayMode: item.display,
            throwOnError: true,
            strict: 'ignore',
            trust: false,
          });
        } catch (err) {
          failures.push(`${entry.id}:${card.id}.${item.field}: ${(err as Error).message} :: ${item.expr}`);
        }
      }
    }
  }

  assert.ok(count > 1800, `expected >1800 math expressions across 5 decks, got ${count}`);
  assert.deepEqual(failures, [], `LaTeX syntax errors found:\n${failures.join('\n')}`);
});

test('all 5 exported .apkg files exist in public/ and are valid ZIP archives', () => {
  for (const entry of ALL_DECKS) {
    const apkgPath = path.resolve(process.cwd(), 'public', entry.downloadFilename);
    assert.ok(fs.existsSync(apkgPath), `.apkg file missing: ${entry.downloadFilename}`);
    const buf = fs.readFileSync(apkgPath);
    assert.ok(buf.length > 10000, `.apkg unexpectedly small (${entry.downloadFilename}): ${buf.length} bytes`);
    assert.equal(buf[0], 0x50);
    assert.equal(buf[1], 0x4b);
    assert.equal(buf[2], 0x03);
    assert.equal(buf[3], 0x04);
  }
});

test('parseMathSegments handles mixed inline and display MathJax delimiters', () => {
  const segs = parseMathSegments('Solve \\(y\' = x\\) using \\[\\int x\\,dx = \\frac{x^2}{2}\\] now.');
  assert.equal(segs.length, 5);
  assert.deepEqual(segs[0], { type: 'text', value: 'Solve ' });
  assert.deepEqual(segs[1], { type: 'inline', value: "y' = x" });
  assert.deepEqual(segs[2], { type: 'text', value: ' using ' });
  assert.deepEqual(segs[3], { type: 'display', value: '\\int x\\,dx = \\frac{x^2}{2}' });
  assert.deepEqual(segs[4], { type: 'text', value: ' now.' });
});

test('filterCards and computeProgressStats handle subdeck, priority, and mastery filters accurately', () => {
  const diffEq = ALL_DECKS[0].data;
  const linearOnly = filterCards(diffEq.cards, {
    subdeck: '4. Linear Equations & I.F.',
    query: '',
  });
  assert.equal(linearOnly.length, 24);

  const examExtraOnly = filterCards(diffEq.cards, {
    subdeck: 'all',
    priority: 'exam-extra',
    query: '',
  });
  assert.equal(examExtraOnly.length, 24);

  const secQuery = filterCards(diffEq.cards, {
    subdeck: '4. Linear Equations & I.F.',
    query: 'tan x',
  });
  assert.ok(secQuery.length >= 1);
  assert.ok(secQuery.some((c) => c.id === 'lin-013'));

  const mastered = new Set(['lin-001', 'lin-002', 'lin-003']);
  const unmastered = filterCards(diffEq.cards, {
    subdeck: '4. Linear Equations & I.F.',
    query: '',
    onlyUnmastered: true,
    masteredIds: mastered,
  });
  assert.equal(unmastered.length, 21);

  const stats = computeProgressStats(diffEq.cards, mastered);
  assert.deepEqual(stats, { total: 70, mastered: 3, remaining: 67, percent: 4 });
});
