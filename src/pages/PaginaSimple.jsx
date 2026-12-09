import React from 'react';
import { ArrowLeft } from 'lucide-react';
import Footer from '../components/Footer.jsx';

// Marco común de las páginas sueltas (/privacidad, /baja): cabecera con el logo y pie.
export default function PaginaSimple({ children }) {
  return (
    <div className="min-h-screen bg-slate-950 text-slate-100 font-sans flex flex-col">
      <header className="border-b border-slate-800/80">
        <div className="max-w-3xl mx-auto px-4 sm:px-6 h-16 flex items-center justify-between">
          <a href="/" className="flex items-center gap-3">
            <img src="/logo.jpg" alt="Logo Mates para Noobs" className="w-10 h-10 rounded-full border-2 border-indigo-400/70 object-cover" />
            <span className="font-black text-lg text-white tracking-tight">
              MatesPara<span className="text-indigo-400">Noobs</span>
            </span>
          </a>
          <a href="/" className="inline-flex items-center gap-1.5 text-xs sm:text-sm font-bold text-slate-400 hover:text-white">
            <ArrowLeft className="w-4 h-4" />
            Volver a la web
          </a>
        </div>
      </header>
      <main className="flex-1 max-w-3xl w-full mx-auto px-4 sm:px-6 py-12">{children}</main>
      <Footer />
    </div>
  );
}
