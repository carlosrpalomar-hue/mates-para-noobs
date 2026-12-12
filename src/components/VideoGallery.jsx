import React, { useState, useEffect, useMemo } from 'react';
import { Youtube, Search, Flame, Clock, ChevronDown } from 'lucide-react';
import { VIDEO_DATABASE, RECENT_VIDEOS, POPULAR_VIDEOS } from '../data/videos.js';
import { matchesQuery, videoMatchesCourse, byRelevance } from '../utils/search.js';
import FilterBar, { ChipRow } from './FilterBar.jsx';
import VideoCard from './VideoCard.jsx';

// Dónde busca el buscador de vídeos. Además del título y la descripción del vídeo,
// mira los nombres de sus fichas: el título de YouTube no siempre dice el tema
// («Ecuaciones con FRACCIONES y PARÉNTESIS» es de ecuaciones de primer grado).
const camposPropios = (v) => [
  v.title, v.desc, v.pdfTitle, ...(v.otherPdfs || []).map((o) => o.pdfTitle),
];
const camposVideo = (v) => [...camposPropios(v), v.categoryLabel, v.level];

// Nº de vídeos por tema (para los chips)
const VIDEO_COUNTS = VIDEO_DATABASE.reduce((acc, v) => {
  acc[v.category] = (acc[v.category] || 0) + 1;
  return acc;
}, {});

const HOME_SIZE = 6;   // vídeos que se ven al entrar (populares / recientes)
const PAGE_SIZE = 12;  // vídeos que se añaden cada vez que se pulsa "Mostrar más"

// Vista inicial: solo destacados. Al buscar, filtrar o pulsar "Ver todos", lista paginada.
export default function VideoGallery({ onSelectVideo, filtro }) {
  const [tab, setTab] = useState('recent');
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
    return byRelevance(RECENT_VIDEOS.filter((v) =>
      (category === 'all' || v.category === category) &&
      videoMatchesCourse(v, course) &&
      matchesQuery(camposVideo(v), query)
    ), camposPropios, query);
  }, [listMode, query, course, category]);

  const clearAll = () => {
    setQuery('');
    setCourse('all');
    setCategory('all');
    setShowAll(false);
  };

  // Si algún día no hay destacados definidos, se usan los recientes.
  const popular = POPULAR_VIDEOS.length > 0 ? POPULAR_VIDEOS : RECENT_VIDEOS;
  const homeVideos = (tab === 'popular' ? popular : RECENT_VIDEOS).slice(0, HOME_SIZE);
  const total = VIDEO_DATABASE.length;

  return (
    <section id="videos" className="py-20 relative scroll-mt-16">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">

        <div className="flex flex-col md:flex-row md:items-end justify-between mb-8 gap-6">
          <div>
            <div className="inline-flex items-center gap-2 px-3 py-1 bg-indigo-500/10 text-indigo-400 rounded-lg text-xs font-bold border border-indigo-500/20 mb-3">
              <Youtube className="w-4 h-4 text-red-500" />
              <span>Biblioteca de Vídeos</span>
            </div>
            <h2 className="text-3xl sm:text-4xl font-black text-white tracking-tight">
              Aprende por Temas
            </h2>
          </div>

          <FilterBar
            query={query} onQuery={setQuery}
            course={course} onCourse={setCourse}
            placeholder="Buscar (Ruffini, reducción...)"
          />
        </div>

        <ChipRow category={category} onCategory={setCategory} allLabel="Todos los temas" counts={VIDEO_COUNTS} />

        {!listMode ? (
          <>
            <div className="flex items-center gap-2 mb-6" role="tablist" aria-label="Vídeos destacados">
              <button
                type="button"
                role="tab"
                aria-selected={tab === 'recent'}
                onClick={() => setTab('recent')}
                className={`inline-flex items-center gap-2 px-4 py-2 rounded-xl text-xs sm:text-sm font-bold transition-all ${
                  tab === 'recent' ? 'bg-slate-800 text-white' : 'text-slate-400 hover:text-slate-200'
                }`}
              >
                <Clock className="w-4 h-4 text-cyan-400" />
                Más recientes
              </button>
              <button
                type="button"
                role="tab"
                aria-selected={tab === 'popular'}
                onClick={() => setTab('popular')}
                className={`inline-flex items-center gap-2 px-4 py-2 rounded-xl text-xs sm:text-sm font-bold transition-all ${
                  tab === 'popular' ? 'bg-slate-800 text-white' : 'text-slate-400 hover:text-slate-200'
                }`}
              >
                <Flame className="w-4 h-4 text-orange-400" />
                Destacados
              </button>
            </div>

            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
              {homeVideos.map((video) => (
                <VideoCard key={video.id} video={video} onSelect={onSelectVideo} />
              ))}
            </div>

            {total > HOME_SIZE && (
              <div className="mt-10 text-center">
                <p className="text-slate-500 text-xs sm:text-sm mb-4">
                  Mostrando {homeVideos.length} de {total} vídeos. Usa el buscador o elige un tema para ver el resto.
                </p>
                <button
                  type="button"
                  onClick={() => setShowAll(true)}
                  className="inline-flex items-center gap-2 px-6 py-3 rounded-xl bg-slate-900 border border-slate-800 hover:border-indigo-500/60 text-slate-200 text-xs sm:text-sm font-bold transition-all"
                >
                  Ver todos los vídeos
                  <ChevronDown className="w-4 h-4" />
                </button>
              </div>
            )}
          </>
        ) : results.length > 0 ? (
          <>
            <div className="flex items-center justify-between mb-5 gap-4">
              <p className="text-slate-400 text-xs sm:text-sm font-semibold">
                {results.length} {results.length === 1 ? 'vídeo' : 'vídeos'}
                {isFiltering ? (results.length === 1 ? ' encontrado' : ' encontrados') : ''}
              </p>
              <button
                type="button"
                onClick={clearAll}
                className="text-xs sm:text-sm font-bold text-indigo-400 hover:text-indigo-300"
              >
                {isFiltering ? 'Limpiar filtros' : 'Volver a destacados'}
              </button>
            </div>

            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
              {results.slice(0, visible).map((video) => (
                <VideoCard key={video.id} video={video} onSelect={onSelectVideo} />
              ))}
            </div>

            {visible < results.length && (
              <div className="mt-10 text-center">
                <button
                  type="button"
                  onClick={() => setVisible((n) => n + PAGE_SIZE)}
                  className="inline-flex items-center gap-2 px-6 py-3 rounded-xl bg-slate-900 border border-slate-800 hover:border-indigo-500/60 text-slate-200 text-xs sm:text-sm font-bold transition-all"
                >
                  Mostrar más ({results.length - visible} restantes)
                  <ChevronDown className="w-4 h-4" />
                </button>
              </div>
            )}
          </>
        ) : (
          <div className="text-center py-16 bg-slate-900/50 rounded-3xl border border-slate-800">
            <Search className="w-10 h-10 text-slate-600 mx-auto mb-3" />
            <h3 className="text-slate-300 font-bold text-base mb-1">No se encontraron vídeos</h3>
            <p className="text-slate-500 text-xs mb-4">Prueba a cambiar el filtro de curso o el término de búsqueda</p>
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
