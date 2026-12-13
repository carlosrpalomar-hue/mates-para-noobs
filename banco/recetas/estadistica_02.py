"""Ejercicios de la ficha estadistica-02 · Estadística: tablas de frecuencias y parámetros (2º ESO).

Tema nuevo, sin vídeo. Parte de lo de 1º (estadistica-01) y avanza:
Nivel 1: media, mediana, moda y rango de una lista (con decimales y negativos).
Nivel 2: frecuencia acumulada F (la mediana se busca en F), diagrama de barras, datos agrupados
(marca de clase), histograma y tabla con huecos.
Nivel 3: diagrama de sectores, sumar a todos los datos, dato mal copiado, media de una parte del grupo,
una frecuencia desconocida (ecuación) y dos frecuencias desconocidas (sistema).
Cada ejercicio es una tupla (forma, datos...); `solucion` da el enunciado, el desarrollo y el resumen.
"""
from fractions import Fraction as F

from recetas.estadistica_01 import (AMBAR, AZUL, ROJO, VERDE, R, barras, c, corto, expandir, lst, media,
                                    mediana, modas, ordinal, tabla_tex, tabla_enunciado)

from recetas.estadistica_01 import d as _d

MOTOR = None


def d(x):
    """Como en 1º, pero sin punto de millar por debajo de 10 000 (1307,5)."""
    t = _d(x)
    return t.replace("{.}", "") if abs(F(x)) < 10000 else t

FICHA = {
    "id": "estadistica-02",
    "titulo": "Estadística: tablas de frecuencias y parámetros",
    "curso": "2º ESO",
    "bloque": "Estadística y Probabilidad",
    "instruccion": "Calcula",
}

P = r"\par\nobreak\vspace{2pt} "


def par(x):
    """Número con paréntesis si es negativo (para restarlo)."""
    return f"({d(x)})" if x < 0 else d(x)


def htabla(filas, tam=r"\normalsize"):
    """Tabla horizontal para el enunciado: la primera columna es el nombre de cada fila."""
    n = len(filas[0])
    cuerpo = r" \\ \hline ".join(" & ".join(f) for f in filas)
    return (rf"{{{tam}\renewcommand{{\arraystretch}}{{1.25}}$\begin{{array}}[t]{{l|{'c' * (n - 1)}}}"
            + cuerpo + r"\end{array}$}")


def intervalo(a, b):
    return rf"{{}}[{d(a)},\,{d(b)})"     # {} delante: tras \\ un «[» se leería como \\[espacio]


def acumuladas(fs):
    out, k = [], 0
    for f in fs:
        k += f
        out.append(k)
    return out


def valor_en(xs, Fs, k):
    """El dato que ocupa el puesto k: el primero cuya F llega a k."""
    return next(x for x, Fx in zip(xs, Fs) if Fx >= k)


def linea_mediana_F(xs, fs):
    """Mediana buscando en la columna F. Devuelve (texto, mediana, valores del centro)."""
    N, Fs = sum(fs), acumuladas(fs)
    if N % 2:
        k = N // 2 + 1
        v = valor_en(xs, Fs, k)
        Fv = Fs[xs.index(v)]
        txt = (rf"$N = {N}$: el del centro es el {ordinal(k)}. La primera $F$ que llega a {k} es "
               rf"${c(AZUL, Fv)}$, en $x = {d(v)}$.{P}Me $= {R(d(v))}$")
        return txt, F(v), {v}
    k1, k2 = N // 2, N // 2 + 1
    a, b = valor_en(xs, Fs, k1), valor_en(xs, Fs, k2)
    txt = rf"$N = {N}$: los del centro son el {ordinal(k1)} y el {ordinal(k2)}.{P}"
    if a == b:
        Fa = Fs[xs.index(a)]
        txt += (rf"Los dos están en $x = {d(a)}$ (su $F = {c(AZUL, Fa)}$ ya llega a {k2}).{P}Me $= {R(d(a))}$")
        return txt, F(a), {a}
    Fa = Fs[xs.index(a)]
    me = F(a + b, 2)
    txt += (rf"$F = {c(AZUL, Fa)}$ en $x = {d(a)}$: el {ordinal(k1)} es ${d(a)}$ y el {ordinal(k2)} ya es ${d(b)}$.{P}"
            rf"Me $= \dfrac{{{d(a)} + {d(b)}}}{{2}} = {R(d(me))}$")
    return txt, me, {a, b}


def lado(tabla, texto, w=0.34):
    """La tabla a la izquierda y la explicación a la derecha (la solución ocupa menos alto)."""
    return (rf"\begin{{minipage}}[t]{{{w}\linewidth}}\vspace{{0pt}}{tabla}\end{{minipage}}\hfill"
            rf"\begin{{minipage}}[t]{{{0.98 - w:.2f}\linewidth}}\vspace{{0pt}}\raggedright {texto}\end{{minipage}}")


def texto_moda(xs, fs, nota="la $f$ mayor"):
    ms, veces = modas(expandir(xs, fs))
    return ("Mo $= " + "$ y $".join(R(d(m)) for m in ms) + rf"$ {{\footnotesize\color{{{AMBAR}}}({nota}: {veces})}}",
            "Mo $= " + "$ y $".join(R(d(m)) for m in ms) + "$")


# ── Nivel 1: media, mediana, moda y rango de una lista ─────────────────────
def sep(xs):
    return r";\ " if any(F(x).denominator > 1 for x in xs) else r",\ "


def sol_lista(xs):
    s, n = sorted(xs), len(xs)
    larga = sum(len(d(x)) + 2 for x in xs) > 20
    cen = [n // 2] if n % 2 else [n // 2 - 1, n // 2]
    orden = sep(xs).join(c(AZUL, d(x)) if k in cen else d(x) for k, x in enumerate(s))
    m, me, (ms, veces) = media(xs), mediana(xs), modas(xs)
    suma = " + ".join(par(x) if k else d(x) for k, x in enumerate(xs))
    lin = [rf"Ordenamos ($n = {n}$):{P}${orden}$",
           (rf"$\bar{{x}} = \dfrac{{{suma}}}{{{n}}} = \dfrac{{{d(sum(xs))}}}{{{n}}} = {R(d(m))}$" if not larga else
            rf"Suma: ${' + '.join(par(x) if k else d(x) for k, x in enumerate(xs[:n // 2]))}$"
            rf"{P}$\phantom{{\text{{Suma: }}}}+ {' + '.join(par(x) for x in xs[n // 2:])} = {d(sum(xs))}$"
            rf"{P}$\bar{{x}} = \dfrac{{{d(sum(xs))}}}{{{n}}} = {R(d(m))}$")]
    if n % 2:
        lin.append(rf"Me $= {R(d(me))}$ \enspace{{\footnotesize\color{{{AZUL}}}(el {ordinal(n // 2 + 1)} dato)}}")
    else:
        a, b = s[n // 2 - 1], s[n // 2]
        lin.append(rf"Me $= \dfrac{{{d(a)} + {par(b)}}}{{2}} = {R(d(me))}$")
    lin.append("Mo $= " + "$ y $".join(R(d(x)) for x in ms)
               + rf"$ \enspace{{\footnotesize\color{{{AMBAR}}}(sale{'n' if len(ms) > 1 else ''} {veces} veces)}}")
    rg = max(xs) - min(xs)
    lin.append(rf"Rango $= {d(max(xs))} - {par(min(xs))} = {R(d(rg))}$")
    cuerpo = P.join(lin)
    resumen = (rf"$\bar{{x}} = {R(d(m))}$, Me $= {R(d(me))}$, Mo $= " + "$ y $".join(R(d(x)) for x in ms)
               + rf"$, rango $= {R(d(rg))}$")
    return ("; " if ";" in sep(xs) else ", ").join(f"${d(x)}$" for x in xs), cuerpo, resumen


# ── Nivel 2: frecuencia acumulada, barras, datos agrupados ─────────────────
CTX_ACUM = {
    "libros": ("Libros leídos en un mes por", "alumnos", "han leído {k} libros o menos"),
    "hermanos": ("Número de hermanos de", "alumnos", "tienen {k} hermanos o menos"),
    "mascotas": ("Número de mascotas de", "familias", "tienen {k} mascotas o menos"),
}


def sol_acumuladas(tema, datos, k):
    """Datos sueltos: tabla con f, F, h y %, y cuántos llegan hasta k (la F de k)."""
    que, quien, pregunta = CTX_ACUM[tema]
    xs = sorted(set(datos))
    fs = [datos.count(x) for x in xs]
    N, Fs = len(datos), acumuladas(fs)
    enun = (rf"{que} {N} {quien}: ${lst(datos)}$.\par "
            rf"Haz la tabla con $f$, $F$, $h$ y $\%$. ¿Cuántos {quien} {pregunta.format(k=k)}?")
    filas = [[d(x), str(f), c(AZUL, Fx) if x == k else str(Fx), d(F(f, N)), d(F(100 * f, N))]
             for x, f, Fx in zip(xs, fs, Fs)]
    tabla = tabla_tex(["x", "f", "F", "h", r"\%"], filas, [r"\text{Total}", str(N), "", "1", "100"])
    Fk = Fs[xs.index(k)]
    cuerpo = (tabla + P + rf"{{\footnotesize\color{{{AZUL}}}$F$ = la $f$ de su fila más la $F$ de la fila de arriba}}" + P
              + rf"{k} o menos: la $F$ de $x = {k}$ $\Rightarrow$ ${R(Fk)}$ {quien}")
    resumen = r"$F$: " + ", ".join(map(str, Fs)) + rf"; ${R(Fk)}$ {quien}"
    return enun, cuerpo, resumen


def sol_mediana_F(ctx, xs, fs):
    """Mediana y moda desde una tabla, buscando el centro en la columna F."""
    enun = rf"{ctx[0]}. Calcula la mediana y la moda.\par\nobreak \vspace{{3pt}}" + tabla_enunciado(ctx[1], xs, fs)
    txt, me, centro = linea_mediana_F(xs, fs)
    Fs = acumuladas(fs)
    filas = [[c(AZUL, d(x)) if x in centro else d(x), str(f), str(Fx)] for x, f, Fx in zip(xs, fs, Fs)]
    tm, rm = texto_moda(xs, fs)
    cuerpo = lado(tabla_tex(["x", "f", "F"], filas), txt + P + tm, 0.26)
    return enun, cuerpo, rf"Me $= {R(d(me))}$, " + rm


def sol_barras_F(ctx, xs, fs):
    """Diagrama de barras → media (con x · f), mediana (con F) y moda."""
    enun = (r"\begin{minipage}[t]{0.56\linewidth}\raggedright "
            + rf"El diagrama muestra {ctx[0]}. Calcula la media, la mediana y la moda."
            + r"\end{minipage}\hfill\begin{minipage}[t]{0.4\linewidth}\vspace{0pt}\centering "
            + barras(xs, fs, ctx[1]) + r"\end{minipage}")
    N, S, Fs = sum(fs), sum(x * f for x, f in zip(xs, fs)), acumuladas(fs)
    txt, me, centro = linea_mediana_F(xs, fs)
    filas = [[c(AZUL, d(x)) if x in centro else d(x), str(f), d(x * f), str(Fx)] for x, f, Fx in zip(xs, fs, Fs)]
    tabla = tabla_tex(["x", "f", r"x \cdot f", "F"], filas, [r"\text{Total}", c(VERDE, N), c(ROJO, d(S)), ""])
    m = F(S, N)
    tm, rm = texto_moda(xs, fs, "la barra más alta")
    cuerpo = lado(tabla, rf"$\bar{{x}} = \dfrac{{{c(ROJO, d(S))}}}{{{c(VERDE, N)}}} = {R(d(m))}$" + P + txt + P + tm, 0.42)
    return enun, cuerpo, rf"$\bar{{x}} = {R(d(m))}$, Me $= {R(d(me))}$, " + rm


def tabla_intervalos(cab, lims, fs):
    return htabla([[cab, *[intervalo(a, b) for a, b in zip(lims, lims[1:])]], ["f", *map(str, fs)]])


def sol_agrupados(ctx, lims, fs):
    """Datos agrupados: marca de clase, media aproximada e intervalo modal."""
    enun = (rf"{ctx[0]}. Calcula la media aproximada y el intervalo modal.\par\nobreak \vspace{{3pt}}"
            + tabla_intervalos(ctx[1], lims, fs))
    marcas = [F(a + b, 2) for a, b in zip(lims, lims[1:])]
    N, S = sum(fs), sum(x * f for x, f in zip(marcas, fs))
    mx = max(fs)
    k = fs.index(mx)
    filas = [[intervalo(a, b), c(AZUL, d(x)), str(f), d(x * f)] for a, b, x, f in zip(lims, lims[1:], marcas, fs)]
    tabla = tabla_tex([r"\text{Intervalo}", c(AZUL, r"x_i"), "f", r"x_i \cdot f"], filas,
                      [r"\text{Total}", "", c(VERDE, N), c(ROJO, d(S))])
    m = F(S, N)
    modal = rf"$[{d(lims[k])},\,{d(lims[k + 1])})$"
    cuerpo = (tabla + P
              + rf"{{\footnotesize\color{{{AZUL}}}$x_i$ = marca de clase, el punto medio: $\tfrac{{{d(lims[0])} + {d(lims[1])}}}{{2}} = {d(marcas[0])}$}}"
              + P + rf"$\bar{{x}} \approx \dfrac{{{c(ROJO, d(S))}}}{{{c(VERDE, N)}}} = {R(d(m))}$" + P
              + rf"Intervalo modal: \textbf{{{modal}}} {{\footnotesize\color{{{AMBAR}}}(la $f$ mayor: {mx})}}")
    return enun, cuerpo, rf"$\bar{{x}} \approx {R(d(m))}$; modal \textbf{{{modal}}}"


def histograma(lims, fs, etiqueta):
    """Histograma (TikZ): barras pegadas, una por intervalo."""
    top = max(fs) + 2
    paso = 2 if top > 10 else 1
    w = lims[1] - lims[0]
    sx, sy = 3.1 / (lims[-1] - lims[0]), 2.2 / top
    t = [rf"\begin{{tikzpicture}}[x={sx:.4f}cm, y={sy:.4f}cm, baseline={{([yshift=-1.6ex]current bounding box.north)}}]",
         rf"\draw[mpnBorder!70!mpnMuted, very thin] ({lims[0]},0) grid[xstep=1000, ystep={paso}] ({lims[-1] + w * 0.3},{top});",
         rf"\draw[->, >=stealth, mpnMuted] ({lims[0]},0) -- ({lims[-1] + w * 0.4},0);",
         rf"\draw[->, >=stealth, mpnMuted] ({lims[0]},0) -- ({lims[0]},{top + 0.6}) node[above, font=\scriptsize, text=black] {{$f$}};"]
    for k in range(paso, top + 1, paso):
        t.append(rf"\node[left, font=\tiny] at ({lims[0]},{k}) {{{k}}};")
    for a, b, f in zip(lims, lims[1:], fs):
        t.append(rf"\fill[mpnBlue!55, draw=mpnBlue] ({a},0) rectangle ({b},{f});")
    for a in lims:
        t.append(rf"\node[below, font=\tiny] at ({a},0) {{{d(a)}}};")
    t.append(rf"\node[below, font=\scriptsize] at ({(lims[0] + lims[-1]) / 2},{-top * 0.17:.2f}) {{{etiqueta}}};")
    t.append(r"\end{tikzpicture}")
    return "".join(t)


def sol_histograma(ctx, lims, fs, menos, desde):
    """Histograma → tabla con F; cuántos están por debajo de un valor y qué % está por encima de otro."""
    quien = ctx[2]
    enun = (r"\begin{minipage}[t]{0.56\linewidth}\raggedright "
            + rf"El histograma muestra {ctx[0]}. ¿Cuántos {quien} {ctx[3]} menos de {d(menos)} {ctx[4]}? "
            + rf"¿Qué porcentaje {ctx[5]} {d(desde)} {ctx[4]} o más?"
            + r"\end{minipage}\hfill\begin{minipage}[t]{0.4\linewidth}\vspace{0pt}\centering "
            + histograma(lims, fs, ctx[1]) + r"\end{minipage}")
    N, Fs = sum(fs), acumuladas(fs)
    i = lims.index(menos) - 1
    j = lims.index(desde)
    mas = sum(fs[j:])
    filas = [[intervalo(a, b), str(f), c(AZUL, Fx) if k == i else str(Fx)]
             for k, (a, b, f, Fx) in enumerate(zip(lims, lims[1:], fs, Fs))]
    tabla = tabla_tex([r"\text{Intervalo}", "f", "F"], filas, [r"\text{Total}", str(N), ""])
    pc = F(100 * mas, N)
    sumas = " + ".join(map(str, fs[j:]))
    cuerpo = lado(tabla, rf"Menos de {d(menos)}: la $F$ de ${intervalo(lims[i], lims[i + 1])}$ $\Rightarrow$ ${R(Fs[i])}$ {quien}"
              + P + rf"{d(desde)} o más: ${sumas + ' = ' if len(fs[j:]) > 1 else ''}{mas}$ de {N}"
              + P + rf"$\tfrac{{{mas}}}{{{N}}} \cdot 100 = {R(d(pc))}\%$", 0.4)
    return enun, cuerpo, rf"${R(Fs[i])}$ {quien}; ${R(d(pc))}\%$"


def sol_huecos_F(xs, fs, dadof, dadoF):
    """Tabla con huecos en f y en F: se completa con F = F de arriba + f, y luego la mediana."""
    Fs = acumuladas(fs)
    h = r"\ldots"
    fila_f = [str(f) if df else h for f, df in zip(fs, dadof)]
    fila_F = [str(Fx) if dF else h for Fx, dF in zip(Fs, dadoF)]
    enun = (r"Completa la tabla y calcula la mediana.\par\nobreak \vspace{3pt}"
            + htabla([["x", *map(d, xs)], ["f", *fila_f], ["F", *fila_F]]))
    notas, filas = [], []
    for k, (x, f, Fx, df, dF) in enumerate(zip(xs, fs, Fs, dadof, dadoF)):
        arriba = Fs[k - 1] if k else 0
        if not df:
            notas.append(rf"$f$ de ${d(x)}$: ${Fx} - {arriba} = {f}$")
        if not dF:
            notas.append(rf"$F$ de ${d(x)}$: ${arriba} + {f} = {Fx}$")
        filas.append([d(x), str(f) if df else c(VERDE, f), str(Fx) if dF else c(VERDE, Fx)])
    txt, me, _ = linea_mediana_F(xs, fs)
    cuerpo = lado(tabla_tex(["x", "f", "F"], filas), r"{\footnotesize " + r"\par ".join(notas) + "}" + P + txt, 0.26)
    return enun, cuerpo, r"$f$: " + ", ".join(map(str, fs)) + rf"; Me $= {R(d(me))}$"


# ── Nivel 3: razonar ────────────────────────────────────────────────────────
COLORES_SECTOR = ["mpnBlue!60", "mpnGreen!55", "mpnAmberText!55", "mpnRed!45", "mpnMuted!40"]


def tarta(nombres, grados):
    t = [r"\begin{tikzpicture}[baseline={([yshift=-1.6ex]current bounding box.north)}]"]
    a = 90
    for k, (nom, g) in enumerate(zip(nombres, grados)):
        b = a - g
        t.append(rf"\fill[{COLORES_SECTOR[k]}, draw=white, thick] (0,0) -- ({a}:0.85) arc ({a}:{b}:0.85) -- cycle;")
        mid = (a + b) / 2
        t.append(rf"\node[font=\tiny] at ({mid:.1f}:0.52) {{{g}$^\circ$}};")
        t.append(rf"\node[font=\tiny, anchor={'west' if -90 < (mid % 360 if mid % 360 <= 180 else mid % 360 - 360) < 90 else 'east'}] "
                 rf"at ({mid:.1f}:0.9) {{{nom}}};")
        a = b
    t.append(r"\end{tikzpicture}")
    return "".join(t)


def sol_sectores(que, nombres, fs):
    N = sum(fs)
    enun = (rf"Se pregunta a {N} alumnos {que}. ¿Cuántos grados mide cada sector del diagrama de sectores?"
            r"\par\nobreak \vspace{3pt}" + htabla([[r"\text{Respuesta}", *[rf"\text{{{n}}}" for n in nombres]],
                                                    ["f", *map(str, fs)]]))
    grados = [360 * f // N for f in fs]
    lin = [rf"Cada sector: $\tfrac{{f}}{{N}} \cdot 360^\circ$"]
    for n, f, g in zip(nombres, fs, grados):
        lin.append(rf"{n}: $\tfrac{{{f}}}{{{N}}} \cdot 360 = {R(str(g) + r'^\circ')}$")
    lin.append(rf"{{\footnotesize\color{{{VERDE}}}Comprobación: ${' + '.join(map(str, grados))} = 360^\circ$}}")
    cuerpo = (r"\begin{minipage}[t]{0.54\linewidth}\raggedright " + P.join(lin) + r"\end{minipage}\hfill"
              r"\begin{minipage}[t]{0.44\linewidth}\vspace{0pt}\centering " + tarta(nombres, grados) + r"\end{minipage}")
    resumen = ", ".join(rf"${R(str(g) + r'^\circ')}$" for g in grados)
    return enun, cuerpo, resumen


def sol_sumar(m, me, mo, rg, k):
    pts = "punto" if k == 1 else "puntos"
    enun = (rf"Las notas de un examen tienen media ${d(m)}$, mediana ${d(me)}$, moda ${d(mo)}$ y rango ${d(rg)}$. "
            rf"El profesor sube {k} {pts} a todos. ¿Cuánto valen ahora?")
    cuerpo = P.join([
        rf"Todas las notas suben ${k}$: la suma sube ${k}$ por cada nota, y la media también sube ${k}$.",
        rf"$\bar{{x}} = {d(m)} + {k} = {R(d(m + k))}$",
        rf"El orden no cambia: la del centro sube ${k}$ $\Rightarrow$ Me $= {d(me)} + {k} = {R(d(me + k))}$",
        rf"La más repetida sigue siéndolo $\Rightarrow$ Mo $= {d(mo)} + {k} = {R(d(mo + k))}$",
        rf"La mayor y la menor suben lo mismo $\Rightarrow$ rango $= {R(d(rg))}$ {{\footnotesize\color{{{AMBAR}}}(no cambia)}}"])
    resumen = (rf"$\bar{{x}} = {R(d(m + k))}$, Me $= {R(d(me + k))}$, Mo $= {R(d(mo + k))}$, rango $= {R(d(rg))}$")
    return enun, cuerpo, resumen


def sol_copiado(n, m, bien, mal):
    S = n * m
    S2 = S - mal + bien
    m2 = F(S2, n)
    enun = (rf"La media de {n} datos es ${d(m)}$, pero luego se ve que un ${d(bien)}$ se copió mal como ${d(mal)}$. "
            r"¿Cuál es la media correcta?")
    cuerpo = P.join([rf"Suma con el error: ${n} \cdot {d(m)} = {d(S)}$",
                     rf"Quitamos el ${d(mal)}$ y ponemos el ${d(bien)}$: ${d(S)} - {d(mal)} + {d(bien)} = {d(S2)}$",
                     rf"Siguen siendo {n} datos: $\bar{{x}} = \dfrac{{{d(S2)}}}{{{n}}} = {R(d(m2))}$"])
    return enun, cuerpo, rf"$\bar{{x}} = {R(d(m2))}$"


def sol_parte(N, m, n1, m1):
    n2 = N - n1
    S, S1 = N * m, n1 * m1
    m2 = F(S - S1, n2)
    enun = (rf"En una clase de {N} alumnos, la media de un examen es ${d(m)}$. Los {n1} que han suspendido "
            rf"tienen de media ${d(m1)}$. ¿Cuál es la media de los aprobados?")
    cuerpo = P.join([rf"Suma de toda la clase: ${N} \cdot {d(m)} = {d(S)}$",
                     rf"Suma de los suspensos: ${n1} \cdot {d(m1)} = {d(S1)}$",
                     rf"Aprobados: ${N} - {n1} = {n2}$ alumnos, que suman ${d(S)} - {d(S1)} = {d(S - S1)}$",
                     rf"$\bar{{x}} = \dfrac{{{d(S - S1)}}}{{{n2}}} = {R(d(m2))}$"])
    return enun, cuerpo, rf"$\bar{{x}} = {R(d(m2))}$"


def ecuacion(lineas):
    return (r"$\begin{array}{@{}l@{}}" + r" \\[3pt] ".join(lineas) + r"\end{array}$")


def sol_desconocida(xs, fs, k, m):
    """Una frecuencia desconocida a (en la posición k) para que la media sea m."""
    fe = [("a" if j == k else str(f)) for j, f in enumerate(fs)]
    enun = (rf"En esta tabla falta una frecuencia. Halla $a$ sabiendo que la media es ${d(m)}$."
            r"\par\nobreak \vspace{3pt}" + htabla([["x", *map(d, xs)], ["f", *fe]]))
    otros = [(x, f) for j, (x, f) in enumerate(zip(xs, fs)) if j != k]
    n0, s0, xk = sum(f for _, f in otros), sum(x * f for x, f in otros), xs[k]
    a = fs[k]
    sum_txt = " + ".join(rf"{d(x)} \cdot {f}" if j != k else rf"{d(x)}a" for j, (x, f) in enumerate(zip(xs, fs)))
    cuerpo = P.join([
        rf"$N = {n0} + a$; \enspace suma $= {sum_txt} = {d(s0)} + {d(xk)}a$",
        rf"Media ${d(m)}$: \enspace $\dfrac{{{d(s0)} + {d(xk)}a}}{{{n0} + a}} = {d(m)}$",
        ecuacion([rf"{d(s0)} + {d(xk)}a = {d(m)} \cdot ({n0} + a)",
                  rf"{d(s0)} + {d(xk)}a = {d(m * n0)} + {d(m)}a",
                  rf"{d(s0 - m * n0)} = {d(m - xk)}a" if m > xk else rf"{d(m * n0 - s0)} = {d(xk - m)}a",
                  rf"a = {R(str(a))}"]),
        rf"{{\footnotesize\color{{{VERDE}}}Comprobación: $\tfrac{{{d(s0 + xk * a)}}}{{{n0 + a}}} = {d(m)}$}}"])
    return enun, cuerpo, rf"$a = {R(str(a))}$"


def sol_sistema(xs, fs, ka, kb, m):
    """Dos frecuencias desconocidas a y b con N y la media conocidos: sistema por sustitución."""
    N = sum(fs)
    fe = [("a" if j == ka else "b" if j == kb else str(f)) for j, f in enumerate(fs)]
    enun = (rf"En esta tabla hay {N} datos y la media es ${d(m)}$. Halla las frecuencias $a$ y $b$."
            r"\par\nobreak \vspace{3pt}" + htabla([["x", *map(d, xs)], ["f", *fe]]))
    otros = [(x, f) for j, (x, f) in enumerate(zip(xs, fs)) if j not in (ka, kb)]
    n0, s0 = sum(f for _, f in otros), sum(x * f for x, f in otros)
    xa, xb, a, b = xs[ka], xs[kb], fs[ka], fs[kb]
    K, T = N - n0, N * m - s0
    ta = "a" if xa == 1 else rf"{d(xa)}a"
    cuerpo = P.join([
        rf"Hay {N} datos: ${n0} + a + b = {N}$ $\Rightarrow$ $a + b = {K}$",
        rf"Suma $= {N} \cdot {d(m)} = {d(N * m)}$ $\Rightarrow$ ${d(s0)} + {ta} + {d(xb)}b = {d(N * m)}$ $\Rightarrow$ ${ta} + {d(xb)}b = {d(T)}$",
        r"Sustituimos $a = " + rf"{K} - b$:",
        ecuacion([rf"{d(xa) + ' ' if xa != 1 else ''}{'(' if xa != 1 else ''}{K} - b{')' if xa != 1 else ''} + {d(xb)}b = {d(T)}",
                  rf"{d(xa * K)} - {d(xa) if xa != 1 else ''}b + {d(xb)}b = {d(T)}",
                  *([rf"{d(xb - xa)}b = {d(T - xa * K)}"] if xb - xa != 1 else []),
                  rf"b = {R(str(b))}, \quad a = {K} - {b} = {R(str(a))}"]),
        rf"{{\footnotesize\color{{{VERDE}}}Comprobación: ${n0 + a + b}$ datos y suma ${d(s0 + xa * a + xb * b)} = {N} \cdot {d(m)}$}}"])
    return enun, cuerpo, rf"$a = {R(str(a))}$, $b = {R(str(b))}$"


SOLVERS = {"lista": sol_lista, "acumuladas": sol_acumuladas, "mediana_F": sol_mediana_F, "barras_F": sol_barras_F,
           "agrupados": sol_agrupados, "histograma": sol_histograma, "huecos_F": sol_huecos_F,
           "sectores": sol_sectores, "sumar": sol_sumar, "copiado": sol_copiado, "parte": sol_parte,
           "desconocida": sol_desconocida, "sistema": sol_sistema}


def solucion(item):
    return SOLVERS[item[0]](*item[1:])


EJERCICIOS = {
    # Nivel 1: media, mediana, moda y rango
    1: ("lista", (6, 9, 4, 9, 7)),
    2: ("lista", (4, 7, 3, 8, 7, 1)),
    3: ("lista", (12, 15, 11, 15, 18, 13, 14)),
    4: ("lista", (F("1.2"), F("1.5"), F("1.8"), F("1.5"), F(2))),
    5: ("lista", (-3, 2, 0, -1, 2, 4, -2, 2)),
    6: ("lista", (15, 18, 20, 15, 22, 25, 18, 15, 20, 22)),
    # Nivel 2: frecuencia acumulada, barras, datos agrupados, histograma, huecos
    7: ("acumuladas", "libros", (1, 3, 0, 2, 1, 4, 2, 1, 3, 0, 2, 1, 3, 1, 2, 0, 4, 1, 2, 3), 2),
    8: ("mediana_F", ("Número de hermanos de 20 alumnos", r"\text{Hermanos}"), (0, 1, 2, 3, 4), (3, 5, 2, 6, 4)),
    9: ("barras_F", ("los goles que ha marcado un equipo en cada partido", "goles"), (0, 1, 2, 3, 4), (3, 4, 5, 6, 2)),
    10: ("agrupados", ("Peso en kg de 25 alumnos", r"\text{Peso}"), (40, 45, 50, 55, 60, 65), (3, 6, 8, 5, 3)),
    11: ("histograma", ("cuánto tardan 40 alumnos en llegar al instituto", "minutos", "alumnos", "tardan", "minutos", "tarda"),
         (0, 10, 20, 30, 40), (6, 14, 12, 8), 20, 30),
    12: ("huecos_F", (1, 2, 3, 4, 5), (4, 5, 6, 3, 3), (True, False, True, False, True), (True, True, False, True, False)),
    # Nivel 3: razonar
    13: ("sectores", "cómo vienen al instituto", ("Andando", "Bus", "Coche", "Bici"), (18, 10, 8, 4)),
    14: ("sumar", F("5.8"), 6, 7, 6, 1),
    15: ("copiado", 10, F("6.4"), 9, 4),
    16: ("parte", 25, 6, 5, 3),
    17: ("desconocida", (1, 2, 3, 4), (6, 3, 6, 5), 1, F("2.5")),
    18: ("sistema", (1, 2, 3, 4), (4, 7, 6, 3), 1, 2, F("2.4")),
}


# ---------------------------------------------------------------------------
# Recetas para el generador de exámenes
# ---------------------------------------------------------------------------
def _fs(r, k, N):
    """k frecuencias positivas que suman N."""
    cortes = sorted(r.sample(range(1, N), k - 1))
    return [b - a for a, b in zip([0] + cortes, cortes + [N])]


def nivel1(r):
    n = r.randint(5, 10)
    forma = r.choice(["enteros", "negativos", "decimales"])
    if forma == "enteros":
        xs = [r.randint(0, 25) for _ in range(n)]
    elif forma == "negativos":
        xs = [r.randint(-6, 6) for _ in range(n)]
    else:
        xs = [F(r.randint(10, 25), 10) for _ in range(n)]
    for _ in range(r.randint(1, 2)):          # algún dato repetido para que haya moda
        xs[r.randrange(n)] = xs[r.randrange(n)]
    return ("lista", tuple(xs))


CTX_TABLA = [("Número de hermanos de {N} alumnos", r"\text{Hermanos}"),
             ("Notas de un examen de {N} alumnos", r"\text{Nota}"),
             ("Días de lluvia por semana en {N} semanas", r"\text{Días}"),
             ("Horas de deporte a la semana de {N} alumnos", r"\text{Horas}")]
CTX_BARRAS = [("los goles que ha marcado un equipo en cada partido", "goles"),
              ("cuántos hermanos tienen los alumnos de una clase", "hermanos"),
              ("los libros que han leído unos alumnos en un mes", "libros")]
CTX_AGRUP = [("Peso en kg de {N} alumnos", r"\text{Peso}", (40, 5)),
             ("Altura en cm de {N} alumnos", r"\text{Altura}", (150, 5)),
             ("Minutos que dedican {N} alumnos a los deberes", r"\text{Minutos}", (0, 15))]
CTX_HIST = [(("cuánto tardan {N} alumnos en llegar al instituto", "minutos", "alumnos", "tardan", "minutos", "tarda"), (0, 10)),
            (("la altura de {N} alumnos", "cm", "alumnos", "miden", "cm", "mide"), (140, 10)),
            (("cuántas horas duermen {N} adultos", "horas", "adultos", "duermen", "horas", "duerme"), (4, 1))]
SECTORES = [("cómo vienen al instituto", ("Andando", "Bus", "Coche", "Bici")),
            ("por su deporte favorito", ("Fútbol", "Baloncesto", "Tenis", "Natación")),
            ("por su estación favorita", ("Primavera", "Verano", "Otoño", "Invierno"))]


def nivel2(r):
    forma = r.choice(["acumuladas", "mediana_F", "barras_F", "agrupados", "histograma", "huecos_F"])
    if forma == "acumuladas":
        N = r.choice([20, 25])
        fs = _fs(r, 5, N)
        datos = [x for x, f in zip(range(5), fs) for _ in range(f)]
        r.shuffle(datos)
        return ("acumuladas", r.choice(list(CTX_ACUM)), tuple(datos), r.randint(1, 3))
    if forma in ("mediana_F", "barras_F"):
        k = r.randint(4, 6)
        ini = r.randint(0, 4)
        xs = tuple(range(ini, ini + k))
        N = r.randint(12, 25) if forma == "mediana_F" else r.randint(10, 20)
        fs = tuple(_fs(r, k, N))
        if forma == "barras_F":
            return ("barras_F", r.choice(CTX_BARRAS), xs, fs)
        t = r.choice(CTX_TABLA)
        return ("mediana_F", (t[0].format(N=N), t[1]), xs, fs)
    if forma == "agrupados":
        t = r.choice(CTX_AGRUP)
        k = r.randint(4, 5)
        lims = tuple(t[2][0] + t[2][1] * i for i in range(k + 1))
        N = r.choice([20, 25, 30, 40])
        return ("agrupados", (t[0].format(N=N), t[1]), lims, tuple(_fs(r, k, N)))
    if forma == "histograma":
        ctx, (a, w) = r.choice(CTX_HIST)
        k = r.randint(4, 5)
        lims = tuple(a + w * i for i in range(k + 1))
        N = r.choice([20, 25, 40, 50])
        ctx = (ctx[0].format(N=N), *ctx[1:])
        menos = lims[r.randint(1, k - 1)]
        desde = lims[r.randint(1, k - 1)]
        return ("histograma", ctx, lims, tuple(_fs(r, k, N)), menos, desde)
    k = 5
    xs = tuple(range(1, 6))
    fs = tuple(_fs(r, k, r.randint(15, 25)))
    dadof = [True] * k
    dadoF = [True] * k
    for j in r.sample(range(1, k), 2):
        dadof[j] = False
    for j in range(1, k):
        if dadof[j] and r.random() < 0.6:
            dadoF[j] = False
    return ("huecos_F", xs, fs, tuple(dadof), tuple(dadoF))


def nivel3(r):
    forma = r.choice(["sectores", "sumar", "copiado", "parte", "desconocida", "sistema"])
    if forma == "sectores":
        que, nombres = r.choice(SECTORES)
        N = r.choice([20, 24, 30, 36, 40, 60])
        return ("sectores", que, nombres, tuple(_fs(r, 4, N)))
    if forma == "sumar":
        me = r.randint(4, 7)
        return ("sumar", F(r.randint(40, 75), 10), me, r.randint(4, 8), r.randint(4, 8), r.randint(1, 2))
    if forma == "copiado":
        bien, mal = r.sample(range(1, 11), 2)
        return ("copiado", r.choice([5, 8, 10, 20]), F(r.randint(40, 80), 10), bien, mal)
    if forma == "parte":
        N = r.choice([20, 24, 25, 30])
        return ("parte", N, r.randint(5, 7), r.randint(3, 8), r.randint(2, 4))
    xs = (1, 2, 3, 4)
    fs = [r.randint(2, 8) for _ in xs]
    N = sum(fs)
    m = F(sum(x * f for x, f in zip(xs, fs)), N)
    if forma == "desconocida":
        return ("desconocida", xs, tuple(fs), r.randrange(4), m)
    ka, kb = sorted(r.sample(range(4), 2))
    return ("sistema", xs, tuple(fs), ka, kb, m)


RECETAS = [
    {"id": "media-mediana-moda-rango", "nivel": 1, "ejemplos": [1, 2, 3, 4, 5, 6],
     "descripcion": "Media, mediana, moda y rango de una lista (con decimales y negativos)", "crear": nivel1},
    {"id": "frecuencia-acumulada-agrupados", "nivel": 2, "ejemplos": [7, 8, 9, 10, 11, 12],
     "descripcion": "Frecuencia acumulada, mediana con F, diagrama de barras, datos agrupados e histograma",
     "crear": nivel2},
    {"id": "razonar-estadistica-2", "nivel": 3, "ejemplos": [13, 14, 15, 16, 17, 18],
     "descripcion": "Diagrama de sectores, propiedades de la media y frecuencias desconocidas", "crear": nivel3},
]


def _dos_modas_max(xs, fs):
    return len(modas(expandir(xs, fs))[0]) <= 2


def valido(receta, item, lineas=None, resultado=None):
    forma = item[0]
    try:
        if forma == "lista":
            xs = item[1]
            ms, veces = modas(xs)
            return corto(media(xs), 2) and corto(mediana(xs), 2) and veces >= 2 and len(ms) <= 2
        if forma == "acumuladas":
            datos = list(item[2])
            N = len(datos)
            xs = sorted(set(datos))
            return (item[3] in xs[:-1] and len(xs) == 5
                    and all(corto(F(datos.count(x), N)) for x in xs))
        if forma in ("mediana_F", "barras_F"):
            xs, fs = item[2], item[3]
            ok = corto(media(expandir(xs, fs)), 2) if forma == "barras_F" else True
            return ok and min(fs) >= 1 and _dos_modas_max(xs, fs) and corto(mediana(expandir(xs, fs)), 1)
        if forma == "agrupados":
            lims, fs = item[2], item[3]
            marcas = [F(a + b, 2) for a, b in zip(lims, lims[1:])]
            m = F(sum(x * f for x, f in zip(marcas, fs)), sum(fs))
            return min(fs) >= 1 and fs.count(max(fs)) == 1 and corto(m, 2)
        if forma == "histograma":
            lims, fs, menos, desde = item[2], item[3], item[4], item[5]
            j = lims.index(desde)
            return min(fs) >= 1 and corto(F(100 * sum(fs[j:]), sum(fs)), 1) and menos != desde
        if forma == "huecos_F":
            xs, fs, dadof, dadoF = item[1:]
            # se rellena de arriba abajo: basta con que cada fila tenga su f o su F
            deducible = all(a or b for a, b in zip(dadof, dadoF)) and not all(dadof) + all(dadoF) == 2
            return min(fs) >= 1 and deducible and corto(mediana(expandir(xs, fs)), 1)
        if forma == "sectores":
            fs = item[3]
            N = sum(fs)
            return min(fs) >= 2 and all((360 * f) % N == 0 for f in fs) and len(set(fs)) == len(fs)
        if forma == "sumar":
            m, me, mo, rg, k = item[1:]
            return m + k <= 10 and mo + k <= 10 and me + k <= 10 and me != mo
        if forma == "copiado":
            n, m, bien, mal = item[1:]
            return corto(F(n * m - mal + bien, n), 2) and bien != mal
        if forma == "parte":
            N, m, n1, m1 = item[1:]
            m2 = F(N * m - n1 * m1, N - n1)
            return m1 < 5 <= m2 <= 10 and corto(m2, 2) and m2 > m
        if forma == "desconocida":
            xs, fs, k, m = item[1:]
            return corto(m, 1) and m != xs[k] and len(set(fs)) >= 3
        if forma == "sistema":
            xs, fs, ka, kb, m = item[1:]
            return corto(m, 1) and fs[ka] != fs[kb]
    except (ValueError, KeyError, TypeError, ZeroDivisionError, IndexError, StopIteration):
        return False
    return False


def ejercicio(receta, item):
    if not valido(receta, item):
        return None
    try:
        e, sol, res = solucion(item)
    except (ValueError, StopIteration):          # algún número con demasiados decimales
        return None
    return {"enunciado": e, "solucion": sol, "resumen": res}


FICHA_APROBADA = EJERCICIOS
