import { Code2, Copy, Check } from 'lucide-react';
import { useState } from 'react';
import { formatRecallLatex, type DeckCard } from '../utils/deck';
import { MathBlock, MathText } from './MathText';

interface AnkiCardPreviewProps {
  card: DeckCard;
  side: 'front' | 'back';
  showRaw: boolean;
  onToggleRaw: () => void;
}

export function AnkiCardPreview({ card, side, showRaw, onToggleRaw }: AnkiCardPreviewProps) {
  const [copied, setCopied] = useState(false);
  const rawHtml = side === 'front' ? card.frontHtml : card.backHtml;

  const handleCopy = async () => {
    try {
      await navigator.clipboard.writeText(rawHtml);
      setCopied(true);
      setTimeout(() => setCopied(false), 1600);
    } catch {
      setCopied(false);
    }
  };

  return (
    <div className="w-full">
      <div
        className="rounded-xl bg-[#0f1629] border border-[#26324f] overflow-hidden"
        style={{ borderTop: `3px solid ${card.accent}` }}
      >
        {/* Subtle card top strip */}
        <div className="flex items-center justify-between gap-3 px-5 pt-4 pb-2">
          <div className="text-xs font-semibold tracking-wide min-w-0 truncate" style={{ color: card.accent }}>
            {card.subdeck}
            {side === 'back' && (
              <>
                <span className="text-slate-500 mx-2 hidden sm:inline" aria-hidden="true">·</span>
                <span className="text-slate-400 font-medium hidden sm:inline">{card.source}</span>
              </>
            )}
          </div>
          <div className="flex items-center gap-2 shrink-0">
            <span className="text-xs font-mono text-slate-400 tabular-nums">
              {side === 'front' ? 'Front' : 'Back'}
            </span>
            <button
              type="button"
              onClick={onToggleRaw}
              className="inline-flex items-center gap-1.5 px-2.5 py-1 text-xs font-medium text-slate-300 hover:text-white rounded-md border border-[#2a3859] hover:border-slate-500 transition-colors whitespace-nowrap shrink-0 cursor-pointer"
              aria-pressed={showRaw}
              aria-label={showRaw ? 'Show rendered card' : 'Inspect raw Anki HTML'}
            >
              <Code2 className="w-3.5 h-3.5" aria-hidden="true" />
              {showRaw ? 'Rendered' : 'HTML'}
            </button>
          </div>
        </div>

        {showRaw ? (
          <div className="px-5 pb-5 pt-2">
            <div className="flex items-center justify-between mb-2">
              <span className="text-xs text-slate-400">
                Exact {side} field stored in collection.anki2 (MathJax LaTeX)
              </span>
              <button
                type="button"
                onClick={handleCopy}
                className="inline-flex items-center gap-1.5 px-2.5 py-1 text-xs font-medium text-slate-200 hover:text-white rounded-md bg-[#161f38] border border-[#283554] hover:border-slate-500 transition-colors whitespace-nowrap shrink-0 cursor-pointer"
              >
                {copied ? (
                  <>
                    <Check className="w-3.5 h-3.5 text-emerald-400" aria-hidden="true" />
                    Copied
                  </>
                ) : (
                  <>
                    <Copy className="w-3.5 h-3.5" aria-hidden="true" />
                    Copy HTML
                  </>
                )}
              </button>
            </div>
            <pre className="math-scroll rounded-lg bg-[#080c17] border border-[#1e293b] p-4 text-xs font-mono text-slate-300 leading-relaxed max-h-[420px] overflow-y-auto whitespace-pre-wrap break-words">
              {rawHtml}
            </pre>
          </div>
        ) : side === 'front' ? (
          <div className="px-5 pb-6 pt-2 space-y-4">
            {/* 1. Title */}
            <h3 className="text-xl sm:text-2xl font-bold text-slate-50 leading-snug">
              <MathText text={card.title} />
            </h3>

            {/* 2. Recall the formula (Sky Blue) */}
            <section className="rounded-lg bg-[#0d1d35] border border-[#1f4b75] border-l-4 border-l-[#38bdf8] p-4">
              <div className="text-xs font-bold tracking-wider mb-2 text-[#38bdf8]">
                Recall the formula
              </div>
              <MathBlock
                latex={formatRecallLatex(card.lhs)}
                className="text-slate-50 text-lg py-1"
              />
              {card.hint && (
                <p className="mt-2.5 pt-2.5 border-t border-[#1e3a5f] text-sm text-slate-200 leading-relaxed">
                  <span className="text-[#fbbf24] font-bold">Condition / Hint: </span>
                  <MathText text={card.hint} />
                </p>
              )}
            </section>

            {/* 3. Apply it (Violet) */}
            <section className="rounded-lg bg-[#1b1536] border border-[#4f3585] border-l-4 border-l-[#c084fc] p-4">
              <div className="text-xs font-bold tracking-wider text-[#c084fc] mb-2">
                Apply it
                <span className="text-purple-400/70 mx-2" aria-hidden="true">·</span>
                <span className="font-semibold text-[#e9d5ff]">
                  {card.source}
                </span>
              </div>
              <div className="text-[15px] text-slate-50 leading-relaxed">
                <MathText text={card.question} />
              </div>
            </section>
          </div>
        ) : (
          <div className="px-5 pb-5 pt-2 space-y-3.5">
            {/* 1. Complete formula (Sky Blue) */}
            <section className="rounded-lg bg-[#0c1c34] px-4 py-3.5 border border-[#245785] border-l-4 border-l-[#38bdf8]">
              <div className="text-xs font-bold tracking-wider mb-1.5 text-[#38bdf8]">
                Complete formula
              </div>
              <MathBlock
                latex={card.formula}
                className="text-slate-50 text-[16.5px] py-0.5"
              />
            </section>

            {/* 2. Question (Violet) */}
            <section className="rounded-lg bg-[#191432] border border-[#4c3582] border-l-4 border-l-[#c084fc] px-4 py-3">
              <div className="text-xs font-bold tracking-wider text-[#c084fc] mb-1">
                Question
                <span className="text-purple-400/70 mx-2" aria-hidden="true">·</span>
                <span className="font-semibold text-[#e9d5ff]">{card.source}</span>
              </div>
              <div className="text-[14.5px] text-slate-100 leading-relaxed">
                <MathText text={card.question} />
              </div>
            </section>

            {/* 3. Step-by-step solution (Amber) */}
            <section className="rounded-lg bg-[#181726] border border-[#6b4e16] border-l-4 border-l-[#fbbf24] px-4 py-3.5">
              <div className="text-xs font-bold tracking-wider mb-2 text-[#fbbf24]">
                Step-by-step solution ({card.steps.length} steps)
              </div>
              <ol className="divide-y divide-[#2e2a3d]">
                {card.steps.map((step, idx) => (
                  <li key={idx} className="py-2.5 first:pt-1 last:pb-1">
                    <div className="text-sm text-slate-100 leading-relaxed mb-1.5 flex items-start gap-2">
                      <span className="inline-block shrink-0 bg-[#3a2b10] text-[#fbbf24] border border-[#92681a] rounded-md text-xs font-bold leading-tight px-1.5 py-0.5 mt-0.5 tabular-nums">
                        Step {idx + 1}
                      </span>
                      <span>
                        <MathText text={step.reason} />
                      </span>
                    </div>
                    <div className="bg-[#0b1224] border-l-2 border-[#fbbf24] rounded-md px-3 py-2">
                      <MathBlock
                        latex={step.equation}
                        className="text-slate-50 text-[15.5px]"
                      />
                    </div>
                  </li>
                ))}
              </ol>
            </section>

            {/* 4. Final answer (Emerald) */}
            <section className="rounded-lg bg-[#0a241f] px-4 py-3.5 border border-[#1d6f5f] border-l-4 border-l-[#34d399]">
              <div className="text-xs font-bold tracking-wider mb-1 text-[#34d399]">
                Final answer
              </div>
              <MathBlock
                latex={card.answer}
                className="text-white text-[16.5px] font-semibold py-0.5"
              />
            </section>
          </div>
        )}
      </div>
    </div>
  );
}
