import React, { useState, useEffect, useMemo } from 'react';
import { BookOpen, Search, ChevronDown, Download, Play } from 'lucide-react';
import { WORKSHEETS } from '../data/videos.js';
import { matchesQuery, matchesCourse } from '../utils/search.js';
import FilterBar, { ChipRow } from './FilterBar.jsx';

const HOME_SIZE = 6;
const PAGE_SIZE = 12;

function WorksheetCard({ ws, onSelectVideo }) {
  return (
    <div className="bg-slate-950 border border-slate-800 hover:border-indigo-500/50 rounded-2xl p-6 flex flex-col justify-between transition-all hover:-translate-y-1">
      <div>
        <div className="flex items-center justify-between mb-3 gap-2">
          <span className="text-xs font-mono font-bold text-cyan-400 bg-cyan-500/10 px-2.5 py-1 rounded border border-cyan-500/20 shrink-0">
            {ws.level}
          </span>
          {ws.info && (
            <span className="text-[11px] text-slate-400 font-mono font-semibold text-right">{ws.info}</span>
          )}
        </div>
        <span className="text-[11px] font-mono font-semibold text-indigo-400 uppercase tracking-wider block mb-1">
          {ws.categoryLabel}
        </span>
        <h3 className="font-bold text-white text-lg mb-2 leading-snug">{ws.title}</h3>
        <p className="text-slate-400 text-xs leading-relaxed mb-6">{ws.desc}</p>
      </div>

      <div className="flex flex-col gap-2">
        <a
          href={ws.pdfUrl}
          target="_blank"
          rel="noreferrer"
          className="w-full py-3 bg-indigo-600 hover:bg-indigo-500 text-white rounded-xl text-xs font-bold flex items-center justify-center gap-2 transition-colors shadow-md shadow-indigo-600/20"
        >
          <Download className="w-4 h-4" />
          <span>Descargar Ficha PDF</span>
        </a>
        {ws.video && (
          <button
            type="button"
            onClick={() => onSelectVideo(ws.video)}
            className="w-full py-2.5 bg-slate-900 hover:bg-slate-800 border border-slate-800 text-slate-200 rounded-xl text-xs font-bold flex items-center justify-center gap-2 transition-colors"
          >
            <Play className="w-3.5 h-3.5 fill-current" />
            <span>Ver el vídeo de esta ficha</span>
          </button>
        )}
      </div>
    </div>
  );
}

// Buscador de fichas PDF. Se rellena solo con los vídeos que tienen pdfUrl.
export default function WorksheetSearch({ onSelectVideo }) {
  const [query, setQuery] = useState('');
  const [course, setCourse] = useState('all');
  const [category, setCategory] = useState('all');
  const [showAll, setShowAll] = useState(false);
  const [visible, setVisible] = useState(PAGE_SIZE);

  const isFiltering = query.trim() !== '' || course !== 'all' || category !== 'all';
  const listMode = isFiltering || showAll;

  useEffect(() => {
    setVisible(PAGE_SIZE);
  }, [query, course, category, showAll]);

  const results = useMemo(() => {
    if (!listMode) return [];
    return WORKSHEETS.filter((w) =>
      (category === 'all' || w.category === category) &&
      matchesCourse(w.level, course) &&
      matchesQuery([w.title, w.desc, w.categoryLabel, w.level], query)
    );
  }, [listMode, query, course, category]);

  const clearAll = () => {
    setQuery('');
    setCourse('all');
    setCategory('all');
    setShowAll(false);
  };

  const homeItems = WORKSHEETS.slice(0, HOME_SIZE);
  const total = WORKSHEETS.length;

  return (
    <section id="fichas" className="py-20 bg-slate-900/50 border-y border-slate-800/80 scroll-mt-16">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">

        <div className="flex flex-col md:flex-row md:items-end justify-between mb-8 gap-6">
          <div>
            <div className="inline-flex items-center gap-2 px-3 py-1 bg-indigo-500/10 text-indigo-400 rounded-lg text-xs font-bold border border-indigo-500/20 mb-3">
              <BookOpen className="w-4 h-4" />
              <span>Fichas Listas para Imprimir</span>
            </div>
            <h2 className="text-3xl sm:text-4xl font-black text-white tracking-tight">
              Fichas de Ejercicios en PDF
            </h2>
            <p className="text-slate-400 text-sm sm:text-base mt-2 max-w-xl">
              Una ficha por cada vídeo, con problemas típicos de examen por niveles y sus soluciones.
            </p>
          </div>

          <FilterBar
            query={query} onQuery={setQuery}
            course={course} onCourse={setCourse}
            placeholder="Buscar ficha (fracciones, sistemas...)"
          />
        </div>

        <ChipRow category={category} onCategory={setCategory} allLabel="Todos los temas" />

        {total === 0 ? (
          <div className="text-center py-16 bg-slate-950/60 rounded-3xl border border-slate-800">
            <BookOpen className="w-10 h-10 text-slate-600 mx-auto mb-3" />
            <h3 className="text-slate-300 font-bold text-base mb-1">Muy pronto, nuevas fichas</h3>
            <p className="text-slate-500 text-xs">Estamos preparando una ficha para cada vídeo.</p>
          </div>
        ) : !listMode ? (
          <>
            <p className="text-slate-400 text-xs sm:text-sm font-semibold mb-5">Últimas fichas</p>
            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
              {homeItems.map((ws) => (
                <WorksheetCard key={ws.key} ws={ws} onSelectVideo={onSelectVideo} />
              ))}
            </div>

            {total > HOME_SIZE && (
              <div className="mt-10 text-center">
                <p className="text-slate-500 text-xs sm:text-sm mb-4">
                  Mostrando {homeItems.length} de {total} fichas. Usa el buscador o elige un tema para ver el resto.
                </p>
                <button
                  type="button"
                  onClick={() => setShowAll(true)}
                  className="inline-flex items-center gap-2 px-6 py-3 rounded-xl bg-slate-950 border border-slate-800 hover:border-indigo-500/60 text-slate-200 text-xs sm:text-sm font-bold transition-all"
                >
                  Ver todas las fichas
                  <ChevronDown className="w-4 h-4" />
                </button>
              </div>
            )}
          </>
        ) : results.length > 0 ? (
          <>
            <div className="flex items-center justify-between mb-5 gap-4">
              <p className="text-slate-400 text-xs sm:text-sm font-semibold">
                {results.length} {results.length === 1 ? 'ficha' : 'fichas'}
                {isFiltering ? ' encontradas' : ''}
              </p>
              <button
                type="button"
                onClick={clearAll}
                className="text-xs sm:text-sm font-bold text-indigo-400 hover:text-indigo-300"
              >
                {isFiltering ? 'Limpiar filtros' : 'Volver a las últimas'}
              </button>
            </div>

            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
              {results.slice(0, visible).map((ws) => (
                <WorksheetCard key={ws.key} ws={ws} onSelectVideo={onSelectVideo} />
              ))}
            </div>

            {visible < results.length && (
              <div className="mt-10 text-center">
                <button
                  type="button"
                  onClick={() => setVisible((n) => n + PAGE_SIZE)}
                  className="inline-flex items-center gap-2 px-6 py-3 rounded-xl bg-slate-950 border border-slate-800 hover:border-indigo-500/60 text-slate-200 text-xs sm:text-sm font-bold transition-all"
                >
                  Mostrar más ({results.length - visible} restantes)
                  <ChevronDown className="w-4 h-4" />
                </button>
              </div>
            )}
          </>
        ) : (
          <div className="text-center py-16 bg-slate-950/60 rounded-3xl border border-slate-800">
            <Search className="w-10 h-10 text-slate-600 mx-auto mb-3" />
            <h3 className="text-slate-300 font-bold text-base mb-1">No se encontraron fichas</h3>
            <p className="text-slate-500 text-xs mb-4">
              Puede que aún no exista una ficha para ese tema. Prueba con otro filtro.
            </p>
            <button
              type="button"
              onClick={clearAll}
              className="text-xs sm:text-sm font-bold text-indigo-400 hover:text-indigo-300"
            >
              Limpiar filtros
            </button>
          </div>
        )}

      </div>
    </section>
  );
}
