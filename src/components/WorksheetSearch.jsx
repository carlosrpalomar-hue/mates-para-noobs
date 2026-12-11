import React, { useState, useEffect, useMemo } from 'react';
import { BookOpen, Search, ChevronDown, Download, Play } from 'lucide-react';
import { WORKSHEETS } from '../data/videos.js';
import { matchesQuery, matchesCourse, byRelevance } from '../utils/search.js';
import FilterBar, { ChipRow } from './FilterBar.jsx';
import ShareClassroom from './ShareClassroom.jsx';

// Nº de fichas por tema (para los chips). Los temas sin fichas no aparecen.
const WORKSHEET_COUNTS = WORKSHEETS.reduce((acc, w) => {
  acc[w.category] = (acc[w.category] || 0) + 1;
  return acc;
}, {});

const HOME_SIZE = 8;    // fichas que se ven al entrar
const PAGE_SIZE = 20;   // fichas que se añaden con "Mostrar más"

// Etiqueta de curso: celeste para ESO, violeta si es solo Bachillerato.
function courseBadgeClass(level) {
  const onlyBach = level.includes('Bach') && !level.includes('ESO');
  return onlyBach
    ? 'text-violet-300 bg-violet-500/10 border-violet-500/30'
    : 'text-cyan-300 bg-cyan-500/10 border-cyan-500/30';
}

// Fila compacta: curso · título claro · tema · de qué va la ficha · botones.
function WorksheetRow({ ws, onSelectVideo }) {
  return (
    <li className="flex flex-col sm:flex-row sm:items-center gap-3 sm:gap-4 px-4 py-3.5 hover:bg-slate-900/70 transition-colors">
      {/* Curso: columna fija para poder escanear la lista de un vistazo */}
      <span
        className={`shrink-0 sm:w-32 text-center px-2.5 py-1.5 rounded-lg border text-xs font-mono font-bold leading-tight self-start sm:self-center ${courseBadgeClass(ws.level)}`}
      >
        {ws.level}
      </span>

      <div className="min-w-0 flex-1">
        <h3 className="font-bold text-white text-sm sm:text-base leading-snug">{ws.title}</h3>
        <p className="text-xs mt-0.5">
          <span className="text-indigo-300 font-semibold">{ws.categoryLabel}</span>
          {ws.info && <span className="text-slate-500"> · {ws.info}</span>}
        </p>
        {ws.desc && (
          <p className="text-slate-400 text-xs sm:text-[13px] mt-1.5 leading-relaxed line-clamp-2">{ws.desc}</p>
        )}
      </div>

      <div className="flex items-center gap-2 shrink-0">
        {ws.video && (
          <button
            type="button"
            onClick={() => onSelectVideo(ws.video)}
            aria-label={`Ver el vídeo de la ficha: ${ws.title}`}
            className="inline-flex items-center gap-1.5 px-3 py-2 rounded-lg text-xs font-bold text-slate-300 hover:text-white bg-slate-900 hover:bg-slate-800 border border-slate-800 transition-colors"
          >
            <Play className="w-3.5 h-3.5 fill-current text-red-500" />
            <span>Vídeo</span>
          </button>
        )}
        <a
          href={ws.pdfUrl}
          target="_blank"
          rel="noreferrer"
          aria-label={`Descargar ficha PDF: ${ws.title}`}
          className="inline-flex items-center gap-1.5 px-3.5 py-2 rounded-lg text-xs font-bold text-white bg-indigo-600 hover:bg-indigo-500 transition-colors"
        >
          <Download className="w-3.5 h-3.5" />
          <span>PDF</span>
        </a>
        <ShareClassroom url={ws.pdfUrl} title={ws.title} compact />
      </div>
    </li>
  );
}

function WorksheetList({ items, onSelectVideo }) {
  return (
    <ul className="divide-y divide-slate-800/80 bg-slate-950 border border-slate-800 rounded-2xl overflow-hidden">
      {items.map((ws) => (
        <WorksheetRow key={ws.key} ws={ws} onSelectVideo={onSelectVideo} />
      ))}
    </ul>
  );
}

// Buscador de fichas PDF. Se rellena solo con los vídeos que tienen pdfUrl.
export default function WorksheetSearch({ onSelectVideo, filtro }) {
  const [query, setQuery] = useState('');
  const [course, setCourse] = useState('all');
  const [category, setCategory] = useState('all');
  const [showAll, setShowAll] = useState(false);
  const [visible, setVisible] = useState(PAGE_SIZE);

  const isFiltering = query.trim() !== '' || course !== 'all' || category !== 'all';
  const listMode = isFiltering || showAll;

  // Cuando el Temario manda un filtro, se aplica aquí.
  useEffect(() => {
    if (!filtro) return;
    setQuery(filtro.query);
    setCourse(filtro.course);
    setCategory(filtro.category);
  }, [filtro]);

  useEffect(() => {
    setVisible(PAGE_SIZE);
  }, [query, course, category, showAll]);

  const results = useMemo(() => {
    if (!listMode) return [];
    return byRelevance(WORKSHEETS.filter((w) =>
      (category === 'all' || w.category === category) &&
      matchesCourse(w.level, course) &&
      matchesQuery([w.title, w.desc, w.categoryLabel, w.level], query)
    ), (w) => [w.title, w.desc], query);
  }, [listMode, query, course, category]);

  const clearAll = () => {
    setQuery('');
    setCourse('all');
    setCategory('all');
    setShowAll(false);
  };

  const homeItems = WORKSHEETS.slice(0, HOME_SIZE);
  const total = WORKSHEETS.length;

  const moreButton = (
    <button
      type="button"
      onClick={() => setVisible((n) => n + PAGE_SIZE)}
      className="inline-flex items-center gap-2 px-6 py-3 rounded-xl bg-slate-950 border border-slate-800 hover:border-indigo-500/60 text-slate-200 text-xs sm:text-sm font-bold transition-all"
    >
      Mostrar más ({results.length - visible} restantes)
      <ChevronDown className="w-4 h-4" />
    </button>
  );

  return (
    <section id="fichas" className="py-20 bg-slate-900/50 border-y border-slate-800/80 scroll-mt-16">
      <div className="max-w-5xl mx-auto px-4 sm:px-6 lg:px-8">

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
              Ejercicios de examen por niveles, con soluciones. Busca por tema o filtra por tu curso.
            </p>
          </div>

          <FilterBar
            query={query} onQuery={setQuery}
            course={course} onCourse={setCourse}
            placeholder="Buscar ficha (fracciones, sistemas...)"
          />
        </div>

        <ChipRow category={category} onCategory={setCategory} allLabel="Todos los temas" counts={WORKSHEET_COUNTS} />

        {total === 0 ? (
          <div className="text-center py-16 bg-slate-950/60 rounded-3xl border border-slate-800">
            <BookOpen className="w-10 h-10 text-slate-600 mx-auto mb-3" />
            <h3 className="text-slate-300 font-bold text-base mb-1">Muy pronto, nuevas fichas</h3>
            <p className="text-slate-500 text-xs">Estamos preparando una ficha para cada vídeo.</p>
          </div>
        ) : !listMode ? (
          <>
            <p className="text-slate-400 text-xs sm:text-sm font-semibold mb-4">Fichas de los vídeos más recientes</p>
            <WorksheetList items={homeItems} onSelectVideo={onSelectVideo} />

            {total > HOME_SIZE && (
              <div className="mt-8 text-center">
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
            <div className="flex items-center justify-between mb-4 gap-4">
              <p className="text-slate-400 text-xs sm:text-sm font-semibold">
                {results.length} {results.length === 1 ? 'ficha' : 'fichas'}
                {isFiltering ? (results.length === 1 ? ' encontrada' : ' encontradas') : ''}
              </p>
              <button
                type="button"
                onClick={clearAll}
                className="text-xs sm:text-sm font-bold text-indigo-400 hover:text-indigo-300"
              >
                {isFiltering ? 'Limpiar filtros' : 'Volver a las últimas'}
              </button>
            </div>

            <WorksheetList items={results.slice(0, visible)} onSelectVideo={onSelectVideo} />

            {visible < results.length && <div className="mt-8 text-center">{moreButton}</div>}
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
