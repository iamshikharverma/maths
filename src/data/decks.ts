import diffEqJson from './deck.json';
import diffJson from './deck-differentiability.json';
import intJson from './deck-integrals.json';
import limJson from './deck-limits-derivatives.json';
import vecJson from './deck-vector-algebra.json';
import type { DeckData } from '../utils/deck';

export interface DeckCollectionEntry {
  id: string;
  shortLabel: string;
  title: string;
  eyebrow: string;
  description: string;
  exclusionNote?: string;
  downloadFilename: string;
  sizeKb: string;
  accent: string;
  storageKey: string;
  data: DeckData;
}

export const ALL_DECKS: DeckCollectionEntry[] = [
  {
    id: 'diffeq-ch9',
    shortLabel: 'DiffEq · Unit III',
    title: 'Differential Equations Anki Deck',
    eyebrow: 'MDM-MAT-751-301 · Unit III + Exam Paper Q7, Q8, Q19–Q22',
    description:
      'Order & degree, separable, homogeneous, and exam-tested linear DEs with core integrating factors, log anchors, method-selection maps, and Exam Paper Q7, Q8, Q19–Q22 worked solutions.',
    exclusionNote: 'Excludes word problems, partial fractions, and duplicate basic integrals/derivatives.',
    downloadFilename: 'differential-equations-anki.apkg',
    sizeKb: '37 KB',
    accent: '#38bdf8',
    storageKey: 'diffeq_anki_mastered_v1',
    data: diffEqJson as unknown as DeckData,
  },
  {
    id: 'differentiability-ch5',
    shortLabel: 'Diff Extras · Unit I',
    title: 'Differentiability Anki Deck',
    eyebrow: 'MDM-MAT-751-301 · Unit I Exam Extras (Q3, Q12–Q14)',
    description:
      'Chain rule, implicit differentiation, inverse-trig derivatives & Ch. 2 identities, exponential/logarithmic differentiation, rule-selection maps, and Exam Paper Q3, Q12–Q14 solutions.',
    exclusionNote: 'Excludes continuity, 2nd-order derivatives, parametric curves, corner tests, and duplicates in Limits.',
    downloadFilename: 'differentiability-anki.apkg',
    sizeKb: '30 KB',
    accent: '#34d399',
    storageKey: 'anki_mastered_v1_differentiability_ch5',
    data: diffJson as unknown as DeckData,
  },
  {
    id: 'integrals-ch7',
    shortLabel: 'Integrals · Unit II',
    title: 'Integrals Anki Deck',
    eyebrow: 'MDM-MAT-751-301 · Unit II + Exam Paper Q4–Q6, Q15–Q18',
    description:
      'Standard integrals, substitutions, polynomial division, root-sign rules, method-selection maps, by-parts, FTC, properties P0–P6, and Exam Paper Q4–Q6, Q15–Q18 worked solutions.',
    exclusionNote: 'Excludes partial fractions, average value, and unused quadratic root-form templates.',
    downloadFilename: 'integrals-anki.apkg',
    sizeKb: '57 KB',
    accent: '#fbbf24',
    storageKey: 'anki_mastered_v1_integrals_ch7',
    data: intJson as unknown as DeckData,
  },
  {
    id: 'limits-derivatives-ch12',
    shortLabel: 'Limits & Deriv · Unit I',
    title: 'Limits & Derivatives Anki Deck',
    eyebrow: 'MDM-MAT-751-301 · Unit I + Exam Paper Q1, Q2, Q11',
    description:
      'Standard algebraic, trig, exp & log limits, allied angles, sector/triangle areas, Sandwich Theorem proof, 0/0 method-selection map, first principles, derivative rules, and Exam Paper Q1, Q2, Q11.',
    exclusionNote: 'Excludes greatest integer jumps, binomial expansion, and redundant minor shortcuts.',
    downloadFilename: 'limits-and-derivatives-anki.apkg',
    sizeKb: '44 KB',
    accent: '#c084fc',
    storageKey: 'anki_mastered_v1_limits_ch12',
    data: limJson as unknown as DeckData,
  },
  {
    id: 'vector-algebra-ch10',
    shortLabel: 'Vectors · Unit IV',
    title: 'Vector Algebra Anki Deck',
    eyebrow: 'MDM-MAT-751-301 · Unit IV + Exam Paper Q9, Q10, Q23–Q26',
    description:
      'Direction cosines, addition laws, collinearity, midpoint identities, dot & cross products, distributivity, dot-vs-cross strategy, areas, and Exam Paper Q9, Q10, Q23–Q26 proofs.',
    exclusionNote: 'Excludes non-midpoint section formula, duplicate equal-diagonals card, work done, and inequalities.',
    downloadFilename: 'vector-algebra-anki.apkg',
    sizeKb: '32 KB',
    accent: '#2dd4bf',
    storageKey: 'anki_mastered_v1_vectors_ch10',
    data: vecJson as unknown as DeckData,
  },
];

export const TOTAL_CARDS_ALL_DECKS = ALL_DECKS.reduce((sum, d) => sum + d.data.totalCards, 0);
