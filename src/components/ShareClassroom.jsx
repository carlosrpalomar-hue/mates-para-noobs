import React from 'react';
import { GraduationCap } from 'lucide-react';

const SITE = 'https://www.matesparanoobs.com';

// Enlace "Compartir en Classroom". Es un enlace directo: no carga ningún script de Google,
// así que nadie queda rastreado solo por visitar la web. Classroom se abre en otra pestaña.
// - url: dirección a compartir. Si empieza por "/", es un archivo de la web (un PDF).
// - compact: versión pequeña para las filas de fichas.
export default function ShareClassroom({ url, title, compact = false }) {
  const full = url.startsWith('/') ? SITE + url : url;
  // Formato documentado por Google: solo el parámetro url (Classroom saca el título de la propia página).
  const href = `https://classroom.google.com/share?url=${encodeURIComponent(full)}`;

  const base = 'inline-flex items-center justify-center font-bold text-white bg-[#1e8e3e] hover:bg-[#188038] transition-colors';
  const size = compact
    ? 'gap-1.5 px-3 py-2 rounded-lg text-xs'
    : 'gap-2 px-5 py-2.5 rounded-xl text-xs w-full sm:w-auto';

  return (
    <a
      href={href}
      target="_blank"
      rel="noreferrer"
      aria-label={`Compartir en Google Classroom: ${title || full}`}
      title="Compartir en Google Classroom"
      className={`${base} ${size}`}
    >
      <GraduationCap className={compact ? 'w-3.5 h-3.5' : 'w-4 h-4'} />
      <span>Classroom</span>
    </a>
  );
}
