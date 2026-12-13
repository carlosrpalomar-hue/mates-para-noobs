"""Ejercicios de la ficha estadistica-01 · Estadística: tablas de frecuencias y parámetros (1º ESO).

Tema nuevo y primera ficha del bloque Estadística y Probabilidad (sin vídeo).
Nivel 1: media, mediana y moda de una lista. Nivel 2: tablas de frecuencias (con datos sueltos, con una tabla
o con un diagrama de barras). Nivel 3: razonar con la media, el rango y la mediana.
Cada ejercicio es una tupla (forma, datos...); `solucion` da el enunciado, el desarrollo y el resumen.
"""
from collections import Counter
from fractions import Fraction as F

from recetas.aritmetica_17 import d

MOTOR = None

FICHA = {
    "id": "estadistica-01",
    "titulo": "Estadística: tablas de frecuencias y parámetros",
    "curso": "1º ESO",
    "bloque": "Estadística y Probabilidad",
    "instruccion": "Calcula",
}

AZUL, VERDE, AMBAR, ROJO = "mpnBlue", "mpnGreen", "mpnAmberText", "mpnRed"


def c(color, t):
    return rf"{{\color{{{color}}}{t}}}"


def R(x):
    return rf"\res{{{x}}}"


def lst(xs, sep=r",\ "):
    return sep.join(d(x) for x in xs)


def corto(x, decimales=2):
    """¿Sale el número con 2 decimales como mucho?"""
    return (F(x) * 10 ** decimales).denominator == 1


def ordinal(k):
    return rf"{k}.\textsuperscript{{o}}"


# ── Cálculos ───────────────────────────────────────────────────────────────
def media(xs):
    return F(sum(xs), len(xs))


def mediana(xs):
    s, n = sorted(xs), len(xs)
    return F(s[n // 2]) if n % 2 else F(s[n // 2 - 1] + s[n // 2], 2)


def modas(xs):
    cnt = Counter(xs)
    m = max(cnt.values())
    return sorted(k for k, v in cnt.items() if v == m), m


def expandir(xs, fs):
    return [x for x, f in zip(xs, fs) for _ in range(f)]


def texto_modas(ms, nombres=None):
    ms = [nombres[m] if nombres else d(m) for m in ms]
    return ms[0] if len(ms) == 1 else " y ".join(ms)


# ── Nivel 1: media, mediana y moda de una lista ────────────────────────────
def sol_lista(xs):
    s, n = sorted(xs), len(xs)
    cen = [n // 2] if n % 2 else [n // 2 - 1, n // 2]
    orden = r",\ ".join(c(AZUL, d(x)) if k in cen else d(x) for k, x in enumerate(s))
    me, ms = mediana(xs), modas(xs)[0]
    m = media(xs)
    lin = [rf"Ordenamos ($n = {n}$):\par\nobreak ${orden}$",
           rf"$\bar{{x}} = \dfrac{{{' + '.join(d(x) for x in xs)}}}{{{n}}} = \dfrac{{{sum(xs)}}}{{{n}}} = {R(d(m))}$"]
    if n % 2:
        lin.append(rf"Me $= {R(d(me))}$ \enspace{{\footnotesize\color{{{AZUL}}}(el {ordinal(n // 2 + 1)} dato)}}")
    else:
        a, b = s[n // 2 - 1], s[n // 2]
        lin.append(rf"Me $= \dfrac{{{d(a)} + {d(b)}}}{{2}} = {R(d(me))}$ \enspace{{\footnotesize\color{{{AZUL}}}(los dos del centro)}}")
    veces = modas(xs)[1]
    lin.append(rf"Mo $= " + r"$ y $".join(R(d(x)) for x in ms)
               + rf"$ \enspace{{\footnotesize\color{{{AMBAR}}}(sale{'n' if len(ms) > 1 else ''} {veces} veces)}}")
    cuerpo = r"\par\nobreak \vspace{2pt}".join(lin)
    resumen = (rf"$\bar{{x}} = {R(d(m))}$, Me $= {R(d(me))}$, Mo $= "
               + r"$ y $".join(R(d(x)) for x in ms) + "$")
    return f"${lst(xs)}$", cuerpo, resumen


# ── Nivel 2: tablas de frecuencias ─────────────────────────────────────────
def tabla_tex(cab, filas, total=None, tam=r"\small"):
    cols = "c|" * (len(cab) - 1) + "c"
    t = (rf"{{{tam}\renewcommand{{\arraystretch}}{{1.25}}$\begin{{array}}[t]{{{cols}}}"
         + " & ".join(cab) + r" \\ \hline " + r" \\ ".join(" & ".join(f) for f in filas))
    if total:
        t += r" \\ \hline " + " & ".join(total)
    return t + r"\end{array}$}"


FRUTAS = {"M": "manzana", "P": "plátano", "F": "fresa", "N": "naranja", "U": "uva", "K": "kiwi"}
COLORES = {"A": "azul", "R": "rojo", "V": "verde", "N": "negro", "B": "blanco"}
LEYENDAS = {"frutas": ("su fruta favorita", FRUTAS), "colores": ("su color favorito", COLORES)}


def sol_cualitativa(tema, letras):
    """Dato cualitativo: tabla con f y %, y la moda."""
    pregunta, nombres = LEYENDAS[tema]
    cnt = Counter(letras)
    N = len(letras)
    orden = [k for k in nombres if k in cnt]
    leyenda = ", ".join(f"{k} = {nombres[k]}" for k in orden)
    enun = (rf"Se pregunta a {N} alumnos por {pregunta} ({leyenda}): \par\nobreak "
            rf"\hspace*{{1em}}{', '.join(letras)}.\par Haz la tabla con la frecuencia absoluta y el porcentaje, y di cuál es la moda.")
    filas = [[rf"\text{{{nombres[k].capitalize()}}}", str(cnt[k]),
              rf"\tfrac{{{cnt[k]}}}{{{N}}} \cdot 100 = {d(F(cnt[k] * 100, N))}"] for k in orden]
    tabla = tabla_tex([r"\text{Fruta}" if tema == "frutas" else r"\text{Color}", "f", r"\%"], filas,
                      [r"\text{Total}", str(N), "100"])
    ms, veces = modas(letras)
    mo = texto_modas(ms, nombres)
    cuerpo = (tabla + r"\par\nobreak \vspace{2pt}"
              + rf"Mo $=$ \textbf{{{mo}}} {{\footnotesize\color{{{AMBAR}}}(la más repetida: {veces} veces)}}")
    resumen = (r"$f$: " + ", ".join(str(cnt[k]) for k in orden) + r"; \%: "
               + ", ".join(d(F(cnt[k] * 100, N)) for k in orden) + rf"; Mo: \textbf{{{mo}}}")
    return enun, cuerpo, resumen


def filas_frec(xs, fs, N, con_h=True):
    out = []
    for x, f in zip(xs, fs):
        fila = [d(x), str(f)]
        if con_h:
            fila.append(rf"\tfrac{{{f}}}{{{N}}} = {d(F(f, N))}")
        fila.append(d(F(f * 100, N)))
        out.append(fila)
    return out


def sol_frecuencias(ctx, datos):
    """Datos numéricos sueltos: tabla con f, h y %, y la moda."""
    quien, que = ctx
    xs = sorted(set(datos))
    cnt = Counter(datos)
    fs = [cnt[x] for x in xs]
    N = len(datos)
    enun = (rf"{que} de {N} {quien}: ${lst(datos)}$.\par "
            r"Haz la tabla con la frecuencia absoluta, la relativa y el porcentaje, y di cuál es la moda.")
    tabla = tabla_tex(["x", "f", "h", r"\%"], filas_frec(xs, fs, N), [r"\text{Total}", str(N), "1", "100"])
    ms, veces = modas(datos)
    cuerpo = (tabla + r"\par\nobreak \vspace{2pt}"
              + "Mo $= " + "$ y $".join(R(d(m)) for m in ms) + rf"$ {{\footnotesize\color{{{AMBAR}}}(sale {veces} veces)}}")
    resumen = (r"$f$: " + ", ".join(map(str, fs)) + r"; $h$: " + "; ".join(d(F(f, N)) for f in fs)
               + "; Mo $= " + "$ y $".join(R(d(m)) for m in ms) + "$")
    return enun, cuerpo, resumen


def tabla_enunciado(cab, xs, fs):
    return tabla_tex([cab, *[d(x) for x in xs]], [["f", *map(str, fs)]], tam=r"\normalsize").replace(
        "c|" * len(xs) + "c", "l|" + "c" * len(xs))


def sol_media_tabla(ctx, xs, fs):
    """Media con la columna x · f."""
    N, S = sum(fs), sum(x * f for x, f in zip(xs, fs))
    enun = rf"{ctx[0]}. Calcula la media.\par\nobreak \vspace{{3pt}}" + tabla_enunciado(ctx[1], xs, fs)
    filas = [[d(x), str(f), rf"{d(x)} \cdot {f} = {d(x * f)}"] for x, f in zip(xs, fs)]
    tabla = tabla_tex(["x", "f", r"x \cdot f"], filas, [r"\text{Total}", c(VERDE, str(N)), c(AZUL, d(S))])
    m = F(S, N)
    cuerpo = (tabla + r"\par\nobreak \vspace{2pt}"
              + rf"$\bar{{x}} = \dfrac{{{c(AZUL, d(S))}}}{{{c(VERDE, str(N))}}} = {R(d(m))}$")
    return enun, cuerpo, rf"$\bar{{x}} = {R(d(m))}$"


def puestos(fs):
    out, k = [], 0
    for f in fs:
        out.append(ordinal(k + 1) if f == 1 else rf"{ordinal(k + 1)}\text{{ a }}{ordinal(k + f)}")
        k += f
    return out


def linea_mediana(xs, fs):
    datos, N = expandir(xs, fs), sum(fs)
    me = mediana(datos)
    if N % 2:
        return (rf"$N = {N}$: el del centro es el {ordinal(N // 2 + 1)}.\par\nobreak "
                rf"Me $= {R(d(me))}$"), me
    a, b = datos[N // 2 - 1], datos[N // 2]
    txt = rf"$N = {N}$: los del centro son el {ordinal(N // 2)} y el {ordinal(N // 2 + 1)}.\par\nobreak "
    txt += rf"Me $= {R(d(me))}$" if a == b else rf"Me $= \dfrac{{{d(a)} + {d(b)}}}{{2}} = {R(d(me))}$"
    return txt, me


def sol_mediana_tabla(ctx, xs, fs):
    """Mediana y moda contando los puestos de cada valor."""
    enun = rf"{ctx[0]}. Calcula la mediana y la moda.\par\nobreak \vspace{{3pt}}" + tabla_enunciado(ctx[1], xs, fs)
    filas = [[d(x), str(f), rf"\text{{del }}{p}"] for x, f, p in zip(xs, fs, puestos(fs))]
    tabla = tabla_tex(["x", "f", r"\text{Puestos}"], filas)
    lm, me = linea_mediana(xs, fs)
    ms, veces = modas(expandir(xs, fs))
    cuerpo = (tabla + r"\par\nobreak \vspace{2pt}" + lm + r"\par\nobreak "
              + "Mo $= " + "$ y $".join(R(d(m)) for m in ms) + rf"$ {{\footnotesize\color{{{AMBAR}}}(la $f$ mayor: {veces})}}")
    resumen = rf"Me $= {R(d(me))}$, Mo $= " + "$ y $".join(R(d(m)) for m in ms) + "$"
    return enun, cuerpo, resumen


def barras(xs, fs, etiqueta):
    """Diagrama de barras (TikZ)."""
    top = max(fs) + 1
    sx, sy = 0.62, 2.3 / top
    t = [rf"\begin{{tikzpicture}}[x={sx}cm, y={sy}cm, baseline={{([yshift=-1.6ex]current bounding box.north)}}]",
         rf"\draw[mpnBorder!70!mpnMuted, very thin] (0,0) grid[xstep=100, ystep=1] ({len(xs) + 0.4},{top});",
         rf"\draw[->, >=stealth, mpnMuted] (0,0) -- ({len(xs) + 0.6},0);",
         rf"\draw[->, >=stealth, mpnMuted] (0,0) -- (0,{top + 0.5}) node[above, font=\scriptsize, text=black] {{$f$}};"]
    for k in range(1, top + 1):
        t.append(rf"\node[left, font=\tiny] at (0,{k}) {{{k}}};")
    for i, (x, f) in enumerate(zip(xs, fs)):
        t.append(rf"\fill[mpnBlue!55, draw=mpnBlue] ({i + 0.7},0) rectangle ({i + 1.3},{f});")
        t.append(rf"\node[below, font=\scriptsize] at ({i + 1},0) {{{d(x)}}};")
    t.append(rf"\node[below, font=\scriptsize] at ({(len(xs) + 1) / 2},-0.9) {{{etiqueta}}};")
    t.append(r"\end{tikzpicture}")
    return "".join(t)


def sol_barras(ctx, xs, fs):
    """Diagrama de barras → tabla, media, mediana y moda."""
    enun = (r"\begin{minipage}[t]{0.56\linewidth}\raggedright "
            + rf"El diagrama muestra {ctx[0]}. Haz la tabla de frecuencias y calcula la media, la mediana y la moda."
            + r"\end{minipage}\hfill\begin{minipage}[t]{0.4\linewidth}\vspace{0pt}\centering "
            + barras(xs, fs, ctx[1]) + r"\end{minipage}")
    N, S = sum(fs), sum(x * f for x, f in zip(xs, fs))
    filas = [[d(x), str(f), d(x * f), rf"{p}"] for x, f, p in zip(xs, fs, puestos(fs))]
    tabla = tabla_tex(["x", "f", r"x \cdot f", r"\text{Puestos}"], filas,
                      [r"\text{Total}", c(VERDE, str(N)), c(AZUL, d(S)), ""])
    m = F(S, N)
    lm, me = linea_mediana(xs, fs)
    ms, veces = modas(expandir(xs, fs))
    cuerpo = (tabla + r"\par\nobreak \vspace{2pt}"
              + rf"$\bar{{x}} = \dfrac{{{c(AZUL, d(S))}}}{{{c(VERDE, str(N))}}} = {R(d(m))}$\par\nobreak "
              + lm + r"\par\nobreak "
              + "Mo $= " + "$ y $".join(R(d(x)) for x in ms) + rf"$ {{\footnotesize\color{{{AMBAR}}}(la barra más alta)}}")
    resumen = (rf"$\bar{{x}} = {R(d(m))}$, Me $= {R(d(me))}$, Mo $= " + "$ y $".join(R(d(x)) for x in ms) + "$")
    return enun, cuerpo, resumen


def sol_huecos(N, nombres, fs, dados):
    """Tabla con huecos: de cada fila se da f o el %; la última se deduce del total."""
    pcts = [F(f * 100, N) for f in fs]
    hueco = r"\ldots"
    filas_e = []
    for k, (nom, f, p) in enumerate(zip(nombres, fs, pcts)):
        filas_e.append([rf"\text{{{nom}}}", str(f) if dados[k] == "f" else hueco, d(p) if dados[k] == "%" else hueco])
    enun = (rf"Se pregunta a {N} alumnos por su deporte favorito. Completa la tabla y di cuál es la moda."
            r"\par\nobreak \vspace{3pt}" + tabla_tex([r"\text{Deporte}", "f", r"\%"], filas_e,
                                                     [r"\text{Total}", str(N), "100"], tam=r"\normalsize"))
    filas, notas = [], []
    for k, (nom, f, p) in enumerate(zip(nombres, fs, pcts)):
        if dados[k] == "f":
            fila = [rf"\text{{{nom}}}", str(f), c(VERDE, d(p))]
            notas.append(rf"{nom.lower()}: $\tfrac{{{f}}}{{{N}}} \cdot 100 = {d(p)}$")
        elif dados[k] == "%":
            fila = [rf"\text{{{nom}}}", c(VERDE, str(f)), d(p)]
            notas.append(rf"{nom.lower()}: ${d(p)}\%$ de ${N} = {f}$")
        else:
            fila = [rf"\text{{{nom}}}", c(VERDE, str(f)), c(VERDE, d(p))]
            otros = [g for j, g in enumerate(fs) if j != k]
            notas.append(rf"{nom.lower()}: ${N} - {sum(otros)} = {f}$ y $\tfrac{{{f}}}{{{N}}} \cdot 100 = {d(p)}$")
        filas.append(fila)
    tabla = tabla_tex([r"\text{Deporte}", "f", r"\%"], filas, [r"\text{Total}", str(N), "100"])
    mx = max(fs)
    mo = " y ".join(n.lower() for n, f in zip(nombres, fs) if f == mx)
    cuerpo = (tabla + r"\par\nobreak \vspace{2pt}{\footnotesize " + r"\par\nobreak ".join(notas) + r"}\par\nobreak "
              + rf"Mo $=$ \textbf{{{mo}}}")
    resumen = r"$f$: " + ", ".join(map(str, fs)) + r"; \%: " + ", ".join(d(p) for p in pcts) + rf"; Mo: \textbf{{{mo}}}"
    return enun, cuerpo, resumen


# ── Nivel 3: razonar con la media, el rango y la mediana ──────────────────
def sol_anadir(n, m, nuevo, que):
    S = n * m
    m2 = F(S + nuevo, n + 1)
    enun = (rf"La media de {n} {que[0]} es ${d(m)}$. Si {que[1]} ${d(nuevo)}$, ¿cuál es la nueva media?")
    cuerpo = (rf"Suma de los {n}: ${n} \cdot {d(m)} = {d(S)}$\par\nobreak "
              rf"Con el nuevo: ${d(S)} + {d(nuevo)} = {d(S + nuevo)}$, y ahora hay ${n + 1}$ datos\par\nobreak "
              rf"$\bar{{x}} = \dfrac{{{d(S + nuevo)}}}{{{n + 1}}} = {R(d(m2))}$")
    return enun, cuerpo, rf"$\bar{{x}} = {R(d(m2))}$"


def sol_nota(nombre, notas, objetivo):
    k = len(notas) + 1
    falta = k * objetivo - sum(notas)
    enun = (rf"{nombre} tiene un ${lst(notas[:-1])}$ y un ${d(notas[-1])}$ en los exámenes de un trimestre. "
            rf"¿Qué nota necesita en el próximo examen para que su media sea un ${d(objetivo)}$?")
    cuerpo = (rf"Con {k} notas y media ${d(objetivo)}$, la suma debe ser ${k} \cdot {d(objetivo)} = {d(k * objetivo)}$\par\nobreak "
              rf"Ya tiene ${' + '.join(d(x) for x in notas)} = {d(sum(notas))}$\par\nobreak "
              rf"Necesita ${d(k * objetivo)} - {d(sum(notas))} = {R(d(falta))}$")
    return enun, cuerpo, rf"un ${R(d(falta))}$"


def sol_regular(nombres, a, b, que):
    enun = (rf"{que[0]} de {nombres[0]}: ${lst(a)}$. De {nombres[1]}: ${lst(b)}$. "
            r"Calcula la media y el rango de cada uno. ¿Quién es más regular?")
    ma, mb = media(a), media(b)
    ra, rb = max(a) - min(a), max(b) - min(b)
    gana = nombres[0] if ra < rb else nombres[1]
    cuerpo = (rf"{nombres[0]}: $\bar{{x}} = \dfrac{{{d(sum(a))}}}{{{len(a)}}} = {R(d(ma))}$, "
              rf"rango $= {max(a)} - {min(a)} = {R(d(ra))}$\par\nobreak "
              rf"{nombres[1]}: $\bar{{x}} = \dfrac{{{d(sum(b))}}}{{{len(b)}}} = {R(d(mb))}$, "
              rf"rango $= {max(b)} - {min(b)} = {R(d(rb))}$\par\nobreak "
              rf"Más regular: \textbf{{{gana}}} {{\footnotesize\color{{{AMBAR}}}(su rango es menor: {que[1]} más parecidos)}}")
    resumen = (rf"medias ${R(d(ma))}$ y ${R(d(mb))}$; rangos ${R(d(ra))}$ y ${R(d(rb))}$; \textbf{{{gana}}}")
    return enun, cuerpo, resumen


def sol_atipico(datos, que):
    m, me = media(datos), mediana(datos)
    s = sorted(datos)
    enun = (rf"{que[0]}: ${lst(datos)}$ {que[1]}. Calcula la media y la mediana. ¿Cuál representa mejor a los datos?")
    cuerpo = (rf"$\bar{{x}} = \dfrac{{{d(sum(datos))}}}{{{len(datos)}}} = {R(d(m))}$\par\nobreak "
              rf"Ordenados: ${lst(s)}$ $\Rightarrow$ Me $= {R(d(me))}$\par\nobreak "
              rf"Representa mejor \textbf{{la mediana}}: el ${d(max(datos))}$ sube mucho la media, "
              rf"y {sum(1 for x in datos if x < m)} de los {len(datos)} datos están por debajo de ella.")
    resumen = rf"$\bar{{x}} = {R(d(m))}$, Me $= {R(d(me))}$; \textbf{{la mediana}}"
    return enun, cuerpo, resumen


def sol_ponderada(g1, g2):
    (n1, m1, q1), (n2, m2, q2) = g1, g2
    S1, S2 = n1 * m1, n2 * m2
    m = F(S1 + S2, n1 + n2)
    enun = (rf"En una clase, la media de los {n1} {q1} es ${d(m1)}$ y la de los {n2} {q2}, ${d(m2)}$. "
            r"¿Cuál es la media de toda la clase?")
    cuerpo = (rf"Suma de los {q1}: ${n1} \cdot {d(m1)} = {d(S1)}$\par\nobreak "
              rf"Suma de los {q2}: ${n2} \cdot {d(m2)} = {d(S2)}$\par\nobreak "
              rf"$\bar{{x}} = \dfrac{{{d(S1)} + {d(S2)}}}{{{n1} + {n2}}} = \dfrac{{{d(S1 + S2)}}}{{{n1 + n2}}} = {R(d(m))}$\par\nobreak "
              rf"{{\footnotesize\color{{{AMBAR}}}No es $\tfrac{{{d(m1)} + {d(m2)}}}{{2}} = {d(F(m1 + m2, 2))}$: hay más {q2 if n2 > n1 else q1}.}}")
    return enun, cuerpo, rf"$\bar{{x}} = {R(d(m))}$"


def construir(n, m, me, mo):
    """5 datos con media m, mediana me y moda mo (mo < me): mo, mo, me, a, b con me < a < b."""
    resto = n * m - 2 * mo - me
    a = (resto - 1) // 2
    b = resto - a
    if not (me < a < b) or not mo < me:
        return None
    return [mo, mo, me, a, b]


def sol_construir(n, m, me, mo):
    xs = construir(n, m, me, mo)
    a, b = xs[3], xs[4]
    enun = (rf"Escribe {n} números enteros con media ${d(m)}$, mediana ${d(me)}$ y moda ${d(mo)}$.")
    cuerpo = (rf"Moda ${d(mo)}$: ponemos dos ${d(mo)}$. Mediana ${d(me)}$: el del centro (3.\textsuperscript{{o}}) es ${d(me)}$.\par\nobreak "
              rf"${d(mo)},\ {d(mo)},\ {c(AZUL, d(me))},\ \_\_,\ \_\_$\par\nobreak "
              rf"Media ${d(m)}$: la suma es ${n} \cdot {d(m)} = {d(n * m)}$; faltan ${d(n * m)} - {d(2 * mo + me)} = {d(a + b)}$, "
              rf"en dos números mayores que ${d(me)}$ y distintos: ${a}$ y ${b}$.\par\nobreak "
              rf"Por ejemplo: ${R(lst(xs))}$")
    return enun, cuerpo, rf"por ejemplo ${R(lst(xs))}$"


SOLVERS = {"lista": sol_lista, "cualitativa": sol_cualitativa, "frecuencias": sol_frecuencias,
           "media_tabla": sol_media_tabla, "mediana_tabla": sol_mediana_tabla, "barras": sol_barras,
           "huecos": sol_huecos, "anadir": sol_anadir, "nota": sol_nota, "regular": sol_regular,
           "atipico": sol_atipico, "ponderada": sol_ponderada, "construir": sol_construir}


def solucion(item):
    e, cuerpo, res = SOLVERS[item[0]](*item[1:])
    if item[0] in ("anadir", "nota", "regular", "atipico", "ponderada", "construir"):
        cuerpo = cuerpo.replace(r"\par\nobreak ", r"\par\nobreak\vspace{2pt} ")   # aire para las fracciones
    return e, cuerpo, res


EJERCICIOS = {
    # Nivel 1: media, mediana y moda de una lista
    1: ("lista", (3, 7, 5, 7, 8)),
    2: ("lista", (5, 1, 4, 8, 4, 6, 7)),
    3: ("lista", (7, 3, 8, 5, 8, 11)),
    4: ("lista", (3, 6, 1, 6, 3, 4, 5)),
    5: ("lista", (12, 15, 10, 15, 14, 9, 15, 14)),
    6: ("lista", (0, 2, 1, 3, 2, 0, 4, 2, 1, 3)),
    # Nivel 2: tablas de frecuencias
    7: ("cualitativa", "frutas", tuple("FMPMNMFPMMNPFMPMNFPM")),
    8: ("frecuencias", ("familias", "Número de mascotas"), (1, 0, 2, 1, 1, 3, 0, 1, 2, 0, 1, 1, 0, 2, 1, 3, 0, 1, 2, 0)),
    9: ("media_tabla", ("Estas son las notas de un examen de 20 alumnos", r"\text{Nota}"), (4, 5, 6, 7, 8, 9), (2, 3, 5, 5, 3, 2)),
    10: ("mediana_tabla", ("Horas de deporte a la semana de 16 alumnos", r"\text{Horas}"), (1, 2, 3, 4, 5), (3, 4, 3, 5, 1)),
    11: ("barras", ("los goles que ha marcado un equipo en cada partido", "goles"), (0, 1, 2, 3, 4), (4, 6, 5, 3, 2)),
    12: ("huecos", 40, ("Fútbol", "Baloncesto", "Tenis", "Natación"), (14, 10, 6, 10), ("f", "%", "f", "")),
    # Nivel 3: razonar con la media, el rango y la mediana
    13: ("anadir", 6, 5, 12, ("números", "añadimos un")),
    14: ("nota", "Elena", (5, 7, 6), 7),
    15: ("regular", ("Luis", "Carla"), (5, 6, 7, 6, 6), (2, 10, 6, 9, 3), ("Puntos en 5 partidos", "sus puntos son")),
    16: ("atipico", (1100, 1200, 1300, 1200, 5200), ("Sueldos de las 5 personas de una tienda", "(en euros)")),
    17: ("ponderada", (10, 6, "chicos"), (15, 8, "chicas")),
    18: ("construir", 5, 6, 5, 4),
}


# ---------------------------------------------------------------------------
# Recetas para el generador de exámenes
# ---------------------------------------------------------------------------
def nivel1(r):
    n = r.randint(5, 10)
    xs = tuple(r.randint(0, 15) for _ in range(n))
    return ("lista", xs)


CTX_FREC = [("familias", "Número de mascotas"), ("alumnos", "Número de hermanos"),
            ("alumnos", "Libros leídos en verano"), ("familias", "Número de coches")]
CTX_TABLA = [("Estas son las notas de un examen", r"\text{Nota}"), ("Horas de deporte a la semana", r"\text{Horas}"),
             ("Número de hermanos de los alumnos de una clase", r"\text{Hermanos}"),
             ("Días que llovió cada semana de un trimestre", r"\text{Días}")]
CTX_BARRAS = [("los goles que ha marcado un equipo en cada partido", "goles"),
              ("cuántos hermanos tienen los alumnos de una clase", "hermanos"),
              ("los libros que han leído unos alumnos en un mes", "libros")]
DEPORTES = ["Fútbol", "Baloncesto", "Tenis", "Natación", "Atletismo"]


def _fs(r, k, N):
    """k frecuencias positivas que suman N."""
    cortes = sorted(r.sample(range(1, N), k - 1))
    return [b - a for a, b in zip([0] + cortes, cortes + [N])]


def nivel2(r):
    forma = r.choice(["cualitativa", "frecuencias", "media_tabla", "mediana_tabla", "barras", "huecos"])
    if forma == "cualitativa":
        tema = r.choice(list(LEYENDAS))
        N = r.choice([20, 25])
        ks = r.sample(list(LEYENDAS[tema][1]), 4)
        letras = [k for k, f in zip(ks, _fs(r, 4, N)) for _ in range(f)]
        r.shuffle(letras)
        return ("cualitativa", tema, tuple(letras))
    if forma == "frecuencias":
        N = r.choice([10, 20, 25])
        datos = [x for x, f in zip(range(4), _fs(r, 4, N)) for _ in range(f)]
        r.shuffle(datos)
        return ("frecuencias", r.choice(CTX_FREC), tuple(datos))
    if forma == "huecos":
        N = r.choice([20, 40, 50])
        noms = tuple(r.sample(DEPORTES, 4))
        dados = [r.choice("f%") for _ in range(3)] + [""]
        return ("huecos", N, noms, tuple(_fs(r, 4, N)), tuple(dados))
    k = r.randint(4, 6)
    ini = r.randint(0, 5)
    xs = tuple(range(ini, ini + k))
    N = r.randint(10, 20) if forma == "barras" else r.choice([16, 20, 25])
    fs = tuple(_fs(r, k, N))
    if forma == "barras":
        return ("barras", r.choice(CTX_BARRAS), xs, fs)
    ctx = r.choice(CTX_TABLA)
    ctx = (f"{ctx[0]} ({N} datos)", ctx[1])
    return (forma, ctx, xs, fs)


def nivel3(r):
    forma = r.choice(["anadir", "nota", "regular", "atipico", "ponderada", "construir"])
    if forma == "anadir":
        n = r.randint(4, 9)
        return ("anadir", n, r.randint(3, 9), r.randint(1, 20), ("números", "añadimos un"))
    if forma == "nota":
        notas = tuple(r.randint(3, 9) for _ in range(r.randint(2, 4)))
        return ("nota", r.choice(["Elena", "Mario", "Lucía", "Hugo"]), notas, r.randint(5, 8))
    if forma == "regular":
        m = r.randint(4, 8)
        a = [m + r.randint(-1, 1) for _ in range(4)]
        a.append(5 * m - sum(a))
        b = [m + r.randint(-4, 4) for _ in range(4)]
        b.append(5 * m - sum(b))
        par = r.choice([("Luis", "Carla"), ("Ana", "Pablo"), ("Sara", "Iván")])
        return ("regular", par, tuple(a), tuple(b), ("Puntos en 5 partidos", "sus puntos son"))
    if forma == "atipico":
        base = r.choice([900, 1000, 1100, 1200])
        datos = [base + 100 * r.randint(0, 3) for _ in range(4)] + [base + 100 * r.randint(30, 50)]
        r.shuffle(datos)
        return ("atipico", tuple(datos), ("Sueldos de las 5 personas de una tienda", "(en euros)"))
    if forma == "ponderada":
        n1, n2 = r.randint(8, 15), r.randint(8, 15)
        return ("ponderada", (n1, r.randint(5, 8), "chicos"), (n2, r.randint(5, 8), "chicas"))
    mo = r.randint(2, 6)
    me = mo + r.randint(1, 3)
    return ("construir", 5, r.randint(me + 1, me + 4), me, mo)


RECETAS = [
    {"id": "media-mediana-moda-lista", "nivel": 1, "ejemplos": [1, 2, 3, 4, 5, 6],
     "descripcion": "Media, mediana y moda de una lista de datos", "crear": nivel1},
    {"id": "tablas-frecuencias", "nivel": 2, "ejemplos": [7, 8, 9, 10, 11, 12],
     "descripcion": "Tablas de frecuencias: con datos sueltos, con una tabla o con un diagrama de barras", "crear": nivel2},
    {"id": "razonar-parametros", "nivel": 3, "ejemplos": [13, 14, 15, 16, 17, 18],
     "descripcion": "Razonar con la media, el rango y la mediana", "crear": nivel3},
]


def valido(receta, item, lineas=None, resultado=None):
    forma = item[0]
    try:
        if forma == "lista":
            xs = item[1]
            ms, veces = modas(xs)
            return corto(media(xs), 1) and veces >= 2 and len(ms) <= 2
        if forma in ("cualitativa", "frecuencias"):
            datos = item[2]
            N = len(datos)
            ms, _ = modas(datos)
            return len(ms) <= 2 and all(corto(F(f * 100, N), 0) and corto(F(f, N)) for f in Counter(datos).values())
        if forma in ("media_tabla", "mediana_tabla", "barras"):
            xs, fs = item[2], item[3]
            if min(fs) < 1:
                return False
            datos = expandir(xs, fs)
            ok = corto(media(datos), 2) if forma != "mediana_tabla" else True
            return ok and len(modas(datos)[0]) <= 2 and corto(mediana(datos), 1)
        if forma == "huecos":
            N, fs = item[1], item[3]
            return min(fs) >= 1 and all(corto(F(f * 100, N), 0) for f in fs) and fs.count(max(fs)) <= 2
        if forma == "anadir":
            n, m, nuevo = item[1], item[2], item[3]
            return corto(F(n * m + nuevo, n + 1), 1) and nuevo != m
        if forma == "nota":
            notas, obj = item[2], item[3]
            falta = (len(notas) + 1) * obj - sum(notas)
            return 1 <= falta <= 10
        if forma == "regular":
            a, b = item[2], item[3]
            ra, rb = max(a) - min(a), max(b) - min(b)
            return min(a + b) >= 0 and ra != rb and abs(ra - rb) >= 3 and media(a) == media(b)
        if forma == "atipico":
            datos = item[1]
            return media(datos).denominator == 1 and media(datos) > mediana(datos) + 300
        if forma == "ponderada":
            (n1, m1, _), (n2, m2, _) = item[1], item[2]
            m = F(n1 * m1 + n2 * m2, n1 + n2)
            return m1 != m2 and n1 != n2 and corto(m, 1) and m != F(m1 + m2, 2)
        if forma == "construir":
            return construir(*item[1:]) is not None
    except (ValueError, KeyError, TypeError, ZeroDivisionError, IndexError):
        return False
    return False


def ejercicio(receta, item):
    if not valido(receta, item):
        return None
    try:
        e, sol, res = solucion(item)
    except ValueError:              # algún número con demasiados decimales
        return None
    return {"enunciado": e, "solucion": sol, "resumen": res}


FICHA_APROBADA = EJERCICIOS
