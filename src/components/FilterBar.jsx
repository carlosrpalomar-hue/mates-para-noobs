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

export function ChipRow({ category, onCategory, allLabel }) {
  const chips = [{ id: 'all', label: allLabel }, ...CATEGORIES];
  return (
    <div className="flex items-center gap-2 overflow-x-auto pb-4 mb-8 scrollbar-thin scrollbar-thumb-slate-800">
      {chips.map((cat) => (
        <button
          key={cat.id}
          type="button"
          onClick={() => onCategory(cat.id)}
          className={`px-4 py-2.5 rounded-xl text-xs sm:text-sm font-bold whitespace-nowrap transition-all shrink-0 ${
            category === cat.id
              ? 'bg-indigo-600 text-white shadow-lg shadow-indigo-600/20'
              : 'bg-slate-900 text-slate-400 hover:text-slate-200 border border-slate-800'
          }`}
        >
          {cat.label}
        </button>
      ))}
    </div>
  );
}
