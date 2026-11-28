import React from 'react';
import { Search, GraduationCap, ChevronDown } from 'lucide-react';
import { CATEGORIES } from '../data/videos.js';
import { COURSES } from '../utils/search.js';

// Buscador + selector de curso (y, aparte, los chips de tema). Lo usan vídeos y fichas.
export default function FilterBar({
  query, onQuery,
  course, onCourse,
  placeholder,
}) {
  return (
    <>
      <div className="flex flex-col sm:flex-row items-center gap-4 w-full md:w-auto">
        <div className="relative w-full sm:w-48 shrink-0">
          <GraduationCap className="w-4 h-4 absolute left-3.5 top-1/2 -translate-y-1/2 text-slate-400" />
          <select
            value={course}
            onChange={(e) => onCourse(e.target.value)}
            aria-label="Filtrar por curso"
            className="w-full bg-slate-900 border border-slate-800 rounded-xl py-2.5 pl-10 pr-10 text-xs sm:text-sm text-white appearance-none focus:outline-none focus:border-indigo-500 transition-colors cursor-pointer"
          >
            <option value="all">Todos los cursos</option>
            {COURSES.map((c) => <option key={c} value={c}>{c}</option>)}
          </select>
          <ChevronDown className="w-4 h-4 absolute right-3.5 top-1/2 -translate-y-1/2 text-slate-400 pointer-events-none" />
        </div>

        <div className="relative w-full sm:w-64 shrink-0">
          <Search className="w-4 h-4 absolute left-3.5 top-1/2 -translate-y-1/2 text-slate-400" />
          <input
            type="search"
            value={query}
            onChange={(e) => onQuery(e.target.value)}
            placeholder={placeholder}
            aria-label="Buscar"
            className="w-full bg-slate-900 border border-slate-800 rounded-xl py-2.5 pl-10 pr-4 text-xs sm:text-sm text-white placeholder-slate-500 focus:outline-none focus:border-indigo-500 transition-colors"
          />
        </div>
      </div>
    </>
  );
}

// Filtro por tema.
//  · Móvil: un desplegable (ocupa una sola línea y se ven todos los temas).
//  · Pantallas mayores: botones repartidos en filas, sin deslizador.
// `counts` = { idDelTema: nº de elementos }. Solo se muestran los temas con contenido.
export function ChipRow({ category, onCategory, allLabel, counts }) {
  const total = Object.values(counts).reduce((a, n) => a + n, 0);
  const chips = [
    { id: 'all', label: allLabel, count: total },
    ...CATEGORIES.filter((c) => (counts[c.id] || 0) > 0).map((c) => ({ ...c, count: counts[c.id] })),
  ];
  return (
    <div className="mb-8">
      <div className="relative sm:hidden">
        <select
          value={category}
          onChange={(e) => onCategory(e.target.value)}
          aria-label="Filtrar por tema"
          className="w-full bg-slate-900 border border-slate-800 rounded-xl py-3 pl-4 pr-10 text-sm font-semibold text-white appearance-none focus:outline-none focus:border-indigo-500 transition-colors cursor-pointer"
        >
          {chips.map((cat) => (
            <option key={cat.id} value={cat.id}>{cat.label} ({cat.count})</option>
          ))}
        </select>
        <ChevronDown className="w-4 h-4 absolute right-3.5 top-1/2 -translate-y-1/2 text-slate-400 pointer-events-none" />
      </div>

      <div className="hidden sm:flex flex-wrap items-center gap-2" role="group" aria-label="Filtrar por tema">
        {chips.map((cat) => (
          <button
            key={cat.id}
            type="button"
            onClick={() => onCategory(cat.id)}
            aria-pressed={category === cat.id}
            className={`px-4 py-2.5 rounded-xl text-sm font-bold transition-all ${
              category === cat.id
                ? 'bg-indigo-600 text-white shadow-lg shadow-indigo-600/20'
                : 'bg-slate-900 text-slate-400 hover:text-slate-200 border border-slate-800'
            }`}
          >
            {cat.label}
            <span className={`ml-1.5 font-mono text-[11px] ${category === cat.id ? 'text-indigo-200' : 'text-slate-500'}`}>
              {cat.count}
            </span>
          </button>
        ))}
      </div>
    </div>
  );
}
