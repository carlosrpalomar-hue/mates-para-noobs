import React from 'react';
import { Youtube } from 'lucide-react';

// Footer con redes sociales
export default function Footer() {
  return (
    <footer className="bg-slate-950 border-t border-slate-800/80 py-12">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 flex flex-col md:flex-row items-center justify-between gap-6">
        
        <div className="flex items-center gap-3">
          <img 
            src="/logo.jpg" 
            alt="Logo Mates para Noobs" 
            className="w-8 h-8 rounded-full border border-indigo-400/50 object-cover"
          />
          <span className="font-black text-lg text-white">
            MatesPara<span className="text-indigo-400">Noobs</span>
          </span>
        </div>

        <div className="text-slate-500 text-xs sm:text-sm font-medium text-center md:text-left space-y-1">
          <p>Explicaciones de Matemáticas para la ESO y Bachillerato.</p>
          <p>
            Fichas con licencia{' '}
            <a href="/aviso-legal" className="underline hover:text-slate-300">CC BY-NC-SA</a>
            {' · '}
            <a href="/aviso-legal" className="underline hover:text-slate-300">Aviso legal</a>
            {' · '}
            <a href="/privacidad" className="underline hover:text-slate-300">Privacidad</a>
          </p>
        </div>

        <div className="flex items-center gap-5">
          <a 
            href="https://youtube.com/@matesparanoobs" 
            target="_blank" 
            rel="noreferrer"
            className="inline-flex items-center gap-2 text-slate-400 hover:text-red-400 text-xs sm:text-sm font-semibold transition-colors"
          >
            <Youtube className="w-4 h-4 text-red-500 fill-current" />
            <span>YouTube</span>
          </a>
          <a 
            href="https://www.instagram.com/matesparanoobs/" 
            target="_blank" 
            rel="noreferrer"
            className="inline-flex items-center gap-2 text-slate-400 hover:text-pink-400 text-xs sm:text-sm font-semibold transition-colors"
          >
            <svg className="w-4 h-4 fill-current text-pink-500" viewBox="0 0 24 24">
              <path d="M12 2.163c3.204 0 3.584.012 4.85.07 3.252.148 4.771 1.691 4.919 4.919.058 1.265.069 1.645.069 4.849 0 3.205-.012 3.584-.069 4.849-.149 3.225-1.664 4.771-4.919 4.919-1.266.058-1.644.07-4.85.07-3.204 0-3.584-.012-4.849-.07-3.26-.149-4.771-1.699-4.919-4.92-.058-1.265-.07-1.644-.07-4.849 0-3.204.013-3.583.07-4.849.149-3.227 1.664-4.771 4.919-4.919 1.266-.057 1.645-.069 4.849-.069zm0-2.163c-3.259 0-3.667.014-4.947.072-4.358.2-6.78 2.618-6.98 6.98-.059 1.281-.073 1.689-.073 4.948 0 3.259.014 3.668.072 4.948.2 4.358 2.618 6.78 6.98 6.98 1.281.058 1.689.072 4.948.072 3.259 0 3.668-.014 4.948-.072 4.354-.2 6.782-2.618 6.979-6.98.059-1.28.073-1.689.073-4.948 0-3.259-.014-3.667-.072-4.947-.196-4.354-2.617-6.78-6.979-6.98-1.281-.059-1.69-.073-4.949-.073zm0 5.838c-3.403 0-6.162 2.759-6.162 6.162s2.759 6.163 6.162 6.163 6.162-2.759 6.162-6.163c0-3.403-2.759-6.162-6.162-6.162zm0 10.162c-2.209 0-4-1.79-4-4 0-2.209 1.791-4 4-4s4 1.791 4 4c0 2.21-1.791 4-4 4zm6.406-11.845c-.796 0-1.441.645-1.441 1.44s.645 1.44 1.441 1.44c.795 0 1.439-.645 1.439-1.44s-.644-1.44-1.439-1.44z"/>
            </svg>
            <span>Instagram</span>
          </a>
          <a 
            href="https://www.tiktok.com/@mates.para.noobs?is_from_webapp=1&sender_device=pc" 
            target="_blank" 
            rel="noreferrer"
            className="inline-flex items-center gap-2 text-slate-400 hover:text-cyan-400 text-xs sm:text-sm font-semibold transition-colors"
          >
            <svg className="w-4 h-4 fill-current text-cyan-400" viewBox="0 0 24 24">
              <path d="M19.59 6.69a4.83 4.83 0 0 1-3.77-4.25V2h-3.45v13.67a2.89 2.89 0 0 1-5.2 1.74 2.89 2.89 0 0 1 2.31-4.64 2.93 2.93 0 0 1 .88.13V9.4a6.84 6.84 0 0 0-1-.05A6.33 6.33 0 0 0 5 20.1a6.34 6.34 0 0 0 10.86-4.43v-7a8.16 8.16 0 0 0 4.77 1.52v-3.4a4.85 4.85 0 0 1-1-.1z"/>
            </svg>
            <span>TikTok</span>
          </a>
        </div>

      </div>
    </footer>
  );
}
