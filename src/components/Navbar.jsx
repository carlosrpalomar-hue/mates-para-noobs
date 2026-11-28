import React, { useState } from 'react';
import { Youtube, X, Menu } from 'lucide-react';

// Barra de navegación sticky
export default function Navbar() {
  const [mobileMenuOpen, setMobileMenuOpen] = useState(false);

  const links = [
    { label: 'Vídeos', href: '#videos' },
    { label: 'Fichas PDF', href: '#fichas' },
    { label: 'Chuletas', href: '#formulas' },
    { label: 'Test', href: '#test' },
    { label: 'El Profe', href: '#profe' },
  ];

  return (
    <nav className="sticky top-0 z-40 bg-slate-950/80 backdrop-blur-md border-b border-slate-800/80">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 h-16 flex items-center justify-between">
        
        <a href="#" className="flex items-center gap-3 group">
          <img 
            src="https://i.postimg.cc/rFRP3pd8/Logo-circular.jpg" 
            alt="Logo Mates para Noobs" 
            className="w-11 h-11 rounded-full border-2 border-indigo-400/70 shadow-lg shadow-indigo-500/20 group-hover:scale-105 transition-transform shrink-0 object-cover"
          />
          <span className="font-black text-xl text-white tracking-tight">
            MatesPara<span className="text-indigo-400">Noobs</span>
          </span>
        </a>

        <div className="hidden md:flex items-center gap-6">
          {links.map((link, idx) => (
            <a
              key={idx}
              href={link.href}
              className="text-xs sm:text-sm font-semibold text-slate-300 hover:text-indigo-400 transition-colors"
            >
              {link.label}
            </a>
          ))}
          <a
            href="https://youtube.com/@matesparanoobs"
            target="_blank"
            rel="noreferrer"
            className="inline-flex items-center gap-2 px-4 py-2 rounded-xl bg-red-600 hover:bg-red-500 text-white text-xs font-bold transition-all shadow-md shadow-red-600/20"
          >
            <Youtube className="w-4 h-4 fill-current" />
            <span>Ver Canal</span>
          </a>
        </div>

        <button
          onClick={() => setMobileMenuOpen(!mobileMenuOpen)}
          className="md:hidden p-2 text-slate-400 hover:text-white"
          aria-label="Abrir menú"
        >
          {mobileMenuOpen ? <X className="w-6 h-6" /> : <Menu className="w-6 h-6" />}
        </button>

      </div>

      {mobileMenuOpen && (
        <div className="md:hidden bg-slate-950 border-b border-slate-800 px-4 pt-2 pb-6 space-y-3">
          {links.map((link, idx) => (
            <a
              key={idx}
              href={link.href}
              onClick={() => setMobileMenuOpen(false)}
              className="block py-2 text-sm font-semibold text-slate-300 hover:text-indigo-400"
            >
              {link.label}
            </a>
          ))}
          <a
            href="https://youtube.com/@matesparanoobs"
            target="_blank"
            rel="noreferrer"
            className="flex items-center justify-center gap-2 w-full py-2.5 rounded-xl bg-red-600 text-white text-xs font-bold"
          >
            <Youtube className="w-4 h-4 fill-current" />
            <span>Ir al canal de YouTube</span>
          </a>
        </div>
      )}
    </nav>
  );
}
