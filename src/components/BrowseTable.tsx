import { CheckCircle2, Search, X } from 'lucide-react';
import {
  getCardPriority,
  PRIORITY_LABELS,
  type DeckCard,
  type PriorityTag,
  type SubdeckInfo,
} from '../utils/deck';
import { MathText } from './MathText';

interface BrowseTableProps {
  cards: DeckCard[];
  subdecks: SubdeckInfo[];
  selectedSubdeck: string;
  onSelectSubdeck: (subdeck: string) => void;
  selectedPriority: 'all' | PriorityTag;
  onSelectPriority: (priority: 'all' | PriorityTag) => void;
  query: string;
  onQueryChange: (q: string) => void;
  onlyUnmastered: boolean;
  onToggleUnmastered: () => void;
  masteredIds: Set<string>;
  activeCardId: string;
  onOpenCard: (cardId: string) => void;
}

const PRIORITY_TEXT_COLORS: Record<PriorityTag, string> = {
  'in-syllabus': '#34d399',
  'exam-extra': '#fbbf24',
  'optional-ncert': '#94a3b8',
};

export function BrowseTable({
  cards,
  subdecks,
  selectedSubdeck,
  onSelectSubdeck,
  selectedPriority,
  onSelectPriority,
  query,
  onQueryChange,
  onlyUnmastered,
  onToggleUnmastered,
  masteredIds,
  activeCardId,
  onOpenCard,
}: BrowseTableProps) {
  return (
    <section id="browse" className="py-12 border-t border-[#1c2640] scroll-mt-16">
      <div className="flex flex-col md:flex-row md:items-end justify-between gap-4 mb-6">
        <div>
          <h2 className="text-2xl font-bold text-slate-50 tracking-tight">
            Browse all cards
          </h2>
          <p className="text-sm text-slate-400 mt-1">
            Showing <span className="font-mono text-slate-200 tabular-nums">{cards.length}</span> cards
            <span className="mx-2 text-slate-600" aria-hidden="true">·</span>
            Click any row to open it in the card viewer.
          </p>
        </div>

        <div className="flex flex-col sm:flex-row items-stretch sm:items-center gap-3">
          <label className="relative flex-1 sm:w-72">
            <span className="sr-only">Search cards</span>
            <Search
              className="w-4 h-4 text-slate-500 absolute left-3 top-1/2 -translate-y-1/2 pointer-events-none"
              aria-hidden="true"
            />
            <input
              type="search"
              value={query}
              onChange={(e) => onQueryChange(e.target.value)}
              placeholder="Search formula, source, topic..."
              className="w-full pl-9 pr-8 py-2 text-sm bg-[#0f1629] border border-[#26324f] rounded-lg text-slate-100 placeholder:text-slate-500 focus:outline-none focus:border-[#38bdf8] transition-colors"
            />
            {query && (
              <button
                type="button"
                onClick={() => onQueryChange('')}
                aria-label="Clear search"
                className="absolute right-2.5 top-1/2 -translate-y-1/2 text-slate-400 hover:text-white cursor-pointer"
              >
                <X className="w-4 h-4" aria-hidden="true" />
              </button>
            )}
          </label>

          <select
            aria-label="Filter by syllabus priority"
            value={selectedPriority}
            onChange={(e) => onSelectPriority(e.target.value as 'all' | PriorityTag)}
            className="px-3 py-2 text-xs font-semibold rounded-lg border border-[#26324f] bg-[#0f1629] text-slate-200 focus:outline-none focus:border-[#38bdf8] cursor-pointer"
          >
            <option value="all">All priorities</option>
            <option value="in-syllabus">In syllabus</option>
            <option value="exam-extra">Exam extra</option>
            <option value="optional-ncert">Optional NCERT</option>
          </select>

          <button
            type="button"
            onClick={onToggleUnmastered}
            aria-pressed={onlyUnmastered}
            className={`px-3.5 py-2 text-xs font-semibold rounded-lg border transition-colors whitespace-nowrap shrink-0 cursor-pointer ${
              onlyUnmastered
                ? 'bg-[#172540] text-[#7dd3fc] border-[#38bdf8]/60'
                : 'bg-[#0f1629] text-slate-300 border-[#26324f] hover:border-slate-500'
            }`}
          >
            {onlyUnmastered ? 'Unmastered only' : 'All statuses'}
          </button>
        </div>
      </div>

      {/* Interactive subdeck filter tabs */}
      <div
        role="tablist"
        aria-label="Filter cards by subdeck"
        className="flex flex-wrap items-center gap-1.5 pb-4 mb-2 border-b border-[#1c2640]"
      >
        <button
          type="button"
          role="tab"
          aria-selected={selectedSubdeck === 'all'}
          onClick={() => onSelectSubdeck('all')}
          className={`px-3 py-1.5 text-xs font-medium rounded-md transition-colors whitespace-nowrap shrink-0 cursor-pointer ${
            selectedSubdeck === 'all'
              ? 'bg-slate-100 text-[#080d1a]'
              : 'text-slate-300 hover:text-white hover:bg-[#131c33]'
          }`}
        >
          All subdecks
        </button>
        {subdecks.map((sub) => {
          const isActive = selectedSubdeck === sub.name;
          return (
            <button
              key={sub.name}
              type="button"
              role="tab"
              aria-selected={isActive}
              onClick={() => onSelectSubdeck(sub.name)}
              className={`px-3 py-1.5 text-xs font-medium rounded-md transition-colors whitespace-nowrap shrink-0 cursor-pointer ${
                isActive
                  ? 'bg-[#17223d] text-white'
                  : 'text-slate-300 hover:text-white hover:bg-[#131c33]'
              }`}
              style={isActive ? { boxShadow: `inset 0 -2px 0 ${sub.accent}` } : undefined}
            >
              {sub.name}
              <span className="ml-1.5 font-mono text-[11px] opacity-75 tabular-nums">
                {sub.count}
              </span>
            </button>
          );
        })}
      </div>

      {cards.length === 0 ? (
        <div className="rounded-xl bg-[#0f1629] border border-[#26324f] p-10 text-center">
          <p className="text-base font-medium text-slate-200">No matching cards found</p>
          <p className="text-sm text-slate-400 mt-1">
            Try clearing your search query or switching to all subdecks and priorities.
          </p>
          <button
            type="button"
            onClick={() => {
              onQueryChange('');
              onSelectSubdeck('all');
              onSelectPriority('all');
              if (onlyUnmastered) onToggleUnmastered();
            }}
            className="mt-4 px-4 py-2 text-xs font-semibold text-[#080d1a] bg-[#38bdf8] hover:bg-[#7dd3fc] rounded-lg transition-colors cursor-pointer"
          >
            Reset filters
          </button>
        </div>
      ) : (
        <div className="rounded-xl bg-[#0f1629] border border-[#26324f] overflow-hidden">
          <div className="overflow-x-auto">
            <table className="w-full text-left border-collapse min-w-[720px]">
              <thead>
                <tr className="border-b border-[#1c2640] text-xs font-semibold text-slate-400">
                  <th className="py-3 pl-4 pr-3 w-12">#</th>
                  <th className="py-3 px-3">Card title</th>
                  <th className="py-3 px-3 w-52">Subdeck</th>
                  <th className="py-3 px-3 w-32">Priority</th>
                  <th className="py-3 px-3 w-44">Source</th>
                  <th className="py-3 pl-3 pr-4 w-24 text-right">Steps</th>
                </tr>
              </thead>
              <tbody className="divide-y divide-[#182238] text-sm">
                {cards.map((card, idx) => {
                  const isActive = card.id === activeCardId;
                  const isMastered = masteredIds.has(card.id);
                  const priority = getCardPriority(card);
                  return (
                    <tr
                      key={card.id}
                      onClick={() => onOpenCard(card.id)}
                      className={`cursor-pointer transition-colors ${
                        isActive ? 'bg-[#17233f]' : 'hover:bg-[#131d34]'
                      }`}
                    >
                      <td className="py-3 pl-4 pr-3 font-mono text-xs text-slate-500 tabular-nums">
                        {String(idx + 1).padStart(2, '0')}
                      </td>
                      <td className="py-3 px-3">
                        <button
                          type="button"
                          onClick={(e) => {
                            e.stopPropagation();
                            onOpenCard(card.id);
                          }}
                          className="text-left text-slate-100 hover:text-white font-medium flex items-center gap-2 cursor-pointer"
                        >
                          {isMastered && (
                            <CheckCircle2
                              className="w-4 h-4 text-emerald-400 shrink-0"
                              aria-label="Mastered"
                            />
                          )}
                          <span>
                            <MathText text={card.title} />
                          </span>
                        </button>
                      </td>
                      <td className="py-3 px-3 text-xs font-medium whitespace-nowrap" style={{ color: card.accent }}>
                        {card.subdeck}
                      </td>
                      <td
                        className="py-3 px-3 text-xs font-medium whitespace-nowrap"
                        style={{ color: PRIORITY_TEXT_COLORS[priority] }}
                      >
                        {PRIORITY_LABELS[priority]}
                      </td>
                      <td className="py-3 px-3 text-xs text-slate-400 whitespace-nowrap">
                        {card.source}
                      </td>
                      <td className="py-3 pl-3 pr-4 text-xs font-mono text-slate-400 text-right tabular-nums">
                        {card.steps.length} steps
                      </td>
                    </tr>
                  );
                })}
              </tbody>
            </table>
          </div>
        </div>
      )}
    </section>
  );
}
