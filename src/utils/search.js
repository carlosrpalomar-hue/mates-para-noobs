// Utilidades de búsqueda y filtrado compartidas por vídeos y fichas.

export const COURSES = [
  '1º ESO',
  '2º ESO',
  '3º ESO',
  '4º ESO',
  '1º Bachillerato',
  '2º Bachillerato',
];

// Minúsculas y sin tildes: "reduccion" encuentra "REDUCCIÓN".
export function normalize(text = '') {
  return String(text)
    .toLowerCase()
    .normalize('NFD')
    .replace(/[̀-ͯ]/g, '');
}

// Raíz aproximada de una palabra para que no importe el plural ni la forma:
// "problemas" → "problema", "raices" → "raiz", "factorizacion" / "factorizar" → "factoriz",
// "simplificar" → "simplific", "dividir" → "divid". Las palabras cortas se dejan igual
// ("ecuacion", "funcion"), porque su raíz sería demasiado corta y encontraría de todo.
function raiz(t) {
  if (t.endsWith('ces') && t.length > 5) return `${t.slice(0, -3)}z`;
  for (const suf of ['acion', 'cion']) {
    if (t.endsWith(suf) && t.length - suf.length >= 6) return t.slice(0, -suf.length);
  }
  if (/(ar|er|ir)$/.test(t) && t.length >= 7) return t.slice(0, -2);
  if (t.endsWith('es') && t.length > 5) return t.slice(0, -2);
  if (t.endsWith('s') && t.length > 4) return t.slice(0, -1);
  return t;
}

// Sin puntos, para que "mcm" encuentre "m.c.m.".
const limpia = (text) => normalize(text).replace(/\./g, '');

// Todas las palabras de la búsqueda deben aparecer (tal cual o su raíz) en alguno de los campos.
// "ruffini polinomios" encuentra vídeos que mencionen ambas cosas.
export function matchesQuery(fields, query) {
  const terms = limpia(query).split(/\s+/).filter(Boolean);
  if (terms.length === 0) return true;
  const haystack = limpia(fields.filter(Boolean).join(' '));
  return terms.every((term) => haystack.includes(term) || haystack.includes(raiz(term)));
}

// Pone primero los resultados que nombran la búsqueda en sus campos propios (título,
// descripción…), y después los que solo la cumplen por el nombre del bloque o el curso.
// Así "sistemas de ecuaciones" no empieza por un problema de edades solo porque su
// bloque se llama «Ecuaciones y Sistemas». Dentro de cada grupo se respeta el orden.
export function byRelevance(list, ownFields, query) {
  if (!query.trim()) return list;
  const first = [];
  const rest = [];
  for (const item of list) (matchesQuery(ownFields(item), query) ? first : rest).push(item);
  return [...first, ...rest];
}

// Los niveles se escriben como "3º/4º ESO", "4º ESO / 1º Bach", "2º Bachillerato"...
export function matchesCourse(levelStr, course) {
  if (course === 'all') return true;
  switch (course) {
    case '1º ESO':
      return levelStr.includes('1º ESO') || levelStr.includes('1º/2º ESO');
    case '2º ESO':
      return levelStr.includes('2º ESO') || levelStr.includes('1º/2º ESO') || levelStr.includes('2º/3º ESO');
    case '3º ESO':
      return levelStr.includes('3º ESO') || levelStr.includes('2º/3º ESO') || levelStr.includes('3º/4º ESO');
    case '4º ESO':
      return levelStr.includes('4º ESO') || levelStr.includes('3º/4º ESO');
    case '1º Bachillerato':
      return levelStr.includes('1º Bach') || levelStr.includes('1º/2º Bach') || levelStr.includes('& Bach');
    case '2º Bachillerato':
      return levelStr.includes('2º Bach') || levelStr.includes('1º/2º Bach') || levelStr.includes('& Bach');
    default:
      return false;
  }
}

// Un vídeo sirve a un curso si está marcado para él o si tiene una ficha de ese curso
// (otherPdfs). Así un alumno de 1º encuentra el vídeo de 2º/3º que explica sus fichas.
export function videoMatchesCourse(video, course) {
  return matchesCourse(video.level, course)
    || (video.otherPdfs || []).some((o) => matchesCourse(o.pdfLevel, course));
}
