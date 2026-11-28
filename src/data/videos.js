// ─────────────────────────────────────────────────────────────────────────────
// BASE DE DATOS DE VÍDEOS Y FICHAS
//
// Para añadir un vídeo nuevo, copia una línea y cambia sus campos:
//   id            → el código del vídeo de YouTube (lo que va tras ?v=)
//   category      → uno de los ids de CATEGORIES (abajo)
//   level         → curso(s) al que va dirigido
//   date          → (recomendado) fecha de publicación 'AAAA-MM-DD'. Con ella la
//                   pestaña "Más recientes" ordena sola. Sin fecha, el vídeo
//                   aparece después de los que sí la tienen.
//
// Para añadirle una ficha PDF:
//   1. Guarda el PDF en la carpeta /public (nombre sin espacios ni tildes).
//   2. Añade al vídeo:  pdfUrl: '/ficha_nombre.pdf'
//   3. (opcional) pdfTitle, pdfLevel, pdfDesc, pdfInfo para personalizar cómo
//      se ve la ficha en el buscador de fichas. Si no los pones, usa los del vídeo.
//   La sección "Fichas PDF" se rellena sola con los vídeos que tengan pdfUrl.
// ─────────────────────────────────────────────────────────────────────────────

export const CATEGORIES = [
  { id: 'aritmetica', label: 'Aritmética' },
  { id: 'polinomios', label: 'Polinomios y Álgebra' },
  { id: 'algebra', label: 'Ecuaciones y Sistemas' },
  { id: 'sucesiones', label: 'Sucesiones y Progresiones' },
  { id: 'funciones', label: 'Funciones y Límites' },
  { id: 'integrales', label: 'Integrales y Derivadas' },
  { id: 'geometria', label: 'Geometría y Vectores' },
  { id: 'matrices', label: 'Matrices y Determinantes' },
];

export const VIDEO_DATABASE = [
  { id: 'Es3P-R4V_MQ', title: 'Aprende el MÉTODO DE REDUCCIÓN para resolver sistemas de ecuaciones', category: 'algebra', categoryLabel: 'Ecuaciones y Sistemas', level: '3º/4º ESO', desc: 'Explicación paso a paso con ejemplos prácticos para no equivocarte con las multiplicaciones.', pdfUrl: '/ficha_reduccion.pdf', pdfTitle: 'Sistemas de Ecuaciones: Método de Reducción', pdfLevel: '3º/4º ESO', pdfInfo: '15 ejercicios · 3 niveles + soluciones', pdfDesc: 'Ficha en 3 niveles de dificultad progresiva con soluciones finales incluidas.' },
  { id: 'R-sqTXj5prY', title: 'Método de IGUALACIÓN para Sistemas de Ecuaciones', category: 'algebra', categoryLabel: 'Ecuaciones y Sistemas', level: '3º/4º ESO', desc: 'Paso a paso con ejemplos resueltos para despejar la misma incógnita sin líos.' },
  { id: 'Ez8XBPwnVe4', title: 'Método de SUSTITUCIÓN paso a paso (Sistemas con 2 incógnitas)', category: 'algebra', categoryLabel: 'Ecuaciones y Sistemas', level: '3º/4º ESO', desc: 'Aprende a aislar la incógnita más fácil y sustituirla correctamente.' },
  { id: 'kCJBNMH-dk0', title: 'Aprende a RESOLVER un sistema de ecuaciones con el MÉTODO GRÁFICO', category: 'algebra', categoryLabel: 'Ecuaciones y Sistemas', level: '3º/4º ESO', desc: 'Dibuja las dos rectas en los ejes cartesianos y encuentra el punto de corte.' },
  { id: 'HWNA5ZTEFPM', title: 'SISTEMAS de ECUACIONES 2x2 COMPLEJOS', category: 'algebra', categoryLabel: 'Ecuaciones y Sistemas', level: '4º ESO / 1º Bach', desc: 'Sustitución, igualación y reducción en sistemas con paréntesis y fracciones.' },
  { id: 'LDHTn0H0R90', title: 'Ecuaciones BICUADRADAS Paso a Paso', category: 'algebra', categoryLabel: 'Ecuaciones y Sistemas', level: '4º ESO', desc: '¿Por qué pueden tener hasta 4 soluciones? Cambio de variable x² = t explicada fácil.' },
  { id: '-a5Zqm0Guzg', title: 'Cómo Resolver ECUACIONES con RAÍCES paso a paso', category: 'algebra', categoryLabel: 'Ecuaciones y Sistemas', level: '4º ESO / 1º Bach', desc: 'Aísla la raíz, eleva al cuadrado a ambos lados e incluye la comprobación obligatoria.' },
  { id: 'vdbre01j-Zo', title: 'Ecuaciones de Segundo Grado (Fórmula General + Incompletas)', category: 'algebra', categoryLabel: 'Ecuaciones y Sistemas', level: '2º/3º ESO', desc: 'Aprende a aplicar la fórmula general y los trucos para incompletas.' },
  { id: 'EbBWnuwRbjQ', title: 'Sistema de INECUACIONES con una incógnita', category: 'algebra', categoryLabel: 'Ecuaciones y Sistemas', level: '4º ESO / 1º Bach', desc: 'Resuelve cada inecuación por separado y encuentra la intersección de intervalos.' },

  // Polinomios y Ruffini
  { id: 'W_l-vQRMDJc', title: 'Suma y Resta de Polinomios (Ejemplos paso a paso)', category: 'polinomios', categoryLabel: 'Polinomios y Álgebra', level: '2º/3º ESO', desc: 'Agrupa monomios semejantes y vigila los cambios de signo al restar polinomios.' },
  { id: 'UzduFGyiT1A', title: 'Factoriza POLINOMIOS PASO A PASO', category: 'polinomios', categoryLabel: 'Polinomios y Álgebra', level: '3º/4º ESO & Bach', desc: 'Combina Ruffini, factor común y la ecuación de segundo grado para factorizar al máximo.' },
  { id: 'rKDo7OQE3R4', title: 'Aprende la REGLA DE RUFFINI (División de Polinomios FÁCIL)', category: 'polinomios', categoryLabel: 'Polinomios y Álgebra', level: '3º/4º ESO', desc: 'Explicación clara para dividir polinomios entre (x - a) y encontrar raíces.' },
  { id: 'MHUhz92k1oM', title: 'Suma, Resta y Multiplicación de Polinomios', category: 'polinomios', categoryLabel: 'Polinomios y Álgebra', level: '2º/3º ESO', desc: 'Domina las operaciones fundamentales de álgebra básica desde cero.' },
  { id: 'D1Fp0NyiUfE', title: 'Cómo SACAR FACTOR COMÚN paso a paso', category: 'polinomios', categoryLabel: 'Polinomios y Álgebra', level: '1º/2º ESO', desc: 'El primer paso fundamental antes de cualquier factorización.' },
  { id: 'kbBrVff8_QM', title: 'Domina los MONOMIOS en minutos', category: 'polinomios', categoryLabel: 'Polinomios y Álgebra', level: '1º ESO', desc: 'Coeficiente, parte literal y grado explicados con ejemplos muy sencillos.' },
  { id: 'tc7GnqHhPZw', title: 'Cuadrado de una suma, diferencia y suma por diferencia', category: 'polinomios', categoryLabel: 'Polinomios y Álgebra', level: '2º/3º ESO', desc: 'Las tres identidades notables explicadas sin líos para no equivocarte en el examen.' },

  // Fracciones Algebraicas
  { id: '1U8-Euhk01g', title: 'Aprende a TACHAR DENOMINADORES en ecuaciones algebraicas', category: 'fracciones', categoryLabel: 'Fracciones Algebraicas', level: '4º ESO / 1º Bach', desc: 'Cuándo se pueden eliminar denominadores y cómo calcular el mcm correctamente.' },
  { id: 'g_ct5e6VXQM', title: '¿Qué son las FRACCIONES ALGEBRAICAS? Simplificar y Factorizar', category: 'fracciones', categoryLabel: 'Fracciones Algebraicas', level: '4º ESO', desc: 'Paso a paso para simplificar numeradores y denominadores factorizando.' },
  { id: '70ryMnvvz8Q', title: 'Fracciones Algebraicas con DISTINTO DENOMINADOR', category: 'fracciones', categoryLabel: 'Fracciones Algebraicas', level: '4º ESO / 1º Bach', desc: 'Suma y resta reduciendo a común denominador mediante el mcm.' },
  { id: 'DrXIjEvdQ4A', title: 'Cómo sacar el COMÚN DENOMINADOR de 3 fracciones algebraicas', category: 'fracciones', categoryLabel: 'Fracciones Algebraicas', level: '4º ESO', desc: 'Método práctico del Mínimo Común Múltiplo de polinomios.' },
  { id: 'QrZhnRQplcI', title: 'Multiplica y Divide Fracciones Algebraicas', category: 'fracciones', categoryLabel: 'Fracciones Algebraicas', level: '4º ESO', desc: 'Multiplicación en línea y división en cruz simplificando antes de operar.' },

  // Funciones y Límites
  { id: 'z420fcNnXmk', title: '¿ES CONTINUA ESTA FUNCIÓN? Comprobar continuidad con a y b', category: 'funciones', categoryLabel: 'Funciones y Límites', level: '1º/2º Bachillerato', desc: 'Halla los parámetros a y b calculando límites laterales en los puntos de corte.' },
  { id: 'KqB0_yajXKw', title: '¿Qué es la CONTINUIDAD en una función? Tipos y definiciones', category: 'funciones', categoryLabel: 'Funciones y Límites', level: '1º/2º Bachillerato', desc: 'Discontinuidades evitables, de salto finito e infinito explicadas con gráficas.' },
  { id: 'QAg9k30iQc0', title: 'LÍMITES para PRINCIPIANTES paso a paso', category: 'funciones', categoryLabel: 'Funciones y Límites', level: '1º Bachillerato', desc: 'Aprende a resolver límites directos e indeterminaciones básicas.' },
  { id: 'CO4AOcUpttw', title: 'Desarrollar funciones VALOR ABSOLUTO a trozos', category: 'funciones', categoryLabel: 'Funciones y Límites', level: '1º/2º Bachillerato', desc: 'Descompón expresiones |f(x)| definiendo intervalos según los signos.' },
  { id: 'OOC7tqWDfE0', title: 'Funciones por Partes (Aprende a Graficarlas)', category: 'funciones', categoryLabel: 'Funciones y Límites', level: '4º ESO / 1º Bach', desc: 'Dibuja cada tramo respetando los dominios definidos en la función.' },
  { id: 'ymyjNGkkEjc', title: 'FUNCIONES CUADRÁTICAS desde CERO (Dibuja Parábolas)', category: 'funciones', categoryLabel: 'Funciones y Límites', level: '3º/4º ESO', desc: 'Calcula el vértice V(-b/2a, y), los puntos de corte con los ejes y el eje de simetría.' },

  // Integrales y Derivadas
  { id: 'CGjsNbeDmNg', title: 'Aprende INTEGRACIÓN por PARTES (Regla ALPES)', category: 'integrales', categoryLabel: 'Integrales y Derivadas', level: '2º Bachillerato', desc: 'Aplica ∫ u dv = u·v - ∫ v du eligiendo "u" con el truco infalible ALPES.' },
  { id: 'WFUaZCSWgQw', title: 'Integral tipo Logaritmo Neperiano + Arcotangente', category: 'integrales', categoryLabel: 'Integrales y Derivadas', level: '2º Bachillerato', desc: 'Ejemplo completo resuelto paso a paso separando la fracción.' },
  { id: '9rqFbSAFxik', title: 'Método de SUSTITUCIÓN para INTEGRALES con raíces', category: 'integrales', categoryLabel: 'Integrales y Derivadas', level: '2º Bachillerato', desc: 'Cambios de variable t² = f(x) para deshacerte de los radicales fácilmente.' },
  { id: 'GyO3gkmdSgo', title: 'Aprende el MÉTODO de FRACCIONES SIMPLES paso a paso', category: 'integrales', categoryLabel: 'Integrales y Derivadas', level: '2º Bachillerato', desc: 'Descomposición A/(x-a) + B/(x-b) para integrar funciones racionales.' },
  { id: 'cBcNqaGrZEA', title: 'Aprende la INTEGRAL de ARCOTANGENTE paso a paso', category: 'integrales', categoryLabel: 'Integrales y Derivadas', level: '2º Bachillerato', desc: 'Ajusta el numerador y completa el cuadrado en el denominador.' },
  { id: 'uekp1d0rMBE', title: 'Derivadas vs Integrales (¿Qué relación tienen?)', category: 'integrales', categoryLabel: 'Integrales y Derivadas', level: '2º Bachillerato', desc: 'Concepto de primitiva y Teorema Fundamental del Cálculo explicado sin tecnicismos.' },

  // Geometría y Vectores
  { id: 'a-Il4CTc0s4', title: 'Posición Relativa de Rectas (Secantes, Paralelas o Coincidentes)', category: 'geometria', categoryLabel: 'Geometría y Vectores', level: '4º ESO / 1º Bach', desc: 'Compara las pendientes m1 y m2 o los vectores directores para clasificar las rectas.' },
  { id: 'YK-BV-Mr-9U', title: 'ESCRIBIR ecuaciones de rectas paralelas y perpendiculares', category: 'geometria', categoryLabel: 'Geometría y Vectores', level: '4º ESO / 1º Bach', desc: 'Usa la misma pendiente para paralelas y m2 = -1/m1 para perpendiculares.' },
  { id: '-t3Y4w_ieHI', title: 'Todos los TIPOS de ECUACIONES DE LA RECTA', category: 'geometria', categoryLabel: 'Geometría y Vectores', level: '4º ESO / 1º Bach', desc: 'Vectorial, Paramétricas, Continua, General/Implícita y Explícita.' },
  { id: 'oYpJuLAgBv4', title: 'Aprende VECTORES desde CERO', category: 'geometria', categoryLabel: 'Geometría y Vectores', level: '4º ESO', desc: 'Coordenadas de un vector AB = B - A, módulo, dirección y sentido.' },
  { id: 'bxUhfZRh4R8', title: 'PUNTO MEDIO y PUNTO SIMÉTRICO de un segmento', category: 'geometria', categoryLabel: 'Geometría y Vectores', level: '4º ESO / 1º Bach', desc: 'Fórmulas directas con ejemplos prácticos para exámenes.' },

  // Matrices y Determinantes
  { id: 'XwALSVvaX0w', title: 'Determinantes desde CERO con Regla de Sarrus', category: 'matrices', categoryLabel: 'Matrices y Determinantes', level: '2º Bachillerato', desc: 'Cálculo de determinantes 1x1, 2x2 y 3x3 paso a paso.' },
  { id: '2yqMeM-CXic', title: 'Cómo calcular la MATRIZ INVERSA paso a paso (A⁻¹ = Adj(A)ᵀ / |A|)', category: 'matrices', categoryLabel: 'Matrices y Determinantes', level: '2º Bachillerato', desc: 'Cálculo de determinantes, matriz adjunta y traspuesta para 2x2 y 3x3.' },
  { id: 'cbCfHHSInb4', title: '¿CÓMO SABER el RANGO de una MATRIZ con PARÁMETROS?', category: 'matrices', categoryLabel: 'Matrices y Determinantes', level: '2º Bachillerato', desc: 'Discusión del rango igualando el determinante a cero según el parámetro k.' },
  { id: 'HEB2Zc8B_KI', title: 'Cómo hallar la MATRIZ ENÉSIMA (Aⁿ)', category: 'matrices', categoryLabel: 'Matrices y Determinantes', level: '2º Bachillerato', desc: 'Calcula A², A³ y deduce la ley de inducción para Selectividad / PAU.' }
];

// ─────────────────────────────────────────────────────────────────────────────
// VÍDEOS DESTACADOS ("Más populares")
// Lista de ids de YouTube, en el orden en que quieres que salgan.
// ⚠️ PROVISIONAL: son ejemplos. Sustitúyelos por tus vídeos más vistos
// (los ves en YouTube Studio → Contenido → ordenar por visualizaciones).
// ─────────────────────────────────────────────────────────────────────────────
export const FEATURED_IDS = [
  'Es3P-R4V_MQ', // Método de reducción
  'rKDo7OQE3R4', // Regla de Ruffini
  'vdbre01j-Zo', // Ecuaciones de segundo grado
  'QAg9k30iQc0', // Límites para principiantes
  'CGjsNbeDmNg', // Integración por partes
  '2yqMeM-CXic', // Matriz inversa
];

// ─────────────────────────────────────────────────────────────────────────────
// FICHAS SIN VÍDEO ASOCIADO (opcional)
// Si tienes una ficha que no va ligada a ningún vídeo, añádela aquí:
//   { title, level, category, desc, info, pdfUrl: '/ficha_x.pdf', date: '2025-01-31' }
// ─────────────────────────────────────────────────────────────────────────────
export const EXTRA_WORKSHEETS = [
  {
    title: 'Comparación y Ordenación de Fracciones',
    level: '1º/2º ESO',
    category: 'aritmetica',
    desc: 'Igual denominador, igual numerador y reducción a común denominador mediante m.c.m. con negativos.',
    info: '15 ejercicios · 3 niveles + soluciones',
    pdfUrl: '/ficha_fracciones.pdf',
  },
];

// ───────────────────────────── Utilidades de orden ────────────────────────────

// Orden por fecha (más reciente primero). Los que no tienen fecha van detrás,
// conservando el orden en que aparecen en la lista.
function sortByRecency(list) {
  return list
    .map((item, i) => ({ item, i }))
    .sort((a, b) => {
      const da = a.item.date || '';
      const db = b.item.date || '';
      if (da !== db) return db.localeCompare(da);
      return a.i - b.i;
    })
    .map(({ item }) => item);
}

export const RECENT_VIDEOS = sortByRecency(VIDEO_DATABASE);

export const POPULAR_VIDEOS = FEATURED_IDS
  .map((id) => VIDEO_DATABASE.find((v) => v.id === id))
  .filter(Boolean);

// Fichas = vídeos que tienen pdfUrl + fichas sueltas de EXTRA_WORKSHEETS
const fromVideos = VIDEO_DATABASE.filter((v) => v.pdfUrl).map((v) => ({
  key: `v-${v.id}`,
  title: v.pdfTitle || v.title,
  level: v.pdfLevel || v.level,
  category: v.category,
  categoryLabel: v.categoryLabel,
  desc: v.pdfDesc || v.desc,
  info: v.pdfInfo || '',
  pdfUrl: v.pdfUrl,
  date: v.date,
  video: v,
}));

const extras = EXTRA_WORKSHEETS.map((w) => ({
  ...w,
  key: `x-${w.pdfUrl}`,
  categoryLabel: CATEGORIES.find((c) => c.id === w.category)?.label ?? '',
  video: null,
}));

export const WORKSHEETS = sortByRecency([...fromVideos, ...extras]);
