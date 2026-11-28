import React from 'react';
import { Play, BookOpen, Flame } from 'lucide-react';
import { VIDEO_DATABASE } from '../data/videos.js';

// "+40" si hay entre 40 y 49 vídeos, "+50" si hay 50-59... (sube de decena en decena).
// Se calcula solo a partir de la lista de vídeos de src/data/videos.js.
function roundedCount(n) {
  if (n < 10) return String(n);
  return `+${Math.floor(n / 10) * 10}`;
}

export default function Hero() {
  const videoCount = roundedCount(VIDEO_DATABASE.length);

  return (
    <section className="relative pt-16 pb-20 sm:pt-24 sm:pb-28 overflow-hidden">
      <div className="absolute top-1/4 left-1/2 -translate-x-1/2 -translate-y-1/2 w-[600px] h-[350px] bg-indigo-600/15 blur-[160px] rounded-full pointer-events-none"></div>

      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 relative z-10 text-center">

        <div className="inline-flex items-center gap-2 px-3.5 py-1.5 rounded-full bg-indigo-500/10 border border-indigo-500/20 text-indigo-400 text-xs font-bold mb-6">
          <Flame className="w-4 h-4 text-indigo-400 animate-pulse" />
          <span>Matemáticas para ESO y Bachillerato en plan fácil</span>
        </div>

        <h1 className="text-4xl sm:text-6xl lg:text-7xl font-black text-white tracking-tight leading-[1.1] max-w-4xl mx-auto mb-6">
          Aprueba Mates <br className="hidden sm:inline" />
          <span className="bg-gradient-to-r from-indigo-400 via-violet-300 to-cyan-400 bg-clip-text text-transparent">
            sin rodeos ni rollos teóricos
          </span>
        </h1>

        <p className="text-slate-400 text-base sm:text-xl max-w-2xl mx-auto leading-relaxed mb-8">
          Explicaciones paso a paso, resolución de ejercicios clave de examen y fichas en PDF para practicar antes del control.
        </p>

        <div className="flex flex-col sm:flex-row items-center justify-center gap-4">
          <a
            href="#videos"
            className="w-full sm:w-auto px-8 py-4 rounded-2xl bg-indigo-600 hover:bg-indigo-500 text-white font-bold text-sm sm:text-base flex items-center justify-center gap-3 shadow-xl shadow-indigo-600/25 transition-all hover:scale-[1.02]"
          >
            <Play className="w-5 h-5 fill-current" />
            <span>Explorar Vídeos</span>
          </a>
          <a
            href="#fichas"
            className="w-full sm:w-auto px-8 py-4 rounded-2xl bg-slate-900 border border-slate-800 hover:border-slate-700 text-slate-200 font-bold text-sm sm:text-base flex items-center justify-center gap-2 transition-all"
          >
            <BookOpen className="w-4 h-4 text-indigo-400" />
            <span>Buscar Fichas PDF</span>
          </a>
        </div>

        <div className="mt-14 grid grid-cols-2 md:grid-cols-4 gap-4 max-w-4xl mx-auto">
          <div className="p-4 rounded-2xl bg-slate-900/60 border border-slate-800/80 text-center">
            <div className="text-2xl font-black text-white mb-0.5">{videoCount}</div>
            <div className="text-xs font-semibold text-slate-400">Vídeos de examen</div>
          </div>
          <div className="p-4 rounded-2xl bg-slate-900/60 border border-slate-800/80 text-center">
            <div className="text-2xl font-black text-white mb-0.5">ESO & Bach</div>
            <div className="text-xs font-semibold text-slate-400">Temario Oficial</div>
          </div>
          <div className="p-4 rounded-2xl bg-slate-900/60 border border-slate-800/80 text-center">
            <div className="text-2xl font-black text-white mb-0.5">Paso a paso</div>
            <div className="text-xs font-semibold text-slate-400">Sin saltarse nada</div>
          </div>
          <div className="p-4 rounded-2xl bg-slate-900/60 border border-slate-800/80 text-center">
            <div className="text-2xl font-black text-white mb-0.5">Fichas PDF</div>
            <div className="text-xs font-semibold text-slate-400">Para imprimir y practicar</div>
          </div>
        </div>

      </div>
    </section>
  );
}
