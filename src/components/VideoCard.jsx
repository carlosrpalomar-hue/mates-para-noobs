import React from 'react';
import { Play, BookOpen, ChevronRight } from 'lucide-react';

export default function VideoCard({ video, onSelect }) {
  const open = () => onSelect(video);

  return (
    <div
      role="button"
      tabIndex={0}
      onClick={open}
      onKeyDown={(e) => {
        if (e.key === 'Enter' || e.key === ' ') {
          e.preventDefault();
          open();
        }
      }}
      aria-label={`Ver vídeo: ${video.title}`}
      className="group bg-slate-900/90 border border-slate-800 hover:border-indigo-500/50 focus:outline-none focus-visible:border-indigo-400 focus-visible:ring-2 focus-visible:ring-indigo-500/50 rounded-2xl overflow-hidden cursor-pointer transition-all hover:-translate-y-1 shadow-lg flex flex-col"
    >
      <div className="relative aspect-video bg-slate-950 overflow-hidden">
        <img
          src={`https://img.youtube.com/vi/${video.id}/hqdefault.jpg`}
          alt=""
          className="w-full h-full object-cover group-hover:scale-105 transition-transform duration-300"
          loading="lazy"
        />
        <div className="absolute inset-0 bg-gradient-to-t from-slate-950/80 via-transparent to-transparent"></div>

        <div className="absolute inset-0 flex items-center justify-center">
          <div className="w-12 h-12 rounded-full bg-indigo-600/90 text-white flex items-center justify-center group-hover:scale-110 transition-transform shadow-xl">
            <Play className="w-5 h-5 fill-current ml-0.5" />
          </div>
        </div>

        <div className="absolute top-3 left-3 px-2.5 py-1 bg-slate-950/80 backdrop-blur-md rounded-md text-[11px] font-mono font-bold text-indigo-300 border border-slate-800">
          {video.level}
        </div>

        {video.pdfUrl && (
          <div className="absolute top-3 right-3 px-2.5 py-1 bg-indigo-600/90 backdrop-blur-md rounded-md text-[10px] font-mono font-bold text-white shadow-md flex items-center gap-1">
            <BookOpen className="w-3 h-3" />
            <span>{video.otherPdfs?.length ? `+ ${1 + video.otherPdfs.length} PDF` : '+ PDF'}</span>
          </div>
        )}
      </div>

      <div className="p-5 flex-1 flex flex-col justify-between">
        <div>
          <span className="text-[11px] font-mono font-semibold text-cyan-400 uppercase tracking-wider block mb-1">
            {video.categoryLabel}
          </span>
          <h3 className="font-bold text-white text-sm sm:text-base line-clamp-2 leading-snug group-hover:text-indigo-300 transition-colors">
            {video.title}
          </h3>
          <p className="text-slate-400 text-xs mt-2 line-clamp-2 leading-relaxed">
            {video.desc}
          </p>
        </div>

        <div className="mt-4 pt-3 border-t border-slate-800/80 flex items-center justify-between text-xs font-semibold text-indigo-400 group-hover:text-indigo-300">
          <span>Ver explicación en vídeo</span>
          <ChevronRight className="w-4 h-4 group-hover:translate-x-1 transition-transform" />
        </div>
      </div>
    </div>
  );
}
