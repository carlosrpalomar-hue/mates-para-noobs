import React, { useEffect, useState } from 'react';
import { X, BookOpen, Youtube, ExternalLink, ChevronDown } from 'lucide-react';
import ShareClassroom from './ShareClassroom.jsx';
import { COURSES, matchesCourse } from '../utils/search.js';

const BOTON_FICHAS = 'inline-flex items-center justify-center gap-2 bg-indigo-600 hover:bg-indigo-500 border border-indigo-400/30 px-5 py-2.5 rounded-xl text-xs font-bold text-white transition-colors w-full sm:w-auto shadow-md shadow-indigo-600/20';

// Posición del primer curso al que sirve una ficha ("2º/3º ESO" → 2º ESO), para ordenarlas.
const ordenCurso = (level) => {
  const i = COURSES.findIndex((c) => matchesCourse(level, c));
  return i === -1 ? COURSES.length : i;
};

// Modal reproductor. Si el vídeo tiene una sola ficha, «Ejercicios (PDF)» la abre directamente;
// si tiene varias (otherPdfs), abre una lista con todas, de menor a mayor curso.
export default function VideoModal({ video, onClose }) {
  const [showFichas, setShowFichas] = useState(false);
  const fichas = video.pdfUrl
    ? [
        { pdfUrl: video.pdfUrl, pdfLevel: video.level, pdfTitle: video.pdfTitle || 'Ejercicios' },
        ...(video.otherPdfs || []),
      ].sort((a, b) => ordenCurso(a.pdfLevel) - ordenCurso(b.pdfLevel))
    : [];

  useEffect(() => {
    const handleKeyDown = (e) => {
      if (e.key === 'Escape') onClose();
    };
    window.addEventListener('keydown', handleKeyDown);
    return () => window.removeEventListener('keydown', handleKeyDown);
  }, [onClose]);

  return (
    <div 
      className="fixed inset-0 z-50 flex items-center justify-center p-4 bg-slate-950/90 backdrop-blur-md"
      onClick={(e) => { if (e.target === e.currentTarget) onClose(); }}
    >
      <div className="relative w-full max-w-4xl max-h-[92vh] overflow-y-auto bg-slate-900 border border-slate-800 rounded-3xl shadow-2xl flex flex-col">
        
        <div className="px-6 py-4 bg-slate-950 border-b border-slate-800 flex items-center justify-between">
          <div className="flex items-center gap-2">
            <span className="w-2.5 h-2.5 rounded-full bg-red-500"></span>
            <span className="text-xs font-mono font-bold text-slate-300 uppercase tracking-wider">
              {video.categoryLabel} ({video.level})
            </span>
          </div>
          <button 
            onClick={onClose}
            className="p-1.5 text-slate-400 hover:text-white rounded-lg bg-slate-900 border border-slate-800 hover:border-slate-700 transition-colors"
            aria-label="Cerrar vídeo"
          >
            <X className="w-5 h-5" />
          </button>
        </div>

        <div className="relative aspect-video bg-black w-full">
          <iframe 
            src={`https://www.youtube-nocookie.com/embed/${video.id}?autoplay=1&rel=0`} 
            title={video.title}
            className="w-full h-full border-0"
            allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" 
            allowFullScreen
          ></iframe>
        </div>

        {/* Título arriba y botones debajo: con 4 botones en la misma fila el título
            quedaba en una columna estrechísima. */}
        <div className="p-6 bg-slate-900 flex flex-col gap-4">
          <div>
            <h3 className="font-bold text-white text-lg leading-snug mb-1">
              {video.title}
            </h3>
            <p className="text-slate-400 text-xs sm:text-sm">
              {video.desc}
            </p>
          </div>

          <div className="flex flex-col sm:flex-row sm:flex-wrap items-center gap-3">
            {fichas.length === 1 && (
              <a
                href={fichas[0].pdfUrl}
                target="_blank"
                rel="noreferrer"
                className={BOTON_FICHAS}
              >
                <BookOpen className="w-4 h-4" />
                <span>Ejercicios (PDF)</span>
              </a>
            )}
            {fichas.length > 1 && (
              <button
                type="button"
                onClick={() => setShowFichas((v) => !v)}
                aria-expanded={showFichas}
                aria-controls="fichas-del-video"
                className={BOTON_FICHAS}
              >
                <BookOpen className="w-4 h-4" />
                <span>Ejercicios PDF ({fichas.length})</span>
                <ChevronDown className={`w-4 h-4 transition-transform ${showFichas ? 'rotate-180' : ''}`} />
              </button>
            )}
            <a 
              href={`https://www.youtube.com/watch?v=${video.id}`}
              target="_blank"
              rel="noreferrer"
              className="inline-flex items-center justify-center gap-2 bg-red-600 hover:bg-red-500 px-5 py-2.5 rounded-xl text-xs font-bold text-white transition-colors w-full sm:w-auto"
            >
              <Youtube className="w-4 h-4 fill-current" />
              <span>Ver en YouTube</span>
              <ExternalLink className="w-3.5 h-3.5" />
            </a>
            {/* Se comparte la web con el vídeo abierto: Classroom no adjunta los enlaces de YouTube
                que llegan por el botón de compartir, pero sí los enlaces normales. */}
            <ShareClassroom url={`/?video=${video.id}`} title={video.title} />
          </div>
        </div>

        {showFichas && fichas.length > 1 && (
          <ul id="fichas-del-video" className="px-6 pb-6 bg-slate-900 flex flex-col gap-2" aria-label="Fichas de ejercicios por curso">
            {fichas.map((o) => (
              <li key={o.pdfUrl}>
                {/* Toda la fila abre el PDF: no hace falta un botón aparte. */}
                <a
                  href={o.pdfUrl}
                  target="_blank"
                  rel="noreferrer"
                  className="group flex items-center gap-3 p-3 rounded-xl bg-slate-950 border border-slate-800 hover:border-indigo-500/60 hover:bg-slate-800/60 transition-colors"
                >
                  <span className="shrink-0 px-2.5 py-1 rounded-lg border text-xs font-mono font-bold text-cyan-300 bg-cyan-500/10 border-cyan-500/30">
                    {o.pdfLevel}
                  </span>
                  <span className="min-w-0 flex-1 text-xs sm:text-sm text-slate-200 group-hover:text-white leading-snug">{o.pdfTitle}</span>
                  <ExternalLink className="shrink-0 w-4 h-4 text-slate-500 group-hover:text-indigo-300 transition-colors" aria-hidden="true" />
                </a>
              </li>
            ))}
          </ul>
        )}

      </div>
    </div>
  );
}
