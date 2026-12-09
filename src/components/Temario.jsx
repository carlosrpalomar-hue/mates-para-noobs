import React, { useState } from 'react';
import { Map, Search, Play, FileText, ArrowRight } from 'lucide-react';
import { CATEGORIES, VIDEO_DATABASE, WORKSHEETS } from '../data/videos.js';
import { COURSES, matchesCourse } from '../utils/search.js';

// ─────────────────────────────────────────────────────────────────────────────
// TEMARIO: mapa ligero de cursos y temas.
// Eliges curso y ves SOLO sus temas, con cuántos vídeos y fichas tiene cada uno.
// Al pulsar un tema, la web baja a «Vídeos» o a «Fichas PDF» con ese curso y ese
// tema ya filtrados (allí están las miniaturas y el botón de Classroom).
// Se rellena solo a partir de src/data/videos.js: no hay que tocar nada aquí.
// ─────────────────────────────────────────────────────────────────────────────

const CORTO = {
  '1º ESO': '1º ESO', '2º ESO': '2º ESO', '3º ESO': '3º ESO', '4º ESO': '4º ESO',
  '1º Bachillerato': '1º Bach', '2º Bachillerato': '2º Bach',
};
const CLAVE = 'mpn-curso';  // el navegador recuerda el último curso elegido
const POCAS = 8;            // por debajo de estas fichas, se invita a pedir más

function cursoGuardado() {
  try {
    const c = localStorage.getItem(CLAVE);
    return COURSES.includes(c) ? c : '3º ESO';
  } catch {
    return '3º ESO';
  }
}

// Para cada curso: sus temas con nº de vídeos y de fichas (solo los que tienen algo).
const MAPA = Object.fromEntries(COURSES.map((c) => {
  const temas = CATEGORIES.map((t) => ({
    ...t,
    videos: VIDEO_DATABASE.filter((v) => v.category === t.id && matchesCourse(v.level, c)).length,
    fichas: WORKSHEETS.filter((w) => w.category === t.id && matchesCourse(w.level, c)).length,
  })).filter((t) => t.videos + t.fichas > 0);
  return [c, { temas, fichas: temas.reduce((n, t) => n + t.fichas, 0) }];
}));

const plural = (n, uno, varios) => `${n} ${n === 1 ? uno : varios}`;

export default function Temario({ onFiltrar }) {
  const [curso, setCurso] = useState(cursoGuardado);
  const [busca, setBusca] = useState('');
  const { temas, fichas } = MAPA[curso];

  const elegir = (c) => {
    setCurso(c);
    try { localStorage.setItem(CLAVE, c); } catch { /* sin memoria: no pasa nada */ }
  };

  const buscar = (e) => {
    e.preventDefault();
    if (busca.trim()) onFiltrar({ course: 'all', category: 'all', query: busca.trim() }, 'videos');
  };

  return (
    <section id="temario" className="pt-8 pb-16 scroll-mt-16">
      <div className="max-w-6xl mx-auto px-4 sm:px-6 lg:px-8">

        <div className="flex flex-col lg:flex-row lg:items-end justify-between gap-5 mb-6">
          <div>
            <div className="inline-flex items-center gap-2 px-3 py-1 bg-cyan-500/10 text-cyan-300 rounded-lg text-xs font-bold border border-cyan-500/20 mb-3">
              <Map className="w-4 h-4" />
              <span>Temario por cursos</span>
            </div>
            <h2 className="text-3xl sm:text-4xl font-black text-white tracking-tight">
              Elige tu curso y encuentra tu tema
            </h2>
          </div>

          <form onSubmit={buscar} role="search" className="relative w-full lg:w-80 shrink-0">
            <Search className="w-4 h-4 absolute left-3.5 top-1/2 -translate-y-1/2 text-slate-400" />
            <input
              id="temario-busca"
              type="search"
              value={busca}
              onChange={(e) => setBusca(e.target.value)}
              placeholder="Busca un tema: ruffini, logaritmos…"
              aria-label="Buscar un tema en todos los cursos"
              enterKeyHint="search"
              className="w-full bg-slate-900 border border-slate-800 rounded-xl py-3 pl-10 pr-12 text-base sm:text-sm text-white placeholder-slate-500 focus:outline-none focus:border-indigo-500 transition-colors"
            />
            <button
              type="submit"
              aria-label="Buscar"
              className="absolute right-1.5 top-1/2 -translate-y-1/2 w-9 h-9 inline-flex items-center justify-center rounded-lg bg-indigo-600 hover:bg-indigo-500 text-white transition-colors"
            >
              <ArrowRight className="w-4 h-4" />
            </button>
          </form>
        </div>

        {/* Cursos: pastillas pequeñas en una fila (en el móvil pasan a dos filas) */}
        <div className="flex flex-wrap gap-2 mb-5" role="group" aria-label="Elige tu curso">
          {COURSES.map((c) => {
            const activo = curso === c;
            return (
              <button
                key={c}
                type="button"
                onClick={() => elegir(c)}
                aria-pressed={activo}
                className={`inline-flex items-baseline gap-1.5 rounded-full px-4 py-2 text-sm font-bold transition-all border ${
                  activo
                    ? 'bg-indigo-600 border-indigo-500 text-white shadow-lg shadow-indigo-600/20'
                    : 'bg-slate-900 border-slate-800 text-slate-300 hover:border-indigo-500/60 hover:text-white'
                }`}
              >
                {CORTO[c]}
                <span className={`font-mono text-[11px] ${activo ? 'text-indigo-200' : 'text-slate-500'}`}>{MAPA[c].fichas}</span>
              </button>
            );
          })}
        </div>

        {/* Temas del curso: solo el nombre y cuántos vídeos y fichas tiene */}
        <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-3">
          {temas.map((t) => {
            const filtro = { course: curso, category: t.id, query: '' };
            return (
              <article key={t.id} className="bg-slate-950 border border-slate-800 hover:border-cyan-500/40 rounded-2xl p-4 transition-colors">
                <h3 className="text-cyan-300 font-black text-sm uppercase tracking-wider">{t.label}</h3>
                <div className="flex gap-2 mt-3">
                  {t.videos > 0 && (
                    <button
                      type="button"
                      onClick={() => onFiltrar(filtro, 'videos')}
                      className="flex-1 inline-flex items-center justify-center gap-1.5 h-10 rounded-lg text-xs font-bold text-slate-200 bg-slate-900 hover:bg-slate-800 border border-slate-800 transition-colors"
                    >
                      <Play className="w-3.5 h-3.5 fill-current text-red-500" />
                      {plural(t.videos, 'vídeo', 'vídeos')}
                    </button>
                  )}
                  {t.fichas > 0 && (
                    <button
                      type="button"
                      onClick={() => onFiltrar(filtro, 'fichas')}
                      className="flex-1 inline-flex items-center justify-center gap-1.5 h-10 rounded-lg text-xs font-bold text-white bg-indigo-600 hover:bg-indigo-500 transition-colors"
                    >
                      <FileText className="w-3.5 h-3.5" />
                      {plural(t.fichas, 'ficha', 'fichas')}
                    </button>
                  )}
                </div>
              </article>
            );
          })}
        </div>

        {fichas < POCAS && (
          <p className="text-slate-400 text-sm mt-5">
            Estoy preparando más material de {curso}. ¿Te falta algún tema?{' '}
            <a href="#pide" className="font-bold text-indigo-400 hover:text-indigo-300">Pídemelo aquí</a>.
          </p>
        )}

      </div>
    </section>
  );
}
