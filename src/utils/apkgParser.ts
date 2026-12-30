import JSZip from 'jszip';
import initSqlJs, { type SqlJsStatic } from 'sql.js';
import sqlWasmUrl from 'sql.js/dist/sql-wasm.wasm?url';
import type { DeckCard } from './deck';

export interface UploadedNote {
  id: string;
  deck: string;
  modelName: string;
  fields: string[];
  frontText: string;
  backText: string;
  tags: string[];
}

export interface ParsedUploadedDeck {
  fileName: string;
  format: 'apkg' | 'text' | 'json';
  deckNames: string[];
  totalNotes: number;
  totalCards: number;
  notes: UploadedNote[];
  warnings: string[];
}

export type MatchStatus = 'matched' | 'partial' | 'missing';

export interface ComparedNote {
  note: UploadedNote;
  status: MatchStatus;
  score: number;
  bestMatch: {
    deckId: string;
    deckLabel: string;
    card: DeckCard;
  } | null;
}

export interface ComparisonSummary {
  total: number;
  matched: number;
  partial: number;
  missing: number;
  results: ComparedNote[];
}

export interface BuiltInCardRef {
  deckId: string;
  deckLabel: string;
  card: DeckCard;
}

let sqlPromise: Promise<SqlJsStatic> | null = null;

function getSql(): Promise<SqlJsStatic> {
  if (!sqlPromise) {
    sqlPromise = initSqlJs({
      locateFile: () => sqlWasmUrl,
    });
  }
  return sqlPromise;
}

const HTML_ENTITIES: Record<string, string> = {
  amp: '&',
  lt: '<',
  gt: '>',
  quot: '"',
  apos: "'",
  nbsp: ' ',
  times: '×',
  middot: '·',
  minus: '-',
  ndash: '–',
  mdash: '—',
  rarr: '→',
  larr: '←',
  rArr: '⇒',
  iff: '⇔',
  le: '≤',
  ge: '≥',
  ne: '≠',
  int: '∫',
  infty: '∞',
  pi: 'π',
  theta: 'θ',
  alpha: 'α',
  beta: 'β',
};

function decodeEntities(input: string): string {
  return input
    .replace(/&#(\d+);/g, (_, dec) => {
      const code = Number(dec);
      return Number.isFinite(code) ? String.fromCodePoint(code) : '';
    })
    .replace(/&#x([0-9a-fA-F]+);/g, (_, hex) => {
      const code = Number.parseInt(hex, 16);
      return Number.isFinite(code) ? String.fromCodePoint(code) : '';
    })
    .replace(/&([a-zA-Z]+);/g, (match, name) => HTML_ENTITIES[name] ?? match);
}

/**
 * Converts Anki HTML field content to readable plain text while preserving
 * LaTeX delimiters (\( ... \), \[ ... \], $$ ... $$, $ ... $).
 */
export function stripAnkiHtml(raw: string): string {
  if (!raw) return '';
  let text = raw
    .replace(/<style[\s\S]*?<\/style>/gi, ' ')
    .replace(/<script[\s\S]*?<\/script>/gi, ' ')
    .replace(/<br\s*\/?>/gi, '\n')
    .replace(/<\/(p|div|li|tr|h[1-6])>/gi, '\n')
    .replace(/<li[^>]*>/gi, '• ')
    .replace(/\[sound:[^\]]*\]/gi, '')
    .replace(/<img[^>]*alt=["']([^"']*)["'][^>]*>/gi, ' [Image: $1] ')
    .replace(/<img[^>]*>/gi, ' [Image] ')
    .replace(/<[^>]+>/g, '');

  text = decodeEntities(text);
  // Collapse excessive whitespace while preserving single line breaks
  return text
    .split('\n')
    .map((line) => line.replace(/[ \t]+/g, ' ').trim())
    .filter((line) => line.length > 0)
    .join('\n')
    .trim();
}

function tableExists(db: InstanceType<SqlJsStatic['Database']>, tableName: string): boolean {
  const res = db.exec(
    `SELECT name FROM sqlite_master WHERE type='table' AND name='${tableName.replace(/'/g, "''")}'`,
  );
  return res.length > 0 && res[0].values.length > 0;
}

async function parseApkgFile(file: File): Promise<ParsedUploadedDeck> {
  const warnings: string[] = [];
  const arrayBuffer = await file.arrayBuffer();
  const zip = await JSZip.loadAsync(arrayBuffer);

  const entryNames = Object.keys(zip.files);
  const anki21 = zip.file('collection.anki21');
  const anki2 = zip.file('collection.anki2');
  const anki21b = zip.file('collection.anki21b');

  // Newer Anki exports include a dummy collection.anki2 stub plus a zstd-compressed collection.anki21b
  const dbEntry = anki21 ?? anki2;
  if (!dbEntry && anki21b) {
    throw new Error(
      'This .apkg uses Anki’s compressed zstd format (collection.anki21b). In Anki Desktop, re-export with “Support older Anki versions” checked, or export as “Notes in Plain Text (.txt)”.',
    );
  }
  if (!dbEntry) {
    throw new Error(
      `No Anki SQLite collection found inside ${file.name} (found: ${entryNames.slice(0, 5).join(', ') || 'empty archive'}).`,
    );
  }

  const dbBytes = new Uint8Array(await dbEntry.async('uint8array'));
  const SQL = await getSql();
  const db = new SQL.Database(dbBytes);

  try {
    const deckMap = new Map<string, string>();
    const modelMap = new Map<string, { name: string; fieldNames: string[] }>();

    // Legacy / standard JSON metadata in `col` table
    if (tableExists(db, 'col')) {
      const colRes = db.exec('SELECT decks, models FROM col LIMIT 1');
      if (colRes.length > 0 && colRes[0].values.length > 0) {
        const [decksRaw, modelsRaw] = colRes[0].values[0];
        if (typeof decksRaw === 'string' && decksRaw.trim()) {
          try {
            const parsedDecks = JSON.parse(decksRaw) as Record<string, { name?: string }>;
            for (const [id, info] of Object.entries(parsedDecks)) {
              if (info?.name) deckMap.set(id, info.name);
            }
          } catch {
            warnings.push('Could not parse legacy decks metadata.');
          }
        }
        if (typeof modelsRaw === 'string' && modelsRaw.trim()) {
          try {
            const parsedModels = JSON.parse(modelsRaw) as Record<
              string,
              { name?: string; flds?: Array<{ name?: string }> }
            >;
            for (const [id, info] of Object.entries(parsedModels)) {
              modelMap.set(id, {
                name: info?.name ?? 'Note',
                fieldNames: Array.isArray(info?.flds)
                  ? info.flds.map((f) => f?.name ?? '')
                  : [],
              });
            }
          } catch {
            warnings.push('Could not parse legacy note-type metadata.');
          }
        }
      }
    }

    // Newer normalized tables (schema v18+)
    if (deckMap.size === 0 && tableExists(db, 'decks')) {
      const dRes = db.exec('SELECT id, name FROM decks');
      if (dRes.length > 0) {
        for (const row of dRes[0].values) {
          if (row[0] != null && typeof row[1] === 'string') {
            deckMap.set(String(row[0]), row[1].replace(/\x1f/g, '::'));
          }
        }
      }
    }
    if (modelMap.size === 0 && tableExists(db, 'notetypes')) {
      const mRes = db.exec('SELECT id, name FROM notetypes');
      if (mRes.length > 0) {
        for (const row of mRes[0].values) {
          if (row[0] != null && typeof row[1] === 'string') {
            modelMap.set(String(row[0]), { name: row[1], fieldNames: [] });
          }
        }
      }
    }

    // Map noteId -> primary deck name via cards table
    const noteDeckMap = new Map<string, string>();
    let totalCards = 0;
    if (tableExists(db, 'cards')) {
      const cRes = db.exec('SELECT nid, did FROM cards');
      if (cRes.length > 0) {
        totalCards = cRes[0].values.length;
        for (const row of cRes[0].values) {
          const nid = String(row[0]);
          const did = String(row[1]);
          if (!noteDeckMap.has(nid)) {
            noteDeckMap.set(nid, deckMap.get(did) ?? 'Default');
          }
        }
      }
    }

    const notes: UploadedNote[] = [];
    if (tableExists(db, 'notes')) {
      const nRes = db.exec('SELECT id, mid, flds, tags FROM notes');
      if (nRes.length > 0) {
        for (const row of nRes[0].values) {
          const nid = String(row[0]);
          const mid = String(row[1]);
          const rawFlds = typeof row[2] === 'string' ? row[2] : '';
          const rawTags = typeof row[3] === 'string' ? row[3] : '';
          const fields = rawFlds.split('\x1f').map((f) => stripAnkiHtml(f));
          const nonEmpty = fields.filter((f) => f.length > 0);
          const frontText = nonEmpty[0] ?? '';
          const backText = nonEmpty.slice(1).join('\n\n');
          const tags = rawTags
            .split(/\s+/)
            .map((t) => t.trim())
            .filter(Boolean);
          const model = modelMap.get(mid);

          notes.push({
            id: `${file.name}:${nid}`,
            deck: noteDeckMap.get(nid) ?? 'Default',
            modelName: model?.name ?? 'Note',
            fields,
            frontText,
            backText,
            tags,
          });
        }
      }
    }

    // Detect Anki 2.1.50+ placeholder stub warning
    if (
      notes.length <= 1 &&
      anki21b &&
      notes.every((n) => /please update to the latest anki/i.test(`${n.frontText} ${n.backText}`))
    ) {
      throw new Error(
        'This .apkg only contains a placeholder stub because the real database is zstd-compressed (collection.anki21b). In Anki Desktop, re-export with “Support older Anki versions” checked, or export as “Notes in Plain Text (.txt)”.',
      );
    }

    const deckNames = Array.from(new Set(notes.map((n) => n.deck))).sort();

    return {
      fileName: file.name,
      format: 'apkg',
      deckNames,
      totalNotes: notes.length,
      totalCards: totalCards || notes.length,
      notes,
      warnings,
    };
  } finally {
    db.close();
  }
}

function splitDelimitedLine(line: string, delimiter: string): string[] {
  const result: string[] = [];
  let current = '';
  let inQuotes = false;
  for (let i = 0; i < line.length; i += 1) {
    const ch = line[i];
    if (ch === '"') {
      if (inQuotes && line[i + 1] === '"') {
        current += '"';
        i += 1;
      } else {
        inQuotes = !inQuotes;
      }
    } else if (ch === delimiter && !inQuotes) {
      result.push(current);
      current = '';
    } else {
      current += ch;
    }
  }
  result.push(current);
  return result;
}

async function parseTextDeckFile(file: File): Promise<ParsedUploadedDeck> {
  const raw = await file.text();
  const lines = raw.replace(/\r\n/g, '\n').replace(/\r/g, '\n').split('\n');

  let delimiter = file.name.toLowerCase().endsWith('.csv') ? ',' : '\t';
  let deckCol = -1;
  let tagsCol = -1;
  let noteTypeCol = -1;
  const warnings: string[] = [];

  const dataLines: string[] = [];
  for (const line of lines) {
    const trimmed = line.trim();
    if (!trimmed) continue;
    if (trimmed.startsWith('#')) {
      const sepMatch = trimmed.match(/^#separator:(.+)$/i);
      if (sepMatch) {
        const sep = sepMatch[1].trim().toLowerCase();
        if (sep === 'tab') delimiter = '\t';
        else if (sep === 'comma') delimiter = ',';
        else if (sep === 'semicolon') delimiter = ';';
        else if (sep === 'space') delimiter = ' ';
        else if (sep.length === 1) delimiter = sep;
      }
      const deckMatch = trimmed.match(/^#deck column:(\d+)$/i);
      if (deckMatch) deckCol = Number(deckMatch[1]) - 1;
      const tagsMatch = trimmed.match(/^#tags column:(\d+)$/i);
      if (tagsMatch) tagsCol = Number(tagsMatch[1]) - 1;
      const ntMatch = trimmed.match(/^#notetype column:(\d+)$/i);
      if (ntMatch) noteTypeCol = Number(ntMatch[1]) - 1;
      continue;
    }
    dataLines.push(line);
  }

  // Fallback delimiter detection if tabs aren't present
  if (delimiter === '\t' && dataLines.length > 0 && !dataLines[0].includes('\t')) {
    if (dataLines[0].includes(',')) {
      delimiter = ',';
    } else if (dataLines[0].includes(';')) {
      delimiter = ';';
    }
  }

  const defaultDeckName = file.name.replace(/\.(txt|tsv|csv)$/i, '');
  const notes: UploadedNote[] = [];

  dataLines.forEach((line, idx) => {
    const cols = splitDelimitedLine(line, delimiter);
    const deck = deckCol >= 0 && cols[deckCol] ? stripAnkiHtml(cols[deckCol]) : defaultDeckName;
    const modelName =
      noteTypeCol >= 0 && cols[noteTypeCol] ? stripAnkiHtml(cols[noteTypeCol]) : 'Text note';
    const tagsRaw = tagsCol >= 0 && cols[tagsCol] ? cols[tagsCol] : '';
    const tags = tagsRaw
      .split(/\s+/)
      .map((t) => t.trim())
      .filter(Boolean);

    const contentCols = cols
      .filter((_, cIdx) => cIdx !== deckCol && cIdx !== tagsCol && cIdx !== noteTypeCol)
      .map((c) => stripAnkiHtml(c));
    const nonEmpty = contentCols.filter((c) => c.length > 0);
    if (nonEmpty.length === 0) return;

    notes.push({
      id: `${file.name}:line-${idx + 1}`,
      deck,
      modelName,
      fields: contentCols,
      frontText: nonEmpty[0] ?? '',
      backText: nonEmpty.slice(1).join('\n\n'),
      tags,
    });
  });

  if (notes.length === 0) {
    warnings.push('No readable notes were found in this text file.');
  }

  const deckNames = Array.from(new Set(notes.map((n) => n.deck))).sort();
  return {
    fileName: file.name,
    format: 'text',
    deckNames,
    totalNotes: notes.length,
    totalCards: notes.length,
    notes,
    warnings,
  };
}

async function parseJsonDeckFile(file: File): Promise<ParsedUploadedDeck> {
  const raw = await file.text();
  const parsed = JSON.parse(raw) as Record<string, unknown>;
  const warnings: string[] = [];
  const defaultDeck =
    typeof parsed.parentDeck === 'string'
      ? parsed.parentDeck
      : file.name.replace(/\.json$/i, '');

  const rawItems: unknown[] = Array.isArray(parsed)
    ? parsed
    : Array.isArray(parsed.cards)
      ? parsed.cards
      : Array.isArray(parsed.notes)
        ? parsed.notes
        : [];

  const notes: UploadedNote[] = rawItems.map((item, idx) => {
    const rec = (item ?? {}) as Record<string, unknown>;
    const deck =
      typeof rec.subdeck === 'string'
        ? rec.subdeck
        : typeof rec.deck === 'string'
          ? rec.deck
          : defaultDeck;
    const tags = Array.isArray(rec.tags)
      ? rec.tags.filter((t): t is string => typeof t === 'string')
      : [];
    const frontParts = [rec.title, rec.question, rec.lhs, rec.front, rec.frontText].filter(
      (v): v is string => typeof v === 'string' && v.trim().length > 0,
    );
    const backParts = [rec.formula, rec.answer, rec.back, rec.backText].filter(
      (v): v is string => typeof v === 'string' && v.trim().length > 0,
    );
    const fields = Array.isArray(rec.fields)
      ? rec.fields.filter((f): f is string => typeof f === 'string')
      : [...frontParts, ...backParts];

    return {
      id: `${file.name}:${typeof rec.id === 'string' ? rec.id : idx + 1}`,
      deck,
      modelName: typeof rec.modelName === 'string' ? rec.modelName : 'JSON note',
      fields,
      frontText: stripAnkiHtml(frontParts[0] ?? fields[0] ?? ''),
      backText: stripAnkiHtml(backParts.join('\n\n') || fields.slice(1).join('\n\n')),
      tags,
    };
  });

  if (notes.length === 0) {
    warnings.push('No cards or notes array found in JSON file.');
  }

  const deckNames = Array.from(new Set(notes.map((n) => n.deck))).sort();
  return {
    fileName: file.name,
    format: 'json',
    deckNames,
    totalNotes: notes.length,
    totalCards: notes.length,
    notes,
    warnings,
  };
}

export async function parseUploadedDeckFile(file: File): Promise<ParsedUploadedDeck> {
  const lower = file.name.toLowerCase();
  if (lower.endsWith('.apkg') || lower.endsWith('.colpkg') || lower.endsWith('.zip')) {
    return parseApkgFile(file);
  }
  if (lower.endsWith('.json')) {
    return parseJsonDeckFile(file);
  }
  if (lower.endsWith('.txt') || lower.endsWith('.tsv') || lower.endsWith('.csv')) {
    return parseTextDeckFile(file);
  }
  throw new Error(
    `Unsupported file type for "${file.name}". Upload .apkg, .txt, .tsv, .csv, or .json.`,
  );
}

const STOPWORDS = new Set([
  'the',
  'and',
  'for',
  'with',
  'that',
  'this',
  'from',
  'are',
  'was',
  'were',
  'into',
  'find',
  'solve',
  'show',
  'what',
  'when',
  'where',
  'which',
  'how',
  'using',
  'given',
  'then',
  'let',
  'text',
  'left',
  'right',
  'frac',
  'cdot',
  'quad',
  'qquad',
  'mathrm',
  'mathbf',
  'displaystyle',
]);

function normalizeMathText(input: string): string {
  return input
    .toLowerCase()
    .replace(/\\[()[\]]/g, ' ')
    .replace(/\\(left|right|quad|qquad|displaystyle|text|mathrm|mathbf|bigint|Big|big|bigl|bigr)/g, ' ')
    .replace(/\\[,;!]/g, ' ')
    .replace(/\\([a-zA-Z]+)/g, ' $1 ')
    .replace(/[^a-z0-9]+/g, ' ')
    .replace(/\s+/g, ' ')
    .trim();
}

function tokenize(input: string): Set<string> {
  const norm = normalizeMathText(input);
  const tokens = new Set<string>();
  for (const part of norm.split(' ')) {
    if (!part) continue;
    if (STOPWORDS.has(part)) continue;
    if (part.length === 1 && !/[0-9xyzab]/.test(part)) continue;
    tokens.add(part);
  }
  return tokens;
}

function compactFormula(input: string): string {
  return input
    .toLowerCase()
    .replace(/\\[()[\]]/g, '')
    .replace(/\\(left|right|quad|qquad|displaystyle|text|mathrm|mathbf)/g, '')
    .replace(/\\[,;!]/g, '')
    .replace(/\s+/g, '')
    .replace(/[{}]/g, '');
}

export function compareUploadedNotes(
  notes: UploadedNote[],
  targets: BuiltInCardRef[],
): ComparisonSummary {
  const preparedTargets = targets.map((t) => {
    const combined = [
      t.card.title,
      t.card.question,
      t.card.lhs,
      t.card.formula,
      t.card.answer,
      t.card.source,
      t.card.subdeck,
    ].join(' ');
    return {
      ref: t,
      tokens: tokenize(combined),
      compactTitle: compactFormula(t.card.title),
      compactFormula: compactFormula(t.card.formula),
    };
  });

  let matched = 0;
  let partial = 0;
  let missing = 0;

  const results: ComparedNote[] = notes.map((note) => {
    const noteText = `${note.frontText} ${note.backText}`;
    const noteTokens = tokenize(noteText);
    const noteCompact = compactFormula(noteText);

    let bestScore = 0;
    let bestRef: BuiltInCardRef | null = null;

    if (noteTokens.size > 0) {
      for (const target of preparedTargets) {
        if (target.tokens.size === 0) continue;
        let overlap = 0;
        for (const tok of noteTokens) {
          if (target.tokens.has(tok)) overlap += 1;
        }
        if (overlap === 0) continue;

        // Weighted Dice / containment hybrid (favors short cards matching longer worked cards)
        const dice = (2 * overlap) / (noteTokens.size + target.tokens.size);
        const containment = overlap / Math.min(noteTokens.size, target.tokens.size);
        let score = dice * 0.6 + containment * 0.4;

        // Boost if formula or title appears verbatim
        if (
          target.compactFormula.length >= 6 &&
          noteCompact.includes(target.compactFormula)
        ) {
          score = Math.max(score, 0.85);
        } else if (
          target.compactTitle.length >= 8 &&
          noteCompact.includes(target.compactTitle)
        ) {
          score = Math.max(score, 0.78);
        }

        if (score > bestScore) {
          bestScore = score;
          bestRef = target.ref;
        }
      }
    }

    const roundedScore = Math.round(bestScore * 100) / 100;
    let status: MatchStatus = 'missing';
    if (roundedScore >= 0.46) {
      status = 'matched';
      matched += 1;
    } else if (roundedScore >= 0.28) {
      status = 'partial';
      partial += 1;
    } else {
      missing += 1;
    }

    return {
      note,
      status,
      score: roundedScore,
      bestMatch: bestRef,
    };
  });

  return {
    total: notes.length,
    matched,
    partial,
    missing,
    results,
  };
}

function singleLine(text: string, max = 140): string {
  const flat = text.replace(/\s+/g, ' ').trim();
  return flat.length > max ? `${flat.slice(0, max - 1)}…` : flat;
}

export function formatComparisonReport(
  decks: ParsedUploadedDeck[],
  scopeLabel: string,
  summary: ComparisonSummary,
): string {
  const lines: string[] = [];
  lines.push(`# Uploaded Anki Deck Comparison Report`);
  lines.push(`- **Files**: ${decks.map((d) => `${d.fileName} (${d.totalNotes} notes)`).join(', ')}`);
  lines.push(`- **Compared against**: ${scopeLabel}`);
  lines.push(
    `- **Summary**: ${summary.total} uploaded · ${summary.matched} matched · ${summary.partial} partial overlap · ${summary.missing} possibly missing`,
  );
  lines.push('');

  const missingItems = summary.results.filter((r) => r.status === 'missing');
  const partialItems = summary.results.filter((r) => r.status === 'partial');

  lines.push(`## Possibly Missing from Our Deck (${missingItems.length})`);
  if (missingItems.length === 0) {
    lines.push('_None — every uploaded note matched an existing card._');
  } else {
    const cap = 80;
    missingItems.slice(0, cap).forEach((item, idx) => {
      const tagStr = item.note.tags.length > 0 ? ` [${item.note.tags.join(', ')}]` : '';
      lines.push(
        `${idx + 1}. **(${item.note.deck})** ${singleLine(item.note.frontText, 120)} → ${singleLine(item.note.backText, 120)}${tagStr}`,
      );
    });
    if (missingItems.length > cap) {
      lines.push(`_…and ${missingItems.length - cap} more. Download JSON for the full list._`);
    }
  }
  lines.push('');

  lines.push(`## Partial Overlap — Worth Reviewing (${partialItems.length})`);
  if (partialItems.length === 0) {
    lines.push('_None._');
  } else {
    const cap = 50;
    partialItems.slice(0, cap).forEach((item, idx) => {
      const matchLabel = item.bestMatch
        ? `${item.bestMatch.deckLabel} / ${item.bestMatch.card.title} (${Math.round(item.score * 100)}%)`
        : '—';
      lines.push(
        `${idx + 1}. **(${item.note.deck})** ${singleLine(item.note.frontText, 100)} ↔ *${matchLabel}*`,
      );
    });
    if (partialItems.length > cap) {
      lines.push(`_…and ${partialItems.length - cap} more. Download JSON for the full list._`);
    }
  }

  return lines.join('\n');
}
