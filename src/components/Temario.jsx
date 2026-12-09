import React, { useMemo, useState } from 'react';
import { Map, Search, Play, Download, ChevronDown, X } from 'lucide-react';
import { CATEGORIES, WORKSHEETS } from '../data/videos.js';
import { COURSES, matchesCourse, matchesQuery } from '../utils/search.js';

// ─────────────────────────────────────────────────────────────────────────────
// TEMARIO: mapa de cursos y temas.
// Eliges tu curso y ves todos sus temas, cada uno con sus fichas y su vídeo juntos.
// El buscador de arriba busca en TODOS los cursos a la vez.
// Se rellena solo a partir de src/data/videos.js: no hay que tocar nada aquí.
// ─────────────────────────────────────────────────────────────────────────────

const CORTO = {
  '1º ESO': '1º ESO', '2º ESO': '2º ESO', '3º ESO': '3º ESO', '4º ESO': '4º ESO',
  '1º Bachillerato': '1º Bach', '2º Bachillerato': '2º Bach',
};
const POR_TEMA = 5;          // fichas que se ven por tema antes de «Ver todas»
const CLAVE = 'mpn-curso';   // el navegador recuerda el último curso elegido

function cursoGuardado() {
  try {
    const c = localStorage.getItem(CLAVE);
    return COURSES.includes(c) ? c : '3º ESO';
  } catch {
    return '3º ESO';
  }
}

// Orden del temario: el número del nombre del PDF (algebra-01, algebra-02…).
const ordenFicha = (a, b) => a.pdfUrl.localeCompare(b.pdfUrl, 'es', { numeric: true });

// Agrupa una lista de fichas por tema, en el orden de CATEGORIES.
function porTemas(fichas) {
  return CATEGORIES
    .map((c) => ({ ...c, fichas: fichas.filter((f) => f.category === c.id).sort(ordenFicha) }))
    .filter((t) => t.fichas.length > 0);
}

const CUENTA = Object.fromEntries(
  COURSES.map((c) => [c, WORKSHEETS.filter((w) => matchesCourse(w.level, c)).length]),
);

function Fila({ ficha, onSelectVideo, conCurso }) {
  return (
    <li className="flex items-center gap-3 py-2.5">
      <div className="min-w-0 flex-1">
        <p className="text-sm font-semibold text-slate-100 leading-snug">{ficha.title}</p>
        {conCurso && <p className="text-[11px] font-mono text-cyan-300 mt-0.5">{ficha.level}</p>}
      </div>
      {ficha.video && (
        <button
          type="button"
          onClick={() => onSelectVideo(ficha.video)}
          aria-label={`Ver el vídeo: ${ficha.title}`}
          title="Ver el vídeo"
          className="shrink-0 inline-flex items-center justify-center w-9 h-9 rounded-lg bg-slate-900 hover:bg-slate-800 border border-slate-800 transition-colors"
        >
          <Play className="w-4 h-4 fill-current text-red-500" />
        </button>
      )}
      <a
        href={ficha.pdfUrl}
        target="_blank"
        rel="noreferrer"
        aria-label={`Descargar la ficha PDF: ${ficha.title}`}
        title="Descargar la ficha"
        className="shrink-0 inline-flex items-center gap-1 h-9 px-3 rounded-lg text-xs font-bold text-white bg-indigo-600 hover:bg-indigo-500 transition-colors"
      >
        <Download className="w-3.5 h-3.5" />
        PDF
      </a>
    </li>
  );
}

function Tema({ tema, onSelectVideo, conCurso, abierto }) {
  const [todas, setTodas] = useState(false);
  const visibles = todas || abierto ? tema.fichas : tema.fichas.slice(0, POR_TEMA);
  const resto = tema.fichas.length - visibles.length;
  return (
    <article className="bg-slate-950 border border-slate-800 rounded-2xl px-4 pt-4 pb-2">
      <h3 className="flex items-baseline justify-between gap-3 pb-2 border-b border-cyan-500/30 text-cyan-300 font-black text-sm uppercase tracking-wider">
        <span>{tema.label}</span>
        <span className="text-xs font-mono font-normal normal-case tracking-normal text-slate-500 shrink-0">
          {tema.fichas.length} {tema.fichas.length === 1 ? 'ficha' : 'fichas'}
        </span>
      </h3>
      <ul className="divide-y divide-slate-800/80 mt-1">
        {visibles.map((f) => (
          <Fila key={f.key} ficha={f} onSelectVideo={onSelectVideo} conCurso={conCurso} />
        ))}
      </ul>
      {resto > 0 && (
        <button
          type="button"
          onClick={() => setTodas(true)}
          className="w-full flex items-center justify-center gap-1.5 py-2.5 text-xs font-bold text-indigo-400 hover:text-indigo-300"
        >
          Ver {resto} más <ChevronDown className="w-4 h-4" />
        </button>
      )}
    </article>
  );
}

export default function Temario({ onSelectVideo }) {
  const [curso, setCurso] = useState(cursoGuardado);
  const [busca, setBusca] = useState('');
  const buscando = busca.trim() !== '';

  const elegir = (c) => {
    setCurso(c);
    setBusca('');
    try { localStorage.setItem(CLAVE, c); } catch { /* sin memoria: no pasa nada */ }
  };

  const temas = useMemo(() => {
    const fichas = buscando
      ? WORKSHEETS.filter((w) => matchesQuery([w.title, w.desc, w.categoryLabel, w.level], busca))
      : WORKSHEETS.filter((w) => matchesCourse(w.level, curso));
    return porTemas(fichas);
  }, [buscando, busca, curso]);

  const total = temas.reduce((n, t) => n + t.fichas.length, 0);

  return (
    <section id="temario" className="pt-8 pb-20 scroll-mt-16">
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
            <p className="text-slate-400 text-sm sm:text-base mt-2 max-w-xl">
              Cada tema con su vídeo explicado y su ficha de ejercicios con soluciones.
            </p>
          </div>

          <div className="relative w-full lg:w-80 shrink-0">
            <Search className="w-4 h-4 absolute left-3.5 top-1/2 -translate-y-1/2 text-slate-400" />
            <input
              id="temario-busca"
              type="search"
              value={busca}
              onChange={(e) => setBusca(e.target.value)}
              placeholder="Busca un tema: ruffini, logaritmos…"
              aria-label="Buscar un tema en todos los cursos"
              className="w-full bg-slate-900 border border-slate-800 rounded-xl py-3 pl-10 pr-10 text-base sm:text-sm text-white placeholder-slate-500 focus:outline-none focus:border-indigo-500 transition-colors"
            />
            {buscando && (
              <button
                type="button"
                onClick={() => setBusca('')}
                aria-label="Borrar la búsqueda"
                className="absolute right-2 top-1/2 -translate-y-1/2 w-8 h-8 inline-flex items-center justify-center text-slate-400 hover:text-white"
              >
                <X className="w-4 h-4" />
              </button>
            )}
          </div>
        </div>

        {/* Cursos: pastillas pequeñas en una fila (en el móvil pasan a dos filas) */}
        <div className="flex flex-wrap gap-2 mb-6" role="group" aria-label="Elige tu curso">
          {COURSES.map((c) => {
            const activo = !buscando && curso === c;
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
                <span className={`font-mono text-[11px] ${activo ? 'text-indigo-200' : 'text-slate-500'}`}>{CUENTA[c]}</span>
              </button>
            );
          })}
        </div>

        <p className="text-slate-400 text-xs sm:text-sm font-semibold mb-4" aria-live="polite">
          {buscando
            ? `${total} ${total === 1 ? 'ficha encontrada' : 'fichas encontradas'} en todos los cursos`
            : `${curso}: ${temas.length} temas y ${total} fichas`}
        </p>

        {temas.length > 0 ? (
          <div className="grid md:grid-cols-2 gap-4 items-start">
            {temas.map((t) => (
              <Tema
                key={`${buscando ? 'b' : curso}-${t.id}`}
                tema={t}
                onSelectVideo={onSelectVideo}
                conCurso={buscando}
                abierto={buscando}
              />
            ))}
          </div>
        ) : (
          <div className="text-center py-14 bg-slate-900/60 rounded-3xl border border-slate-800">
            <Search className="w-10 h-10 text-slate-600 mx-auto mb-3" />
            <h3 className="text-slate-300 font-bold text-base mb-1">No hay fichas de «{busca}» todavía</h3>
            <p className="text-slate-500 text-sm">
              Pídela en <a href="#pide" className="font-bold text-indigo-400 hover:text-indigo-300">Pide tu ficha</a> y la preparo.
            </p>
          </div>
        )}

      </div>
    </section>
  );
}
