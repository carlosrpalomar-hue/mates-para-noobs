# Banco de ejercicios (base del futuro generador de exámenes)

Aquí cada ficha se convierte en **reglas** que inventan ejercicios nuevos, ya resueltos paso a paso y comprobados.
No forma parte de la web todavía: la página `/generador` usará lo que salga de aquí.

## Piezas

- `motor_enteros.py`: resuelve sumas y restas de enteros con paréntesis y corchetes paso a paso, con las normas de las fichas:
  - primero los paréntesis de dentro; si sale negativo, se queda entre paréntesis;
  - al quitar paréntesis, solo se marcan los signos;
  - un color por paso y una nota a la derecha.

  Comprueba que cada línea vale lo mismo que el enunciado.
- `motor_enteros_md.py`: lo mismo para multiplicaciones y divisiones de enteros. Va de izquierda a derecha y pone la regla de los signos de cada paso, del tipo «(−) · (+) = (−)». Si se hacen dos corchetes a la vez, cada uno va en un color.
- `recetas/aritmetica_04.py` y `ficha_aritmetica_04.py`: los 6 tipos de ejercicio de la ficha «Multiplicaciones y divisiones de números enteros», y el script que escribe la ficha aprobada.
- `motor_combinadas.py`: operaciones combinadas con enteros. Sigue este orden:
  1. paréntesis;
  2. multiplicaciones y divisiones;
  3. quitar paréntesis con la regla de los signos;
  4. sumas y restas.

  Si en un paso se hacen dos cosas a la vez, cada una va en su color.
- `recetas/aritmetica_05.py` y `ficha_aritmetica_05.py`: la ficha «Operaciones combinadas con números enteros». Cada tipo de ejercicio es un esquema de la ficha que se rellena con números al azar.
- `recetas/trigonometria_02.py` y `ficha_trigonometria_02.py`: «Relaciones y ángulos notables» de 4º ESO, 2.ª de las cinco de trigonometría. N1 razones exactas de 30°, 45° y 60°, N2 dada una razón hallar las otras dos, N3 razonar, simplificar y demostrar. Reutiliza `tri`, `al_lado` y los colores de `trigonometria_01`; cada valor se comprueba con SymPy (18 ejercicios).
- `recetas/trigonometria_01.py` y `ficha_trigonometria_01.py`: «Razones trigonométricas» (de un ángulo agudo) de 4º ESO, 1.ª de las cinco de trigonometría (bloque nuevo). N1 razones en un triángulo dibujado, N2 calculadora y razonar, N3 de la razón al triángulo. `tri` dibuja el triángulo rectángulo con TikZ (opuesto rojo, contiguo azul, hipotenusa verde, α y β en ámbar) y `al_lado` pone «Solución» y el dibujo bajo los pasos; los valores de calculadora y las ternas se comprueban con `math` (18 ejercicios).
- `recetas/aritmetica_36.py` y `ficha_aritmetica_36.py`: «Radicales: operaciones y racionalización» de 4º ESO, repaso mixto (3.ª de las tres de radicales, sin repetir la 187 ni la 188). N1 extraer (con letras), introducir y simplificar el índice; N2 semejantes, índice común e identidades; N3 racionalizar y operar a la vez. `x_por` escribe la fracción por la que se multiplica aparte; cada línea se compara con SymPy con el valor del enunciado (18 ejercicios).
- `recetas/aritmetica_38.py` y `ficha_aritmetica_38.py`: «Racionalizar» de 4º ESO (2.ª de las tres de radicales). Un nivel por tipo: N1 raíz cuadrada, N2 otro índice (completar el exponente), N3 conjugado. El primer paso escribe lo que se multiplica como fracción aparte (a/√b · √b/√b), como pidió el usuario; las filas con valor `None` (segunda línea de un paso) no se comprueban, las demás se comparan con SymPy con el valor del enunciado (18 ejercicios).
- `recetas/aritmetica_37.py` y `ficha_aritmetica_37.py`: «Sumas, restas y producto de radicales» de 3º ESO (1.ª de las tres de radicales: 187 operar, 188 racionalizar, 144 repaso). N1 semejantes y producto sin extraer, N2 extraer factores y operar, N3 coeficientes, raíces cúbicas, paréntesis e identidades. Cada solución empieza por el enunciado; los pasos en color (ámbar extraer, azul operar, verde resultado) y cada línea se compara con SymPy con el valor del enunciado (18 ejercicios).
- `recetas/funciones_13.py` y `ficha_funciones_13.py`: «Dominio y recorrido de una función» de 3º ESO (adaptación de la Nº 40, sin repetir sus funciones). N1 seis gráficas para leer (extremos rellenos o huecos, flechas), N2 gráficas con huecos y dos trozos más dominios de fórmulas sencillas, N3 problemas (temperatura, área, taxi) y dos condiciones. `grafica` dibuja con TikZ la función en azul marino, el dominio en ámbar sobre el eje X y el recorrido en verde sobre el Y, con cuadrícula gris; cada resultado de fórmula se comprueba con SymPy (`continuous_domain`, `function_range`). Usa `escribir()` de `ficha_estadistica_04.py`, que ahora acepta `bloque`, `marca` y `resumen` en su configuración (18 ejercicios).
- `recetas/estadistica_06.py` y `ficha_estadistica_06.py`: «Probabilidad: problemas de Laplace y árboles» de 4º ESO, mezcla más difícil (no repite la 04 ni la 05). N1 Laplace, contrario, unión y con reemplazamiento, N2 porcentajes, tablas y sin reemplazamiento, N3 problemas con árbol (moneda trucada, cambio de urna, turnos, test médico, mejor de tres, hallar x). Cada probabilidad se comprueba contando todos los casos o sumando todas las ramas (18 ejercicios).
- `recetas/estadistica_05.py` y `ficha_estadistica_05.py`: «Probabilidad: diagramas de árbol» de 3º ESO, solo árboles (dibujados con TikZ y las ramas buenas en color, escritas como intersecciones). N1 una rama, N2 varias ramas y sin reemplazamiento, N3 tres etapas, «al menos uno» y dos caminos. Cada probabilidad se comprueba contando todos los casos (18 ejercicios).
- `recetas/probabilidad_comun.py`: piezas comunes de las fichas de probabilidad (pasos en color con su nota, tabla 6 × 6 de dos dados y diagrama de árbol en TikZ, contar casos con `Fraction`). `ficha_estadistica_04.py` tiene la función `escribir()` que usan también las fichas estadistica-05 y -06.
- `recetas/estadistica_04.py` y `ficha_estadistica_04.py`: «Probabilidad: regla de Laplace» de 3º ESO, solo Laplace (sin árboles). N1 un experimento, N2 contrario, unión y tabla de contingencia, N3 dos dados con la tabla 6 × 6. Cada probabilidad se cuenta sobre todos los casos (18 ejercicios).
- `recetas/integrales_18.py` y `ficha_integrales_18.py`: «Derivadas: reglas de derivación» de 2º Bachillerato CCSS (sin trigonometría). N1 reglas directas, N2 producto, cociente y cadena (tipos con parámetros: `sol_polinomio`, `sol_cociente`, `sol_cadena_pot`, `sol_cadena_exp`), N3 la regla de la cadena varias veces seguidas, una capa por paso (fuera en rojo, medio en ámbar, dentro en azul, simplificar en verde), escritas a mano en `fijo`. Cada derivada escrita se compara con la de SymPy (277 ejercicios).
- `recetas/funciones_18.py` y `ficha_funciones_18.py`: «Repaso de límites, asíntotas y continuidad» de 2º Bachillerato (a partir de la ficha del tema 4 del usuario, con ejercicios nuevos). Una función por tipo (`sol_factor`, `sol_conj0`, `sol_grado`, `sol_conjinf`, `sol_param_p`, `sol_asint_h`, `sol_asint_ob`, `sol_agujero`, `sol_clasifica`, `sol_k_evitable`…) que comprueba su límite con SymPy; `pasos` pinta cada paso y su nota del mismo color; `grafica` dibuja con TikZ las asíntotas (rojo discontinuo) y los agujeros (punto hueco) (293 ejercicios).
- `recetas/aritmetica_35.py` y `ficha_aritmetica_35.py`: «Magnitudes: ¿directa, inversa o ninguna?» de 1º/2º ESO (ficha entera del tipo del nivel 3 de la Nº 97, sin repetir sus situaciones ni las de la Nº 100). Niveles 1 y 2: la razón en una frase y la palabra en su color. Nivel 3: un ejemplo con números que `tipo_de` comprueba (cociente fijo = directa, producto fijo = inversa, si no, ninguna) (25 ejercicios).
- `recetas/ecuaciones_30.py` y `ficha_ecuaciones_30.py`: «Repaso de sistemas lineales y no lineales» de 4º ESO (mezcla de las Nº 32 y 33 sin repetir sus ejercicios). Lineales: cada término es `T(k, "interior", den)` y `preparar` lleva cada ecuación a ax + by = c (· m.c.m. o · 10, paréntesis, ordenamos); luego `resolver` de `ecuaciones_28`. No lineales: una plantilla `nl_*` por tipo (parábola y recta, suma y producto, exponenciales, circunferencia y recta o parábola, factor común, dos bases, logaritmos, raíces, 1/x), construida al revés desde la solución. `colorea` pinta cada paso y su nota del mismo color según la nota (nada en gris). Cada solución se sustituye en el enunciado con `Fraction` (450 ejercicios).
- `recetas/estadistica_03.py` y `ficha_estadistica_03.py`: «Estadística: tablas de frecuencias y parámetros» de 3º ESO (tema nuevo). Reutiliza `estadistica_01` y `estadistica_02` (tablas, `acumuladas`, `intervalo`). Regla de los puestos: si sale decimal, el siguiente; si sale entero, la media de ese dato y el siguiente (también en los percentiles). Tipos: cuartiles y RI, σ de una lista y con tabla, ¿quién es más regular?, interpretar cuartiles, datos agrupados, CV, transformar datos, atípicos, x̄ ± σ, percentiles, comparar dos clases por sus cuartiles y dos datos desconocidos. Sin diagramas de caja (decisión del usuario). Las formas con σ exacta salen pocas veces al azar: `_con_reintentos` elige la forma y reintenta hasta dar con datos limpios (450 ejercicios).
- `recetas/sucesiones_05.py` y `ficha_sucesiones_05.py`: «Progresiones geométricas» de 3º ESO (tema nuevo, pareja de las aritméticas). Reutiliza la cadena de casillas de `sucesiones_01_2eso` (`cadena`) con flechas «· r» en azul (fracciones con `\tfrac`). Tipos: razón y términos siguientes, término general, r y a₁ a partir de dos términos (raíz entera; con un número par de saltos salen dos soluciones ±), ¿es término?, suma de n términos y problemas (bacterias, depreciación con razón decimal exacta, rebotes, mensajes, ahorro, interpolar). Cada solución lleva su comprobación. El nivel 1 solo admite 93 variantes limpias (393 ejercicios en total).
- `recetas/aritmetica_34.py` y `ficha_aritmetica_34.py`: la versión de 3º ESO de «Operaciones combinadas con fracciones» (adapta la `aritmetica-02` de 2º sin repetir sus ejercicios ni los de la `aritmetica-27` de 1º). Es el motor de `aritmetica_27` ampliado con potencias de exponente entero (también negativo y 0) y raíces cuadradas exactas: `leer()` entiende `^` y `sqrt(...)`, y los pasos nuevos son «exponente negativo: damos la vuelta» (con exponente −1, directamente la fracción inversa), «potencia» (con el signo si la base es negativa) y «raíz cuadrada». Orden: paréntesis y corchetes, potencias y raíces, multiplicaciones y divisiones, sumas y restas. La primera línea de cada solución es el enunciado acabado en «=». Las soluciones van por parejas lado a lado; el número de la derecha va a mano (`\refstepcounter{enumi}`) para que las dos empiecen a la misma altura.
- `recetas/ecuaciones_18_3eso.py` y `ficha_ecuaciones_18_3eso.py`: la versión de 3º ESO de «Repaso general de ecuaciones» (solo 1.er y 2.º grado, sin repetir los ejercicios de la de 4º, `ecuaciones-18`). Tiene su propio motor: una ecuación es (izquierda, derecha) con términos k·(factores)/den, y `resolver_eq()` quita denominadores, desarrolla productos e identidades, quita paréntesis, reduce, transpone y resuelve (despejar, ±√, factor común o fórmula con Δ). Cada paso tiene su color y su nota en ese color (m.c.m. verde, productos ámbar, paréntesis azul, reducir verde, transponer rojo, despejar azul), la solución empieza con el enunciado y la comprobación sustituye en la ecuación original. Todo son ecuaciones que resolver, salvo el ejercicio de cuántas soluciones (discriminante).
- `recetas/ecuaciones_29.py` y `ficha_ecuaciones_29.py`: «Problemas de sistemas de ecuaciones» de 3º ESO (sin repetir los problemas de la de 2º, `ecuaciones-28`). Usa el motor de `ecuaciones_28` y añade los pasos para ordenar el sistema antes de resolverlo (`orden`), y planteamientos con decimales, porcentajes y fracciones. Las soluciones paso a paso van por parejas lado a lado (no en `multicols`), para que una solución larga no deje huecos ni columnas vacías.
- `recetas/sucesiones_01_2eso.py` y `ficha_sucesiones_01_2eso.py`: la versión de 2º ESO de «Progresiones aritméticas: término general» (mismo vídeo que `sucesiones-01`, sin repetir sus ejercicios). Usa la cadena de casillas con flechas de la ficha de 3º (`cadena`), dibujos TikZ de palillos y de una torre de latas, y `sust()` para escribir el término general con la posición sustituida.
- `recetas/estadistica_02.py` y `ficha_estadistica_02.py`: la ficha «Estadística: tablas de frecuencias y parámetros» de 2º ESO. Reutiliza las funciones de `estadistica_01` y añade la frecuencia acumulada (la mediana se busca en la columna F), los datos agrupados con marca de clase, el histograma y el diagrama de sectores (TikZ). `lado()` pone la tabla a la izquierda y la explicación a la derecha. Ojo: un intervalo al principio de una fila de tabla lleva `{}` delante, porque tras `\\` un «[» se leería como espacio.
- `recetas/geometria_15.py` y `ficha_geometria_15.py`: la ficha «Áreas y volúmenes de cuerpos geométricos» (2º/3º ESO). Los cuerpos se dibujan en perspectiva caballera (`P(x, y, z)`) con `caja3d`, `cilindro`, `cono`, `piramide` y `esfera`. Las filas con π se parten en dos líneas (fórmula, y luego kπ ≈ valor), y `chk()` exige resultados exactos con π ≈ 3,14.
- `recetas/geometria_14.py` y `ficha_geometria_14.py`: la ficha «Semejanza y teorema de Tales» (2º/3º ESO). Los datos se guardan completos y `inc` marca lo que se pide, así cada solución se comprueba contra el dato de partida. `despeja()` resuelve a/b = c/d con una incógnita y `chk()` exige resultados exactos. Los dibujos de escenas (sombra, rampa, espejo, foto, mapa) no van a escala entre sí, pero conservan la forma.
- `recetas/geometria_13.py` y `ficha_geometria_13.py`: la ficha «Áreas y perímetros de figuras planas» (2º ESO). El nivel 1 reutiliza las figuras de `geometria_11` (dibujos al 82 %). Los niveles 2 y 3 son propios: Pitágoras con triples, sector, corona, figuras compuestas y escenas (ventana, pista, terreno, rueda). El cuadro resumen pone dos resultados cortos en la misma línea.
- `recetas/aritmetica_33.py` y `ficha_aritmetica_33.py`: la ficha «Notación científica» (2º/3º ESO). `nc(x)` da (m, e) con 1 ≤ m < 10 y `ajuste()` escribe el paso final («ajustamos: 30 = 3 · 10»). Los miles se separan con espacio fino (`\,`), porque el verificador lee el punto como decimal. Las variantes se han comprobado con fracciones exactas.
- `recetas/aritmetica_32.py` y `ficha_aritmetica_32.py`: la ficha «Números decimales y fracción generatriz» (2º/3º ESO). `decimal(p, q)` hace la división larga (parte entera, anteperiodo, periodo y restos) y `generatriz()` aplica la regla. Las variantes de los niveles 2 y 3 salen de fracciones con denominador hasta 12, y `valido()` comprueba que el decimal escrito es el de su fracción (3,5555… es «3,5 periódico», no «3,55 periódico»). El periodo se escribe con el arco de la macro `\per` (`\perb` dentro de `\res`), definida en `MACROS`: el generador de exámenes tiene que incluirla en su preámbulo.
- `recetas/funciones_12.py` y `ficha_funciones_12.py`: la ficha «Funciones lineales y constantes» (2º ESO). Su `grafica()` dibuja rectas y = mx + n con el escalón desde (0, n) y deja margen alrededor de las rectas horizontales. `plano()` de la Nº 123 acepta ahora `rejilla` para no dibujar una cuadrícula demasiado tupida cuando el paso de los ejes es grande.
- `recetas/funciones_11.py` y `ficha_funciones_11.py`: la ficha «Proporcionalidad directa y pendiente» (2º ESO). `grafica()` dibuja rectas y = mx sobre `plano()` de la Nº 123 y, si se le pide, el escalón «avanza q, sube p» de la pendiente (q = denominador de m). Las pendientes son `Fraction` y se escriben con `fr()` (\tfrac) o `num()` (decimal exacto en los problemas).
- `recetas/funciones_10.py` y `ficha_funciones_10.py`: la ficha «Concepto de función» (2º ESO). Las funciones con fórmula son tuplas (`("lin", a, b)`, `("resta", b, a)`, `("div", k, b)`, `("cuad", a, c)`) con `valor`, `tex` y `sust` (la ecuación con el número dentro). `plano()` dibuja la cuadrícula, los ejes con números y las curvas; `ondas()` hace curvas suaves con los máximos y mínimos justo en los nudos, y `tramos()`/`extremos()` sacan de los nudos dónde crece, decrece o es constante.
- `recetas/geometria_12.py` y `ficha_geometria_12.py`: la ficha «Teorema de Pitágoras y aplicaciones» (2º ESO). Tipos: `hip`, `cat`, `es` (¿es rectángulo?) y problemas (`escalera`, `pantalla`, `isosceles`, `diag_cuadrado`, `cometa`, `parque`). Cada problema de contexto tiene su dibujo de la escena real (`cometa()`, `pantalla()`, `parque()`, escalera con peldaños); el lado que falta va con «?» en rojo. Si la raíz no es exacta se da con dos decimales. Los números de cuatro cifras o más llevan punto de miles.
- `recetas/ecuaciones_28.py` y `ficha_ecuaciones_28.py`: la ficha «Problemas de sistemas de ecuaciones» (2º ESO). Cada plantilla (`t_granja`, `t_cafe`…) da los datos, el sistema planteado, su forma `ax + by = c` y la respuesta. `resolver` elige el método: reducción sumando (opuestos) o restando (iguales), sustitución (letra despejada o con un 1) o reducción multiplicando; una igualdad por línea. La comprobación usa las ecuaciones tal como se plantearon (`sustituye`).
- `recetas/aritmetica_31.py` y `ficha_aritmetica_31.py`: la ficha «Porcentajes: aumentos, descuentos y encadenados» (2º ESO). Todo con regla de tres directa y la fila de la x arriba: `regla("res" | "tot" | "pct", …)` según falte el resultado, el precio de antes o el porcentaje; primero 100 % ± p %. Nivel 3: `enc`, `enc-tot`, `enc-pct` y `enc-seg` encadenan dos reglas de tres. En matemáticas, `\%` sin `\,` (con babel español da «Incompatible glue units»).
- `recetas/aritmetica_30.py` y `ficha_aritmetica_30.py`: la ficha «Repartos proporcionales» (2º ESO). Directo: k = total / suma de partes (se simplifican antes las partes con divisor común) y a cada uno sus partes por k. Inverso: k = total / suma de las inversas (con el m.c.m.) y a cada uno k por su inversa. Nivel 3: `parte` (se sabe lo de uno; en el inverso k = lo que le toca · su número) y `dif` (la diferencia entre dos).
- `recetas/aritmetica_29.py` y `ficha_aritmetica_29.py`: la ficha «Regla de tres compuesta» (2º ESO). Esquema con la fila de la x arriba; x/dato = producto de las otras fracciones de arriba a abajo, a la inversa se le da la vuelta, y se despeja. Plantillas con 3 o 4 magnitudes, paso previo (`pre`: llegan más) o posterior (`post`: cuántos días menos).
- `recetas/aritmetica_28.py` y `ficha_aritmetica_28.py`: la ficha «Potencias y raíces: propiedades» (2º ESO). El motor de la `aritmetica_14` generalizado a bases fraccionarias (`Fraction`); en el nivel 3, `reescribe` pone primero cada base como potencia de la base común (4 = 2², 4/9 = (2/3)²).
- `recetas/aritmetica_25.py` y `ficha_aritmetica_25.py`: la ficha «Suma y resta de fracciones» (1º ESO), 3.ª de las 5 de fracciones.
- `recetas/aritmetica_26.py` y `ficha_aritmetica_26.py`: la ficha «Multiplicación y división de fracciones» (1º ESO), 4.ª de las 5 de fracciones. Sus funciones `ancho`, `juntar` y `simplificado` (soluciones en horizontal y simplificar al final, poco a poco con números grandes) las usa también `aritmetica_25`.
- `recetas/aritmetica_27.py` y `ficha_aritmetica_27.py`: la ficha «Operaciones combinadas con fracciones» (1º ESO), 5.ª y última de las de fracciones (adapta la Nº 82 sin potencias ni raíces). Lee la expresión como un árbol (paréntesis y corchetes) y la resuelve en vertical, un paso por línea con su color y su nota a la derecha.
- `recetas/geometria_11.py` y `ficha_geometria_11.py`: la ficha «Áreas y perímetros de figuras planas» (1º ESO). Cada ejercicio es un dict con el tipo de figura y sus medidas; la receta dibuja la figura con TikZ, escribe la solución (fórmula en ámbar) y comprueba las medidas (Pitágoras, apotemas). Con el círculo, π ≈ 3,14.
- `recetas/estadistica_01.py` y `ficha_estadistica_01.py`: la ficha «Estadística: tablas de frecuencias y parámetros» (1º ESO), primera del bloque Estadística y Probabilidad. Cada ejercicio es una tupla (forma, datos); la receta calcula media, mediana, moda y rango con fracciones exactas, escribe las tablas de frecuencias (con una columna «Puestos» para la mediana) y dibuja los diagramas de barras con TikZ.
  - Los ejercicios se escriben como texto (`"-1/2 + 2/3 - (-3/4) - 1/6"`) y `cadena()` los resuelve: quita los paréntesis con la regla de los signos, pasa a común denominador con `flechas()`, opera los numeradores y simplifica.
  - Cada línea va en el color de su paso, con la cuenta de los numeradores en la nota, y se comprueba con `Fraction` que vale lo mismo que el enunciado.
- `recetas/aritmetica_24.py` y `ficha_aritmetica_24.py`: la ficha «Reducir a común denominador y comparar fracciones» (1º ESO), 2.ª de las 5 de fracciones.
  - `flechas()` dibuja el método del usuario sin TikZ: abajo, «: denominador» (azul, del m.c.m. al denominador); arriba, «· número» (verde, al nuevo numerador).
  - Los ejercicios llevan solo las fracciones, sin huecos ni cuadros: se hacen en el cuaderno.
- `recetas/aritmetica_23.py` y `ficha_aritmetica_23.py`: la ficha «Significado de las fracciones y fracciones equivalentes» (1º ESO), 1.ª de las 5 de fracciones.
  - Los dibujos (círculo, barra, rejilla) son TikZ; cada ejercicio con dibujo guarda también `dibujo` (forma, partes, coloreadas) para la web.
  - Los resultados salen con denominador de 12 como mucho: por eso los decimales de dos cifras son solo ,25 y ,75.
- `recetas/ecuaciones_27.py` y `ficha_ecuaciones_27.py`: la ficha «Problemas de fracciones del resto» (1º ESO).
  - Cada problema es una lista de pasos (fracción de lo que queda o un número fijo); `tabla` escribe «Se va · Queda» y `plantear` saca la ecuación (lo que queda, una parte o la diferencia de dos partes), que se resuelve con el motor de `ecuaciones_24`.
- `recetas/ecuaciones_26.py` y `ficha_ecuaciones_26.py`: la ficha «Problemas de depósitos con fracciones» (1º ESO).
  - Solo fracciones de la capacidad x, escritas como `Q(1, b, X(a))` (a·x/b). Cada problema da el enunciado, los datos, la ecuación (motor de `ecuaciones_24`) y la respuesta; el generador elige x para que todos los litros salgan enteros.
- `recetas/ecuaciones_25.py` y `ficha_ecuaciones_25.py`: la ficha «Problemas de trasvases (tinajas)» (1º ESO).
  - Como la de edades: cada problema da el enunciado, una tabla «Al principio · Después», la ecuación y la respuesta. Sin fracciones se resuelve con el motor de `ecuaciones_22`; con fracciones, con el de `ecuaciones_24`.
- `recetas/ecuaciones_24.py` y `ficha_ecuaciones_24.py`: la ficha «Ecuaciones de primer grado con denominadores» (1º ESO).
  - Una fracción es `Q(k, den, *términos)`. La solución escribe todo sobre el m.c.m. (el factor en verde; un número suelto cuenta con denominador 1), quita los denominadores y sigue con el motor de `ecuaciones_21`; la comprobación se hace con las fracciones del enunciado.

- `recetas/ecuaciones_23.py` y `ficha_ecuaciones_23.py`: la ficha «Problemas de edades» (1º ESO).
  - Cada problema es una función que da el enunciado, los datos, la ecuación y la respuesta; la ecuación se resuelve con el motor de `ecuaciones_22`.
  - El generador concuerda los nombres con «hermano», «prima» y «sobrino», y pide al menos 20 años entre padres e hijos y 40 entre abuelos y nietos.
- `recetas/ecuaciones_22.py` y `ficha_ecuaciones_22.py`: la ficha «Ecuaciones de primer grado con paréntesis» (1º ESO).
  - Usa el motor de `ecuaciones_21` con notas más cortas, y la comprobación con cada lado en su línea.
  - Niveles: un paréntesis sencillo; un menos delante o dos paréntesis; paréntesis en los dos lados y negativos.
- `recetas/ecuaciones_21.py` y `ficha_ecuaciones_21.py`: la ficha «Ecuaciones de primer grado» (1º ESO), sin paréntesis ni denominadores.
  - Una ecuación es `(izquierda, derecha)` con términos `X(a)`, `N(b)` y `P(k, ...)` (el paréntesis ya lo resuelve el motor).
  - Pasos con nota: transponer (en rojo lo que cambia de lado), reducir términos semejantes y despejar (en azul lo que pasa dividiendo), y la comprobación.
  - Niveles: muy sencillas, más términos, con negativos.
- `recetas/aritmetica_22.py` y `ficha_aritmetica_22.py`: la ficha «Problemas de porcentajes» (1º ESO).
  - Los tres casos de la ficha 21 con enunciado: falta el resultado, falta la cantidad, falta el porcentaje.
  - `PLANTILLAS` con un paso extra: `resta`/`suma` (lo que pagas, el IVA, lo que falta, la parte que se pregunta).
  - El vistazo dibuja barras de porcentaje con cajas de color (sin TikZ, que el verificador no deja).
- `recetas/aritmetica_21.py` y `ficha_aritmetica_21.py`: la ficha «Calcular porcentajes» (1º ESO).
  - Nivel 1: el % de una cantidad (p · N / 100). Nivel 2: p % de .... = v, falta la cantidad (v · 100 / p).
  - Nivel 3: ....% de N = v, falta el porcentaje (v · 100 / N).
  - El repaso pone cada fórmula en fracción, con un color por magnitud: porcentaje azul, cantidad verde, resultado rojo.
- `recetas/aritmetica_20.py` y `ficha_aritmetica_20.py`: la ficha «Problemas de proporcionalidad» (1º y 2º ESO), que mezcla las Nº 97 a 99.
  - Nivel 1: ¿directa, inversa o ninguna? Situaciones y tablas (primero el cociente; si no, el producto).
  - Problemas: la nota dice primero si es directa (verde) o inversa (azul); directa en cruz, inversa la misma fila.
  - Pasos extra con `pre` (horas a minutos, los que quedan) y `post` (lo que sobra, horas y minutos).
- `recetas/aritmetica_19.py` y `ficha_aritmetica_19.py`: la ficha «Proporcionalidad inversa» (1º/2º ESO), rehecha el 13-12-2026 con el modelo de la 98: tablas con huecos y constante (el producto), reducción a la unidad y regla de tres inversa (de `regla_de_tres_inversa`).
- `recetas/regla_de_tres_inversa.py`: la primera versión de la Nº 99 («Regla de tres inversa»); sus plantillas dan el nivel 3 de la nueva.
  - Nivel 1: tablas, ¿el producto sale siempre igual? (con huecos). Niveles 2 y 3: problemas con el esquema de dos filas.
  - En la inversa se multiplica la misma fila (azul) y se divide entre el otro (verde); la x puede ir a la izquierda (`buscar="arriba"`).
  - Pasos extra: obreros que se van, personas que se unen, pasar horas a minutos.
- `recetas/aritmetica_18.py` y `ficha_aritmetica_18.py`: la ficha «Proporcionalidad directa» (1º/2º ESO), rehecha el 13-12-2026: tablas con huecos y constante, problemas por reducción a la unidad (de `proporcionalidad_directa`) y regla de tres directa (de `regla_de_tres_directa`).
- `recetas/regla_de_tres_directa.py`: la primera versión de la Nº 98 («Regla de tres directa»); sus plantillas dan el nivel 3 de la nueva.
  - 18 plantillas de problema (`PLANTILLAS`) con tres datos; la x puede ir abajo a la derecha o a la izquierda (`buscar`).
  - Esquema en dos filas: los números en cruz en azul y el que divide en verde; nota «más..., más...: directa».
  - Pasos extra: pasar unidades (caracol), lo que sobra (libretas) y la hora de terminar (impresora).
- `recetas/aritmetica_17.py` y `ficha_aritmetica_17.py`: la ficha «Razón, proporción y magnitudes proporcionales» (1º/2º ESO), rehecha el 13-12-2026 como introducción al bloque: razón, proporciones y ¿directa, inversa o ninguna? (solo magnitudes). Reexporta las funciones comunes (`d`, `col`, `nota`, `hueco`, `arr`, `tabla`) para las recetas que las importan de aquí.
- `recetas/proporcionalidad_directa.py`: la primera versión de la Nº 97 (tablas, constante y reducción a la unidad) y las funciones comunes. Se reutilizará en la nueva ficha de proporcionalidad directa (Nº 98).
  - Tipos: prop (¿son proporcionales?, cocientes en verde o rojo, k), completa (huecos dentro de la tabla) y unidad (reducción a la unidad).
  - Números con Fraction y coma decimal (función `d`); los euros con 2 decimales.
  - Los problemas del nivel 3 no llevan hueco: se resuelven en el cuaderno.
- `recetas/aritmetica_16.py` y `ficha_aritmetica_16.py`: la ficha «Potencias de base negativa y propiedades» (4.ª y última de potencias de 1º).
  - Usa el motor de aritmetica_14, que ahora escribe las bases negativas entre paréntesis (la ficha 14 sale igual).
  - Tipos: calcula (regla de los signos paso a paso), opuesto (−2⁴: solo se eleva el 2) y prop (cadenas con corchetes y el valor final con su signo).
- `recetas/aritmetica_15.py` y `ficha_aritmetica_15.py`: la ficha «Raíz cuadrada» (3.ª de potencias).
  - Raíz exacta de memoria («porque 7² = 49») o por tanteo: decenas, pista de la última cifra y número exacto.
  - Raíz entera: tanteo (decenas y el que acaba en 5), r² < n < (r+1)², resto y comprobación.
  - Pocas variantes en los niveles 1 y 2, porque hay pocos cuadrados perfectos razonables.
- `recetas/aritmetica_14.py` y `ficha_aritmetica_14.py`: la ficha «Propiedades de las potencias» (2.ª de potencias).
  - Lleva su propio motor pequeño: P (potencia), S (cadena de · y :) y G (paréntesis o corchete con exponente).
  - Reduce un paso por línea, de dentro hacia fuera y de izquierda a derecha, con la propiedad al lado en el color del trozo nuevo.
  - Si un grupo se queda con una sola potencia, se quita en ese mismo paso.
- `recetas/aritmetica_13.py` y `ficha_aritmetica_13.py`: la ficha «Potencias de base natural» (1.ª de potencias).
  - Se multiplica de izquierda a derecha, una línea por paso, con el resultado nuevo de cada paso en su color. Las notas van siempre al lado.
  - La ficha lleva «=» y puntos para responder en ella; el banco no, porque eso es cosa de cómo se imprime.
- `recetas/aritmetica_12.py` y `ficha_aritmetica_12.py`: la ficha «Problemas de mcm y mcd» (6.ª y última de divisibilidad).
  - Los 18 problemas aprobados viven en la receta. Cada uno lleva tipo (mcm o mcd), números, frase de planteamiento, paso extra opcional y respuesta.
  - Se resuelven con las funciones de aritmetica_10 y aritmetica_11, sin columnas de división (ya se practican en esas fichas).
  - 6 plantillas: coincidir y partes iguales (parejas pequeñas y grandes), mcm de tres con fecha, y mcd de tres con número de trozos.
- `recetas/aritmetica_11.py` y `ficha_aritmetica_11.py`: la ficha «Máximo común divisor» (5.ª de divisibilidad).
  - Igual que el mcm, pero solo con los primos comunes y su menor exponente. Si no hay primos comunes, mcd = 1.
  - La línea del mcd va entera si cabe; si no, en dos (potencias y cuentas).
- `recetas/aritmetica_10.py` y `ficha_aritmetica_10.py`: la ficha «Mínimo común múltiplo» (4.ª de divisibilidad).
  - Solo con factores primos, nunca listando múltiplos. La potencia elegida (primo y exponente) va en el color del primo y las demás en gris.
  - Tipos: parejas pequeñas, parejas grandes, tres números, y cuatro o cinco números.
- `recetas/aritmetica_09.py` y `ficha_aritmetica_09.py`: la ficha «Descomposición en factores primos» (3.ª de divisibilidad).
  - Columna de cocientes y factores primos, con el criterio de cada división en gris al lado, y cada primo de su color.
  - Solo hay 132 variantes: con números de tamaño razonable no hay más.
- `recetas/aritmetica_08.py` y `ficha_aritmetica_08.py`: la ficha «Criterios de divisibilidad y números primos» (2.ª de divisibilidad).
  - También sin motor. Usa la macro `\galera` que trae el preámbulo de la ficha aritmetica-07.
  - Para saber si es primo: criterios para 2, 3, 5 y 11, y división de cuaderno para 7, 13, 17...
- `recetas/aritmetica_07.py` y `ficha_aritmetica_07.py`: la ficha «Múltiplos y divisores» (1.ª de divisibilidad).
  - No usa motor de operaciones (`MOTOR = None`): la propia receta calcula y escribe cada ejercicio con `solucion()`.
  - Las divisiones se dibujan como en el cuaderno con la macro `\galera`, que el script añade al preámbulo.
- `recetas/aritmetica_06.py` y `ficha_aritmetica_06.py`: la ficha «Problemas con números enteros».
  - Los 18 problemas aprobados están en la receta y la ficha los lee de ahí.
  - Cada tipo es una plantilla de enunciado que se rellena con datos al azar y calcula su respuesta.
  - El motor resuelve la operación y se comprueba que da lo mismo que la respuesta.
- `recetas/aritmetica_03.py`: los 12 tipos de ejercicio de la ficha «Sumas y restas de números enteros» (1º ESO). Cada tipo tiene su regla para inventar números, y la ficha aprobada está en `FICHA_APROBADA`.
- `generar_banco.py`: crea `salida/<ficha>.json` con 150 variantes de cada tipo. La salida se puede volver a generar, así que no se guarda en git.
- `ficha_aritmetica_03.py`: escribe el `.tex` de la ficha desde el banco. Sin semilla da la ficha aprobada; con semilla da una ficha nueva con el mismo esquema.
- `comparar_con_ficha.py`: compara los pasos del motor con los de la ficha hecha a mano.

## Uso

```
python generar_banco.py aritmetica_03
python ficha_aritmetica_03.py <tex_con_preambulo> salida.tex [semilla]
```

El preámbulo es el de una ficha aprobada, por ejemplo `Fichas PDF/TEX/aritmetica-02-...tex`. Se compila con `scripts/compilar_ficha.py` de la skill.
