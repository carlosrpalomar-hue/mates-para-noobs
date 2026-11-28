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

// Todas las palabras de la búsqueda deben aparecer en alguno de los campos.
// "ruffini polinomios" encuentra vídeos que mencionen ambas cosas.
export function matchesQuery(fields, query) {
  const terms = normalize(query).split(/\s+/).filter(Boolean);
  if (terms.length === 0) return true;
  const haystack = normalize(fields.filter(Boolean).join(' '));
  return terms.every((term) => haystack.includes(term));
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
