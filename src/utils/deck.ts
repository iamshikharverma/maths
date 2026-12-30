export interface DeckStep {
  reason: string;
  equation: string;
}

export type PriorityTag = 'in-syllabus' | 'exam-extra' | 'optional-ncert';

export interface DeckCard {
  id: string;
  subdeck: string;
  title: string;
  lhs: string;
  hint: string;
  formula: string;
  question: string;
  source: string;
  steps: DeckStep[];
  answer: string;
  tags: string[];
  priority?: PriorityTag;
  accent: string;
  frontHtml: string;
  backHtml: string;
}

export const PRIORITY_LABELS: Record<PriorityTag, string> = {
  'in-syllabus': 'In syllabus',
  'exam-extra': 'Exam extra',
  'optional-ncert': 'Optional NCERT',
};

export function getCardPriority(card: DeckCard): PriorityTag {
  if (card.priority) return card.priority;
  if (card.tags.includes('exam-extra')) return 'exam-extra';
  if (card.tags.includes('optional-ncert')) return 'optional-ncert';
  return 'in-syllabus';
}

export interface SubdeckInfo {
  name: string;
  fullName: string;
  accent: string;
  description: string;
  count: number;
}

export interface DeckData {
  parentDeck: string;
  modelName: string;
  downloadPath: string;
  sourcePdf: string;
  totalCards: number;
  subdecks: SubdeckInfo[];
  ankiCss: string;
  cards: DeckCard[];
}

export type MathSegment =
  | { type: 'text'; value: string }
  | { type: 'inline'; value: string }
  | { type: 'display'; value: string };

/**
 * Splits a MathJax-formatted string containing \( ... \) and \[ ... \]
 * into typed segments without touching non-math text.
 */
export function parseMathSegments(input: string): MathSegment[] {
  const segments: MathSegment[] = [];
  let i = 0;
  let buffer = '';

  const flushText = () => {
    if (buffer) {
      segments.push({ type: 'text', value: buffer });
      buffer = '';
    }
  };

  while (i < input.length) {
    if (input[i] === '\\' && input[i + 1] === '(') {
      const end = input.indexOf('\\)', i + 2);
      if (end !== -1) {
        flushText();
        segments.push({ type: 'inline', value: input.slice(i + 2, end) });
        i = end + 2;
        continue;
      }
    }
    if (input[i] === '\\' && input[i + 1] === '[') {
      const end = input.indexOf('\\]', i + 2);
      if (end !== -1) {
        flushText();
        segments.push({ type: 'display', value: input.slice(i + 2, end) });
        i = end + 2;
        continue;
      }
    }
    buffer += input[i];
    i += 1;
  }
  flushText();
  return segments;
}

export function extractAllMathExpressions(card: DeckCard): Array<{ field: string; expr: string; display: boolean }> {
  const results: Array<{ field: string; expr: string; display: boolean }> = [];

  const collectText = (field: string, text: string) => {
    for (const seg of parseMathSegments(text)) {
      if (seg.type === 'inline') results.push({ field, expr: seg.value, display: false });
      if (seg.type === 'display') results.push({ field, expr: seg.value, display: true });
    }
  };

  collectText('title', card.title);
  collectText('hint', card.hint);
  collectText('question', card.question);
  results.push({ field: 'lhs', expr: card.lhs, display: true });
  results.push({ field: 'formula', expr: card.formula, display: true });
  results.push({ field: 'answer', expr: card.answer, display: true });

  card.steps.forEach((step, idx) => {
    collectText(`step${idx + 1}.reason`, step.reason);
    results.push({ field: `step${idx + 1}.equation`, expr: step.equation, display: true });
  });

  return results;
}

export type CardFilterOptions = {
  subdeck: string;
  priority?: 'all' | PriorityTag;
  query: string;
  onlyUnmastered?: boolean;
  masteredIds?: Set<string>;
};

export function filterCards(cards: DeckCard[], opts: CardFilterOptions): DeckCard[] {
  const normalizedQuery = opts.query.trim().toLowerCase();
  const priorityFilter = opts.priority ?? 'all';
  return cards.filter((card) => {
    if (opts.subdeck !== 'all' && card.subdeck !== opts.subdeck) {
      return false;
    }
    if (priorityFilter !== 'all' && getCardPriority(card) !== priorityFilter) {
      return false;
    }
    if (opts.onlyUnmastered && opts.masteredIds?.has(card.id)) {
      return false;
    }
    if (!normalizedQuery) {
      return true;
    }
    const haystack = [
      card.title,
      card.source,
      card.subdeck,
      card.question,
      card.hint,
      card.formula,
      card.tags.join(' '),
    ]
      .join(' ')
      .toLowerCase();
    return haystack.includes(normalizedQuery);
  });
}

export function formatRecallLatex(lhs: string): string {
  const stripped = lhs.trim();
  if (stripped.endsWith('\\implies') || stripped.endsWith('\\iff')) {
    return `${stripped}\\ ?`;
  }
  if (stripped.endsWith('?')) {
    return stripped;
  }
  if (stripped.startsWith('\\text{Order of }')) {
    return `${stripped}\\ \\implies \\text{Order} = \\ ?`;
  }
  if (stripped.includes('\\text{I.F. when }')) {
    const cond = stripped.replace('\\text{I.F. when }', '').trim();
    return `\\left.\\text{I.F.}\\right|_{${cond}} = \\ ?`;
  }
  if (stripped.startsWith('\\left[1 +')) {
    return `${stripped}\\ \\implies \\text{polynomial form:}\\ ?`;
  }
  if (stripped.includes('=')) {
    if (
      stripped.includes('\\implies') ||
      stripped.includes('\\text{ then }') ||
      stripped.includes('\\text{ for }') ||
      stripped.includes('\\text{ when }')
    ) {
      return `${stripped} = \\ ?`;
    }
    return `${stripped} \\iff \\ ?`;
  }
  return `${stripped} = \\ ?`;
}

export function computeProgressStats(cards: DeckCard[], masteredIds: Set<string>) {
  const total = cards.length;
  const mastered = cards.reduce((acc, c) => acc + (masteredIds.has(c.id) ? 1 : 0), 0);
  const percent = total === 0 ? 0 : Math.round((mastered / total) * 100);
  return { total, mastered, remaining: total - mastered, percent };
}
