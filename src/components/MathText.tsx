import { useMemo } from 'react';
import katex from 'katex';
import { parseMathSegments } from '../utils/deck';

interface MathTextProps {
  text: string;
  className?: string;
}

export function MathText({ text, className = '' }: MathTextProps) {
  const segments = useMemo(() => parseMathSegments(text), [text]);

  return (
    <span className={className}>
      {segments.map((seg, idx) => {
        if (seg.type === 'text') {
          return <span key={idx}>{seg.value}</span>;
        }
        const isDisplay = seg.type === 'display';
        const html = katex.renderToString(seg.value, {
          displayMode: isDisplay,
          throwOnError: false,
          strict: 'ignore',
          trust: false,
        });
        if (isDisplay) {
          return (
            <span
              key={idx}
              className="math-scroll block my-2"
              dangerouslySetInnerHTML={{ __html: html }}
            />
          );
        }
        return (
          <span
            key={idx}
            className="inline-block align-baseline"
            dangerouslySetInnerHTML={{ __html: html }}
          />
        );
      })}
    </span>
  );
}

interface MathBlockProps {
  latex: string;
  className?: string;
}

export function MathBlock({ latex, className = '' }: MathBlockProps) {
  const html = useMemo(
    () =>
      katex.renderToString(latex, {
        displayMode: true,
        throwOnError: false,
        strict: 'ignore',
        trust: false,
      }),
    [latex],
  );

  return (
    <div
      className={`math-scroll ${className}`}
      dangerouslySetInnerHTML={{ __html: html }}
    />
  );
}
