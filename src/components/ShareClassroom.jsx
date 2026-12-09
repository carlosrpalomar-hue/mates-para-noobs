import React from 'react';

const SITE = 'https://www.matesparanoobs.com';

// Enlace "Compartir en Classroom". Es un enlace directo: no carga ningún script de Google,
// así que nadie queda rastreado solo por visitar la web. Classroom se abre en otra pestaña.
// El icono es el oficial de Classroom (public/classroom-logo.svg), sin modificar,
// servido desde nuestra web.
// - url: dirección a compartir. Si empieza por "/", es una dirección de la web (un PDF o ?video=).
// - compact: versión pequeña para las filas de fichas.
export default function ShareClassroom({ url, title, compact = false }) {
  const full = url.startsWith('/') ? SITE + url : url;
  // Formato documentado por Google: solo el parámetro url (Classroom saca el título de la propia página).
  const compartir = `https://classroom.google.com/share?url=${encodeURIComponent(full)}`;
  // Se pasa antes por el selector de cuentas de Google: si no, Classroom usa siempre la cuenta
  // principal del navegador (a menudo la personal, sin clases) y al cambiar de cuenta se pierde
  // lo que se iba a compartir. Así el profe elige la cuenta del centro con un clic.
  const href = `https://accounts.google.com/AccountChooser?continue=${encodeURIComponent(compartir)}`;

  const base = 'inline-flex items-center justify-center font-bold text-slate-100 bg-slate-800 hover:bg-slate-700 border border-slate-700 transition-colors';
  const size = compact
    ? 'gap-1.5 pl-1.5 pr-3 py-1.5 rounded-lg text-xs'
    : 'gap-2 pl-2 pr-5 py-2 rounded-xl text-xs w-full sm:w-auto';

  return (
    <a
      href={href}
      target="_blank"
      rel="noreferrer"
      aria-label={`Compartir en Google Classroom: ${title || full}`}
      title="Compartir en Google Classroom"
      className={`${base} ${size}`}
    >
      <img
        src="/classroom-logo.svg"
        alt=""
        width={compact ? 20 : 24}
        height={compact ? 20 : 24}
        className="rounded-sm"
      />
      <span>Classroom</span>
    </a>
  );
}
