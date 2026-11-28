// ─────────────────────────────────────────────────────────────────────────────
// BASE DE DATOS DE VÍDEOS Y FICHAS (Sincronizada con Catálogo v3: 75 vídeos + 4 fichas)
// ─────────────────────────────────────────────────────────────────────────────

export const CATEGORIES = [
  { id: 'aritmetica', label: 'Aritmética y Números' },
  { id: 'polinomios', label: 'Polinomios y Álgebra' },
  { id: 'algebra', label: 'Ecuaciones y Sistemas' },
  { id: 'sucesiones', label: 'Sucesiones y Progresiones' },
  { id: 'funciones', label: 'Funciones y Límites' },
  { id: 'geometria', label: 'Geometría y Vectores' },
  { id: 'matrices', label: 'Matrices y Determinantes' },
  { id: 'integrales', label: 'Integrales y Derivadas' },
];

export const VIDEO_DATABASE = [
  // Polinomios y Álgebra
  { id: 'Vl18iwWiDy0', title: '📘 Aprende LENGUAJE ALGEBRAICO desde CERO ✍️ Expresiones básicas con letras y números 🔢', category: 'polinomios', categoryLabel: 'Polinomios y Álgebra', level: '1º/2º ESO', desc: 'Traduce enunciados cotidianos a expresiones algebraicas: dobles, mitades, pares, impares, consecutivos y edades.', pdfUrl: '/polinomios-01-lenguaje-algebraico.pdf', pdfTitle: 'Lenguaje algebraico', pdfInfo: 'Ejercicios + soluciones' },
  { id: 'hSomd-VlEw0', title: '📘 ¿Qué es el VALOR NUMÉRICO? Aprende con 4 ejemplos paso a paso ✍️🔢', category: 'polinomios', categoryLabel: 'Polinomios y Álgebra', level: '1º/2º ESO', desc: 'Sustituye el valor de la incógnita en expresiones algebraicas con potencias, paréntesis y fracciones.', pdfUrl: '/polinomios-02-valor-numerico.pdf', pdfTitle: 'Valor numérico de expresiones algebraicas', pdfInfo: 'Ejercicios + soluciones' },
  { id: 'kbBrVff8_QM', title: '🔍✨ ¡Domina los MONOMIOS en minutos! Coeficiente, Parte Literal y Grado explicados fácil 📚', category: 'polinomios', categoryLabel: 'Polinomios y Álgebra', level: '1º/2º ESO', desc: 'Identifica coeficiente, parte literal y grado de un monomio, y aprende a sumar, restar, multiplicar y dividirlos.', pdfUrl: '/polinomios-03-monomios-operaciones.pdf', pdfTitle: 'Monomios: concepto y operaciones', pdfInfo: 'Ejercicios + soluciones' },
  { id: 'W_l-vQRMDJc', title: 'Suma y Resta de Polinomios (Ejemplos paso a paso)', category: 'polinomios', categoryLabel: 'Polinomios y Álgebra', level: '2º/3º ESO', desc: 'Ordena polinomios y agrupa términos semejantes vigilando los cambios de signo en la resta.', pdfUrl: '/polinomios-04-suma-resta-polinomios.pdf', pdfTitle: 'Suma y resta de polinomios', pdfInfo: 'Ejercicios + soluciones' },
  { id: 'MHUhz92k1oM', title: '🧠 Aprende a SUMAR, RESTAR y MULTIPLICAR POLINOMIOS ✍️ Paso a paso desde cero 📚', category: 'polinomios', categoryLabel: 'Polinomios y Álgebra', level: '2º/3º ESO', desc: 'Domina las operaciones básicas con polinomios completos e incompletos, multiplicación y reducción final.', pdfUrl: '/polinomios-05-multiplicacion-polinomios.pdf', pdfTitle: 'Suma, resta y multiplicación de polinomios', pdfInfo: 'Ejercicios + soluciones' },
  { id: 'tc7GnqHhPZw', title: 'Cuadrado de una suma, diferencia y suma por diferencia', category: 'polinomios', categoryLabel: 'Polinomios y Álgebra', level: '2º/3º ESO', desc: 'Aplica las tres identidades notables paso a paso sin memorizar a ciegas y evita los fallos típicos.', pdfUrl: '/polinomios-06-identidades-notables.pdf', pdfTitle: 'Identidades notables', pdfInfo: 'Ejercicios + soluciones' },
  { id: 'D1Fp0NyiUfE', title: '🧠 Cómo SACAR FACTOR COMÚN paso a paso ✍️ Factorización de polinomios con ejemplos fáciles ✅', category: 'polinomios', categoryLabel: 'Polinomios y Álgebra', level: '2º/3º ESO', desc: 'Extrae factores numéricos y literales repetidos en todos los monomios para simplificar expresiones algebraicas.', pdfUrl: '/polinomios-07-factor-comun.pdf', pdfTitle: 'Sacar factor común en polinomios', pdfInfo: 'Ejercicios + soluciones' },
  { id: 'rKDo7OQE3R4', title: '📐 Aprende la REGLA DE RUFFINI ✍️ División de Polinomios FÁCIL y Paso a Paso 🧠', category: 'polinomios', categoryLabel: 'Polinomios y Álgebra', level: '3º/4º ESO', desc: 'Divide cualquier polinomio entre binomios (x - a) obteniendo el cociente y el resto de forma rápida.', pdfUrl: '/polinomios-08-regla-de-ruffini.pdf', pdfTitle: 'Regla de Ruffini y división de polinomios', pdfInfo: 'Ejercicios + soluciones' },
  { id: 'UzduFGyiT1A', title: '🧠 Factoriza POLINOMIOS PASO A PASO ✍️ Ruffini, factor común y ecuación cuadrática 📐', category: 'polinomios', categoryLabel: 'Polinomios y Álgebra', level: '3º/4º ESO', desc: 'Combina factor común, regla de Ruffini y fórmula de segundo grado para descomponer cualquier polinomio.', pdfUrl: '/polinomios-09-factorizacion-polinomios.pdf', pdfTitle: 'Factorización de polinomios', pdfInfo: 'Ejercicios + soluciones' },
  { id: 'g_ct5e6VXQM', title: '¿Qué son las FRACCIONES ALGEBRAICAS? Simplificar y Factorizar', category: 'polinomios', categoryLabel: 'Polinomios y Álgebra', level: '3º/4º ESO', desc: 'Factoriza numerador y denominador mediante identidades notables y Ruffini para simplificar fracciones.', pdfUrl: '/polinomios-10-simplificar-fracciones-algebraicas.pdf', pdfTitle: 'Simplificación de fracciones algebraicas', pdfInfo: 'Ejercicios + soluciones' },
  { id: 'DrXIjEvdQ4A', title: 'Cómo sacar el COMÚN DENOMINADOR de 3 fracciones algebraicas', category: 'polinomios', categoryLabel: 'Polinomios y Álgebra', level: '3º/4º ESO', desc: 'Calcula el mínimo común múltiplo de varios polinomios paso a paso antes de sumar o restar fracciones.', pdfUrl: '/polinomios-11-comun-denominador-fracciones-algebraicas.pdf', pdfTitle: 'Común denominador de fracciones algebraicas', pdfInfo: 'Ejercicios + soluciones' },
  { id: '70ryMnvvz8Q', title: 'Fracciones Algebraicas con DISTINTO DENOMINADOR', category: 'polinomios', categoryLabel: 'Polinomios y Álgebra', level: '3º/4º ESO', desc: 'Suma y resta fracciones algebraicas complejas reduciendo a común denominador y simplificando el resultado.', pdfUrl: '/polinomios-12-suma-resta-fracciones-algebraicas.pdf', pdfTitle: 'Suma y resta de fracciones algebraicas', pdfInfo: 'Ejercicios + soluciones' },
  { id: 'QrZhnRQplcI', title: 'Multiplica y Divide Fracciones Algebraicas', category: 'polinomios', categoryLabel: 'Polinomios y Álgebra', level: '3º/4º ESO', desc: 'Opera productos y cocientes de fracciones algebraicas factorizando antes para tachar factores comunes.', pdfUrl: '/polinomios-13-multiplicar-dividir-fracciones-algebraicas.pdf', pdfTitle: 'Multiplicación y división de fracciones algebraicas', pdfInfo: 'Ejercicios + soluciones' },

  // Ecuaciones y Sistemas
  { id: '1U8-Euhk01g', title: 'Aprende a TACHAR DENOMINADORES en ecuaciones algebraicas', category: 'algebra', categoryLabel: 'Ecuaciones y Sistemas', level: '3º/4º ESO', desc: 'Elimina denominadores multiplicando toda la ecuación por el m.c.m. sin perder ningún signo por el camino.', pdfUrl: '/algebra-01-ecuaciones-fracciones-algebraicas.pdf', pdfTitle: 'Ecuaciones con fracciones algebraicas', pdfInfo: 'Ejercicios + soluciones' },
  { id: '6R1102jn7LI', title: '📘 Ecuaciones con FRACCIONES y PARÉNTESIS ✖️ Paso a paso para NOOBS 🧠💥', category: 'algebra', categoryLabel: 'Ecuaciones y Sistemas', level: '2º/3º ESO', desc: 'Quita paréntesis, calcula el m.c.m. y vigila los signos menos delante de cada fracción.', pdfUrl: '/algebra-02-ecuaciones-primer-grado-parentesis-fracciones.pdf', pdfTitle: 'Ecuaciones de primer grado con paréntesis y fracciones', pdfInfo: 'Ejercicios + soluciones' },
  { id: 'vdbre01j-Zo', title: '🧠 Ecuaciones de Segundo Grado ✍️ Fórmula General + Incompletas EXPLICADAS FÁCIL 💡📐', category: 'algebra', categoryLabel: 'Ecuaciones y Sistemas', level: '2º/3º ESO', desc: 'Resuelve ecuaciones cuadráticas completas con el discriminante y todos los casos de ecuaciones incompletas.', pdfUrl: '/algebra-03-ecuaciones-segundo-grado.pdf', pdfTitle: 'Ecuaciones de segundo grado (completas e incompletas)', pdfInfo: 'Ejercicios + soluciones' },
  { id: 'o5KQYJgooZY', title: '🧓👦 ¿Cuántos años tienen? RESUELVE este problema de EDADES paso a paso 🧠', category: 'algebra', categoryLabel: 'Ecuaciones y Sistemas', level: '2º/3º ESO', desc: 'Organiza pasado, presente y futuro en una tabla para plantear y resolver problemas de edades sin líos.', pdfUrl: '/algebra-04-problemas-edades-ecuaciones.pdf', pdfTitle: 'Problemas de ecuaciones: edades', pdfInfo: 'Ejercicios + soluciones' },
  { id: 'CgHhSmgV5zQ', title: '🍷 El famoso PROBLEMA de las TINAJAS explicado PASO A PASO 🧠💡 | ¡No caigas en la trampa!', category: 'algebra', categoryLabel: 'Ecuaciones y Sistemas', level: '2º/3º ESO', desc: 'Plantea paso a paso el clásico problema de trasvase de litros entre recipientes mediante ecuaciones.', pdfUrl: '/algebra-05-problema-tinajas-ecuaciones.pdf', pdfTitle: 'Problemas de ecuaciones: trasvase de líquidos (tinajas)', pdfInfo: 'Ejercicios + soluciones' },
  { id: 'uWYtNo97U7k', title: '⛽ ¿CUÁNTO CABE en el DEPÓSITO? 🧠 Ecuación con fracciones explicada paso a paso ✍️', category: 'algebra', categoryLabel: 'Ecuaciones y Sistemas', level: '2º/3º ESO', desc: 'Traduce consumos fraccionarios sucesivos a una ecuación de primer grado para hallar la capacidad total.', pdfUrl: '/algebra-06-problemas-depositos-fracciones.pdf', pdfTitle: 'Problemas de ecuaciones con fracciones: depósitos', pdfInfo: 'Ejercicios + soluciones' },
  { id: 'pQbBWldcNE8', title: '🚰 ¿CUÁNTOS LITROS HABÍA EN EL DEPÓSITO? 🧠 Resuelve el problema paso a paso 💧📏', category: 'algebra', categoryLabel: 'Ecuaciones y Sistemas', level: '2º/3º ESO', desc: 'Resuelve problemas de fracciones del resto planteando la ecuación correcta desde el enunciado.', pdfUrl: '/algebra-07-problemas-fracciones-del-resto.pdf', pdfTitle: 'Problemas de ecuaciones: fracciones del resto', pdfInfo: 'Ejercicios + soluciones' },
  { id: 'TWRhZ4Erbzc', title: '✳ Diferencia sistemas de ecuaciones COMPATIBLES e INCOMPATIBLES 🏁 #SCD #SCI #SI', category: 'algebra', categoryLabel: 'Ecuaciones y Sistemas', level: '3º/4º ESO', desc: 'Clasifica sistemas 2x2 en SCD, SCI y SI según la proporcionalidad de sus coeficientes y su representación gráfica.', pdfUrl: '/algebra-08-clasificacion-sistemas-scd-sci-si.pdf', pdfTitle: 'Clasificación de sistemas de ecuaciones (SCD, SCI y SI)', pdfInfo: 'Ejercicios + soluciones' },
  { id: 'kCJBNMH-dk0', title: 'Aprende a RESOLVER un sistema de ecuaciones con el MÉTODO GRÁFICO', category: 'algebra', categoryLabel: 'Ecuaciones y Sistemas', level: '2º/3º ESO', desc: 'Construye tablas de valores, dibuja ambas rectas en el plano y encuentra su punto de intersección.', pdfUrl: '/algebra-09-sistemas-metodo-grafico.pdf', pdfTitle: 'Sistemas de ecuaciones: método gráfico', pdfInfo: 'Ejercicios + soluciones' },
  { id: 'Ez8XBPwnVe4', title: 'Método de SUSTITUCIÓN paso a paso (Sistemas con 2 incógnitas)', category: 'algebra', categoryLabel: 'Ecuaciones y Sistemas', level: '2º/3º ESO', desc: 'Despeja la incógnita más sencilla en una ecuación y sustitúyela en la otra para resolver sistemas 2x2.', pdfUrl: '/algebra-10-sistemas-metodo-sustitucion.pdf', pdfTitle: 'Sistemas de ecuaciones: método de sustitución', pdfInfo: 'Ejercicios + soluciones' },
  { id: 'R-sqTXj5prY', title: 'Método de IGUALACIÓN para Sistemas de Ecuaciones', category: 'algebra', categoryLabel: 'Ecuaciones y Sistemas', level: '2º/3º ESO', desc: 'Despeja la misma incógnita en ambas ecuaciones e iguala las expresiones resultantes paso a paso.', pdfUrl: '/algebra-11-sistemas-metodo-igualacion.pdf', pdfTitle: 'Sistemas de ecuaciones: método de igualación', pdfInfo: 'Ejercicios + soluciones' },
  { id: 'Es3P-R4V_MQ', title: 'Aprende el MÉTODO DE REDUCCIÓN para resolver sistemas de ecuaciones', category: 'algebra', categoryLabel: 'Ecuaciones y Sistemas', level: '2º/3º ESO', desc: 'Iguala coeficientes con signos opuestos y suma ecuaciones para eliminar una incógnita al instante.', pdfUrl: '/algebra-12-sistemas-metodo-reduccion.pdf', pdfTitle: 'Sistemas de ecuaciones: método de reducción', pdfInfo: 'Ejercicios + soluciones' },
  { id: 'HWNA5ZTEFPM', title: 'SISTEMAS de ECUACIONES 2x2 COMPLEJOS', category: 'algebra', categoryLabel: 'Ecuaciones y Sistemas', level: '3º/4º ESO', desc: 'Resuelve sistemas con paréntesis, denominadores e identidades notables reduciéndolos primero a forma general.', pdfUrl: '/algebra-13-sistemas-ecuaciones-complejos.pdf', pdfTitle: 'Sistemas de ecuaciones 2x2 con paréntesis y fracciones', pdfInfo: 'Ejercicios + soluciones' },
  { id: 'LDHTn0H0R90', title: 'Ecuaciones BICUADRADAS Paso a Paso', category: 'algebra', categoryLabel: 'Ecuaciones y Sistemas', level: '3º/4º ESO', desc: 'Aplica el cambio de variable z = x² para resolver ecuaciones de cuarto grado y deshaz el cambio al final.', pdfUrl: '/algebra-14-ecuaciones-bicuadradas.pdf', pdfTitle: 'Ecuaciones bicuadradas', pdfInfo: 'Ejercicios + soluciones' },
  { id: '-a5Zqm0Guzg', title: 'Cómo Resolver ECUACIONES con RAÍCES paso a paso', category: 'algebra', categoryLabel: 'Ecuaciones y Sistemas', level: '3º/4º ESO', desc: 'Aísla el radical, eleva al cuadrado ambos miembros y comprueba siempre las soluciones obtenidas.', pdfUrl: '/algebra-15-ecuaciones-irracionales-raices.pdf', pdfTitle: 'Ecuaciones irracionales (con raíces)', pdfInfo: 'Ejercicios + soluciones' },
  { id: 'XrTXjnmWwBQ', title: '🔍 Aprende INECUACIONES con 1 INCÓGNITA | paso a paso ✍️ | Gráficas, Intervalos y Ejemplos 🎓', category: 'algebra', categoryLabel: 'Ecuaciones y Sistemas', level: '4º ESO / 1º Bach', desc: 'Resuelve inecuaciones de primer y segundo grado expresando la solución en recta real, intervalo y desigualdad.', pdfUrl: '/algebra-16-inecuaciones-una-incognita.pdf', pdfTitle: 'Inecuaciones con una incógnita', pdfInfo: 'Ejercicios + soluciones' },
  { id: 'EbBWnuwRbjQ', title: 'Sistema de INECUACIONES con una incógnita || Resuelve paso a paso', category: 'algebra', categoryLabel: 'Ecuaciones y Sistemas', level: '4º ESO / 1º Bach', desc: 'Resuelve cada inecuación por separado y halla la intersección común sobre la recta real.', pdfUrl: '/algebra-17-sistemas-inecuaciones-una-incognita.pdf', pdfTitle: 'Sistemas de inecuaciones con una incógnita', pdfInfo: 'Ejercicios + soluciones' },
  { id: 'aSmW-gHYpUU', title: '📉 Inecuaciones de Dos Incógnitas ✍️ Resuélvelas y Gráficas Fácil con Ejemplos 🧠📊', category: 'algebra', categoryLabel: 'Ecuaciones y Sistemas', level: '4º ESO / 1º Bach', desc: 'Representa la recta frontera en el plano y determina el semiplano solución mediante un punto de prueba.', pdfUrl: '/algebra-18-inecuaciones-dos-incognitas.pdf', pdfTitle: 'Inecuaciones con dos incógnitas', pdfInfo: 'Ejercicios + soluciones' },

  // Sucesiones y Progresiones
  { id: 'UnhS3NvLpuA', title: '📌 DETERMINAR a1 en una PROGRESIÓN ARITMÉTICA 🔢 Aprende paso a paso con ejemplos ✍️💡', category: 'sucesiones', categoryLabel: 'Sucesiones y Progresiones', level: '3º ESO', desc: 'Identifica una progresión aritmética, calcula su diferencia d y obtén la expresión del término general aₙ.', pdfUrl: '/sucesiones-01-progresiones-aritmeticas-termino-general.pdf', pdfTitle: 'Progresiones aritméticas: término general', pdfInfo: 'Ejercicios + soluciones' },
  { id: '-bj4gqA-kzw', title: '📏 TÉRMINOS EQUIDISTANTES en una progresión ARITMÉTICA 📐 Aprende la propiedad y resuélvelo TODO 🧠', category: 'sucesiones', categoryLabel: 'Sucesiones y Progresiones', level: '3º ESO', desc: 'Aplica la propiedad de la suma de términos equidistantes a los extremos para hallar términos centrales o desconocidos.', pdfUrl: '/sucesiones-02-progresiones-aritmeticas-terminos-equidistantes.pdf', pdfTitle: 'Progresiones aritméticas: términos equidistantes', pdfInfo: 'Ejercicios + soluciones' },
  { id: '7jPsag-ovKg', title: 'Las edades de 4 hermanos están en PROGRESIÓN ARITMÉTICA y suman 32 años 😏 [] SUCESIONES', category: 'sucesiones', categoryLabel: 'Sucesiones y Progresiones', level: '3º ESO', desc: 'Resuelve problemas aplicados de progresiones aritméticas usando el término general y la suma de n términos.', pdfUrl: '/sucesiones-03-problemas-progresiones-aritmeticas.pdf', pdfTitle: 'Problemas de progresiones aritméticas', pdfInfo: 'Ejercicios + soluciones' },

  // Funciones y Límites
  { id: 'YcJDT3Mu2hs', title: '🔍 FUNCIONES Matemáticas para NOOBS | DOMINIO y RANGO explicado con EJEMPLOS 🎯📈', category: 'funciones', categoryLabel: 'Funciones y Límites', level: '4º ESO / 1º Bach', desc: 'Calcula el dominio y recorrido en gráficas, fracciones algebraicas y raíces de índice par.', pdfUrl: '/funciones-01-dominio-y-recorrido-funciones.pdf', pdfTitle: 'Dominio y recorrido de funciones', pdfInfo: 'Ejercicios + soluciones' },
  { id: 'Ql4FhQ9mlgg', title: '📈 FUNCIONES LINEALES para NOOBS ✍️ Gráficas, Pendiente y Ecuaciones EXPLICADAS 💡', category: 'funciones', categoryLabel: 'Funciones y Límites', level: '3º/4º ESO', desc: 'Interpreta la pendiente m y la ordenada en el origen n para graficar y obtener ecuaciones de rectas.', pdfUrl: '/funciones-02-funciones-lineales.pdf', pdfTitle: 'Funciones lineales: pendiente y gráfica', pdfInfo: 'Ejercicios + soluciones' },
  { id: 'ymyjNGkkEjc', title: 'FUNCIONES CUADRÁTICAS desde CERO (Dibuja Parábolas)', category: 'funciones', categoryLabel: 'Funciones y Límites', level: '3º/4º ESO', desc: 'Calcula el vértice, el eje de simetría y los puntos de corte con los ejes para dibujar cualquier parábola.', pdfUrl: '/funciones-03-funciones-cuadraticas-parabolas.pdf', pdfTitle: 'Funciones cuadráticas y parábolas', pdfInfo: 'Ejercicios + soluciones' },
  { id: 'OOC7tqWDfE0', title: 'Funciones por Partes (Aprende a Graficarlas)', category: 'funciones', categoryLabel: 'Funciones y Límites', level: '4º ESO / 1º Bach', desc: 'Representa funciones definidas a trozos respetando los intervalos de definición y puntos abiertos o cerrados.', pdfUrl: '/funciones-04-funciones-definidas-a-trozos.pdf', pdfTitle: 'Funciones definidas a trozos', pdfInfo: 'Ejercicios + soluciones' },
  { id: 'CO4AOcUpttw', title: 'Desarrollar funciones VALOR ABSOLUTO a trozos', category: 'funciones', categoryLabel: 'Funciones y Límites', level: '1º Bachillerato', desc: 'Transforma funciones con valor absoluto en funciones definidas a trozos estudiando el signo del interior.', pdfUrl: '/funciones-05-funciones-valor-absoluto.pdf', pdfTitle: 'Funciones con valor absoluto a trozos', pdfInfo: 'Ejercicios + soluciones' },
  { id: 'QAg9k30iQc0', title: 'LÍMITES para PRINCIPIANTES paso a paso', category: 'funciones', categoryLabel: 'Funciones y Límites', level: '1º/2º Bachillerato', desc: 'Comprende el concepto intuitivo de límite, los límites laterales y cómo resolver las primeras indeterminaciones.', pdfUrl: '/funciones-06-limites-introduccion-indeterminaciones.pdf', pdfTitle: 'Límites de funciones e indeterminaciones', pdfInfo: 'Ejercicios + soluciones' },
  { id: 'KqB0_yajXKw', title: '¿Qué es la CONTINUIDAD en una función? Tipos y definiciones', category: 'funciones', categoryLabel: 'Funciones y Límites', level: '1º/2º Bachillerato', desc: 'Aprende las tres condiciones de continuidad en un punto y clasifica las discontinuidades evitables y de salto.', pdfUrl: '/funciones-07-continuidad-tipos-discontinuidad.pdf', pdfTitle: 'Continuidad y tipos de discontinuidad', pdfInfo: 'Ejercicios + soluciones' },
  { id: 'z420fcNnXmk', title: '¿ES CONTINUA ESTA FUNCIÓN? Comprobar continuidad con a y b', category: 'funciones', categoryLabel: 'Funciones y Límites', level: '1º/2º Bachillerato', desc: 'Calcula los parámetros a y b para que una función definida a trozos sea continua en todo su dominio.', pdfUrl: '/funciones-08-continuidad-con-parametros.pdf', pdfTitle: 'Continuidad de funciones con parámetros', pdfInfo: 'Ejercicios + soluciones' },
  { id: '9_0sRaREOPM', title: '📊 Análisis COMPLETO de una FUNCIÓN RACIONAL 🧠 Asíntotas, Extremos y Gráfica Final 📈', category: 'funciones', categoryLabel: 'Funciones y Límites', level: '1º/2º Bachillerato', desc: 'Simetría, asíntotas verticales y oblicuas, monotonía, máximos, mínimos y representación gráfica completa.', pdfUrl: '/funciones-09-analisis-completo-funcion-racional.pdf', pdfTitle: 'Análisis completo y representación de una función racional', pdfInfo: 'Ejercicios + soluciones' },

  // Geometría y Vectores
  { id: 'oYpJuLAgBv4', title: 'Aprende VECTORES desde CERO', category: 'geometria', categoryLabel: 'Geometría y Vectores', level: '4º ESO / 1º Bach', desc: 'Calcula componentes a partir de dos puntos, módulo de un vector y operaciones básicas de suma y producto.', pdfUrl: '/geometria-01-vectores-desde-cero.pdf', pdfTitle: 'Vectores en el plano: componentes y módulo', pdfInfo: 'Ejercicios + soluciones' },
  { id: 'bxUhfZRh4R8', title: 'PUNTO MEDIO y PUNTO SIMÉTRICO de un segmento', category: 'geometria', categoryLabel: 'Geometría y Vectores', level: '4º ESO / 1º Bach', desc: 'Halla las coordenadas del punto medio entre dos puntos y calcula el simétrico respecto a otro punto.', pdfUrl: '/geometria-02-punto-medio-y-simetrico.pdf', pdfTitle: 'Punto medio y punto simétrico de un segmento', pdfInfo: 'Ejercicios + soluciones' },
  { id: 'iuX-ZNvKt4c', title: '📍Cómo encontrar un punto en un segmento usando vectores 🧮 Paso a paso con ejemplo 🔥', category: 'geometria', categoryLabel: 'Geometría y Vectores', level: '4º ESO / 1º Bach', desc: 'Divide un segmento en partes proporcionales aplicando operaciones con vectores paso a paso.', pdfUrl: '/geometria-03-division-segmento-vectores.pdf', pdfTitle: 'División de un segmento con vectores', pdfInfo: 'Ejercicios + soluciones' },
  { id: 'zrJxp96eFmQ', title: '📐 ¿Están ALINEADOS? Aprende a comprobar la COLINEALIDAD de 3 puntos paso a paso 🔍🧠', category: 'geometria', categoryLabel: 'Geometría y Vectores', level: '4º ESO / 1º Bach', desc: 'Comprueba si tres puntos están en la misma recta o calcula parámetros para que sean colineales.', pdfUrl: '/geometria-04-puntos-alineados-colinealidad.pdf', pdfTitle: 'Puntos alineados (colinealidad)', pdfInfo: 'Ejercicios + soluciones' },
  { id: '-t3Y4w_ieHI', title: 'Todos los TIPOS de ECUACIONES DE LA RECTA', category: 'geometria', categoryLabel: 'Geometría y Vectores', level: '4º ESO / 1º Bach', desc: 'Pasa de una ecuación a otra: vectorial, paramétricas, continua, punto-pendiente, general y explícita.', pdfUrl: '/geometria-05-ecuaciones-de-la-recta.pdf', pdfTitle: 'Ecuaciones de la recta en el plano', pdfInfo: 'Ejercicios + soluciones' },
  { id: 'kOH3GnA1cxU', title: '🧭 Ecuaciones de la RECTA con 2 PUNTOS 🧮 Todas las formas explicadas paso a paso 🟰', category: 'geometria', categoryLabel: 'Geometría y Vectores', level: '4º ESO / 1º Bach', desc: 'Calcula el vector director a partir de dos puntos y obtén todas las ecuaciones de la recta paso a paso.', pdfUrl: '/geometria-06-ecuaciones-recta-dos-puntos.pdf', pdfTitle: 'Ecuaciones de la recta a partir de dos puntos', pdfInfo: 'Ejercicios + soluciones' },
  { id: 'YK-BV-Mr-9U', title: 'ESCRIBIR ecuaciones de rectas paralelas y perpendiculares', category: 'geometria', categoryLabel: 'Geometría y Vectores', level: '4º ESO / 1º Bach', desc: 'Usa vectores directores, normales y pendientes inversas opuestas para construir rectas paralelas o perpendiculares.', pdfUrl: '/geometria-07-rectas-paralelas-y-perpendiculares.pdf', pdfTitle: 'Rectas paralelas y perpendiculares', pdfInfo: 'Ejercicios + soluciones' },
  { id: 'a-Il4CTc0s4', title: 'Posición Relativa de Rectas (Secantes, Paralelas o Coincidentes)', category: 'geometria', categoryLabel: 'Geometría y Vectores', level: '4º ESO / 1º Bach', desc: 'Determina si dos rectas se cortan, son paralelas o coinciden y calcula su punto de intersección.', pdfUrl: '/geometria-08-posicion-relativa-rectas-general.pdf', pdfTitle: 'Posición relativa de dos rectas en el plano', pdfInfo: 'Ejercicios + soluciones' },
  { id: 'Gx8Mhkuztrs', title: '🔎 ¿PARALELAS, COINCIDENTES o SECANTES? | Rectas en el plano explicadas con EJEMPLOS 🧠📐', category: 'geometria', categoryLabel: 'Geometría y Vectores', level: '4º ESO / 1º Bach', desc: 'Compara los coeficientes de las ecuaciones generales para clasificar dos rectas y hallar su punto de corte.', pdfUrl: '/geometria-09-posicion-relativa-rectas-coeficientes.pdf', pdfTitle: 'Posición relativa de rectas (ecuación general)', pdfInfo: 'Ejercicios + soluciones' },
  { id: 'NEO69eLk-eI', title: '📐¿PARALELAS, SECANTES o COINCIDENTES? | Posición Relativa de Rectas ¡Fácil y Visual!🧠', category: 'geometria', categoryLabel: 'Geometría y Vectores', level: '4º ESO / 1º Bach', desc: 'Estudia la proporcionalidad de vectores directores en ecuaciones paramétricas, vectoriales o continuas.', pdfUrl: '/geometria-10-posicion-relativa-rectas-vectores.pdf', pdfTitle: 'Posición relativa de rectas con vectores directores', pdfInfo: 'Ejercicios + soluciones' },

  // Matrices y Determinantes
  { id: 'CtvV7tqUBFU', title: 'MATRICES🖖Introducción🤙Conceptos básicos👍Clasificación de matrices', category: 'matrices', categoryLabel: 'Matrices y Determinantes', level: '2º Bachillerato', desc: 'Aprende qué es una matriz, su dimensión, cómo identificar sus elementos y los tipos principales de matrices.', pdfUrl: '/matrices-01-matrices-introduccion-clasificacion.pdf', pdfTitle: 'Matrices: conceptos básicos y clasificación', pdfInfo: 'Ejercicios + soluciones' },
  { id: 'ta4LF0q38m4', title: 'Operaciones con MATRICES 🧡 Suma, resta y multiplicación 🧡 Transpuesta de una MATRIZ', category: 'matrices', categoryLabel: 'Matrices y Determinantes', level: '2º Bachillerato', desc: 'Domina la suma, resta, producto por un escalar, producto de matrices y cálculo de la matriz transpuesta.' },
  { id: '1OertQ9pmg0', title: 'como hacer la POTENCIA de una MATRIZ 🖖 Calcula Matriz CÍCLICA', category: 'matrices', categoryLabel: 'Matrices y Determinantes', level: '2º Bachillerato', desc: 'Calcula potencias sucesivas A², A³, A⁴ para detectar el ciclo y hallar potencias altas como A²⁰²⁴.' },
  { id: 'HEB2Zc8B_KI', title: 'Cómo hallar la MATRIZ ENÉSIMA (Aⁿ)', category: 'matrices', categoryLabel: 'Matrices y Determinantes', level: '2º Bachillerato', desc: 'Deduce el patrón general de las potencias de una matriz para escribir la expresión de Aⁿ.' },
  { id: 'XwALSVvaX0w', title: 'Determinantes desde CERO con Regla de Sarrus', category: 'matrices', categoryLabel: 'Matrices y Determinantes', level: '2º Bachillerato', desc: 'Calcula determinantes de orden 2 y orden 3 aplicando la Regla de Sarrus paso a paso.' },
  { id: 'flkdmv3LQhE', title: '📐 Método Determinante 4x4 por Adjuntos 🧠 Desarrollo de un determinante por una fila o columna ✍️', category: 'matrices', categoryLabel: 'Matrices y Determinantes', level: '2º Bachillerato', desc: 'Elige la fila o columna con más ceros, aplica la regla de signos y desarrolla determinantes 4x4.' },
  { id: 'v6UGokk2WRQ', title: '📊 ¿Cómo calcular el RANGO de una MATRIZ? 🧠 Ejemplos paso a paso con determinantes ✅', category: 'matrices', categoryLabel: 'Matrices y Determinantes', level: '2º Bachillerato', desc: 'Determina el rango de matrices rectangulares y cuadradas buscando menores no nulos.' },
  { id: 'cbCfHHSInb4', title: '¿CÓMO SABER el RANGO de una MATRIZ con PARÁMETROS?', category: 'matrices', categoryLabel: 'Matrices y Determinantes', level: '2º Bachillerato', desc: 'Discute el rango de una matriz según los valores de un parámetro k igualando determinantes a cero.' },
  { id: '2yqMeM-CXic', title: 'Cómo calcular la MATRIZ INVERSA paso a paso (A⁻¹ = Adj(A)ᵀ / |A|)', category: 'matrices', categoryLabel: 'Matrices y Determinantes', level: '2º Bachillerato', desc: 'Comprueba si existe inversa con el determinante, calcula la matriz adjunta, transponla y divide entre |A|.' },

  // Integrales y Derivadas
  { id: 'uekp1d0rMBE', title: '📈 Derivadas vs Integrales 🧠 ¿Qué relación tienen? Aprende las propiedades básicas ✍️', category: 'integrales', categoryLabel: 'Integrales y Derivadas', level: '2º Bachillerato', desc: 'Comprende la integral indefinida como operación inversa de la derivada, la constante C y la linealidad.' },
  { id: 'C3Hm_GAjmS8', title: '📘 Aprende INTEGRALES TIPO POTENCIA ✍️ Reglas y Ejemplos Paso a Paso 🔥', category: 'integrales', categoryLabel: 'Integrales y Derivadas', level: '2º Bachillerato', desc: 'Calcula integrales de constantes, potencias xⁿ y funciones elevadas a un exponente con su derivada.' },
  { id: 'oU2qPG1h0d8', title: '📘 Aprende a integrar 1/X ✍️ Integrales LOGARÍTMICAS paso a paso 🧠 Con regla de la cadena', category: 'integrales', categoryLabel: 'Integrales y Derivadas', level: '2º Bachillerato', desc: 'Integra funciones del tipo 1/x y f\'(x)/f(x) aplicando logaritmos neperianos en valor absoluto.' },
  { id: 'iYjqSIr6mIA', title: '🚀 Aprende INTEGRALES EXPONENCIALES ✍️ Integral de eˣ y aˣ con ejemplos y ejercicios paso a paso', category: 'integrales', categoryLabel: 'Integrales y Derivadas', level: '2º Bachillerato', desc: 'Resuelve integrales inmediatas de base e y base a ajustando constantes para completar la derivada del exponente.' },
  { id: 'AFcxIw3hwls', title: '📘 Aprende a integrar SENOS y COSENOS ✍️ Ejercicios paso a paso para NOOBS 🚀', category: 'integrales', categoryLabel: 'Integrales y Derivadas', level: '2º Bachillerato', desc: 'Domina las integrales inmediatas trigonométricas de seno y coseno con funciones compuestas.' },
  { id: 'ujh3Nr1kY18', title: '🧠 Aprende Integrales tipo TANGENTE y COTANGENTE ✅ Paso a paso y con ejercicios 🎯', category: 'integrales', categoryLabel: 'Integrales y Derivadas', level: '2º Bachillerato', desc: 'Aplica las equivalencias trigonométricas de secante, cosecante, tangente y cotangente al cuadrado.' },
  { id: 'ojgRDVgBQpA', title: '🧠 Aprende Integrales de Arcoseno y Arcocoseno ✍️ Con Ejemplos y Ejercicios ¡PASO A PASO!', category: 'integrales', categoryLabel: 'Integrales y Derivadas', level: '2º Bachillerato', desc: 'Identifica integrales inmediatas con raíz cuadrada en el denominador y ajusta la derivada del interior.' },
  { id: 'cBcNqaGrZEA', title: 'Aprende la INTEGRAL de ARCOTANGENTE paso a paso', category: 'integrales', categoryLabel: 'Integrales y Derivadas', level: '2º Bachillerato', desc: 'Reconoce integrales del tipo f\'(x)/(1 + f(x)²) y ajusta constantes para obtener el arcotangente.' },
  { id: 'jEmkJ06oqes', title: '🧠 Casos Especiales de ARCOTANGENTE 📐 Cómo Resolver Integrales Paso a Paso ✍️💡', category: 'integrales', categoryLabel: 'Integrales y Derivadas', level: '2º Bachillerato', desc: 'Completa cuadrados en denominadores irreducibles y ajusta constantes para integrar tipo arcotangente.' },
  { id: 'WFUaZCSWgQw', title: 'Integral tipo Logaritmo Neperiano + Arcotangente', category: 'integrales', categoryLabel: 'Integrales y Derivadas', level: '2º Bachillerato', desc: 'Descompón integrales racionales con denominador irreducible en una parte logarítmica y otra arcotangente.' },
  { id: '9rqFbSAFxik', title: 'Método de SUSTITUCIÓN para INTEGRALES con raíces', category: 'integrales', categoryLabel: 'Integrales y Derivadas', level: '2º Bachillerato', desc: 'Aplica cambios de variable adecuados para eliminar radicales, integrar con facilidad y deshacer el cambio.' },
  { id: 'CGjsNbeDmNg', title: 'Aprende INTEGRACIÓN por PARTES (Regla ALPES)', category: 'integrales', categoryLabel: 'Integrales y Derivadas', level: '2º Bachillerato', desc: 'Elige u y dv con la regla ALPES y aplica la fórmula ∫u·dv = u·v - ∫v·du paso a paso.' },
  { id: 'GyO3gkmdSgo', title: 'Aprende el MÉTODO de FRACCIONES SIMPLES paso a paso', category: 'integrales', categoryLabel: 'Integrales y Derivadas', level: '2º Bachillerato', desc: 'Factoriza el denominador, descompón la fracción racional en fracciones simples e integra cada sumando.' },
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
    title: 'Ecuaciones Exponenciales',
    level: '4º ESO',
    category: 'algebra',
    desc: 'Resuelve ecuaciones con la incógnita en el exponente igualando bases mediante factorización prima, sacando factor común y aplicando cambio de variable t = aˣ.',
    info: 'Ficha PDF · Ejercicios + soluciones',
    pdfUrl: '/algebra-19-ecuaciones-exponenciales.pdf',
  },
  {
    title: 'Ecuaciones Logarítmicas',
    level: '4º ESO',
    category: 'algebra',
    desc: 'Resuelve ecuaciones con logaritmos aplicando la definición, las propiedades logarítmicas y el cambio de variable, comprobando la validez en el argumento.',
    info: 'Ficha PDF · Ejercicios + soluciones',
    pdfUrl: '/algebra-20-ecuaciones-logaritmicas.pdf',
  },
  {
    title: 'Repaso General de Ecuaciones',
    level: '4º ESO',
    category: 'algebra',
    desc: 'Practica la resolución combinada de ecuaciones de 1.º y 2.º grado, bicuadradas, racionales e irracionales comprobando la validez de las soluciones.',
    info: 'Ficha PDF · Ejercicios + soluciones',
    pdfUrl: '/algebra-21-repaso-general-ecuaciones.pdf',
  },
  {
    title: 'Suma, Resta, Multiplicación y División de Fracciones',
    level: '1º/2º ESO',
    category: 'aritmetica',
    desc: 'Practica las cuatro operaciones básicas con fracciones aplicando el m.c.m., la jerarquía de operaciones con paréntesis y corchetes y la simplificación final.',
    info: 'Ficha PDF · Ejercicios + soluciones',
    pdfUrl: '/aritmetica-01-operaciones-con-fracciones.pdf',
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
