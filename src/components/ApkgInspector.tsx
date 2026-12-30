import { useMemo, useRef, useState, type DragEvent } from 'react';
import {
  AlertTriangle,
  Check,
  ChevronDown,
  ChevronUp,
  Copy,
  Download,
  FileUp,
  Search,
  Trash2,
  Upload,
  X,
} from 'lucide-react';
import { ALL_DECKS, type DeckCollectionEntry } from '../data/decks';
import {
  compareUploadedNotes,
  formatComparisonReport,
  parseUploadedDeckFile,
  type BuiltInCardRef,
  type MatchStatus,
  type ParsedUploadedDeck,
} from '../utils/apkgParser';
import { MathText } from './MathText';

interface ApkgInspectorProps {
  activeEntry: DeckCollectionEntry;
  onOpenCard: (deckId: string, cardId: string) => void;
}

type StatusFilter = 'all' | MatchStatus;

const STATUS_META: Record<
  MatchStatus,
  { label: string; dotColor: string; textClass: string }
> = {
  matched: {
    label: 'Matched',
    dotColor: '#34d399',
    textClass: 'text-emerald-300',
  },
  partial: {
    label: 'Partial',
    dotColor: '#fbbf24',
    textClass: 'text-amber-300',
  },
  missing: {
    label: 'Possibly missing',
    dotColor: '#fb7185',
    textClass: 'text-rose-300',
  },
};

export function ApkgInspector({ activeEntry, onOpenCard }: ApkgInspectorProps) {
  const inputRef = useRef<HTMLInputElement | null>(null);
  const [uploadedDecks, setUploadedDecks] = useState<ParsedUploadedDeck[]>([]);
  const [isDragging, setIsDragging] = useState(false);
  const [isParsing, setIsParsing] = useState(false);
  const [errorMsg, setErrorMsg] = useState<string | null>(null);
  const [scope, setScope] = useState<'active' | 'all'>('all');
  const [statusFilter, setStatusFilter] = useState<StatusFilter>('all');
  const [query, setQuery] = useState('');
  const [expandedId, setExpandedId] = useState<string | null>(null);
  const [copiedReport, setCopiedReport] = useState(false);

  const handleFiles = async (fileList: FileList | File[]) => {
    const files = Array.from(fileList);
    if (files.length === 0) return;

    setIsParsing(true);
    setErrorMsg(null);
    const parsedBatch: ParsedUploadedDeck[] = [];
    const errors: string[] = [];

    for (const file of files) {
      try {
        const parsed = await parseUploadedDeckFile(file);
        parsedBatch.push(parsed);
      } catch (err) {
        errors.push(`${file.name}: ${(err as Error).message}`);
      }
    }

    if (parsedBatch.length > 0) {
      setUploadedDecks((prev) => {
        const incomingNames = new Set(parsedBatch.map((d) => d.fileName));
        return [...prev.filter((d) => !incomingNames.has(d.fileName)), ...parsedBatch];
      });
      setStatusFilter('all');
      setExpandedId(null);
    }

    if (errors.length > 0) {
      setErrorMsg(errors.join(' | '));
    }
    setIsParsing(false);
  };

  const onDrop = (e: DragEvent<HTMLDivElement>) => {
    e.preventDefault();
    setIsDragging(false);
    if (e.dataTransfer.files.length > 0) {
      void handleFiles(e.dataTransfer.files);
    }
  };

  const removeDeck = (fileName: string) => {
    setUploadedDecks((prev) => prev.filter((d) => d.fileName !== fileName));
    setExpandedId(null);
  };

  const clearAll = () => {
    setUploadedDecks([]);
    setErrorMsg(null);
    setQuery('');
    setStatusFilter('all');
    setExpandedId(null);
    if (inputRef.current) inputRef.current.value = '';
  };

  const targetRefs = useMemo<BuiltInCardRef[]>(() => {
    const sourceEntries = scope === 'active' ? [activeEntry] : ALL_DECKS;
    return sourceEntries.flatMap((entry) =>
      entry.data.cards.map((card) => ({
        deckId: entry.id,
        deckLabel: entry.shortLabel,
        card,
      })),
    );
  }, [scope, activeEntry]);

  const allNotes = useMemo(
    () => uploadedDecks.flatMap((d) => d.notes),
    [uploadedDecks],
  );

  const summary = useMemo(
    () => compareUploadedNotes(allNotes, targetRefs),
    [allNotes, targetRefs],
  );

  const scopeLabel =
    scope === 'active'
      ? `${activeEntry.shortLabel} (${activeEntry.data.totalCards} cards)`
      : `All ${ALL_DECKS.length} built-in decks (${targetRefs.length} cards)`;

  const filteredResults = useMemo(() => {
    const q = query.trim().toLowerCase();
    return summary.results.filter((item) => {
      if (statusFilter !== 'all' && item.status !== statusFilter) return false;
      if (!q) return true;
      const hay = [
        item.note.deck,
        item.note.frontText,
        item.note.backText,
        item.note.tags.join(' '),
        item.bestMatch?.card.title ?? '',
        item.bestMatch?.deckLabel ?? '',
      ]
        .join(' ')
        .toLowerCase();
      return hay.includes(q);
    });
  }, [summary.results, statusFilter, query]);

  const warnings = useMemo(
    () => uploadedDecks.flatMap((d) => d.warnings.map((w) => `${d.fileName}: ${w}`)),
    [uploadedDecks],
  );

  const handleCopyReport = async () => {
    const report = formatComparisonReport(uploadedDecks, scopeLabel, summary);
    try {
      await navigator.clipboard.writeText(report);
      setCopiedReport(true);
      setTimeout(() => setCopiedReport(false), 1800);
    } catch {
      setCopiedReport(false);
    }
  };

  const handleDownloadJson = () => {
    const payload = {
      comparedAgainst: scopeLabel,
      files: uploadedDecks.map((d) => ({
        fileName: d.fileName,
        format: d.format,
        deckNames: d.deckNames,
        totalNotes: d.totalNotes,
        totalCards: d.totalCards,
      })),
      summary: {
        total: summary.total,
        matched: summary.matched,
        partial: summary.partial,
        missing: summary.missing,
      },
      results: summary.results.map((r) => ({
        status: r.status,
        score: r.score,
        deck: r.note.deck,
        tags: r.note.tags,
        frontText: r.note.frontText,
        backText: r.note.backText,
        bestMatch: r.bestMatch
          ? {
              deckId: r.bestMatch.deckId,
              deckLabel: r.bestMatch.deckLabel,
              cardId: r.bestMatch.card.id,
              title: r.bestMatch.card.title,
              subdeck: r.bestMatch.card.subdeck,
            }
          : null,
      })),
    };
    const blob = new Blob([JSON.stringify(payload, null, 2)], {
      type: 'application/json',
    });
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = 'anki-deck-comparison.json';
    a.click();
    URL.revokeObjectURL(url);
  };

  return (
    <section
      id="compare"
      className="py-12 border-t border-[#1c2640] scroll-mt-16 space-y-6"
    >
      <div className="flex flex-col lg:flex-row lg:items-end justify-between gap-4">
        <div className="max-w-2xl">
          <p
            className="text-xs font-semibold mb-1.5"
            style={{ color: activeEntry.accent }}
          >
            Local deck checker
          </p>
          <h2 className="text-2xl font-bold text-slate-50 tracking-tight">
            Upload &amp; compare your Anki decks
          </h2>
          <p className="text-sm text-slate-400 mt-1.5 leading-relaxed">
            Load one or more <span className="font-mono text-slate-200">.apkg</span>,{' '}
            <span className="font-mono text-slate-200">.txt</span> /{' '}
            <span className="font-mono text-slate-200">.csv</span>, or{' '}
            <span className="font-mono text-slate-200">.json</span> files directly in your
            browser to check overlap against our decks, spot missing cards, and copy a
            ready-to-paste report for chat. Files never leave your device.
          </p>
        </div>

        {uploadedDecks.length > 0 && (
          <div className="flex flex-wrap items-center gap-2 shrink-0">
            <button
              type="button"
              onClick={handleCopyReport}
              className="inline-flex items-center gap-2 px-4 py-2 text-sm font-semibold text-[#080d1a] rounded-lg transition-opacity hover:opacity-90 whitespace-nowrap shrink-0 cursor-pointer"
              style={{ backgroundColor: activeEntry.accent }}
            >
              {copiedReport ? (
                <>
                  <Check className="w-4 h-4" aria-hidden="true" />
                  Report copied
                </>
              ) : (
                <>
                  <Copy className="w-4 h-4" aria-hidden="true" />
                  Copy report for chat
                </>
              )}
            </button>
            <button
              type="button"
              onClick={handleDownloadJson}
              className="inline-flex items-center gap-2 px-3.5 py-2 text-sm font-medium text-slate-200 bg-[#0f1629] hover:bg-[#161f38] border border-[#26324f] rounded-lg transition-colors whitespace-nowrap shrink-0 cursor-pointer"
            >
              <Download className="w-4 h-4" aria-hidden="true" />
              Export JSON
            </button>
          </div>
        )}
      </div>

      {/* Dropzone */}
      <div
        onDragOver={(e) => {
          e.preventDefault();
          setIsDragging(true);
        }}
        onDragLeave={() => setIsDragging(false)}
        onDrop={onDrop}
        className={`rounded-xl border border-dashed transition-colors p-6 sm:p-8 ${
          isDragging
            ? 'bg-[#12203f] border-sky-400'
            : 'bg-[#0f1629] border-[#2d3b5e] hover:border-[#3f5280]'
        }`}
      >
        <input
          ref={inputRef}
          type="file"
          accept=".apkg,.colpkg,.zip,.txt,.tsv,.csv,.json"
          multiple
          className="sr-only"
          onChange={(e) => {
            if (e.target.files) {
              void handleFiles(e.target.files);
            }
          }}
        />
        <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-4">
          <div className="flex items-start gap-3.5">
            <div className="p-2.5 rounded-lg bg-[#16213d] border border-[#26324f] text-slate-200 shrink-0">
              {isParsing ? (
                <FileUp className="w-5 h-5 animate-pulse" aria-hidden="true" />
              ) : (
                <Upload className="w-5 h-5" aria-hidden="true" />
              )}
            </div>
            <div>
              <p className="text-sm font-semibold text-slate-100">
                {isParsing
                  ? 'Reading deck archive…'
                  : uploadedDecks.length > 0
                    ? 'Drop another deck to add or replace'
                    : 'Drop .apkg files here, or choose from your device'}
              </p>
              <p className="text-xs text-slate-400 mt-1 leading-relaxed">
                Supports standard <span className="font-mono text-slate-300">.apkg</span>{' '}
                (legacy SQLite), Anki <span className="font-mono text-slate-300">Notes in Plain Text (.txt)</span>,{' '}
                <span className="font-mono text-slate-300">.csv</span>, and{' '}
                <span className="font-mono text-slate-300">.json</span>.
                If Anki exports a zstd <span className="font-mono text-slate-300">.anki21b</span> archive,
                check &ldquo;Support older Anki versions&rdquo; when exporting.
              </p>
            </div>
          </div>

          <button
            type="button"
            onClick={() => inputRef.current?.click()}
            disabled={isParsing}
            className="inline-flex items-center justify-center gap-2 px-4 py-2.5 text-sm font-medium text-slate-100 bg-[#17233f] hover:bg-[#1f2e52] border border-[#2d3e66] rounded-lg transition-colors whitespace-nowrap shrink-0 cursor-pointer disabled:opacity-50"
          >
            <Upload className="w-4 h-4" aria-hidden="true" />
            Select files
          </button>
        </div>
      </div>

      {errorMsg && (
        <div
          role="alert"
          className="flex items-start gap-2.5 rounded-lg bg-rose-950/40 border border-rose-500/40 px-4 py-3 text-xs text-rose-200 leading-relaxed"
        >
          <AlertTriangle className="w-4 h-4 text-rose-400 shrink-0 mt-0.5" aria-hidden="true" />
          <span>{errorMsg}</span>
        </div>
      )}

      {warnings.length > 0 && (
        <div className="flex items-start gap-2.5 rounded-lg bg-amber-950/40 border border-amber-500/40 px-4 py-3 text-xs text-amber-200 leading-relaxed">
          <AlertTriangle className="w-4 h-4 text-amber-400 shrink-0 mt-0.5" aria-hidden="true" />
          <span>{warnings.join(' · ')}</span>
        </div>
      )}

      {uploadedDecks.length > 0 && (
        <div className="space-y-6">
          {/* Loaded files + compare scope bar */}
          <div className="flex flex-wrap items-center justify-between gap-4">
            <div className="flex flex-wrap items-center gap-2">
              {uploadedDecks.map((d) => (
                <div
                  key={d.fileName}
                  className="inline-flex items-center gap-2 rounded-lg bg-[#0f1629] border border-[#26324f] px-3 py-1.5 text-xs"
                >
                  <span className="font-mono text-slate-200 truncate max-w-[200px]">
                    {d.fileName}
                  </span>
                  <span className="text-slate-400 font-mono tabular-nums">
                    {d.totalNotes} notes
                  </span>
                  <button
                    type="button"
                    onClick={() => removeDeck(d.fileName)}
                    aria-label={`Remove ${d.fileName}`}
                    className="text-slate-400 hover:text-white cursor-pointer"
                  >
                    <X className="w-3.5 h-3.5" aria-hidden="true" />
                  </button>
                </div>
              ))}
              <button
                type="button"
                onClick={clearAll}
                className="inline-flex items-center gap-1 text-xs text-slate-400 hover:text-rose-300 px-2 py-1 cursor-pointer"
              >
                <Trash2 className="w-3.5 h-3.5" aria-hidden="true" />
                Clear all
              </button>
            </div>

            <div className="inline-flex items-center rounded-lg bg-[#0f1629] border border-[#26324f] p-1 text-xs font-medium">
              <button
                type="button"
                onClick={() => setScope('all')}
                className={`px-3 py-1.5 rounded-md transition-colors cursor-pointer ${
                  scope === 'all'
                    ? 'bg-[#1a2747] text-white'
                    : 'text-slate-400 hover:text-slate-200'
                }`}
              >
                All 5 decks ({ALL_DECKS.reduce((acc, d) => acc + d.data.totalCards, 0)})
              </button>
              <button
                type="button"
                onClick={() => setScope('active')}
                className={`px-3 py-1.5 rounded-md transition-colors cursor-pointer ${
                  scope === 'active'
                    ? 'bg-[#1a2747] text-white'
                    : 'text-slate-400 hover:text-slate-200'
                }`}
              >
                {activeEntry.shortLabel} ({activeEntry.data.totalCards})
              </button>
            </div>
          </div>

          {/* Unboxed comparison summary metrics */}
          <dl className="grid grid-cols-2 sm:grid-cols-4 gap-6 py-5 border-y border-[#1c2640]">
            <div>
              <dt className="text-xs text-slate-400">Uploaded notes</dt>
              <dd className="text-2xl font-bold text-slate-50 font-mono tabular-nums mt-0.5">
                {summary.total}
              </dd>
            </div>
            <div>
              <dt className="text-xs text-slate-400">Matched in our deck</dt>
              <dd className="text-2xl font-bold text-emerald-300 font-mono tabular-nums mt-0.5">
                {summary.matched}
              </dd>
            </div>
            <div>
              <dt className="text-xs text-slate-400">Partial overlap</dt>
              <dd className="text-2xl font-bold text-amber-300 font-mono tabular-nums mt-0.5">
                {summary.partial}
              </dd>
            </div>
            <div>
              <dt className="text-xs text-slate-400">Possibly missing</dt>
              <dd className="text-2xl font-bold text-rose-300 font-mono tabular-nums mt-0.5">
                {summary.missing}
              </dd>
            </div>
          </dl>

          {/* Filter & search controls */}
          <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-3">
            <div className="flex flex-wrap items-center gap-1.5">
              {(
                [
                  { id: 'all', label: 'All', count: summary.total },
                  { id: 'missing', label: 'Possibly missing', count: summary.missing },
                  { id: 'partial', label: 'Partial', count: summary.partial },
                  { id: 'matched', label: 'Matched', count: summary.matched },
                ] as const
              ).map((tab) => {
                const active = statusFilter === tab.id;
                return (
                  <button
                    key={tab.id}
                    type="button"
                    onClick={() => setStatusFilter(tab.id)}
                    className={`px-3 py-1.5 text-xs font-medium rounded-lg border transition-colors cursor-pointer ${
                      active
                        ? 'bg-[#17233f] border-[#364974] text-white'
                        : 'bg-[#0f1629] border-[#1f2b47] text-slate-400 hover:text-slate-200'
                    }`}
                  >
                    {tab.label}
                    <span className="ml-1.5 font-mono tabular-nums opacity-75">
                      {tab.count}
                    </span>
                  </button>
                );
              })}
            </div>

            <div className="relative w-full sm:w-72">
              <Search
                className="w-4 h-4 text-slate-400 absolute left-3 top-1/2 -translate-y-1/2 pointer-events-none"
                aria-hidden="true"
              />
              <input
                type="search"
                value={query}
                onChange={(e) => setQuery(e.target.value)}
                placeholder="Filter uploaded notes…"
                className="w-full bg-[#0f1629] border border-[#26324f] focus:border-slate-400 rounded-lg pl-9 pr-3 py-2 text-xs text-slate-100 placeholder:text-slate-500 outline-none"
              />
            </div>
          </div>

          {/* Results table */}
          <div className="overflow-x-auto rounded-xl border border-[#26324f] bg-[#0f1629]">
            <table className="w-full text-left text-sm">
              <thead className="border-b border-[#26324f] text-xs text-slate-400">
                <tr>
                  <th className="py-3 px-4 font-semibold">Status</th>
                  <th className="py-3 px-4 font-semibold">Uploaded note (front)</th>
                  <th className="py-3 px-4 font-semibold">Source subdeck</th>
                  <th className="py-3 px-4 font-semibold">Closest match in our deck</th>
                  <th className="py-3 px-4 font-semibold text-right">Details</th>
                </tr>
              </thead>
              <tbody className="divide-y divide-[#1c2640]">
                {filteredResults.length === 0 ? (
                  <tr>
                    <td colSpan={5} className="py-8 px-4 text-center text-xs text-slate-400">
                      No uploaded notes match the current filter.
                    </td>
                  </tr>
                ) : (
                  filteredResults.slice(0, 200).map((item) => {
                    const meta = STATUS_META[item.status];
                    const isExpanded = expandedId === item.note.id;
                    return (
                      <tr
                        key={item.note.id}
                        className="group align-top hover:bg-[#131d34] transition-colors"
                      >
                        <td className="py-3 px-4 whitespace-nowrap">
                          <span className={`inline-flex items-center gap-1.5 text-xs font-medium ${meta.textClass}`}>
                            <span
                              className="w-2 h-2 rounded-full shrink-0"
                              style={{ backgroundColor: meta.dotColor }}
                              aria-hidden="true"
                            />
                            {meta.label}
                          </span>
                          <div className="text-[11px] font-mono text-slate-500 mt-0.5 tabular-nums">
                            {Math.round(item.score * 100)}% similarity
                          </div>
                        </td>
                        <td className="py-3 px-4 max-w-md">
                          <p className="text-xs sm:text-[13px] text-slate-100 line-clamp-2 whitespace-pre-line">
                            {item.note.frontText || '(empty front field)'}
                          </p>
                          {item.note.tags.length > 0 && (
                            <p className="text-[11px] font-mono text-slate-500 mt-1 truncate">
                              {item.note.tags.slice(0, 4).join(' · ')}
                              {item.note.tags.length > 4 ? ` +${item.note.tags.length - 4}` : ''}
                            </p>
                          )}
                          {isExpanded && (
                            <div className="mt-3 pt-3 border-t border-[#1e2a47] space-y-2.5 text-xs">
                              <div>
                                <div className="text-slate-400 font-semibold mb-1">
                                  Full front
                                </div>
                                <pre className="whitespace-pre-wrap break-words font-sans text-slate-200 bg-[#080d1a] rounded-lg p-3 border border-[#1c2640]">
                                  {item.note.frontText || '—'}
                                </pre>
                              </div>
                              <div>
                                <div className="text-slate-400 font-semibold mb-1">
                                  Back / extra fields
                                </div>
                                <pre className="whitespace-pre-wrap break-words font-sans text-slate-200 bg-[#080d1a] rounded-lg p-3 border border-[#1c2640] max-h-56 overflow-y-auto">
                                  {item.note.backText || '—'}
                                </pre>
                              </div>
                            </div>
                          )}
                        </td>
                        <td className="py-3 px-4 text-xs text-slate-400 max-w-[180px] truncate">
                          {item.note.deck}
                        </td>
                        <td className="py-3 px-4 text-xs max-w-sm">
                          {item.bestMatch ? (
                            <div>
                              <div className="text-slate-200 font-medium">
                                <MathText text={item.bestMatch.card.title} />
                              </div>
                              <div className="text-[11px] text-slate-400 mt-0.5">
                                {item.bestMatch.deckLabel} · {item.bestMatch.card.subdeck}
                              </div>
                              {isExpanded && (
                                <div className="mt-3 pt-3 border-t border-[#1e2a47] space-y-1.5">
                                  <div className="text-slate-400 font-semibold">
                                    Our card question
                                  </div>
                                  <div className="text-slate-200 bg-[#080d1a] rounded-lg p-3 border border-[#1c2640]">
                                    <MathText text={item.bestMatch.card.question} />
                                  </div>
                                  <button
                                    type="button"
                                    onClick={() =>
                                      onOpenCard(item.bestMatch!.deckId, item.bestMatch!.card.id)
                                    }
                                    className="mt-1.5 text-xs font-semibold underline underline-offset-2 cursor-pointer"
                                    style={{ color: activeEntry.accent }}
                                  >
                                    Open card in Study stage
                                  </button>
                                </div>
                              )}
                            </div>
                          ) : (
                            <span className="text-slate-500">—</span>
                          )}
                        </td>
                        <td className="py-3 px-4 text-right whitespace-nowrap">
                          <button
                            type="button"
                            onClick={() =>
                              setExpandedId((prev) =>
                                prev === item.note.id ? null : item.note.id,
                              )
                            }
                            className="inline-flex items-center gap-1 px-2.5 py-1 text-xs font-medium text-slate-300 hover:text-white border border-[#2a3859] rounded-md transition-colors cursor-pointer"
                          >
                            {isExpanded ? (
                              <>
                                Hide
                                <ChevronUp className="w-3.5 h-3.5" aria-hidden="true" />
                              </>
                            ) : (
                              <>
                                Inspect
                                <ChevronDown className="w-3.5 h-3.5" aria-hidden="true" />
                              </>
                            )}
                          </button>
                        </td>
                      </tr>
                    );
                  })
                )}
              </tbody>
            </table>
            {filteredResults.length > 200 && (
              <div className="border-t border-[#1c2640] px-4 py-2.5 text-xs text-slate-400">
                Showing first 200 of {filteredResults.length} notes. Use the search box or filter buttons, or export JSON for all entries.
              </div>
            )}
          </div>
        </div>
      )}
    </section>
  );
}
