import { useCallback, useEffect, useMemo, useState } from 'react';
import {
  ArrowLeft,
  ArrowRight,
  Check,
  CheckCircle2,
  Copy,
  Download,
  RotateCcw,
} from 'lucide-react';
import { ALL_DECKS, TOTAL_CARDS_ALL_DECKS } from './data/decks';
import { Header } from './components/Header';
import { AnkiCardPreview } from './components/AnkiCardPreview';
import { BrowseTable } from './components/BrowseTable';
import { ApkgInspector } from './components/ApkgInspector';
import { MathText } from './components/MathText';
import {
  computeProgressStats,
  filterCards,
  getCardPriority,
  PRIORITY_LABELS,
  type PriorityTag,
} from './utils/deck';

function loadMasteredIds(storageKey: string): Set<string> {
  try {
    const raw = localStorage.getItem(storageKey);
    if (!raw) return new Set();
    const parsed = JSON.parse(raw);
    if (Array.isArray(parsed)) {
      return new Set(parsed.filter((v): v is string => typeof v === 'string'));
    }
  } catch {
    // ignore storage errors
  }
  return new Set();
}

export default function App() {
  const [activeDeckId, setActiveDeckId] = useState<string>(ALL_DECKS[0].id);
  const activeEntry = useMemo(
    () => ALL_DECKS.find((d) => d.id === activeDeckId) ?? ALL_DECKS[0],
    [activeDeckId],
  );
  const deck = activeEntry.data;

  const [selectedSubdeck, setSelectedSubdeck] = useState<string>('all');
  const [selectedPriority, setSelectedPriority] = useState<'all' | PriorityTag>('all');
  const [query, setQuery] = useState<string>('');
  const [onlyUnmastered, setOnlyUnmastered] = useState<boolean>(false);
  const [masteredByDeck, setMasteredByDeck] = useState<Record<string, Set<string>>>(() => {
    const map: Record<string, Set<string>> = {};
    for (const entry of ALL_DECKS) {
      map[entry.id] = loadMasteredIds(entry.storageKey);
    }
    return map;
  });
  const [activeCardId, setActiveCardId] = useState<string>(deck.cards[0]?.id ?? '');
  const [side, setSide] = useState<'front' | 'back'>('front');
  const [showRaw, setShowRaw] = useState<boolean>(false);
  const [cssCopied, setCssCopied] = useState<boolean>(false);

  const masteredIds = useMemo(
    () => masteredByDeck[activeEntry.id] ?? new Set<string>(),
    [masteredByDeck, activeEntry.id],
  );

  useEffect(() => {
    try {
      localStorage.setItem(activeEntry.storageKey, JSON.stringify(Array.from(masteredIds)));
    } catch {
      // ignore storage errors
    }
  }, [activeEntry.storageKey, masteredIds]);

  const handleSelectDeck = useCallback((nextId: string) => {
    const nextEntry = ALL_DECKS.find((d) => d.id === nextId);
    if (!nextEntry) return;
    setActiveDeckId(nextId);
    setSelectedSubdeck('all');
    setSelectedPriority('all');
    setQuery('');
    setOnlyUnmastered(false);
    setActiveCardId(nextEntry.data.cards[0]?.id ?? '');
    setSide('front');
    setShowRaw(false);
  }, []);

  const filteredCards = useMemo(
    () =>
      filterCards(deck.cards, {
        subdeck: selectedSubdeck,
        priority: selectedPriority,
        query,
        onlyUnmastered,
        masteredIds,
      }),
    [deck.cards, selectedSubdeck, selectedPriority, query, onlyUnmastered, masteredIds],
  );

  const activeIndex = useMemo(() => {
    const idx = filteredCards.findIndex((c) => c.id === activeCardId);
    return idx >= 0 ? idx : 0;
  }, [filteredCards, activeCardId]);

  const activeCard = filteredCards[activeIndex] ?? deck.cards[0];

  useEffect(() => {
    if (filteredCards.length > 0 && !filteredCards.some((c) => c.id === activeCardId)) {
      setActiveCardId(filteredCards[0].id);
      setSide('front');
    }
  }, [filteredCards, activeCardId]);

  const stats = useMemo(
    () => computeProgressStats(deck.cards, masteredIds),
    [deck.cards, masteredIds],
  );

  const goPrev = useCallback(() => {
    if (filteredCards.length === 0) return;
    const prevIdx = (activeIndex - 1 + filteredCards.length) % filteredCards.length;
    setActiveCardId(filteredCards[prevIdx].id);
    setSide('front');
  }, [filteredCards, activeIndex]);

  const goNext = useCallback(() => {
    if (filteredCards.length === 0) return;
    const nextIdx = (activeIndex + 1) % filteredCards.length;
    setActiveCardId(filteredCards[nextIdx].id);
    setSide('front');
  }, [filteredCards, activeIndex]);

  const toggleMastered = useCallback(() => {
    if (!activeCard) return;
    setMasteredByDeck((prev) => {
      const next = new Set(prev[activeEntry.id] ?? []);
      if (next.has(activeCard.id)) {
        next.delete(activeCard.id);
      } else {
        next.add(activeCard.id);
      }
      return { ...prev, [activeEntry.id]: next };
    });
  }, [activeCard, activeEntry.id]);

  const resetDeckProgress = useCallback(() => {
    setMasteredByDeck((prev) => ({
      ...prev,
      [activeEntry.id]: new Set<string>(),
    }));
  }, [activeEntry.id]);

  // Keyboard shortcuts for study flow (ignored when typing in inputs)
  useEffect(() => {
    const onKeyDown = (e: KeyboardEvent) => {
      const target = e.target as HTMLElement | null;
      if (
        target &&
        (target.tagName === 'INPUT' ||
          target.tagName === 'TEXTAREA' ||
          target.tagName === 'SELECT' ||
          target.isContentEditable)
      ) {
        return;
      }
      if (e.code === 'Space') {
        e.preventDefault();
        setSide((prev) => (prev === 'front' ? 'back' : 'front'));
      } else if (e.code === 'ArrowRight') {
        e.preventDefault();
        goNext();
      } else if (e.code === 'ArrowLeft') {
        e.preventDefault();
        goPrev();
      } else if (e.key.toLowerCase() === 'm') {
        e.preventDefault();
        toggleMastered();
      }
    };
    window.addEventListener('keydown', onKeyDown);
    return () => window.removeEventListener('keydown', onKeyDown);
  }, [goNext, goPrev, toggleMastered]);

  const handleOpenCard = (cardId: string) => {
    setActiveCardId(cardId);
    setSide('front');
    setShowRaw(false);
    document.getElementById('study')?.scrollIntoView({ behavior: 'smooth', block: 'start' });
  };

  const handleOpenCardFromCompare = useCallback((deckId: string, cardId: string) => {
    setActiveDeckId(deckId);
    setSelectedSubdeck('all');
    setSelectedPriority('all');
    setQuery('');
    setOnlyUnmastered(false);
    setActiveCardId(cardId);
    setSide('front');
    setShowRaw(false);
    document.getElementById('study')?.scrollIntoView({ behavior: 'smooth', block: 'start' });
  }, []);

  const handlePickSubdeck = (subName: string) => {
    setSelectedSubdeck(subName);
    setSide('front');
    document.getElementById('study')?.scrollIntoView({ behavior: 'smooth', block: 'start' });
  };

  const handleCopyCss = async () => {
    try {
      await navigator.clipboard.writeText(deck.ankiCss);
      setCssCopied(true);
      setTimeout(() => setCssCopied(false), 1600);
    } catch {
      setCssCopied(false);
    }
  };

  const isMastered = activeCard ? masteredIds.has(activeCard.id) : false;

  return (
    <div id="top" className="min-h-screen bg-[#080d1a] text-slate-100">
      <Header
        downloadPath={deck.downloadPath}
        downloadFilename={activeEntry.downloadFilename}
        accentColor={activeEntry.accent}
      />

      <main className="max-w-6xl mx-auto px-4 sm:px-6 pb-20">
        {/* Multi-deck switcher bar */}
        <nav
          aria-label="Choose Anki deck"
          className="pt-5 border-b border-[#1c2640] overflow-x-auto math-scroll"
        >
          <div className="flex items-stretch gap-1 min-w-max">
            {ALL_DECKS.map((entry) => {
              const isSelected = entry.id === activeEntry.id;
              return (
                <button
                  key={entry.id}
                  type="button"
                  onClick={() => handleSelectDeck(entry.id)}
                  aria-current={isSelected ? 'true' : undefined}
                  className={`relative px-4 py-3 text-sm font-semibold whitespace-nowrap transition-colors cursor-pointer rounded-t-lg ${
                    isSelected
                      ? 'text-slate-50 bg-[#0f1629]'
                      : 'text-slate-400 hover:text-slate-200 hover:bg-[#0c1324]'
                  }`}
                  style={
                    isSelected
                      ? { boxShadow: `inset 0 -2px 0 ${entry.accent}` }
                      : undefined
                  }
                >
                  <span>{entry.shortLabel}</span>
                  <span
                    className="ml-2 text-xs font-mono tabular-nums"
                    style={{ color: isSelected ? entry.accent : '#64748b' }}
                  >
                    {entry.data.totalCards}
                  </span>
                </button>
              );
            })}
          </div>
        </nav>

        {/* Hero summary */}
        <section className="pt-8 pb-8 border-b border-[#1c2640]">
          <div className="flex flex-col lg:flex-row lg:items-end justify-between gap-6">
            <div className="max-w-2xl">
              <p
                className="text-xs font-semibold mb-2"
                style={{ color: activeEntry.accent }}
              >
                {activeEntry.eyebrow}
              </p>
              <h1 className="text-3xl sm:text-4xl font-extrabold text-slate-50 tracking-tight leading-tight">
                {activeEntry.title}
              </h1>
              <p className="text-[15px] text-slate-300 mt-3 leading-relaxed">
                {activeEntry.description}
              </p>
              {activeEntry.exclusionNote && (
                <p className="text-xs text-slate-400 mt-2">
                  Scope note: {activeEntry.exclusionNote}
                </p>
              )}
            </div>

            <div className="flex flex-wrap items-center gap-3 shrink-0">
              <a
                href={deck.downloadPath}
                download={activeEntry.downloadFilename}
                className="inline-flex items-center gap-2 px-5 py-2.5 text-sm font-semibold text-[#080d1a] rounded-lg transition-opacity hover:opacity-90 whitespace-nowrap shrink-0"
                style={{ backgroundColor: activeEntry.accent }}
              >
                <Download className="w-4 h-4" aria-hidden="true" />
                Download .apkg ({activeEntry.sizeKb})
              </a>
              <a
                href={deck.sourcePdf}
                target="_blank"
                rel="noreferrer"
                className="inline-flex items-center gap-2 px-4 py-2.5 text-sm font-medium text-slate-200 bg-[#0f1629] hover:bg-[#161f38] border border-[#26324f] rounded-lg transition-colors whitespace-nowrap shrink-0"
              >
                Open source PDF
              </a>
            </div>
          </div>

          {/* Unboxed deck metrics row */}
          <dl className="mt-7 grid grid-cols-2 sm:grid-cols-4 gap-6 pt-6 border-t border-[#161f38]">
            <div>
              <dt className="text-xs text-slate-400">Cards in active deck</dt>
              <dd className="text-2xl font-bold text-slate-50 font-mono tabular-nums mt-0.5">
                {deck.totalCards}
              </dd>
            </div>
            <div>
              <dt className="text-xs text-slate-400">Subdecks</dt>
              <dd className="text-2xl font-bold text-slate-50 font-mono tabular-nums mt-0.5">
                {deck.subdecks.length}
              </dd>
            </div>
            <div>
              <dt className="text-xs text-slate-400">All 5 decks combined</dt>
              <dd className="text-2xl font-bold text-slate-50 font-mono tabular-nums mt-0.5">
                {TOTAL_CARDS_ALL_DECKS}
              </dd>
            </div>
            <div>
              <dt className="text-xs text-slate-400">Review progress</dt>
              <dd className="text-2xl font-bold text-slate-50 font-mono tabular-nums mt-0.5">
                {stats.mastered}/{stats.total}
              </dd>
            </div>
          </dl>
        </section>

        {/* Interactive Study Stage */}
        <section id="study" className="py-10 scroll-mt-16">
          <div className="grid grid-cols-1 lg:grid-cols-[minmax(0,1fr)_310px] gap-6 items-start">
            {/* Left: Card preview & action bar */}
            <div className="space-y-4">
              <div className="flex flex-wrap items-center justify-between gap-3">
                <div className="text-sm text-slate-300">
                  <span className="font-mono font-semibold text-slate-100 tabular-nums">
                    {filteredCards.length > 0 ? activeIndex + 1 : 0} / {filteredCards.length}
                  </span>
                  <span className="mx-2 text-slate-600" aria-hidden="true">·</span>
                  <span>
                    {selectedSubdeck === 'all' ? 'All subdecks' : selectedSubdeck}
                  </span>
                  {selectedPriority !== 'all' && (
                    <>
                      <span className="mx-2 text-slate-600" aria-hidden="true">·</span>
                      <span className="text-slate-200">{PRIORITY_LABELS[selectedPriority]}</span>
                    </>
                  )}
                </div>

                <div className="hidden sm:flex items-center gap-2 text-xs text-slate-400">
                  <span>Shortcuts:</span>
                  <span className="font-mono text-slate-300">Space</span>
                  <span>flip</span>
                  <span className="text-slate-600" aria-hidden="true">·</span>
                  <span className="font-mono text-slate-300">← →</span>
                  <span>nav</span>
                  <span className="text-slate-600" aria-hidden="true">·</span>
                  <span className="font-mono text-slate-300">M</span>
                  <span>mastered</span>
                </div>
              </div>

              {activeCard && (
                <AnkiCardPreview
                  card={activeCard}
                  side={side}
                  showRaw={showRaw}
                  onToggleRaw={() => setShowRaw((prev) => !prev)}
                />
              )}

              {/* Controls bar */}
              <div className="flex flex-wrap items-center justify-between gap-3 pt-1">
                <div className="flex items-center gap-2">
                  <button
                    type="button"
                    onClick={goPrev}
                    disabled={filteredCards.length <= 1}
                    className="inline-flex items-center gap-1.5 px-3.5 py-2.5 text-sm font-medium text-slate-200 bg-[#0f1629] hover:bg-[#161f38] border border-[#26324f] rounded-lg transition-colors disabled:opacity-40 whitespace-nowrap shrink-0 cursor-pointer"
                  >
                    <ArrowLeft className="w-4 h-4" aria-hidden="true" />
                    Prev
                  </button>
                  <button
                    type="button"
                    onClick={goNext}
                    disabled={filteredCards.length <= 1}
                    className="inline-flex items-center gap-1.5 px-3.5 py-2.5 text-sm font-medium text-slate-200 bg-[#0f1629] hover:bg-[#161f38] border border-[#26324f] rounded-lg transition-colors disabled:opacity-40 whitespace-nowrap shrink-0 cursor-pointer"
                  >
                    Next
                    <ArrowRight className="w-4 h-4" aria-hidden="true" />
                  </button>
                </div>

                <div className="flex items-center gap-2">
                  <button
                    type="button"
                    onClick={toggleMastered}
                    aria-pressed={isMastered}
                    className={`inline-flex items-center gap-1.5 px-3.5 py-2.5 text-sm font-medium rounded-lg border transition-colors whitespace-nowrap shrink-0 cursor-pointer ${
                      isMastered
                        ? 'bg-emerald-950/60 text-emerald-300 border-emerald-500/50'
                        : 'bg-[#0f1629] text-slate-200 border-[#26324f] hover:border-slate-500'
                    }`}
                  >
                    <CheckCircle2 className="w-4 h-4" aria-hidden="true" />
                    {isMastered ? 'Mastered' : 'Mark mastered'}
                  </button>

                  <button
                    type="button"
                    onClick={() => setSide((prev) => (prev === 'front' ? 'back' : 'front'))}
                    className="inline-flex items-center gap-2 px-5 py-2.5 text-sm font-semibold text-[#080d1a] bg-slate-100 hover:bg-white rounded-lg transition-colors whitespace-nowrap shrink-0 cursor-pointer"
                  >
                    <RotateCcw className="w-4 h-4" aria-hidden="true" />
                    {side === 'front' ? 'Show Answer' : 'Show Front'}
                  </button>
                </div>
              </div>
            </div>

            {/* Right: Subdeck switcher & study progress */}
            <aside className="rounded-xl bg-[#0f1629] border border-[#26324f] p-4 space-y-5">
              <div>
                <div className="flex items-center justify-between text-xs mb-2">
                  <span className="font-semibold text-slate-200">Deck mastery</span>
                  <span className="font-mono text-slate-300 tabular-nums">
                    {stats.percent}%
                  </span>
                </div>
                <div className="h-2 rounded-full bg-[#1a243d] overflow-hidden">
                  <div
                    className="h-full bg-emerald-400 transition-transform origin-left duration-200"
                    style={{ width: `${stats.percent}%` }}
                  />
                </div>
                {stats.mastered > 0 && (
                  <button
                    type="button"
                    onClick={resetDeckProgress}
                    className="mt-2 text-xs text-slate-400 hover:text-slate-200 underline underline-offset-2 cursor-pointer"
                  >
                    Reset progress
                  </button>
                )}
              </div>

              <div>
                <h2 className="text-xs font-semibold text-slate-400 mb-2">
                  Filter by subdeck
                </h2>
                <div className="space-y-1">
                  <button
                    type="button"
                    onClick={() => setSelectedSubdeck('all')}
                    className={`w-full flex items-center justify-between px-3 py-2 text-xs font-medium rounded-lg transition-colors text-left cursor-pointer ${
                      selectedSubdeck === 'all'
                        ? 'bg-[#17233f] text-white'
                        : 'text-slate-300 hover:bg-[#131d34] hover:text-white'
                    }`}
                  >
                    <span>All subdecks</span>
                    <span className="font-mono tabular-nums text-slate-400">
                      {deck.totalCards}
                    </span>
                  </button>

                  {deck.subdecks.map((sub) => {
                    const isActive = selectedSubdeck === sub.name;
                    const masteredInSub = deck.cards.filter(
                      (c) => c.subdeck === sub.name && masteredIds.has(c.id),
                    ).length;
                    return (
                      <button
                        key={sub.name}
                        type="button"
                        onClick={() => setSelectedSubdeck(sub.name)}
                        className={`w-full flex items-center justify-between gap-2 px-3 py-2 text-xs font-medium rounded-lg transition-colors text-left cursor-pointer ${
                          isActive
                            ? 'bg-[#17233f] text-white'
                            : 'text-slate-300 hover:bg-[#131d34] hover:text-white'
                        }`}
                      >
                        <span className="flex items-center gap-2 min-w-0">
                          <span
                            className="w-2 h-2 rounded-full shrink-0"
                            style={{ backgroundColor: sub.accent }}
                            aria-hidden="true"
                          />
                          <span className="truncate">{sub.name}</span>
                        </span>
                        <span className="font-mono tabular-nums text-slate-400 shrink-0">
                          {masteredInSub}/{sub.count}
                        </span>
                      </button>
                    );
                  })}
                </div>
              </div>

              <div className="pt-4 border-t border-[#1c2640]">
                <h2 className="text-xs font-semibold text-slate-400 mb-2">
                  Filter by priority tag
                </h2>
                <div className="space-y-1">
                  <button
                    type="button"
                    onClick={() => setSelectedPriority('all')}
                    className={`w-full flex items-center justify-between px-3 py-1.5 text-xs font-medium rounded-lg transition-colors text-left cursor-pointer ${
                      selectedPriority === 'all'
                        ? 'bg-[#17233f] text-white'
                        : 'text-slate-300 hover:bg-[#131d34] hover:text-white'
                    }`}
                  >
                    <span>All priorities</span>
                    <span className="font-mono tabular-nums text-slate-400">
                      {deck.totalCards}
                    </span>
                  </button>
                  {(['in-syllabus', 'exam-extra', 'optional-ncert'] as PriorityTag[]).map((tag) => {
                    const count = deck.cards.filter((c) => getCardPriority(c) === tag).length;
                    if (count === 0) return null;
                    const isActive = selectedPriority === tag;
                    const dotColor =
                      tag === 'in-syllabus'
                        ? '#34d399'
                        : tag === 'exam-extra'
                          ? '#fbbf24'
                          : '#94a3b8';
                    return (
                      <button
                        key={tag}
                        type="button"
                        onClick={() => setSelectedPriority(tag)}
                        className={`w-full flex items-center justify-between px-3 py-1.5 text-xs font-medium rounded-lg transition-colors text-left cursor-pointer ${
                          isActive
                            ? 'bg-[#17233f] text-white'
                            : 'text-slate-300 hover:bg-[#131d34] hover:text-white'
                        }`}
                      >
                        <span className="flex items-center gap-2 min-w-0">
                          <span
                            className="w-2 h-2 rounded-full shrink-0"
                            style={{ backgroundColor: dotColor }}
                            aria-hidden="true"
                          />
                          <span className="truncate">{PRIORITY_LABELS[tag]}</span>
                        </span>
                        <span className="font-mono tabular-nums text-slate-400 shrink-0">
                          {count}
                        </span>
                      </button>
                    );
                  })}
                </div>
              </div>
            </aside>
          </div>
        </section>

        {/* Browse active deck cards */}
        <BrowseTable
          cards={filteredCards}
          subdecks={deck.subdecks}
          selectedSubdeck={selectedSubdeck}
          onSelectSubdeck={setSelectedSubdeck}
          selectedPriority={selectedPriority}
          onSelectPriority={setSelectedPriority}
          query={query}
          onQueryChange={setQuery}
          onlyUnmastered={onlyUnmastered}
          onToggleUnmastered={() => setOnlyUnmastered((prev) => !prev)}
          masteredIds={masteredIds}
          activeCardId={activeCard?.id ?? ''}
          onOpenCard={handleOpenCard}
        />

        {/* Subdeck directory */}
        <section id="subdecks" className="py-12 border-t border-[#1c2640] scroll-mt-16">
          <div className="mb-6">
            <h2 className="text-2xl font-bold text-slate-50 tracking-tight">
              {deck.subdecks.length} subdecks under one parent deck
            </h2>
            <p className="text-sm text-slate-400 mt-1">
              Parent deck: <span className="text-slate-200">{deck.parentDeck}</span>
              <span className="mx-2 text-slate-600" aria-hidden="true">·</span>
              Each subdeck uses its own high-contrast accent color in Anki.
            </p>
          </div>

          <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-4">
            {deck.subdecks.map((sub) => (
              <button
                key={sub.name}
                type="button"
                onClick={() => handlePickSubdeck(sub.name)}
                className="text-left rounded-xl bg-[#0f1629] hover:bg-[#141d36] border border-[#26324f] p-5 transition-colors flex flex-col justify-between cursor-pointer"
                style={{ borderTop: `3px solid ${sub.accent}` }}
              >
                <div>
                  <div className="flex items-baseline justify-between gap-2">
                    <h3 className="text-base font-bold text-slate-50">{sub.name}</h3>
                    <span
                      className="text-xs font-mono font-semibold tabular-nums shrink-0"
                      style={{ color: sub.accent }}
                    >
                      {sub.count} cards
                    </span>
                  </div>
                  <p className="text-sm text-slate-300 mt-2 leading-relaxed">
                    <MathText text={sub.description} />
                  </p>
                </div>
                <span
                  className="mt-4 inline-flex items-center gap-1.5 text-xs font-semibold"
                  style={{ color: sub.accent }}
                >
                  Study this subdeck
                  <ArrowRight className="w-3.5 h-3.5" aria-hidden="true" />
                </span>
              </button>
            ))}
          </div>
        </section>

        {/* Download all 5 decks + Anki import & styling details */}
        <section id="import" className="py-12 border-t border-[#1c2640] scroll-mt-16 space-y-10">
          <div>
            <h2 className="text-2xl font-bold text-slate-50 tracking-tight">
              Download all 5 Anki decks (.apkg)
            </h2>
            <p className="text-sm text-slate-400 mt-1">
              Each file imports as its own parent deck with color-coded subdecks, syllabus priority tags, and verified MathJax LaTeX.
            </p>
            <div className="mt-5 overflow-x-auto rounded-xl border border-[#26324f] bg-[#0f1629]">
              <table className="w-full text-left text-sm">
                <thead className="border-b border-[#26324f] text-xs text-slate-400">
                  <tr>
                    <th className="py-3 px-4 font-semibold">Deck</th>
                    <th className="py-3 px-4 font-semibold">Cards</th>
                    <th className="py-3 px-4 font-semibold">File</th>
                    <th className="py-3 px-4 font-semibold text-right">Download</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-[#1c2640]">
                  {ALL_DECKS.map((entry) => (
                    <tr key={entry.id} className="hover:bg-[#131d34] transition-colors">
                      <td className="py-3 px-4">
                        <div className="font-semibold text-slate-100">{entry.data.parentDeck}</div>
                        {entry.exclusionNote && (
                          <div className="text-xs text-slate-400 mt-0.5">{entry.exclusionNote}</div>
                        )}
                      </td>
                      <td className="py-3 px-4 font-mono tabular-nums text-slate-200 whitespace-nowrap">
                        {entry.data.totalCards}
                      </td>
                      <td className="py-3 px-4 font-mono text-xs text-slate-400 whitespace-nowrap">
                        {entry.downloadFilename}
                      </td>
                      <td className="py-3 px-4 text-right whitespace-nowrap">
                        <a
                          href={entry.data.downloadPath}
                          download={entry.downloadFilename}
                          className="inline-flex items-center gap-1.5 px-3 py-1.5 text-xs font-semibold text-[#080d1a] rounded-md transition-opacity hover:opacity-90"
                          style={{ backgroundColor: entry.accent }}
                        >
                          <Download className="w-3.5 h-3.5" aria-hidden="true" />
                          {entry.sizeKb}
                        </a>
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </div>

          <div className="grid grid-cols-1 lg:grid-cols-2 gap-8 items-start">
            <div>
              <h3 className="text-xl font-bold text-slate-50 tracking-tight">
                How to import into Anki
              </h3>
              <ol className="mt-4 space-y-3.5 text-sm text-slate-300 leading-relaxed">
                <li>
                  <span
                    className="font-mono font-semibold mr-2"
                    style={{ color: activeEntry.accent }}
                  >
                    1.
                  </span>
                  Download any <span className="font-mono text-slate-100">.apkg</span> file from the table above.
                </li>
                <li>
                  <span
                    className="font-mono font-semibold mr-2"
                    style={{ color: activeEntry.accent }}
                  >
                    2.
                  </span>
                  In Anki Desktop, choose <span className="text-slate-100 font-medium">File → Import</span> (or tap the file on AnkiDroid / AnkiMobile).
                </li>
                <li>
                  <span
                    className="font-mono font-semibold mr-2"
                    style={{ color: activeEntry.accent }}
                  >
                    3.
                  </span>
                  Each deck loads with fixed-dark styling, horizontal equation scrolling, color-coded subdecks, and <span className="font-mono text-slate-100">in-syllabus</span> / <span className="font-mono text-slate-100">exam-extra</span> / <span className="font-mono text-slate-100">optional-ncert</span> tags ready for MathJax.
                </li>
              </ol>
            </div>

            <div className="rounded-xl bg-[#0f1629] border border-[#26324f] p-5">
              <div className="flex items-center justify-between gap-4 mb-3">
                <h3 className="text-sm font-semibold text-slate-100">
                  Embedded Anki dark theme CSS
                </h3>
                <button
                  type="button"
                  onClick={handleCopyCss}
                  className="inline-flex items-center gap-1.5 px-2.5 py-1 text-xs font-medium text-slate-300 hover:text-white border border-[#2a3859] rounded-md transition-colors whitespace-nowrap shrink-0 cursor-pointer"
                >
                  {cssCopied ? (
                    <>
                      <Check className="w-3.5 h-3.5 text-emerald-400" aria-hidden="true" />
                      Copied
                    </>
                  ) : (
                    <>
                      <Copy className="w-3.5 h-3.5" aria-hidden="true" />
                      Copy CSS
                    </>
                  )}
                </button>
              </div>
              <pre className="math-scroll rounded-lg bg-[#080c17] border border-[#1c2640] p-4 text-xs font-mono text-slate-300 leading-relaxed max-h-64 overflow-y-auto">
                {deck.ankiCss}
              </pre>
            </div>
          </div>
        </section>

        {/* Local .apkg / .txt / .json deck upload & comparison */}
        <ApkgInspector
          activeEntry={activeEntry}
          onOpenCard={handleOpenCardFromCompare}
        />
      </main>

      <footer className="border-t border-[#1c2640] py-6">
        <div className="max-w-6xl mx-auto px-4 sm:px-6 flex flex-col sm:flex-row items-center justify-between gap-3 text-xs text-slate-400">
          <span>{ALL_DECKS.length} MDM-MAT-751-301 Anki Decks · {TOTAL_CARDS_ALL_DECKS} verified cards</span>
          <a
            href={deck.downloadPath}
            download={activeEntry.downloadFilename}
            className="text-slate-300 hover:text-white transition-colors"
          >
            {activeEntry.downloadFilename}
          </a>
        </div>
      </footer>
    </div>
  );
}
