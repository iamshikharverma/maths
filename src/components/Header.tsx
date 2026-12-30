import { Download } from 'lucide-react';

interface HeaderProps {
  downloadPath: string;
  downloadFilename: string;
  accentColor: string;
}

export function Header({ downloadPath, downloadFilename, accentColor }: HeaderProps) {
  return (
    <header className="sticky top-0 z-30 bg-[#080d1a]/95 backdrop-blur-md border-b border-[#1c2640]">
      <div className="max-w-6xl mx-auto px-4 sm:px-6 h-16 flex items-center justify-between gap-8">
        <a
          href="#top"
          className="font-bold text-lg tracking-tight text-slate-50 whitespace-nowrap shrink-0"
          style={{ fontFamily: 'var(--font-display)' }}
        >
          Math Anki Decks
        </a>

        <nav
          aria-label="Primary navigation"
          className="hidden md:flex items-center gap-6 text-sm font-medium text-slate-300"
        >
          <a
            href="#study"
            className="hover:text-white transition-colors whitespace-nowrap shrink-0"
          >
            Study
          </a>
          <a
            href="#browse"
            className="hover:text-white transition-colors whitespace-nowrap shrink-0"
          >
            Browse
          </a>
          <a
            href="#subdecks"
            className="hover:text-white transition-colors whitespace-nowrap shrink-0"
          >
            Subdecks
          </a>
          <a
            href="#import"
            className="hover:text-white transition-colors whitespace-nowrap shrink-0"
          >
            Import
          </a>
          <a
            href="#compare"
            className="hover:text-white transition-colors whitespace-nowrap shrink-0"
          >
            Compare
          </a>
        </nav>

        <a
          href={downloadPath}
          download={downloadFilename}
          className="inline-flex items-center gap-2 px-4 py-2 text-xs sm:text-sm font-semibold text-[#080d1a] rounded-lg transition-opacity hover:opacity-90 whitespace-nowrap shrink-0 focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-[#38bdf8]"
          style={{ backgroundColor: accentColor }}
        >
          <Download className="w-4 h-4" aria-hidden="true" />
          Download .apkg
        </a>
      </div>
    </header>
  );
}
