// ─────────────────────────────────────────────────────────────────────────────
// BASE DE DATOS DE VÍDEOS Y FICHAS
//
// VÍDEO NUEVO → añade una línea a VIDEO_DATABASE (copia una existente):
//   id, date ('AAAA-MM-DD'), title, category (id de CATEGORIES), categoryLabel,
//   level, desc
//
// FICHA PRINCIPAL del vídeo (la del curso al que va dirigido el vídeo):
//   pdfUrl, pdfTitle, pdfDesc, pdfInfo      (el PDF va en la carpeta /public)
//
// OTRAS FICHAS del mismo vídeo (para otros cursos): añade al vídeo
//   otherPdfs: [
//     { pdfUrl: '/ecuaciones-03-...-4eso.pdf', pdfLevel: '4º ESO',
//       pdfTitle: '...', pdfDesc: '...', pdfInfo: 'Ejercicios + soluciones' },
//   ]
//   · En el reproductor, «Ejercicios PDF» abre una lista con todas las fichas del vídeo.
//   · En el buscador de fichas cada una sale como una ficha más (con su curso).
//   · Cada ficha lleva su propio pdfLevel (el curso de ESA ficha).
//
// TEMA NUEVO → añádelo a CATEGORIES (id corto sin tildes + nombre visible).
// ─────────────────────────────────────────────────────────────────────────────

export const CATEGORIES = [
  { id: 'aritmetica', label: 'Aritmética y Números' },
  { id: 'algebra', label: 'Álgebra' },
  { id: 'ecuaciones', label: 'Ecuaciones y Sistemas' },
  { id: 'inecuaciones', label: 'Inecuaciones' },
  { id: 'sucesiones', label: 'Sucesiones y Progresiones' },
  { id: 'funciones', label: 'Funciones y Límites' },
  { id: 'geometria', label: 'Geometría y Vectores' },
  { id: 'matrices', label: 'Matrices y Determinantes' },
  { id: 'integrales', label: 'Integrales y Derivadas' },
  { id: 'estadistica', label: 'Estadística y Probabilidad' },
];

export const VIDEO_DATABASE = [
  // Álgebra
  { id: 'Vl18iwWiDy0', date: '2020-04-10', title: '📘 Aprende LENGUAJE ALGEBRAICO desde CERO ✍️ Expresiones básicas con letras y números 🔢', category: 'algebra', categoryLabel: 'Álgebra', level: '1º/2º ESO', desc: 'Traduce enunciados cotidianos a expresiones algebraicas: dobles, mitades, pares, impares, consecutivos y edades.', pdfUrl: '/algebra-01-lenguaje-algebraico.pdf', pdfTitle: 'Lenguaje algebraico', pdfDesc: 'Practica la traducción de enunciados verbales a expresiones algebraicas (dobles, mitades, consecutivos, pares, impares y edades) mediante 18 ejercicios progresivos con soluciones.', pdfInfo: 'Ejercicios + soluciones' },
  { id: 'hSomd-VlEw0', date: '2020-05-19', title: '📘 ¿Qué es el VALOR NUMÉRICO? Aprende con 4 ejemplos paso a paso ✍️🔢', category: 'algebra', categoryLabel: 'Álgebra', level: '1º/2º ESO', desc: 'Sustituye el valor de la incógnita en expresiones algebraicas con potencias, paréntesis y fracciones.', pdfUrl: '/algebra-02-valor-numerico.pdf', pdfTitle: 'Valor numérico de expresiones algebraicas', pdfDesc: 'Calcula el valor numérico de expresiones algebraicas sustituyendo incógnitas positivas, negativas y fraccionarias con potencias y paréntesis en 18 ejercicios resueltos.', pdfInfo: 'Ejercicios + soluciones' },
  { id: 'kbBrVff8_QM', date: '2024-01-24', title: '🔍✨ ¡Domina los MONOMIOS en minutos! Coeficiente, Parte Literal y Grado explicados fácil 📚', category: 'algebra', categoryLabel: 'Álgebra', level: '1º/2º ESO', desc: 'Identifica coeficiente, parte literal y grado de un monomio, y aprende a sumar, restar, multiplicar y dividirlos.', pdfUrl: '/algebra-03-monomios-operaciones.pdf', pdfTitle: 'Monomios: concepto y operaciones', pdfDesc: 'Identifica coeficiente, parte literal y grado de monomios y resuelve sumas, restas, multiplicaciones y divisiones paso a paso con 18 ejercicios y soluciones.', pdfInfo: 'Ejercicios + soluciones' },
  { id: 'W_l-vQRMDJc', date: '2025-03-18', title: 'Suma y Resta de Polinomios (Ejemplos paso a paso)', category: 'algebra', categoryLabel: 'Álgebra', level: '2º/3º ESO', desc: 'Ordena polinomios y agrupa términos semejantes vigilando los cambios de signo en la resta.', pdfUrl: '/algebra-04-suma-resta-polinomios.pdf', pdfTitle: 'Suma y resta de polinomios', pdfDesc: 'Ordena polinomios, completa términos y practica sumas y restas vigilando los cambios de signo delante del paréntesis mediante 18 ejercicios con soluciones.', pdfInfo: 'Ejercicios + soluciones' },
  { id: 'MHUhz92k1oM', date: '2024-01-24', title: '🧠 Aprende a SUMAR, RESTAR y MULTIPLICAR POLINOMIOS ✍️ Paso a paso desde cero 📚', category: 'algebra', categoryLabel: 'Álgebra', level: '2º/3º ESO', desc: 'Suma, resta y multiplicación de polinomios completos e incompletos, paso a paso hasta reducir el resultado.', pdfUrl: '/algebra-05-multiplicacion-polinomios.pdf', pdfTitle: 'Suma, resta y multiplicación de polinomios', pdfDesc: 'Resuelve operaciones combinadas de suma, resta y multiplicación de polinomios aplicando la propiedad distributiva y reduciendo términos semejantes en 18 ejercicios.', pdfInfo: 'Ejercicios + soluciones' },
  { id: 'tc7GnqHhPZw', date: '2024-02-16', title: 'Cuadrado de una suma, diferencia y suma por diferencia', category: 'algebra', categoryLabel: 'Álgebra', level: '2º/3º ESO', desc: 'Identidades notables (productos notables): cuadrado de una suma, de una diferencia y suma por diferencia, sin memorizar a ciegas y evitando los fallos típicos.', pdfUrl: '/algebra-06-identidades-notables.pdf', pdfTitle: 'Identidades notables', pdfDesc: 'Desarrolla y factoriza expresiones aplicando el cuadrado de una suma, el cuadrado de una diferencia y suma por diferencia en 18 ejercicios graduales con soluciones.', pdfInfo: 'Ejercicios + soluciones' },
  { id: 'D1Fp0NyiUfE', date: '2024-01-24', title: '🧠 Cómo SACAR FACTOR COMÚN paso a paso ✍️ Factorización de polinomios con ejemplos fáciles ✅', category: 'algebra', categoryLabel: 'Álgebra', level: '2º/3º ESO', desc: 'Extrae factores numéricos y literales repetidos en todos los monomios para simplificar expresiones algebraicas.', pdfUrl: '/algebra-07-factor-comun.pdf', pdfTitle: 'Sacar factor común en polinomios', pdfDesc: 'Extrae el máximo factor común numérico y literal en expresiones algebraicas y polinomios de varios términos mediante 18 ejercicios progresivos con soluciones.', pdfInfo: 'Ejercicios + soluciones' },
  { id: 'rKDo7OQE3R4', date: '2024-01-24', title: '📐 Aprende la REGLA DE RUFFINI ✍️ División de Polinomios FÁCIL y Paso a Paso 🧠', category: 'algebra', categoryLabel: 'Álgebra', level: '3º/4º ESO', desc: 'Divide cualquier polinomio entre binomios (x - a) obteniendo el cociente y el resto de forma rápida.', pdfUrl: '/algebra-08-regla-de-ruffini.pdf', pdfTitle: 'Regla de Ruffini y división de polinomios', pdfDesc: 'Aplica la regla de Ruffini para dividir polinomios entre binomios (x − a), hallar cociente y resto y calcular parámetros mediante el teorema del resto en 18 ejercicios.', pdfInfo: 'Ejercicios + soluciones' },
  { id: 'UzduFGyiT1A', date: '2024-02-01', title: '🧠 Factoriza POLINOMIOS PASO A PASO ✍️ Ruffini, factor común y ecuación cuadrática 📐', category: 'algebra', categoryLabel: 'Álgebra', level: '3º/4º ESO', desc: 'Combina factor común, regla de Ruffini y fórmula de segundo grado para descomponer cualquier polinomio.', pdfUrl: '/algebra-09-factorizacion-polinomios.pdf', pdfTitle: 'Factorización de polinomios', pdfDesc: 'Descompón polinomios en factores irreducibles combinando factor común, identidades notables, regla de Ruffini y ecuación de segundo grado en 18 ejercicios con soluciones.', pdfInfo: 'Ejercicios + soluciones' },
  { id: 'g_ct5e6VXQM', date: '2024-02-16', title: '¿Qué son las FRACCIONES ALGEBRAICAS? Simplificar y Factorizar', category: 'algebra', categoryLabel: 'Álgebra', level: '3º/4º ESO', desc: 'Factoriza numerador y denominador mediante identidades notables y Ruffini para simplificar fracciones.', pdfUrl: '/algebra-10-simplificar-fracciones-algebraicas.pdf', pdfTitle: 'Simplificación de fracciones algebraicas', pdfDesc: 'Simplifica fracciones algebraicas factorizando numerador y denominador para cancelar factores comunes mediante 18 ejercicios progresivos con soluciones.', pdfInfo: 'Ejercicios + soluciones' },
  { id: 'DrXIjEvdQ4A', date: '2024-02-16', title: 'Cómo sacar el COMÚN DENOMINADOR de 3 fracciones algebraicas', category: 'algebra', categoryLabel: 'Álgebra', level: '3º/4º ESO', desc: 'Común denominador de fracciones algebraicas: calcula el mínimo común múltiplo (m.c.m.) de varios polinomios paso a paso antes de sumar o restar.', pdfUrl: '/algebra-11-comun-denominador-fracciones-algebraicas.pdf', pdfTitle: 'Común denominador de fracciones algebraicas', pdfDesc: 'Factoriza denominadores polinómicos, calcula su mínimo común múltiplo y reduce fracciones algebraicas a común denominador en 18 ejercicios con soluciones.', pdfInfo: 'Ejercicios + soluciones' },
  { id: '70ryMnvvz8Q', date: '2024-02-15', title: 'Fracciones Algebraicas con DISTINTO DENOMINADOR', category: 'algebra', categoryLabel: 'Álgebra', level: '3º/4º ESO', desc: 'Suma y resta fracciones algebraicas complejas reduciendo a común denominador y simplificando el resultado.', pdfUrl: '/algebra-12-suma-resta-fracciones-algebraicas.pdf', pdfTitle: 'Suma y resta de fracciones algebraicas', pdfDesc: 'Resuelve sumas y restas de fracciones algebraicas con distinto denominador reduciendo a común denominador y simplificando el resultado en 18 ejercicios con soluciones.', pdfInfo: 'Ejercicios + soluciones' },
  { id: 'QrZhnRQplcI', date: '2024-02-17', title: 'Multiplica y Divide Fracciones Algebraicas', category: 'algebra', categoryLabel: 'Álgebra', level: '3º/4º ESO', desc: 'Multiplicación y división de fracciones algebraicas: factoriza antes para tachar factores comunes y simplificar el resultado.', pdfUrl: '/algebra-13-multiplicar-dividir-fracciones-algebraicas.pdf', pdfTitle: 'Multiplicación y división de fracciones algebraicas', pdfDesc: 'Multiplica, divide y opera fracciones algebraicas combinadas factorizando previamente para simplificar antes de operar en 18 ejercicios con soluciones.', pdfInfo: 'Ejercicios + soluciones' },

  // Ecuaciones y Sistemas
  { id: '1U8-Euhk01g', date: '2024-02-25', title: 'Aprende a TACHAR DENOMINADORES en ecuaciones algebraicas', category: 'ecuaciones', categoryLabel: 'Ecuaciones y Sistemas', level: '3º/4º ESO', desc: 'Ecuaciones con fracciones algebraicas (ecuaciones racionales): elimina denominadores multiplicando toda la ecuación por el m.c.m. sin perder ningún signo.', pdfUrl: '/ecuaciones-01-ecuaciones-fracciones-algebraicas.pdf', pdfTitle: 'Ecuaciones con fracciones algebraicas', pdfDesc: 'Resuelve ecuaciones racionales con la incógnita en el denominador calculando el m.c.m. y comprobando las soluciones válidas en 18 ejercicios graduales.', pdfInfo: 'Ejercicios + soluciones' },
  { id: '6R1102jn7LI', date: '2024-02-20', title: '📘 Ecuaciones con FRACCIONES y PARÉNTESIS ✖️ Paso a paso para NOOBS 🧠💥', category: 'ecuaciones', categoryLabel: 'Ecuaciones y Sistemas', level: '2º/3º ESO', desc: 'Resuelve ecuaciones de primer grado con paréntesis y fracciones: quita paréntesis, calcula el m.c.m. y vigila los signos menos delante de cada fracción.', pdfUrl: '/ecuaciones-02-ecuaciones-primer-grado-parentesis-fracciones.pdf', pdfTitle: 'Ecuaciones de primer grado con paréntesis y fracciones', pdfDesc: 'Practica ecuaciones de primer grado con paréntesis anidados y denominadores numéricos aplicando el m.c.m. y cuidando los signos en 18 ejercicios con soluciones.', pdfInfo: 'Ejercicios + soluciones', otherPdfs: [{ pdfUrl: '/ecuaciones-21-ecuaciones-primer-grado.pdf', pdfLevel: '1º ESO', pdfTitle: 'Ecuaciones de primer grado', pdfDesc: 'Practica los tres pasos de las ecuaciones de primer grado: transponer, reducir términos semejantes y despejar la x, también con negativos, en 18 ejercicios con soluciones.', pdfInfo: 'Ejercicios + soluciones' }, { pdfUrl: '/ecuaciones-22-ecuaciones-primer-grado-parentesis.pdf', pdfLevel: '1º ESO', pdfTitle: 'Ecuaciones de primer grado con paréntesis', pdfDesc: 'Quita paréntesis cuidando los signos y resuelve ecuaciones de primer grado más completas, también con soluciones negativas, en 18 ejercicios con soluciones.', pdfInfo: 'Ejercicios + soluciones' }, { pdfUrl: '/ecuaciones-24-ecuaciones-primer-grado-denominadores.pdf', pdfLevel: '1º ESO', pdfTitle: 'Ecuaciones de primer grado con denominadores', pdfDesc: 'Pasa a común denominador, quita los denominadores y resuelve ecuaciones de primer grado con fracciones, también con un menos delante, en 18 ejercicios con soluciones.', pdfInfo: 'Ejercicios + soluciones' }] },
  { id: 'vdbre01j-Zo', date: '2024-02-01', title: '🧠 Ecuaciones de Segundo Grado ✍️ Fórmula General + Incompletas EXPLICADAS FÁCIL 💡📐', category: 'ecuaciones', categoryLabel: 'Ecuaciones y Sistemas', level: '2º/3º ESO', desc: 'Resuelve ecuaciones cuadráticas completas con el discriminante y todos los casos de ecuaciones incompletas.', pdfUrl: '/ecuaciones-03-ecuaciones-segundo-grado.pdf', pdfTitle: 'Ecuaciones de segundo grado (completas e incompletas)', pdfDesc: 'Resuelve ecuaciones de segundo grado completas mediante la fórmula general e incompletas (puras y mixtas) analizando el discriminante en 18 ejercicios con soluciones.', pdfInfo: 'Ejercicios + soluciones' },
  { id: 'o5KQYJgooZY', date: '2025-08-06', title: '🧓👦 ¿Cuántos años tienen? RESUELVE este problema de EDADES paso a paso 🧠', category: 'ecuaciones', categoryLabel: 'Ecuaciones y Sistemas', level: '2º/3º ESO', desc: 'Problemas de ecuaciones de edades: organiza los datos, pon la x al más joven y plantea y resuelve la ecuación sin líos.', pdfUrl: '/ecuaciones-04-problemas-edades-ecuaciones.pdf', pdfTitle: 'Problemas de ecuaciones: edades', pdfDesc: 'Plantea y resuelve problemas de edades organizando los datos en tablas de pasado, presente y futuro mediante ecuaciones de primer grado en 18 ejercicios con soluciones.', pdfInfo: 'Ejercicios + soluciones', otherPdfs: [{ pdfUrl: '/ecuaciones-23-problemas-edades.pdf', pdfLevel: '1º ESO', pdfTitle: 'Problemas de ecuaciones: edades', pdfDesc: 'Plantea y resuelve problemas de edades con ecuaciones de primer grado: edades de hoy, tres personas y saltos al pasado y al futuro, en 18 ejercicios con soluciones.', pdfInfo: 'Ejercicios + soluciones' }] },
  { id: 'CgHhSmgV5zQ', date: '2025-05-30', title: '🍷 El famoso PROBLEMA de las TINAJAS explicado PASO A PASO 🧠💡 | ¡No caigas en la trampa!', category: 'ecuaciones', categoryLabel: 'Ecuaciones y Sistemas', level: '2º/3º ESO', desc: 'Plantea paso a paso el clásico problema de trasvase de litros entre recipientes mediante ecuaciones.', pdfUrl: '/ecuaciones-05-problema-tinajas-ecuaciones.pdf', pdfTitle: 'Problemas de ecuaciones: trasvase de líquidos (tinajas)', pdfDesc: 'Resuelve problemas de trasvase e igualación de cantidades entre recipientes planteando ecuaciones de primer grado paso a paso en 18 ejercicios con soluciones.', pdfInfo: 'Ejercicios + soluciones', otherPdfs: [{ pdfUrl: '/ecuaciones-25-problemas-trasvases-tinajas.pdf', pdfLevel: '1º ESO', pdfTitle: 'Problemas de trasvases (tinajas)', pdfDesc: 'Plantea y resuelve problemas de pasar líquido, dinero o cosas de un sitio a otro con ecuaciones de primer grado, también con tres recipientes y fracciones, en 18 ejercicios con soluciones.', pdfInfo: 'Ejercicios + soluciones' }] },
  { id: 'uWYtNo97U7k', date: '2025-05-29', title: '⛽ ¿CUÁNTO CABE en el DEPÓSITO? 🧠 Ecuación con fracciones explicada paso a paso ✍️', category: 'ecuaciones', categoryLabel: 'Ecuaciones y Sistemas', level: '2º/3º ESO', desc: 'Problemas de ecuaciones con fracciones: traduce los consumos sucesivos de un depósito a una ecuación de primer grado y halla la capacidad total.', pdfUrl: '/ecuaciones-06-problemas-depositos-fracciones.pdf', pdfTitle: 'Problemas de ecuaciones con fracciones: depósitos', pdfDesc: 'Calcula capacidades totales y consumos sucesivos planteando ecuaciones de primer grado con fracciones a partir de enunciados en 18 ejercicios con soluciones.', pdfInfo: 'Ejercicios + soluciones', otherPdfs: [{ pdfUrl: '/ecuaciones-26-problemas-depositos-fracciones.pdf', pdfLevel: '1º ESO', pdfTitle: 'Problemas de depósitos con fracciones', pdfDesc: 'Plantea y resuelve problemas de depósitos con fracciones de su capacidad: lo que hay, lo que se gasta y lo que falta, con ecuaciones de primer grado, en 18 ejercicios con soluciones.', pdfInfo: 'Ejercicios + soluciones' }] },
  { id: 'pQbBWldcNE8', date: '2025-05-27', title: '🚰 ¿CUÁNTOS LITROS HABÍA EN EL DEPÓSITO? 🧠 Resuelve el problema paso a paso 💧📏', category: 'ecuaciones', categoryLabel: 'Ecuaciones y Sistemas', level: '2º/3º ESO', desc: 'Resuelve problemas de fracciones del resto planteando la ecuación correcta desde el enunciado.', pdfUrl: '/ecuaciones-07-problemas-fracciones-del-resto.pdf', pdfTitle: 'Problemas de ecuaciones: fracciones del resto', pdfDesc: 'Plantea y resuelve problemas de fracciones sucesivas sobre lo que queda (fracciones del resto) mediante ecuaciones lineales en 18 ejercicios graduales con soluciones.', pdfInfo: 'Ejercicios + soluciones', otherPdfs: [{ pdfUrl: '/ecuaciones-27-problemas-fracciones-resto.pdf', pdfLevel: '1º ESO', pdfTitle: 'Problemas de fracciones del resto', pdfDesc: 'Plantea y resuelve problemas en los que se gasta una fracción del total y después una fracción de lo que queda, con ecuaciones de primer grado, en 18 ejercicios con soluciones.', pdfInfo: 'Ejercicios + soluciones' }] },
  { id: 'TWRhZ4Erbzc', date: '2020-04-14', title: '✳ Diferencia sistemas de ecuaciones COMPATIBLES e INCOMPATIBLES 🏁 #SCD #SCI #SI', category: 'ecuaciones', categoryLabel: 'Ecuaciones y Sistemas', level: '3º/4º ESO', desc: 'Clasifica sistemas 2x2 en SCD, SCI y SI según la proporcionalidad de sus coeficientes y su representación gráfica.', pdfUrl: '/ecuaciones-08-clasificacion-sistemas-scd-sci-si.pdf', pdfTitle: 'Clasificación de sistemas de ecuaciones (SCD, SCI y SI)', pdfDesc: 'Clasifica sistemas lineales 2×2 en compatibles determinados (SCD), indeterminados (SCI) o incompatibles (SI) analizando coeficientes y parámetros en 18 ejercicios.', pdfInfo: 'Ejercicios + soluciones' },
  { id: 'kCJBNMH-dk0', date: '2025-03-05', title: 'Aprende a RESOLVER un sistema de ecuaciones con el MÉTODO GRÁFICO', category: 'ecuaciones', categoryLabel: 'Ecuaciones y Sistemas', level: '2º/3º ESO', desc: 'Construye tablas de valores, dibuja ambas rectas en el plano y encuentra su punto de intersección.', pdfUrl: '/ecuaciones-09-sistemas-metodo-grafico.pdf', pdfTitle: 'Sistemas de ecuaciones: método gráfico', pdfDesc: 'Resuelve sistemas lineales 2×2 mediante el método gráfico construyendo tablas de valores, trazando rectas y hallando su punto de corte en 18 ejercicios con soluciones.', pdfInfo: 'Ejercicios + soluciones' },
  { id: 'Ez8XBPwnVe4', date: '2025-03-09', title: 'Método de SUSTITUCIÓN paso a paso (Sistemas con 2 incógnitas)', category: 'ecuaciones', categoryLabel: 'Ecuaciones y Sistemas', level: '2º/3º ESO', desc: 'Despeja la incógnita más sencilla en una ecuación y sustitúyela en la otra para resolver sistemas 2x2.', pdfUrl: '/ecuaciones-10-sistemas-metodo-sustitucion.pdf', pdfTitle: 'Sistemas de ecuaciones: método de sustitución', pdfDesc: 'Aplica el método de sustitución despejando la incógnita más sencilla y sustituyendo en la otra ecuación para resolver sistemas 2×2 en 18 ejercicios con soluciones.', pdfInfo: 'Ejercicios + soluciones' },
  { id: 'R-sqTXj5prY', date: '2025-03-12', title: 'Método de IGUALACIÓN para Sistemas de Ecuaciones', category: 'ecuaciones', categoryLabel: 'Ecuaciones y Sistemas', level: '2º/3º ESO', desc: 'Despeja la misma incógnita en ambas ecuaciones e iguala las expresiones resultantes paso a paso.', pdfUrl: '/ecuaciones-11-sistemas-metodo-igualacion.pdf', pdfTitle: 'Sistemas de ecuaciones: método de igualación', pdfDesc: 'Resuelve sistemas lineales 2×2 despejando la misma incógnita en ambas ecuaciones e igualando las expresiones resultantes en 18 ejercicios progresivos con soluciones.', pdfInfo: 'Ejercicios + soluciones' },
  { id: 'Es3P-R4V_MQ', date: '2025-03-14', title: 'Aprende el MÉTODO DE REDUCCIÓN para resolver sistemas de ecuaciones', category: 'ecuaciones', categoryLabel: 'Ecuaciones y Sistemas', level: '2º/3º ESO', desc: 'Iguala coeficientes con signos opuestos y suma ecuaciones para eliminar una incógnita al instante.', pdfUrl: '/ecuaciones-12-sistemas-metodo-reduccion.pdf', pdfTitle: 'Sistemas de ecuaciones: método de reducción', pdfDesc: 'Practica el método de reducción igualando coeficientes opuestos y sumando ecuaciones para eliminar una incógnita en sistemas 2×2 mediante 18 ejercicios con soluciones.', pdfInfo: 'Ejercicios + soluciones' },
  { id: 'HWNA5ZTEFPM', date: '2024-03-04', title: 'SISTEMAS de ECUACIONES 2x2 COMPLEJOS', category: 'ecuaciones', categoryLabel: 'Ecuaciones y Sistemas', level: '3º/4º ESO', desc: 'Sistemas de ecuaciones 2×2 con paréntesis y fracciones: redúcelos primero a la forma general, también cuando aparecen identidades notables.', pdfUrl: '/ecuaciones-13-sistemas-ecuaciones-complejos.pdf', pdfTitle: 'Sistemas de ecuaciones 2×2 con paréntesis y fracciones', pdfDesc: 'Simplifica y resuelve sistemas 2×2 con paréntesis, denominadores e identidades notables llevándolos primero a forma general en 18 ejercicios con soluciones.', pdfInfo: 'Ejercicios + soluciones' },
  { id: 'LDHTn0H0R90', date: '2024-02-25', title: 'Ecuaciones BICUADRADAS Paso a Paso', category: 'ecuaciones', categoryLabel: 'Ecuaciones y Sistemas', level: '3º/4º ESO', desc: 'Aplica el cambio de variable z = x² para resolver ecuaciones de cuarto grado y deshaz el cambio al final.', pdfUrl: '/ecuaciones-14-ecuaciones-bicuadradas.pdf', pdfTitle: 'Ecuaciones bicuadradas', pdfDesc: 'Resuelve ecuaciones bicuadradas de cuarto grado aplicando el cambio de variable z = x² y deshaciendo el cambio en 18 ejercicios graduales con soluciones.', pdfInfo: 'Ejercicios + soluciones' },
  { id: '-a5Zqm0Guzg', date: '2024-02-25', title: 'Cómo Resolver ECUACIONES con RAÍCES paso a paso', category: 'ecuaciones', categoryLabel: 'Ecuaciones y Sistemas', level: '3º/4º ESO', desc: 'Ecuaciones irracionales (con raíces): aísla el radical, eleva al cuadrado ambos miembros y comprueba siempre las soluciones obtenidas.', pdfUrl: '/ecuaciones-15-ecuaciones-irracionales-raices.pdf', pdfTitle: 'Ecuaciones irracionales (con raíces)', pdfDesc: 'Resuelve ecuaciones con radicales aislando la raíz, elevando al cuadrado y comprobando todas las soluciones para descartar raíces extrañas en 18 ejercicios.', pdfInfo: 'Ejercicios + soluciones' },
  { id: 'XrTXjnmWwBQ', date: '2024-04-01', title: '🔍 Aprende INECUACIONES con 1 INCÓGNITA | paso a paso ✍️ | Gráficas, Intervalos y Ejemplos 🎓', category: 'inecuaciones', categoryLabel: 'Inecuaciones', level: '4º ESO / 1º Bach', desc: 'Resuelve inecuaciones de primer y segundo grado expresando la solución en recta real, intervalo y desigualdad.', pdfUrl: '/inecuaciones-01-inecuaciones-una-incognita.pdf', pdfTitle: 'Inecuaciones con una incógnita', pdfDesc: 'Resuelve inecuaciones de primer y segundo grado expresando el conjunto solución en forma de desigualdad, intervalo y recta real en 18 ejercicios con soluciones.', pdfInfo: 'Ejercicios + soluciones' },
  { id: 'EbBWnuwRbjQ', date: '2024-04-09', title: 'Sistema de INECUACIONES con una incógnita || Resuelve paso a paso', category: 'inecuaciones', categoryLabel: 'Inecuaciones', level: '4º ESO / 1º Bach', desc: 'Resuelve cada inecuación por separado y halla la intersección común sobre la recta real.', pdfUrl: '/inecuaciones-02-sistemas-inecuaciones-una-incognita.pdf', pdfTitle: 'Sistemas de inecuaciones con una incógnita', pdfDesc: 'Resuelve sistemas de inecuaciones lineales con una incógnita hallando la intersección común de los intervalos sobre la recta real en 18 ejercicios con soluciones.', pdfInfo: 'Ejercicios + soluciones' },
  { id: 'aSmW-gHYpUU', date: '2024-04-01', title: '📉 Inecuaciones de Dos Incógnitas ✍️ Resuélvelas y Gráficas Fácil con Ejemplos 🧠📊', category: 'inecuaciones', categoryLabel: 'Inecuaciones', level: '4º ESO / 1º Bach', desc: 'Representa la recta frontera en el plano y determina el semiplano solución mediante un punto de prueba.', pdfUrl: '/inecuaciones-03-inecuaciones-dos-incognitas.pdf', pdfTitle: 'Inecuaciones con dos incógnitas', pdfDesc: 'Representa la recta frontera en el plano cartesiano y determina el semiplano solución de inecuaciones con dos incógnitas mediante puntos de prueba en 18 ejercicios.', pdfInfo: 'Ejercicios + soluciones' },

  // Sucesiones y Progresiones
  { id: 'UnhS3NvLpuA', date: '2020-03-26', title: '📌 DETERMINAR a1 en una PROGRESIÓN ARITMÉTICA 🔢 Aprende paso a paso con ejemplos ✍️💡', category: 'sucesiones', categoryLabel: 'Sucesiones y Progresiones', level: '3º ESO', desc: 'Identifica una progresión aritmética, calcula su diferencia d y obtén la expresión del término general aₙ.', pdfUrl: '/sucesiones-01-progresiones-aritmeticas-termino-general.pdf', pdfTitle: 'Progresiones aritméticas: término general', pdfDesc: 'Identifica progresiones aritméticas, calcula la diferencia d y halla el primer término a₁ y el término general aₙ mediante 18 ejercicios graduales con soluciones.', pdfInfo: 'Ejercicios + soluciones' },
  { id: '-bj4gqA-kzw', date: '2020-03-31', title: '📏 TÉRMINOS EQUIDISTANTES en una progresión ARITMÉTICA 📐 Aprende la propiedad y resuélvelo TODO 🧠', category: 'sucesiones', categoryLabel: 'Sucesiones y Progresiones', level: '3º ESO', desc: 'Aplica la propiedad de la suma de términos equidistantes a los extremos para hallar términos centrales o desconocidos.', pdfUrl: '/sucesiones-02-progresiones-aritmeticas-terminos-equidistantes.pdf', pdfTitle: 'Progresiones aritméticas: términos equidistantes', pdfDesc: 'Aplica la propiedad de los términos equidistantes a los extremos para calcular términos desconocidos y medios aritméticos en 18 ejercicios con soluciones.', pdfInfo: 'Ejercicios + soluciones' },
  { id: '7jPsag-ovKg', date: '2020-04-20', title: 'Las edades de 4 hermanos están en PROGRESIÓN ARITMÉTICA y suman 32 años 😏 [] SUCESIONES', category: 'sucesiones', categoryLabel: 'Sucesiones y Progresiones', level: '3º ESO', desc: 'Resuelve problemas aplicados de progresiones aritméticas usando el término general y la suma de n términos.', pdfUrl: '/sucesiones-03-problemas-progresiones-aritmeticas.pdf', pdfTitle: 'Problemas de progresiones aritméticas', pdfDesc: 'Resuelve problemas contextualizados de progresiones aritméticas aplicando el término general aₙ y la suma de n términos Sₙ en 18 ejercicios con soluciones.', pdfInfo: 'Ejercicios + soluciones' },

  // Funciones y Límites
  { id: 'YcJDT3Mu2hs', date: '2024-04-01', title: '🔍 FUNCIONES Matemáticas para NOOBS | DOMINIO y RANGO explicado con EJEMPLOS 🎯📈', category: 'funciones', categoryLabel: 'Funciones y Límites', level: '4º ESO / 1º Bach', desc: 'Calcula el dominio y recorrido en gráficas, fracciones algebraicas y raíces de índice par.', pdfUrl: '/funciones-01-dominio-y-recorrido-funciones.pdf', pdfTitle: 'Dominio y recorrido de funciones', pdfDesc: 'Determina el dominio y el recorrido de funciones polinómicas, racionales, irracionales y a partir de su gráfica mediante 18 ejercicios progresivos con soluciones.', pdfInfo: 'Ejercicios + soluciones' },
  { id: 'Ql4FhQ9mlgg', date: '2024-04-01', title: '📈 FUNCIONES LINEALES para NOOBS ✍️ Gráficas, Pendiente y Ecuaciones EXPLICADAS 💡', category: 'funciones', categoryLabel: 'Funciones y Límites', level: '3º/4º ESO', desc: 'Funciones lineales y afines: interpreta la pendiente m y la ordenada en el origen n para dibujar la recta y obtener su ecuación.', pdfUrl: '/funciones-02-funciones-lineales.pdf', pdfTitle: 'Funciones lineales: pendiente y gráfica', pdfDesc: 'Calcula pendientes, ordenadas en el origen y ecuaciones de rectas y representa funciones lineales y afines en el plano mediante 18 ejercicios con soluciones.', pdfInfo: 'Ejercicios + soluciones', otherPdfs: [{ pdfUrl: '/funciones-12-funciones-lineales-constantes.pdf', pdfLevel: '2º ESO', pdfTitle: 'Funciones lineales y constantes', pdfDesc: 'Reconoce funciones lineales y = mx + n y constantes y = n, halla su pendiente y su ordenada en el origen, represéntalas y escribe su ecuación, en 18 ejercicios con soluciones.', pdfInfo: 'Ejercicios + soluciones' }] },
  { id: 'ymyjNGkkEjc', date: '2024-04-09', title: 'FUNCIONES CUADRÁTICAS desde CERO (Dibuja Parábolas)', category: 'funciones', categoryLabel: 'Funciones y Límites', level: '3º/4º ESO', desc: 'Calcula el vértice, el eje de simetría y los puntos de corte con los ejes para dibujar cualquier parábola.', pdfUrl: '/funciones-03-funciones-cuadraticas-parabolas.pdf', pdfTitle: 'Funciones cuadráticas y parábolas', pdfDesc: 'Halla el vértice, el eje de simetría, la concavidad y los puntos de corte con los ejes para representar parábolas mediante 18 ejercicios con soluciones.', pdfInfo: 'Ejercicios + soluciones' },
  { id: 'OOC7tqWDfE0', date: '2024-04-19', title: 'Funciones por Partes (Aprende a Graficarlas)', category: 'funciones', categoryLabel: 'Funciones y Límites', level: '4º ESO / 1º Bach', desc: 'Representa funciones definidas a trozos respetando los intervalos de definición y puntos abiertos o cerrados.', pdfUrl: '/funciones-04-funciones-definidas-a-trozos.pdf', pdfTitle: 'Funciones definidas a trozos', pdfDesc: 'Evalúa, analiza y representa gráficamente funciones definidas a trozos controlando extremos abiertos y cerrados en 18 ejercicios graduales con soluciones.', pdfInfo: 'Ejercicios + soluciones' },
  { id: 'CO4AOcUpttw', date: '2024-04-21', title: 'Desarrollar funciones VALOR ABSOLUTO a trozos', category: 'funciones', categoryLabel: 'Funciones y Límites', level: '1º Bachillerato', desc: 'Transforma funciones con valor absoluto en funciones definidas a trozos estudiando el signo del interior.', pdfUrl: '/funciones-05-funciones-valor-absoluto.pdf', pdfTitle: 'Funciones con valor absoluto a trozos', pdfDesc: 'Expresa funciones con valor absoluto como funciones definidas a trozos estudiando el cambio de signo del interior y represéntalas en 18 ejercicios con soluciones.', pdfInfo: 'Ejercicios + soluciones' },
  { id: 'QAg9k30iQc0', date: '2024-05-07', title: 'LÍMITES para PRINCIPIANTES paso a paso', category: 'funciones', categoryLabel: 'Funciones y Límites', level: '1º/2º Bachillerato', desc: 'Límites de funciones para principiantes: concepto intuitivo de límite, límites laterales y cómo resolver las primeras indeterminaciones.', pdfUrl: '/funciones-06-limites-introduccion-indeterminaciones.pdf', pdfTitle: 'Límites de funciones e indeterminaciones', pdfDesc: 'Calcula límites finitos e infinitos, límites laterales y resuelve indeterminaciones del tipo 0/0 e ∞/∞ mediante 18 ejercicios progresivos con soluciones.', pdfInfo: 'Ejercicios + soluciones' },
  { id: 'KqB0_yajXKw', date: '2024-05-21', title: '¿Qué es la CONTINUIDAD en una función? Tipos y definiciones', category: 'funciones', categoryLabel: 'Funciones y Límites', level: '1º/2º Bachillerato', desc: 'Aprende las tres condiciones de continuidad en un punto y clasifica las discontinuidades evitables y de salto.', pdfUrl: '/funciones-07-continuidad-tipos-discontinuidad.pdf', pdfTitle: 'Continuidad y tipos de discontinuidad', pdfDesc: 'Estudia la continuidad de funciones en un punto y clasifica discontinuidades evitables, de salto finito y de salto infinito en 18 ejercicios con soluciones.', pdfInfo: 'Ejercicios + soluciones' },
  { id: 'z420fcNnXmk', date: '2024-05-28', title: '¿ES CONTINUA ESTA FUNCIÓN? Comprobar continuidad con a y b', category: 'funciones', categoryLabel: 'Funciones y Límites', level: '1º/2º Bachillerato', desc: 'Calcula los parámetros a y b para que una función definida a trozos sea continua en todo su dominio.', pdfUrl: '/funciones-08-continuidad-con-parametros.pdf', pdfTitle: 'Continuidad de funciones con parámetros', pdfDesc: 'Calcula los parámetros a y b que garantizan la continuidad de funciones definidas a trozos igualando límites laterales en 18 ejercicios con soluciones.', pdfInfo: 'Ejercicios + soluciones' },
  { id: '9_0sRaREOPM', date: '2024-02-14', title: '📊 Análisis COMPLETO de una FUNCIÓN RACIONAL 🧠 Asíntotas, Extremos y Gráfica Final 📈', category: 'funciones', categoryLabel: 'Funciones y Límites', level: '1º/2º Bachillerato', desc: 'Simetría, asíntotas verticales y oblicuas, monotonía, máximos, mínimos y representación gráfica completa.', pdfUrl: '/funciones-09-analisis-completo-funcion-racional.pdf', pdfTitle: 'Análisis completo y representación de una función racional', pdfDesc: 'Realiza el estudio completo de funciones racionales (dominio, cortes, simetría, asíntotas, monotonía, extremos y gráfica) mediante 18 ejercicios con soluciones.', pdfInfo: 'Ejercicios + soluciones' },

  // Geometría y Vectores
  { id: 'oYpJuLAgBv4', date: '2024-02-08', title: 'Aprende VECTORES desde CERO', category: 'geometria', categoryLabel: 'Geometría y Vectores', level: '4º ESO / 1º Bach', desc: 'Vectores en el plano desde cero: componentes a partir de dos puntos, módulo de un vector y operaciones básicas de suma y producto.', pdfUrl: '/geometria-01-vectores-desde-cero.pdf', pdfTitle: 'Vectores en el plano: componentes y módulo', pdfDesc: 'Calcula coordenadas de vectores a partir de dos puntos, su módulo y operaciones de suma, resta y producto por un escalar en 18 ejercicios con soluciones.', pdfInfo: 'Ejercicios + soluciones' },
  { id: 'bxUhfZRh4R8', date: '2024-02-08', title: 'PUNTO MEDIO y PUNTO SIMÉTRICO de un segmento', category: 'geometria', categoryLabel: 'Geometría y Vectores', level: '4º ESO / 1º Bach', desc: 'Halla las coordenadas del punto medio entre dos puntos y calcula el simétrico respecto a otro punto.', pdfUrl: '/geometria-02-punto-medio-y-simetrico.pdf', pdfTitle: 'Punto medio y punto simétrico de un segmento', pdfDesc: 'Calcula las coordenadas del punto medio de un segmento y el punto simétrico respecto a otro punto en el plano mediante 18 ejercicios progresivos con soluciones.', pdfInfo: 'Ejercicios + soluciones' },
  { id: 'iuX-ZNvKt4c', date: '2024-02-08', title: '📍Cómo encontrar un punto en un segmento usando vectores 🧮 Paso a paso con ejemplo 🔥', category: 'geometria', categoryLabel: 'Geometría y Vectores', level: '4º ESO / 1º Bach', desc: 'División de un segmento con vectores: divide un segmento en partes proporcionales y encuentra un punto sobre él paso a paso.', pdfUrl: '/geometria-03-division-segmento-vectores.pdf', pdfTitle: 'División de un segmento con vectores', pdfDesc: 'Halla puntos que dividen un segmento en partes o razones dadas utilizando operaciones con vectores paso a paso en 18 ejercicios con soluciones.', pdfInfo: 'Ejercicios + soluciones' },
  { id: 'zrJxp96eFmQ', date: '2024-02-08', title: '📐 ¿Están ALINEADOS? Aprende a comprobar la COLINEALIDAD de 3 puntos paso a paso 🔍🧠', category: 'geometria', categoryLabel: 'Geometría y Vectores', level: '4º ESO / 1º Bach', desc: 'Comprueba si tres puntos están en la misma recta o calcula parámetros para que sean colineales.', pdfUrl: '/geometria-04-puntos-alineados-colinealidad.pdf', pdfTitle: 'Puntos alineados (colinealidad)', pdfDesc: 'Comprueba la colinealidad de tres puntos y calcula coordenadas desconocidas para que estén alineados mediante proporcionalidad de vectores en 18 ejercicios.', pdfInfo: 'Ejercicios + soluciones' },
  { id: '-t3Y4w_ieHI', date: '2024-02-08', title: 'Todos los TIPOS de ECUACIONES DE LA RECTA', category: 'geometria', categoryLabel: 'Geometría y Vectores', level: '4º ESO / 1º Bach', desc: 'Ecuaciones de la recta en el plano: pasa de una a otra (vectorial, paramétricas, continua, punto-pendiente, general y explícita).', pdfUrl: '/geometria-05-ecuaciones-de-la-recta.pdf', pdfTitle: 'Ecuaciones de la recta en el plano', pdfDesc: 'Obtén y transforma entre sí las ecuaciones vectorial, paramétricas, continua, punto-pendiente, general y explícita de una recta en 18 ejercicios con soluciones.', pdfInfo: 'Ejercicios + soluciones' },
  { id: 'kOH3GnA1cxU', date: '2024-02-12', title: '🧭 Ecuaciones de la RECTA con 2 PUNTOS 🧮 Todas las formas explicadas paso a paso 🟰', category: 'geometria', categoryLabel: 'Geometría y Vectores', level: '4º ESO / 1º Bach', desc: 'Calcula el vector director a partir de dos puntos y obtén todas las ecuaciones de la recta paso a paso.', pdfUrl: '/geometria-06-ecuaciones-recta-dos-puntos.pdf', pdfTitle: 'Ecuaciones de la recta a partir de dos puntos', pdfDesc: 'Determina el vector director a partir de dos puntos dados y escribe todas las formas de la ecuación de la recta en 18 ejercicios graduales con soluciones.', pdfInfo: 'Ejercicios + soluciones' },
  { id: 'YK-BV-Mr-9U', date: '2024-02-28', title: 'ESCRIBIR ecuaciones de rectas paralelas y perpendiculares', category: 'geometria', categoryLabel: 'Geometría y Vectores', level: '4º ESO / 1º Bach', desc: 'Usa vectores directores, normales y pendientes inversas opuestas para construir rectas paralelas o perpendiculares.', pdfUrl: '/geometria-07-rectas-paralelas-y-perpendiculares.pdf', pdfTitle: 'Rectas paralelas y perpendiculares', pdfDesc: 'Construye ecuaciones de rectas paralelas y perpendiculares a una dada pasando por un punto mediante vectores y pendientes en 18 ejercicios con soluciones.', pdfInfo: 'Ejercicios + soluciones' },
  { id: 'a-Il4CTc0s4', date: '2024-03-04', title: 'Posición Relativa de Rectas (Secantes, Paralelas o Coincidentes)', category: 'geometria', categoryLabel: 'Geometría y Vectores', level: '4º ESO / 1º Bach', desc: 'Posición relativa de dos rectas en el plano: averigua si se cortan, son paralelas o coinciden y calcula su punto de intersección.', pdfUrl: '/geometria-08-posicion-relativa-rectas-general.pdf', pdfTitle: 'Posición relativa de dos rectas en el plano', pdfDesc: 'Estudia la posición relativa de dos rectas en el plano (secantes, paralelas o coincidentes) y calcula su punto de intersección en 18 ejercicios con soluciones.', pdfInfo: 'Ejercicios + soluciones' },
  { id: 'Gx8Mhkuztrs', date: '2024-03-04', title: '🔎 ¿PARALELAS, COINCIDENTES o SECANTES? | Rectas en el plano explicadas con EJEMPLOS 🧠📐', category: 'geometria', categoryLabel: 'Geometría y Vectores', level: '4º ESO / 1º Bach', desc: 'Posición relativa de rectas con la ecuación general: compara los coeficientes para clasificar dos rectas y hallar su punto de corte.', pdfUrl: '/geometria-09-posicion-relativa-rectas-coeficientes.pdf', pdfTitle: 'Posición relativa de rectas (ecuación general)', pdfDesc: 'Clasifica pares de rectas en ecuación general comparando la proporcionalidad de sus coeficientes y halla puntos de corte y parámetros en 18 ejercicios con soluciones.', pdfInfo: 'Ejercicios + soluciones' },
  { id: 'NEO69eLk-eI', date: '2024-03-04', title: '📐¿PARALELAS, SECANTES o COINCIDENTES? | Posición Relativa de Rectas ¡Fácil y Visual!🧠', category: 'geometria', categoryLabel: 'Geometría y Vectores', level: '4º ESO / 1º Bach', desc: 'Estudia la proporcionalidad de vectores directores en ecuaciones paramétricas, vectoriales o continuas.', pdfUrl: '/geometria-10-posicion-relativa-rectas-vectores.pdf', pdfTitle: 'Posición relativa de rectas con vectores directores', pdfDesc: 'Determina si dos rectas dadas en forma vectorial, paramétrica o continua son secantes, paralelas o coincidentes analizando sus vectores en 18 ejercicios.', pdfInfo: 'Ejercicios + soluciones' },

  // Matrices y Determinantes
  { id: 'CtvV7tqUBFU', date: '2024-04-11', title: 'MATRICES🖖Introducción🤙Conceptos básicos👍Clasificación de matrices', category: 'matrices', categoryLabel: 'Matrices y Determinantes', level: '2º Bachillerato', desc: 'Aprende qué es una matriz, su dimensión, cómo identificar sus elementos y los tipos principales de matrices.', pdfUrl: '/matrices-01-matrices-introduccion-clasificacion.pdf', pdfTitle: 'Matrices: conceptos básicos y clasificación', pdfDesc: 'Identifica dimensiones, elementos aᵢⱼ y tipos de matrices (cuadrada, diagonal, identidad, triangular, simétrica y traspuesta) en 18 ejercicios con soluciones.', pdfInfo: 'Ejercicios + soluciones' },
  { id: 'ta4LF0q38m4', date: '2024-04-16', title: 'Operaciones con MATRICES 🧡 Suma, resta y multiplicación 🧡 Transpuesta de una MATRIZ', category: 'matrices', categoryLabel: 'Matrices y Determinantes', level: '2º Bachillerato', desc: 'Domina la suma, resta, producto por un escalar, producto de matrices y cálculo de la matriz transpuesta.', pdfUrl: '/matrices-02-operaciones-con-matrices.pdf', pdfTitle: 'Operaciones con matrices', pdfDesc: 'Practica sumas, restas, producto por escalares, multiplicación de matrices y cálculo de la matriz traspuesta mediante 18 ejercicios graduales con soluciones.', pdfInfo: 'Ejercicios + soluciones' },
  { id: '1OertQ9pmg0', date: '2024-04-16', title: 'como hacer la POTENCIA de una MATRIZ 🖖 Calcula Matriz CÍCLICA', category: 'matrices', categoryLabel: 'Matrices y Determinantes', level: '2º Bachillerato', desc: 'Calcula potencias sucesivas A², A³, A⁴ para detectar el ciclo y hallar potencias altas como A²⁰²⁴.', pdfUrl: '/matrices-03-potencia-de-una-matriz-ciclica.pdf', pdfTitle: 'Potencia de una matriz cíclica', pdfDesc: 'Calcula potencias sucesivas A², A³ y A⁴ para identificar ciclos de periodicidad y hallar potencias de exponente alto en 18 ejercicios con soluciones.', pdfInfo: 'Ejercicios + soluciones' },
  { id: 'HEB2Zc8B_KI', date: '2024-04-16', title: 'Cómo hallar la MATRIZ ENÉSIMA (Aⁿ)', category: 'matrices', categoryLabel: 'Matrices y Determinantes', level: '2º Bachillerato', desc: 'Deduce el patrón general de las potencias de una matriz para escribir la expresión de Aⁿ.', pdfUrl: '/matrices-04-matriz-enesima.pdf', pdfTitle: 'Matriz enésima (Aⁿ)', pdfDesc: 'Deduce la ley de formación de las potencias de una matriz para obtener la expresión general de Aⁿ y demostrar su validez en 18 ejercicios con soluciones.', pdfInfo: 'Ejercicios + soluciones' },
  { id: 'XwALSVvaX0w', date: '2024-04-21', title: 'Determinantes desde CERO con Regla de Sarrus', category: 'matrices', categoryLabel: 'Matrices y Determinantes', level: '2º Bachillerato', desc: 'Calcula determinantes de orden 2 y orden 3 aplicando la Regla de Sarrus paso a paso.', pdfUrl: '/matrices-05-determinantes-regla-de-sarrus.pdf', pdfTitle: 'Determinantes y regla de Sarrus', pdfDesc: 'Calcula determinantes de orden 2 y orden 3 aplicando la regla de Sarrus y resuelve ecuaciones con determinantes en 18 ejercicios progresivos con soluciones.', pdfInfo: 'Ejercicios + soluciones' },
  { id: 'flkdmv3LQhE', date: '2024-04-23', title: '📐 Método Determinante 4x4 por Adjuntos 🧠 Desarrollo de un determinante por una fila o columna ✍️', category: 'matrices', categoryLabel: 'Matrices y Determinantes', level: '2º Bachillerato', desc: 'Determinantes 4×4 por adjuntos: elige la fila o columna con más ceros, aplica la regla de signos y desarrolla el determinante.', pdfUrl: '/matrices-06-determinantes-4x4-adjuntos.pdf', pdfTitle: 'Determinantes 4×4 por adjuntos', pdfDesc: 'Calcula determinantes de orden 4 desarrollando por los adjuntos de una fila o columna y aplicando propiedades para hacer ceros en 18 ejercicios con soluciones.', pdfInfo: 'Ejercicios + soluciones' },
  { id: 'v6UGokk2WRQ', date: '2024-04-30', title: '📊 ¿Cómo calcular el RANGO de una MATRIZ? 🧠 Ejemplos paso a paso con determinantes ✅', category: 'matrices', categoryLabel: 'Matrices y Determinantes', level: '2º Bachillerato', desc: 'Determina el rango de matrices rectangulares y cuadradas buscando menores no nulos.', pdfUrl: '/matrices-07-rango-de-una-matriz.pdf', pdfTitle: 'Rango de una matriz', pdfDesc: 'Determina el rango de matrices cuadradas y rectangulares mediante el cálculo de menores no nulos en 18 ejercicios graduales con soluciones.', pdfInfo: 'Ejercicios + soluciones' },
  { id: 'cbCfHHSInb4', date: '2024-04-30', title: '¿CÓMO SABER el RANGO de una MATRIZ con PARÁMETROS?', category: 'matrices', categoryLabel: 'Matrices y Determinantes', level: '2º Bachillerato', desc: 'Discute el rango de una matriz según los valores de un parámetro k igualando determinantes a cero.', pdfUrl: '/matrices-08-rango-matriz-con-parametros.pdf', pdfTitle: 'Rango de una matriz con parámetros', pdfDesc: 'Discute el rango de matrices dependientes de un parámetro k analizando determinantes y menores según los valores de k en 18 ejercicios con soluciones.', pdfInfo: 'Ejercicios + soluciones' },
  { id: '2yqMeM-CXic', date: '2024-05-02', title: 'Cómo calcular la MATRIZ INVERSA paso a paso (A⁻¹ = Adj(A)ᵀ / |A|)', category: 'matrices', categoryLabel: 'Matrices y Determinantes', level: '2º Bachillerato', desc: 'Matriz inversa por adjuntos: comprueba con el determinante si existe, calcula la matriz adjunta, transponla y divide entre |A|.', pdfUrl: '/matrices-09-matriz-inversa-adjuntos.pdf', pdfTitle: 'Matriz inversa por adjuntos', pdfDesc: 'Verifica la existencia de matriz inversa mediante el determinante y calcúlala paso a paso con la matriz adjunta traspuesta en 18 ejercicios con soluciones.', pdfInfo: 'Ejercicios + soluciones' },

  // Integrales y Derivadas
  { id: 'uekp1d0rMBE', date: '2024-02-06', title: '📈 Derivadas vs Integrales 🧠 ¿Qué relación tienen? Aprende las propiedades básicas ✍️', category: 'integrales', categoryLabel: 'Integrales y Derivadas', level: '2º Bachillerato', desc: 'Comprende la integral indefinida como operación inversa de la derivada, la constante C y la linealidad.', pdfUrl: '/integrales-01-integrales-concepto-propiedades.pdf', pdfTitle: 'Integrales indefinidas: concepto y propiedades', pdfDesc: 'Calcula primitivas básicas aplicando la definición de integral indefinida como inversa de la derivada y las propiedades de linealidad en 18 ejercicios con soluciones.', pdfInfo: 'Ejercicios + soluciones' },
  { id: 'C3Hm_GAjmS8', date: '2024-02-06', title: '📘 Aprende INTEGRALES TIPO POTENCIA ✍️ Reglas y Ejemplos Paso a Paso 🔥', category: 'integrales', categoryLabel: 'Integrales y Derivadas', level: '2º Bachillerato', desc: 'Integrales inmediatas de tipo potencia: constantes, potencias xⁿ y funciones elevadas a un exponente acompañadas de su derivada.', pdfUrl: '/integrales-02-integrales-tipo-potencia.pdf', pdfTitle: 'Integrales inmediatas de tipo potencia', pdfDesc: 'Resuelve integrales inmediatas de constantes, potencias xⁿ, raíces y funciones elevadas a un exponente ajustando su derivada en 18 ejercicios con soluciones.', pdfInfo: 'Ejercicios + soluciones' },
  { id: 'oU2qPG1h0d8', date: '2024-02-06', title: '📘 Aprende a integrar 1/X ✍️ Integrales LOGARÍTMICAS paso a paso 🧠 Con regla de la cadena', category: 'integrales', categoryLabel: 'Integrales y Derivadas', level: '2º Bachillerato', desc: 'Integrales inmediatas logarítmicas: integra 1/x y f\'(x)/f(x) con el logaritmo neperiano en valor absoluto.', pdfUrl: '/integrales-03-integrales-logaritmicas.pdf', pdfTitle: 'Integrales inmediatas logarítmicas', pdfDesc: 'Calcula integrales inmediatas de tipo logarítmico f′(x)/f(x) ajustando constantes multiplicativas en 18 ejercicios progresivos con soluciones.', pdfInfo: 'Ejercicios + soluciones' },
  { id: 'iYjqSIr6mIA', date: '2024-02-06', title: '🚀 Aprende INTEGRALES EXPONENCIALES ✍️ Integral de eˣ y aˣ con ejemplos y ejercicios paso a paso', category: 'integrales', categoryLabel: 'Integrales y Derivadas', level: '2º Bachillerato', desc: 'Resuelve integrales inmediatas de base e y base a ajustando constantes para completar la derivada del exponente.', pdfUrl: '/integrales-04-integrales-exponenciales.pdf', pdfTitle: 'Integrales inmediatas exponenciales', pdfDesc: 'Resuelve integrales inmediatas exponenciales de base e y base a ajustando la derivada del exponente mediante 18 ejercicios graduales con soluciones.', pdfInfo: 'Ejercicios + soluciones' },
  { id: 'AFcxIw3hwls', date: '2024-02-06', title: '📘 Aprende a integrar SENOS y COSENOS ✍️ Ejercicios paso a paso para NOOBS 🚀', category: 'integrales', categoryLabel: 'Integrales y Derivadas', level: '2º Bachillerato', desc: 'Domina las integrales inmediatas trigonométricas de seno y coseno con funciones compuestas.', pdfUrl: '/integrales-05-integrales-seno-coseno.pdf', pdfTitle: 'Integrales inmediatas de seno y coseno', pdfDesc: 'Practica integrales inmediatas trigonométricas de seno y coseno con funciones compuestas ajustando constantes en 18 ejercicios con soluciones.', pdfInfo: 'Ejercicios + soluciones' },
  { id: 'ujh3Nr1kY18', date: '2024-02-06', title: '🧠 Aprende Integrales tipo TANGENTE y COTANGENTE ✅ Paso a paso y con ejercicios 🎯', category: 'integrales', categoryLabel: 'Integrales y Derivadas', level: '2º Bachillerato', desc: 'Aplica las equivalencias trigonométricas de secante, cosecante, tangente y cotangente al cuadrado.', pdfUrl: '/integrales-06-integrales-tangente-cotangente.pdf', pdfTitle: 'Integrales de tangente y cotangente', pdfDesc: 'Resuelve integrales trigonométricas de tangente, cotangente, secante al cuadrado y cosecante al cuadrado mediante identidades en 18 ejercicios con soluciones.', pdfInfo: 'Ejercicios + soluciones' },
  { id: 'ojgRDVgBQpA', date: '2024-02-19', title: '🧠 Aprende Integrales de Arcoseno y Arcocoseno ✍️ Con Ejemplos y Ejercicios ¡PASO A PASO!', category: 'integrales', categoryLabel: 'Integrales y Derivadas', level: '2º Bachillerato', desc: 'Identifica integrales inmediatas con raíz cuadrada en el denominador y ajusta la derivada del interior.', pdfUrl: '/integrales-07-integrales-arcoseno-arcocoseno.pdf', pdfTitle: 'Integrales inmediatas de arcoseno y arcocoseno', pdfDesc: 'Identifica y resuelve integrales inmediatas de tipo arcoseno y arcocoseno completando constantes bajo la raíz cuadrada en 18 ejercicios con soluciones.', pdfInfo: 'Ejercicios + soluciones' },
  { id: 'cBcNqaGrZEA', date: '2024-02-19', title: 'Aprende la INTEGRAL de ARCOTANGENTE paso a paso', category: 'integrales', categoryLabel: 'Integrales y Derivadas', level: '2º Bachillerato', desc: 'Integrales inmediatas de arcotangente: reconoce el tipo f\'(x)/(1 + f(x)²) y ajusta constantes para obtener el arcotangente.', pdfUrl: '/integrales-08-integrales-arcotangente.pdf', pdfTitle: 'Integrales inmediatas de arcotangente', pdfDesc: 'Calcula integrales inmediatas de tipo arcotangente f′(x)/(1 + f(x)²) ajustando constantes y factorizando denominadores en 18 ejercicios con soluciones.', pdfInfo: 'Ejercicios + soluciones' },
  { id: 'jEmkJ06oqes', date: '2024-02-20', title: '🧠 Casos Especiales de ARCOTANGENTE 📐 Cómo Resolver Integrales Paso a Paso ✍️💡', category: 'integrales', categoryLabel: 'Integrales y Derivadas', level: '2º Bachillerato', desc: 'Integrales tipo arcotangente completando cuadrados: casos especiales con denominador irreducible, ajustando constantes paso a paso.', pdfUrl: '/integrales-09-integrales-arcotangente-completar-cuadrados.pdf', pdfTitle: 'Integrales tipo arcotangente completando cuadrados', pdfDesc: 'Transforma denominadores cuadráticos irreducibles completando cuadrados para resolver integrales tipo arcotangente en 18 ejercicios con soluciones.', pdfInfo: 'Ejercicios + soluciones' },
  { id: 'WFUaZCSWgQw', date: '2024-02-25', title: 'Integral tipo Logaritmo Neperiano + Arcotangente', category: 'integrales', categoryLabel: 'Integrales y Derivadas', level: '2º Bachillerato', desc: 'Descompón integrales racionales con denominador irreducible en una parte logarítmica y otra arcotangente.', pdfUrl: '/integrales-10-integrales-logaritmo-mas-arcotangente.pdf', pdfTitle: 'Integrales tipo logaritmo neperiano más arcotangente', pdfDesc: 'Descompón integrales racionales con denominador de grado 2 irreducible en una suma de integral logarítmica y arcotangente en 18 ejercicios con soluciones.', pdfInfo: 'Ejercicios + soluciones' },
  { id: '9rqFbSAFxik', date: '2024-02-21', title: 'Método de SUSTITUCIÓN para INTEGRALES con raíces', category: 'integrales', categoryLabel: 'Integrales y Derivadas', level: '2º Bachillerato', desc: 'Aplica cambios de variable adecuados para eliminar radicales, integrar con facilidad y deshacer el cambio.', pdfUrl: '/integrales-11-integrales-sustitucion-raices.pdf', pdfTitle: 'Integración por sustitución con raíces', pdfDesc: 'Resuelve integrales con radicales aplicando cambios de variable adecuados para eliminar las raíces y deshaciendo el cambio en 18 ejercicios con soluciones.', pdfInfo: 'Ejercicios + soluciones' },
  { id: 'CGjsNbeDmNg', date: '2024-03-06', title: 'Aprende INTEGRACIÓN por PARTES (Regla ALPES)', category: 'integrales', categoryLabel: 'Integrales y Derivadas', level: '2º Bachillerato', desc: 'Elige u y dv con la regla ALPES y aplica la fórmula ∫u·dv = u·v - ∫v·du paso a paso.', pdfUrl: '/integrales-12-integracion-por-partes-alpes.pdf', pdfTitle: 'Integración por partes (regla ALPES)', pdfDesc: 'Aplica la fórmula de integración por partes seleccionando u y dv según la regla ALPES (incluyendo integrales cíclicas) en 18 ejercicios con soluciones.', pdfInfo: 'Ejercicios + soluciones' },
  { id: 'GyO3gkmdSgo', date: '2024-04-01', title: 'Aprende el MÉTODO de FRACCIONES SIMPLES paso a paso', category: 'integrales', categoryLabel: 'Integrales y Derivadas', level: '2º Bachillerato', desc: 'Integración de funciones racionales por fracciones simples (integrales racionales): factoriza el denominador, descompón la fracción e integra cada sumando.', pdfUrl: '/integrales-13-integrales-fracciones-simples.pdf', pdfTitle: 'Integración de funciones racionales por fracciones simples', pdfDesc: 'Factoriza denominadores y descompón funciones racionales en fracciones simples (raíces reales simples y múltiples) para integrarlas en 18 ejercicios con soluciones.', pdfInfo: 'Ejercicios + soluciones' },
];

export const FEATURED_IDS = [
  'Es3P-R4V_MQ', // Método de reducción
  'rKDo7OQE3R4', // Regla de Ruffini
  'vdbre01j-Zo', // Ecuaciones de segundo grado
  'QAg9k30iQc0', // Límites para principiantes
  'CGjsNbeDmNg', // Integración por partes
  '2yqMeM-CXic', // Matriz inversa
];

export const EXTRA_WORKSHEETS = [
  {
    title: 'Ecuaciones exponenciales',
    level: '4º ESO',
    category: 'ecuaciones',
    desc: 'Resuelve ecuaciones exponenciales igualando bases por factorización prima, sacando factor común y aplicando el cambio de variable t = aˣ en 18 ejercicios con soluciones.',
    info: 'Ficha PDF · Ejercicios + soluciones',
    pdfUrl: '/ecuaciones-16-ecuaciones-exponenciales.pdf',
    date: '2026-11-01',
  },
  {
    title: 'Ecuaciones logarítmicas',
    level: '4º ESO',
    category: 'ecuaciones',
    desc: 'Resuelve ecuaciones logarítmicas aplicando la definición y propiedades de los logaritmos y comprobando la validez en el argumento en 18 ejercicios con soluciones.',
    info: 'Ficha PDF · Ejercicios + soluciones',
    pdfUrl: '/ecuaciones-17-ecuaciones-logaritmicas.pdf',
    date: '2026-11-01',
  },
  {
    title: 'Repaso general de ecuaciones',
    level: '4º ESO',
    category: 'ecuaciones',
    desc: 'Repasa de forma combinada ecuaciones de 1.º y 2.º grado, bicuadradas, racionales e irracionales verificando la validez de sus soluciones en 18 ejercicios.',
    info: 'Ficha PDF · Ejercicios + soluciones',
    pdfUrl: '/ecuaciones-18-repaso-general-ecuaciones.pdf',
    date: '2026-11-01',
  },
  {
    title: 'Sistemas lineales: sustitución, igualación y reducción',
    level: '4º ESO',
    category: 'ecuaciones',
    desc: 'Domina los tres métodos algebraicos para resolver sistemas de dos ecuaciones con dos incógnitas en 18 ejercicios progresivos con soluciones.',
    info: 'Ficha PDF · Ejercicios + soluciones',
    pdfUrl: '/ecuaciones-19-repaso-sistemas-ecuaciones-lineales.pdf',
    date: '2026-12-03',
  },
  {
    title: 'Sistemas de ecuaciones no lineales',
    level: '4º ESO',
    category: 'ecuaciones',
    desc: 'Resuelve sistemas no lineales con potencias, exponenciales y logaritmos aplicando sustitución, reducción, cambios de variable y comprobación en 18 ejercicios con soluciones.',
    info: 'Ficha PDF · Ejercicios + soluciones',
    pdfUrl: '/ecuaciones-20-sistemas-ecuaciones-no-lineales.pdf',
    date: '2026-12-03',
  },
  {
    title: 'Suma, resta, multiplicación y división de fracciones',
    level: '2º ESO',
    category: 'aritmetica',
    desc: 'Practica sumas, restas, multiplicaciones, divisiones y operaciones combinadas con fracciones, paréntesis y corchetes mediante 18 ejercicios graduales con soluciones.',
    info: 'Ficha PDF · Ejercicios + soluciones',
    pdfUrl: '/aritmetica-01-operaciones-con-fracciones.pdf',
  },
  {
    title: 'Operaciones combinadas con fracciones',
    level: '2º ESO',
    category: 'aritmetica',
    desc: 'Practica la jerarquía de operaciones con fracciones, paréntesis, corchetes, potencias y raíces cuadradas exactas obteniendo resultados simplificados en 18 ejercicios con soluciones.',
    info: 'Ficha PDF · Ejercicios + soluciones',
    pdfUrl: '/aritmetica-02-operaciones-combinadas-fracciones.pdf',
    date: '2026-12-03',
  },
  // 1º ESO, tanda 1 (Nº 83-107 del Excel; las de ecuaciones van en sus vídeos)
  {
    title: 'Sumas y restas de números enteros',
    level: '1º ESO',
    category: 'aritmetica',
    desc: 'Practica sumas y restas de números enteros, con y sin paréntesis, con resultados positivos y negativos, en 18 ejercicios con soluciones.',
    info: 'Ficha PDF · Ejercicios + soluciones',
    pdfUrl: '/aritmetica-03-sumas-restas-enteros.pdf',
    date: '2026-12-11',
  },
  {
    title: 'Multiplicaciones y divisiones de números enteros',
    level: '1º ESO',
    category: 'aritmetica',
    desc: 'Practica multiplicaciones y divisiones de números enteros con la regla de los signos, solas, seguidas y mezcladas en orden, en 18 ejercicios con soluciones.',
    info: 'Ficha PDF · Ejercicios + soluciones',
    pdfUrl: '/aritmetica-04-multiplicaciones-divisiones-enteros.pdf',
    date: '2026-12-11',
  },
  {
    title: 'Operaciones combinadas con números enteros',
    level: '1º ESO',
    category: 'aritmetica',
    desc: 'Practica la jerarquía de operaciones con números enteros: sumas, restas, multiplicaciones y divisiones, con paréntesis y corchetes, en 18 ejercicios con soluciones.',
    info: 'Ficha PDF · Ejercicios + soluciones',
    pdfUrl: '/aritmetica-05-operaciones-combinadas-enteros.pdf',
    date: '2026-12-11',
  },
  {
    title: 'Problemas con números enteros',
    level: '1º ESO',
    category: 'aritmetica',
    desc: 'Resuelve problemas de temperaturas, alturas, saldos, ascensores y fechas traduciendo cada dato a un número entero, en 18 ejercicios con soluciones.',
    info: 'Ficha PDF · Ejercicios + soluciones',
    pdfUrl: '/aritmetica-06-problemas-enteros.pdf',
    date: '2026-12-11',
  },
  {
    title: 'Múltiplos y divisores',
    level: '1º ESO',
    category: 'aritmetica',
    desc: 'Calcula múltiplos de un número, halla todos sus divisores con divisiones por parejas y comprueba si un número es múltiplo o divisor de otro, en 18 ejercicios con soluciones.',
    info: 'Ficha PDF · Ejercicios + soluciones',
    pdfUrl: '/aritmetica-07-multiplos-divisores.pdf',
    date: '2026-12-11',
  },
  {
    title: 'Criterios de divisibilidad y números primos',
    level: '1º ESO',
    category: 'aritmetica',
    desc: 'Usa los criterios de divisibilidad del 2, 3, 5, 10 y 11 sin hacer la división y averigua si un número es primo o compuesto, en 18 ejercicios con soluciones.',
    info: 'Ficha PDF · Ejercicios + soluciones',
    pdfUrl: '/aritmetica-08-criterios-divisibilidad-primos.pdf',
    date: '2026-12-11',
  },
  {
    title: 'Descomposición en factores primos',
    level: '1º ESO',
    category: 'aritmetica',
    desc: 'Descompón números en factores primos con la división en columna, usando los criterios de divisibilidad, y escribe el resultado con potencias, en 18 ejercicios con soluciones.',
    info: 'Ficha PDF · Ejercicios + soluciones',
    pdfUrl: '/aritmetica-09-factores-primos.pdf',
    date: '2026-12-11',
  },
  {
    title: 'Mínimo común múltiplo',
    level: '1º ESO',
    category: 'aritmetica',
    desc: 'Calcula el mínimo común múltiplo de dos, tres, cuatro y cinco números con la descomposición en factores primos, en 18 ejercicios con soluciones.',
    info: 'Ficha PDF · Ejercicios + soluciones',
    pdfUrl: '/aritmetica-10-minimo-comun-multiplo.pdf',
    date: '2026-12-11',
  },
  {
    title: 'Máximo común divisor',
    level: '1º ESO',
    category: 'aritmetica',
    desc: 'Calcula el máximo común divisor de dos, tres, cuatro y cinco números con la descomposición en factores primos, en 18 ejercicios con soluciones.',
    info: 'Ficha PDF · Ejercicios + soluciones',
    pdfUrl: '/aritmetica-11-maximo-comun-divisor.pdf',
    date: '2026-12-11',
  },
  {
    title: 'Problemas de mcm y mcd',
    level: '1º ESO',
    category: 'aritmetica',
    desc: 'Decide si cada problema es de mínimo común múltiplo o de máximo común divisor y resuélvelo con la descomposición en factores primos, en 18 ejercicios con soluciones.',
    info: 'Ficha PDF · Ejercicios + soluciones',
    pdfUrl: '/aritmetica-12-problemas-mcm-mcd.pdf',
    date: '2026-12-11',
  },
  {
    title: 'Potencias de base natural',
    level: '1º ESO',
    category: 'aritmetica',
    desc: 'Escribe productos como potencias, calcula potencias multiplicando paso a paso y descompón números con potencias de 10, en 18 ejercicios con soluciones.',
    info: 'Ficha PDF · Ejercicios + soluciones',
    pdfUrl: '/aritmetica-13-potencias-base-natural.pdf',
    date: '2026-12-11',
  },
  {
    title: 'Propiedades de las potencias',
    level: '1º ESO',
    category: 'aritmetica',
    desc: 'Expresa como una sola potencia productos, cocientes y potencias de potencias, con paréntesis y corchetes, indicando la propiedad de cada paso, en 18 ejercicios con soluciones.',
    info: 'Ficha PDF · Ejercicios + soluciones',
    pdfUrl: '/aritmetica-14-propiedades-potencias.pdf',
    date: '2026-12-11',
  },
  {
    title: 'Raíz cuadrada',
    level: '1º ESO',
    category: 'aritmetica',
    desc: 'Calcula raíces cuadradas exactas, de memoria y por tanteo, y raíces enteras con su resto, en 18 ejercicios con soluciones.',
    info: 'Ficha PDF · Ejercicios + soluciones',
    pdfUrl: '/aritmetica-15-raiz-cuadrada.pdf',
    date: '2026-12-11',
  },
  {
    title: 'Potencias de base negativa y propiedades',
    level: '1º ESO',
    category: 'aritmetica',
    desc: 'Calcula potencias de base negativa con la regla de los signos, distingue (−2)⁴ de −2⁴ y aplica las propiedades con paréntesis y corchetes, en 18 ejercicios con soluciones.',
    info: 'Ficha PDF · Ejercicios + soluciones',
    pdfUrl: '/aritmetica-16-potencias-base-negativa.pdf',
    date: '2026-12-11',
  },
  {
    title: 'Razón, proporción y magnitudes proporcionales',
    level: '1º/2º ESO',
    category: 'aritmetica',
    desc: 'Escribe razones, comprueba proporciones, halla el término desconocido y la constante, y reconoce si dos magnitudes son directa o inversamente proporcionales, en 18 ejercicios con soluciones.',
    info: 'Ficha PDF · Ejercicios + soluciones',
    pdfUrl: '/aritmetica-17-razon-proporcion-magnitudes.pdf',
    date: '2026-12-13',
  },
  {
    title: 'Proporcionalidad directa',
    level: '1º/2º ESO',
    category: 'aritmetica',
    desc: 'Completa tablas de proporcionalidad directa y halla la constante, resuelve problemas por reducción a la unidad y con la regla de tres directa, en 18 ejercicios con soluciones.',
    info: 'Ficha PDF · Ejercicios + soluciones',
    pdfUrl: '/aritmetica-18-proporcionalidad-directa.pdf',
    date: '2026-12-13',
  },
  {
    title: 'Proporcionalidad inversa',
    level: '1º/2º ESO',
    category: 'aritmetica',
    desc: 'Completa tablas de proporcionalidad inversa y halla la constante, resuelve problemas por reducción a la unidad y con la regla de tres inversa, en 18 ejercicios con soluciones.',
    info: 'Ficha PDF · Ejercicios + soluciones',
    pdfUrl: '/aritmetica-19-proporcionalidad-inversa.pdf',
    date: '2026-12-13',
  },
  {
    title: 'Problemas de proporcionalidad (directa e inversa)',
    level: '1º/2º ESO',
    category: 'aritmetica',
    desc: 'Decide si cada situación es de proporcionalidad directa, inversa o ninguna, y resuelve problemas mezclados con la regla de tres directa o inversa, en 18 ejercicios con soluciones.',
    info: 'Ficha PDF · Ejercicios + soluciones',
    pdfUrl: '/aritmetica-20-problemas-proporcionalidad.pdf',
    date: '2026-12-11',
  },
  {
    title: 'Calcular porcentajes',
    level: '1º ESO',
    category: 'aritmetica',
    desc: 'Calcula el porcentaje de una cantidad y, al revés, la cantidad o el porcentaje que faltan, en 18 ejercicios con soluciones.',
    info: 'Ficha PDF · Ejercicios + soluciones',
    pdfUrl: '/aritmetica-21-calcular-porcentajes.pdf',
    date: '2026-12-11',
  },
  {
    title: 'Problemas de porcentajes',
    level: '1º ESO',
    category: 'aritmetica',
    desc: 'Resuelve problemas de descuentos, IVA y de la vida diaria: el porcentaje de una cantidad, la cantidad que falta y el porcentaje que falta, en 18 ejercicios con soluciones.',
    info: 'Ficha PDF · Ejercicios + soluciones',
    pdfUrl: '/aritmetica-22-problemas-porcentajes.pdf',
    date: '2026-12-11',
  },
  {
    title: 'Significado de las fracciones y fracciones equivalentes',
    level: '1º ESO',
    category: 'aritmetica',
    desc: 'Pasa del dibujo a la fracción y al revés, escribe decimales exactos como fracción y obtén fracciones equivalentes amplificando y simplificando, en 18 ejercicios con soluciones.',
    info: 'Ficha PDF · Ejercicios + soluciones',
    pdfUrl: '/aritmetica-23-significado-fracciones-equivalentes.pdf',
    date: '2026-12-11',
  },
  {
    title: 'Reducir a común denominador y comparar fracciones',
    level: '1º ESO',
    category: 'aritmetica',
    desc: 'Reduce fracciones a común denominador con el m.c.m., compáralas y ordénalas de menor a mayor, también con números enteros, en 18 ejercicios con soluciones.',
    info: 'Ficha PDF · Ejercicios + soluciones',
    pdfUrl: '/aritmetica-24-comun-denominador-comparar-fracciones.pdf',
    date: '2026-12-11',
  },
  {
    title: 'Suma y resta de fracciones',
    level: '1º ESO',
    category: 'aritmetica',
    desc: 'Suma y resta fracciones con el mismo y con distinto denominador, con números enteros y con negativos, en 18 ejercicios con soluciones.',
    info: 'Ficha PDF · Ejercicios + soluciones',
    pdfUrl: '/aritmetica-25-suma-resta-fracciones.pdf',
    date: '2026-12-13',
  },
  {
    title: 'Multiplicación y división de fracciones',
    level: '1º ESO',
    category: 'aritmetica',
    desc: 'Multiplica fracciones en línea, divídelas en cruz y simplifica, también con enteros, con signos y con varias operaciones, en 18 ejercicios con soluciones.',
    info: 'Ficha PDF · Ejercicios + soluciones',
    pdfUrl: '/aritmetica-26-multiplicacion-division-fracciones.pdf',
    date: '2026-12-13',
  },
  {
    title: 'Operaciones combinadas con fracciones',
    level: '1º ESO',
    category: 'aritmetica',
    desc: 'Combina sumas, restas, multiplicaciones y divisiones de fracciones con paréntesis y corchetes, en el orden correcto, en 18 ejercicios con soluciones.',
    info: 'Ficha PDF · Ejercicios + soluciones',
    pdfUrl: '/aritmetica-27-operaciones-combinadas-fracciones.pdf',
    date: '2026-12-13',
  },
  {
    title: 'Áreas y perímetros de figuras planas',
    level: '1º ESO',
    category: 'geometria',
    desc: 'Calcula el perímetro y el área de polígonos y del círculo, halla una medida a partir de ellos y resuelve problemas, en 18 ejercicios con soluciones.',
    info: 'Ficha PDF · Ejercicios + soluciones',
    pdfUrl: '/geometria-11-areas-perimetros-figuras-planas.pdf',
    date: '2026-12-13',
  },
  {
    title: 'Estadística: tablas de frecuencias y parámetros',
    level: '1º ESO',
    category: 'estadistica',
    desc: 'Haz tablas de frecuencias y calcula la media, la mediana, la moda y el rango, y razona con ellos, en 18 ejercicios con soluciones.',
    info: 'Ficha PDF · Ejercicios + soluciones',
    pdfUrl: '/estadistica-01-tablas-frecuencias-parametros.pdf',
    date: '2026-12-13',
  },
  {
    title: 'Potencias y raíces: propiedades',
    level: '2º ESO',
    category: 'aritmetica',
    desc: 'Calcula potencias y raíces de fracciones y aplica las propiedades de las potencias con enteros y fracciones, buscando la misma base, en 18 ejercicios con soluciones.',
    info: 'Ficha PDF · Ejercicios + soluciones',
    pdfUrl: '/aritmetica-28-potencias-raices-propiedades.pdf',
    date: '2026-12-13',
  },
  {
    title: 'Regla de tres compuesta',
    level: '2º ESO',
    category: 'aritmetica',
    desc: 'Plantea el esquema con tres o más magnitudes, decide si cada una es directa o inversa y resuelve problemas de regla de tres compuesta, en 18 ejercicios con soluciones.',
    info: 'Ficha PDF · Ejercicios + soluciones',
    pdfUrl: '/aritmetica-29-regla-de-tres-compuesta.pdf',
    date: '2026-12-13',
  },
  {
    title: 'Repartos proporcionales',
    level: '2º ESO',
    category: 'aritmetica',
    desc: 'Reparte cantidades de forma directa e inversamente proporcional, decide qué tipo de reparto es y resuelve problemas en los que se conoce una parte, en 18 ejercicios con soluciones.',
    info: 'Ficha PDF · Ejercicios + soluciones',
    pdfUrl: '/aritmetica-30-repartos-proporcionales.pdf',
    date: '2026-12-13',
  },
  {
    title: 'Porcentajes: aumentos, descuentos y encadenados',
    level: '2º ESO',
    category: 'aritmetica',
    desc: 'Calcula aumentos y descuentos con una regla de tres directa, halla el precio de antes o el porcentaje que ha cambiado y encadena varios porcentajes, en 18 ejercicios con soluciones.',
    info: 'Ficha PDF · Ejercicios + soluciones',
    pdfUrl: '/aritmetica-31-porcentajes-aumentos-descuentos-encadenados.pdf',
    date: '2026-12-13',
  },
  {
    title: 'Problemas de sistemas de ecuaciones',
    level: '2º ESO',
    category: 'ecuaciones',
    desc: 'Plantea un sistema de dos ecuaciones con dos incógnitas a partir del enunciado y resuélvelo por el método más cómodo: números, edades, monedas, precios y mezclas, en 18 ejercicios con soluciones.',
    info: 'Ficha PDF · Ejercicios + soluciones',
    pdfUrl: '/ecuaciones-28-problemas-sistemas-ecuaciones.pdf',
    date: '2026-12-13',
  },
  {
    title: 'Teorema de Pitágoras y aplicaciones',
    level: '2º ESO',
    category: 'geometria',
    desc: 'Halla la hipotenusa o un cateto con el teorema de Pitágoras, comprueba si un triángulo es rectángulo y resuelve problemas reales con escaleras, pantallas y diagonales, en 18 ejercicios con soluciones.',
    info: 'Ficha PDF · Ejercicios + soluciones',
    pdfUrl: '/geometria-12-teorema-pitagoras-aplicaciones.pdf',
    date: '2026-12-13',
  },
  {
    title: 'Concepto de función',
    level: '2º ESO',
    category: 'funciones',
    desc: 'Pasa de la ecuación a la tabla y a la gráfica, decide si una relación es una función y estudia dónde crece y dónde decrece, en 18 ejercicios con soluciones.',
    info: 'Ficha PDF · Ejercicios + soluciones',
    pdfUrl: '/funciones-10-concepto-de-funcion.pdf',
    date: '2026-12-13',
  },
  {
    title: 'Proporcionalidad directa y pendiente',
    level: '2º ESO',
    category: 'funciones',
    desc: 'Reconoce la función de proporcionalidad directa y = mx, calcula su pendiente, represéntala y úsala en problemas, en 18 ejercicios con soluciones.',
    info: 'Ficha PDF · Ejercicios + soluciones',
    pdfUrl: '/funciones-11-proporcionalidad-directa-pendiente.pdf',
    date: '2026-12-13',
  },
];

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

// Los títulos de YouTube llevan emojis, hashtags y MAYÚSCULAS para llamar la atención.
// Una ficha necesita un título claro: usa siempre `pdfTitle`. Si algún día falta,
// como último recurso se usa el del vídeo pero limpiado de emojis y #hashtags.
function cleanTitle(title = '') {
  return title
    .replace(/[\p{Extended_Pictographic}\u200d\ufe0f]/gu, '')
    .replace(/#\w+/g, '')
    .replace(/\s*[|\[\]]+\s*/g, ' ')
    .replace(/\s{2,}/g, ' ')
    .trim();
}

// "Ficha PDF · Ejercicios + soluciones" → "Ejercicios + soluciones"
const cleanInfo = (info = '') => info.replace(/^Ficha PDF\s*·\s*/i, '');

// Convierte un PDF de un vídeo (el principal o uno de otherPdfs) en una "ficha".
function makeWorksheet(v, pdf, isMain) {
  if (!pdf.pdfTitle && import.meta.env?.DEV) {
    console.warn(`[fichas] A la ficha ${pdf.pdfUrl} (vídeo ${v.id}) le falta pdfTitle`);
  }
  const level = pdf.pdfLevel || v.level;
  return {
    key: `v-${v.id}-${pdf.pdfUrl}`,
    title: pdf.pdfTitle || (isMain ? cleanTitle(v.title) : `${cleanTitle(v.title)} (${level})`),
    level,
    category: v.category,
    categoryLabel: v.categoryLabel,
    desc: pdf.pdfDesc || '',
    info: cleanInfo(pdf.pdfInfo),
    pdfUrl: pdf.pdfUrl,
    date: v.date,
    isMain,
    video: v,
  };
}

// Todas las fichas de un vídeo: la principal primero y después las de otros cursos.
export function getVideoWorksheets(v) {
  if (!v.pdfUrl) return [];
  return [
    makeWorksheet(v, v, true),
    ...(v.otherPdfs || []).map((pdf) => makeWorksheet(v, pdf, false)),
  ];
}

const fromVideos = VIDEO_DATABASE.flatMap(getVideoWorksheets);

const extras = EXTRA_WORKSHEETS.map((w) => ({
  ...w,
  key: `x-${w.pdfUrl}`,
  info: cleanInfo(w.info),
  categoryLabel: CATEGORIES.find((c) => c.id === w.category)?.label ?? '',
  isMain: true,
  video: null,
}));

// Las fichas de un mismo vídeo quedan juntas (comparten fecha y el orden es estable).
export const WORKSHEETS = sortByRecency([...fromVideos, ...extras]);
