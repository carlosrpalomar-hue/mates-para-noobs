"""Ejercicios de la ficha funciones-10 · Concepto de función (2º ESO). Ficha Nº 123.

Una función relaciona dos magnitudes: a cada valor de x le corresponde un único valor de y.
Se da por un enunciado, una tabla, una ecuación o una gráfica.
- Nivel 1: de la ecuación (o del enunciado) a la tabla de valores, y de la tabla a la ecuación.
- Nivel 2: ¿es función? (tablas y gráficas), leer una gráfica, representar, ¿está el punto en la gráfica?
- Nivel 3: crecimiento y decrecimiento (gráficas, tabla de temperaturas) y problemas con una función.
Las gráficas se dibujan con TikZ: cuadrícula fina, ejes con flecha, curva en mpnNavy, puntos en mpnRed.
"""
import math
from fractions import Fraction as Fr

from recetas.proporcionalidad_directa import d, col, nota, hueco

MOTOR = None

FICHA = {
    "id": "funciones-10",
    "titulo": "Concepto de función: tablas, ecuaciones, gráficas y crecimiento",
    "curso": "2º ESO",
    "bloque": "Funciones y Límites",
    "instruccion": "Completa la tabla de valores",
}

AZUL, VERDE, ROJO, AMBAR, GRIS, NAVY = "mpnBlue", "mpnGreen", "mpnRed", "mpnAmberText", "mpnMuted", "mpnNavy"


def E(tipo, **datos):
    return {"tipo": tipo, **datos, "enunciado": f"{tipo} " + " ".join(f"{k}={v}" for k, v in datos.items())}


# ---------------------------------------------------------------------------
# Funciones con fórmula: ("lin", a, b) y = ax + b · ("resta", b, a) y = b - ax · ("div", k, b) y = x/k + b
# ("cuad", a, c) y = ax^2 + c
# ---------------------------------------------------------------------------
def valor(f, x):
    t = f[0]
    if t == "lin":
        return f[1] * x + f[2]
    if t == "resta":
        return f[1] - f[2] * x
    if t == "div":
        return Fr(x, f[1]) + f[2]
    if t == "cuad":
        return f[1] * x * x + f[2]
    raise ValueError(t)


def _mas(b):
    return "" if b == 0 else (f" + {d(b)}" if b > 0 else f" - {d(-b)}")


def _coef(a, letra):
    if a == 1:
        return letra
    if a == -1:
        return "-" + letra
    return f"{d(a)}{letra}"


def tex(f):
    t = f[0]
    if t == "lin":
        return _coef(f[1], "x") + _mas(f[2])
    if t == "resta":
        return f"{d(f[1])} - {_coef(f[2], 'x')}"
    if t == "div":
        return f"\\dfrac{{x}}{{{f[1]}}}" + _mas(f[2])
    if t == "cuad":
        return _coef(f[1], "x^2") + _mas(f[2])
    raise ValueError(t)


def par(v):
    return f"({d(v)})" if v < 0 else d(v)


def sust(f, x):
    """«2 · 3 + 1»: la ecuación con el número en lugar de la x."""
    t = f[0]
    if t == "lin":
        a, b = f[1], f[2]
        s = par(x) if a == 1 else (f"-{par(x)}" if a == -1 else f"{d(a)} \\cdot {par(x)}")
        return s + _mas(b)
    if t == "resta":
        return f"{d(f[1])} - " + (par(x) if f[2] == 1 else f"{d(f[2])} \\cdot {par(x)}")
    if t == "div":
        return f"{par(x)} : {f[1]}" + _mas(f[2])
    if t == "cuad":
        s = f"{par(x)}^2" if f[1] == 1 else f"{d(f[1])} \\cdot {par(x)}^2"
        return s + _mas(f[2])
    raise ValueError(t)


# ---------------------------------------------------------------------------
# Tablas y gráficas
# ---------------------------------------------------------------------------
def tabla(xs, ys, nx="x", ny="y", mate=False):
    """Tabla de dos filas; None = hueco. nx, ny: nombres de las filas (texto o fórmula)."""
    cel = lambda v: hueco(0.6) if v is None else (d(v) if not isinstance(v, str) else v)
    fila = lambda n, vs: n + " & " + " & ".join(cel(v) for v in vs)
    cuerpo = (r"\begin{array}{|c|" + "c|" * len(xs) + r"}\hline "
              + fila(nx, xs) + r" \\ \hline " + fila(ny, ys) + r" \\ \hline\end{array}")
    if mate:
        return r"\renewcommand{\arraystretch}{1.25}" + cuerpo
    return r"{\renewcommand{\arraystretch}{1.25}$" + cuerpo + "$}"


def plano(xr, yr, curvas=(), puntos=(), w=2.8, h=2.2, paso=(1, 1), etiq=None, nombres=("x", "y"), extra="", rejilla=(1, 1)):
    """Plano con cuadrícula, ejes y números. curvas: [(lista de puntos, color, estilo)];
    puntos: [(x, y, etiqueta, color, posición)]."""
    x0, x1 = xr
    y0, y1 = yr
    sx, sy = w / (x1 - x0), h / (y1 - y0)
    P = lambda X, Y: f"({(X - x0) * sx:.3f},{(Y - y0) * sy:.3f})"
    ex = (0 if x0 <= 0 <= x1 else x0)
    ey = (0 if y0 <= 0 <= y1 else y0)
    o = [r"\begin{tikzpicture}[baseline=(base), every node/.style={inner sep=1pt}]",
         rf"\coordinate (base) at (0,{h:.3f});",
         rf"\draw[mpnMuted!22, very thin, xstep={sx * rejilla[0]:.4f}, ystep={sy * rejilla[1]:.4f}] (0,0) grid ({w:.3f},{h:.3f});",
         rf"\draw[->, mpnMuted, thin] {P(x0, ey)} -- ({w + 0.18:.3f},{(ey - y0) * sy:.3f}) node[right] {{\tiny ${nombres[0]}$}};",
         rf"\draw[->, mpnMuted, thin] {P(ex, y0)} -- ({(ex - x0) * sx:.3f},{h + 0.18:.3f}) node[above] {{\tiny ${nombres[1]}$}};"]
    px, py = paso
    if x1 - x0 > 7 and px == 1:
        px = 2
    if y1 - y0 > 7 and py == 1:
        py = 2
    for X in range(math.ceil(x0 / px) * px, x1 + 1, px):
        if not (X == 0 and ex == 0):
            o.append(rf"\node[below, font=\tiny, text=mpnMuted] at {P(X, ey)} {{${X}$}};")
    for Y in range(math.ceil(y0 / py) * py, y1 + 1, py):
        if not (Y == 0 and ey == 0):
            o.append(rf"\node[left, font=\tiny, text=mpnMuted] at {P(ex, Y)} {{${Y}$}};")
    if ex == 0 and ey == 0:
        o.append(rf"\node[below left, font=\tiny, text=mpnMuted] at {P(0, 0)} {{$0$}};")
    o.append(rf"\begin{{scope}}\clip (0,0) rectangle ({w:.3f},{h:.3f});")
    for pts, color, estilo in curvas:
        o.append(rf"\draw[{color}, {estilo}] " + " -- ".join(P(X, Y) for X, Y in pts) + ";")
    o.append(r"\end{scope}")
    for X, Y, lab, color, pos in puntos:
        o.append(rf"\fill[{color}] {P(X, Y)} circle (1.6pt);")
        if lab:
            o.append(rf"\node[{pos}, font=\tiny] at {P(X, Y)} {{\color{{{color}}}{lab}}};")
    if extra:
        o.append(extra(P))
    o.append(r"\end{tikzpicture}")
    return "\n".join(o)


def muestreo(f, a, b, n=60):
    return [(a + (b - a) * i / n, f(a + (b - a) * i / n)) for i in range(n + 1)]


def ondas(nudos, n=24):
    """Curva suave que pasa por los nudos con tangente horizontal en cada uno: así los máximos y mínimos
    están justo en los nudos y entre dos nudos la curva solo sube o solo baja."""
    pts = []
    for (xa, ya), (xb, yb) in zip(nudos, nudos[1:]):
        for i in range(n):
            t = i / n
            pts.append((xa + (xb - xa) * t, ya + (yb - ya) * (1 - math.cos(math.pi * t)) / 2))
    pts.append(nudos[-1])
    return pts


def tramos(nudos):
    """[(x_ini, x_fin, 'crece'|'decrece'|'constante')] uniendo los tramos seguidos del mismo tipo."""
    out = []
    for (xa, ya), (xb, yb) in zip(nudos, nudos[1:]):
        t = "crece" if yb > ya else ("decrece" if yb < ya else "constante")
        if out and out[-1][2] == t:
            out[-1] = (out[-1][0], xb, t)
        else:
            out.append((xa, xb, t))
    return out


def extremos(nudos):
    """Máximos y mínimos relativos (en los nudos interiores)."""
    mx, mn = [], []
    for (xa, ya), (x, y), (xb, yb) in zip(nudos, nudos[1:], nudos[2:]):
        if y > ya and y > yb:
            mx.append((x, y))
        if y < ya and y < yb:
            mn.append((x, y))
    return mx, mn


def interv(a, b):
    return f"({d(a)},\\ {d(b)})"


# ---------------------------------------------------------------------------
# Ejercicios de la ficha
# ---------------------------------------------------------------------------
EJERCICIOS = {
    # Nivel 1: tablas y ecuaciones
    1: E("tabla", f=("lin", 2, 1), xs=(0, 1, 2, 3)),
    2: E("tabla", f=("resta", 10, 3), xs=(0, 1, 2, 3)),
    3: E("tabla", f=("div", 2, 1), xs=(0, 2, 4, 6)),
    4: E("tabla", f=("cuad", 1, 0), xs=(-2, -1, 0, 1, 2)),
    5: E("enunciado", precio=2, cosa="manzanas", xs=(1, 2, 3, 4)),
    6: E("tabla_ec", k=3, xs=(1, 2, 3, 4)),
    # Nivel 2: ¿es función?, gráficas y puntos
    7: E("es_tablas", a=((1, 2, 3, 4), (2, 4, 4, 8)), b=((1, 1, 2, 3), (3, 5, 7, 9))),
    8: E("es_graficas"),
    9: E("lee", c=-2, x=2, y=-1),
    10: E("representa", f=("lin", 2, -1), xs=(-1, 0, 1, 2)),
    11: E("pertenece", f=("lin", 3, -1), pts=((2, 5), (3, 7))),
    12: E("graf_ec", k=2),
    # Nivel 3: crecimiento y problemas
    13: E("crec", nudos=((-4, 1), (-2, 3), (1, 3), (3, -1), (5, 2))),
    14: E("extremos", nudos=((-3, -1), (-1, 3), (2, -2), (4, 2))),
    15: E("excursion", nudos=((0, 0), (2, 6), (3, 6), (5, 0))),
    16: E("temperatura", horas=(0, 4, 8, 12, 16, 20, 24), temps=(6, 4, 9, 17, 15, 10, 7)),
    17: E("taxi", fijo=3, km=2, x=10, dinero=15),
    18: E("deposito", litros=50, ritmo=5, t=4),
}


def res(t):
    return f"\\res{{{t}}}"


def lista(vs):
    return ",\\ ".join(d(v) for v in vs)


def sol_tabla(f, xs):
    ys = [valor(f, x) for x in xs]
    filas = [f"x = {d(x)}:\\enskip y = {sust(f, x)} = {d(y)}" for x, y in zip(xs, ys)]
    return filas, ys


def resolver(e):
    """(enunciado, filas o bloque de la solución, gráfica de la solución o '', resumen)."""
    t = e["tipo"]
    if t == "tabla":
        f, xs = e["f"], e["xs"]
        filas, ys = sol_tabla(f, xs)
        en = f"$y = {tex(f)}$\\par\\nobreak\\vspace{{3pt}}" + tabla(xs, [None] * len(xs))
        filas.append(f"y\\text{{:}}\\ {res(lista(ys))}")
        return en, filas, "", f"$y$: ${res(lista(ys))}$"
    if t == "enunciado":
        p, xs = e["precio"], e["xs"]
        f = ("lin", p, 0)
        en = (f"Un kilo de {e['cosa']} cuesta ${d(p)}$~€. Escribe la ecuación que da el precio $y$ de $x$ kilos y completa la tabla."
              f"\\par\\nobreak\\vspace{{3pt}}" + tabla(xs, [None] * len(xs), r"\text{kg}", r"\text{€}"))
        filas, ys = sol_tabla(f, xs)
        filas = [f"\\text{{Cada kilo cuesta {d(p)} €: }} {res(f'y = {tex(f)}')}"] + filas
        filas.append(f"\\text{{Precios: }} {res(lista(ys))}")
        return en, filas, "", f"${res(f'y = {tex(f)}')}$; ${res(lista(ys))}$"
    if t == "tabla_ec":
        k, xs = e["k"], e["xs"]
        ys = [k * x for x in xs]
        en = (r"Escribe la ecuación de la función que da esta tabla:\par\nobreak\vspace{3pt}" + tabla(xs, ys))
        filas = [",\\ \\ ".join(f"{d(y)} : {d(x)} = {col(VERDE, d(k))}" for x, y in zip(xs, ys)),
                 f"\\text{{Cada $y$ es {['', '', 'el doble', 'el triple', 'el cuádruple'][k] if k < 5 else str(k) + ' veces'} de su $x$:}}",
                 res(f"y = {k}x")]
        return en, filas, "", f"${res(f'y = {k}x')}$"
    if t == "es_tablas":
        (xa, ya), (xb, yb) = e["a"], e["b"]
        en = (r"¿Cuál de estas dos tablas es una función?\par\nobreak\vspace{3pt}"
              r"a)\ " + tabla(xa, ya) + r"\par\vspace{3pt}b)\ " + tabla(xb, yb))
        def es(xs):
            return len(set(xs)) == len(xs)
        def razon(xs, ys):
            if es(xs):
                rep = [y for y in set(ys) if list(ys).count(y) > 1]
                extra = f"}}\\\\[2pt] \\text{{\\quad (que $y = {d(rep[0])}$ se repita no importa)" if rep else ""
                return f"\\textbf{{Sí}}: cada $x$ tiene un solo valor de $y${extra}"
            xr = [x for x in xs if list(xs).count(x) > 1][0]
            yr = [y for x, y in zip(xs, ys) if x == xr]
            return f"\\textbf{{No}}: $x = {d(xr)}$ tiene dos valores, ${d(yr[0])}$ y ${d(yr[1])}$"
        filas = [f"\\text{{a) }}" + "\\text{" + razon(xa, ya) + "}", f"\\text{{b) }}" + "\\text{" + razon(xb, yb) + "}"]
        r = lambda xs: r"\textbf{Sí}" if es(xs) else r"\textbf{No}"
        return en, filas, "", f"a) {r(xa)}, b) {r(xb)}"
    if t == "es_graficas":
        par_ = plano((-3, 3), (-2, 4), [(muestreo(lambda x: x * x / 2 - 1, -3, 3), NAVY, "thick")], w=2.2, h=1.8)
        circ = plano((-3, 3), (-3, 3), [([(2.2 * math.cos(2 * math.pi * i / 60), 2.2 * math.sin(2 * math.pi * i / 60)) for i in range(61)], NAVY, "thick")],
                     w=2.2, h=2.2)
        en = (r"Decide qué gráfica corresponde a una función.\par\nobreak\vspace{3pt}"
              r"a)\ " + par_ + r"\hspace{6pt}b)\ " + circ)
        circ2 = plano((-3, 3), (-3, 3), [([(2.2 * math.cos(2 * math.pi * i / 60), 2.2 * math.sin(2 * math.pi * i / 60)) for i in range(61)], NAVY, "thick"),
                                         ([(1, -3), (1, 3)], ROJO, "dashed")],
                      puntos=[(1, math.sqrt(2.2 ** 2 - 1), "", ROJO, ""), (1, -math.sqrt(2.2 ** 2 - 1), "", ROJO, "")], w=2.0, h=2.0)
        filas = [r"\text{Truco: una recta vertical tiene que cortar la gráfica}", r"\text{como mucho en un punto.}",
                 r"\text{a) \textbf{Sí}: cada recta vertical la corta una vez.}",
                 r"\text{b) \textbf{No}: la recta vertical la corta dos veces.}"]
        return en, filas, circ2, r"a) \textbf{Sí}, b) \textbf{No}"
    if t == "lee":
        c, x, y = e["c"], e["x"], e["y"]
        f = lambda X: X * X + c
        g = plano((-3, 3), (c - 1, 4), [(muestreo(f, -3, 3), NAVY, "thick")], w=2.4, h=2.4)
        en = (f"En la gráfica de la derecha, ¿cuánto vale $y$ cuando $x = {x}$? ¿Para qué valores de $x$ es $y = {d(y)}$?")
        xs = sorted({-math.isqrt(y - c), math.isqrt(y - c)})
        assert all(X * X + c == y for X in xs) and xs[0] != xs[1]
        g2 = plano((-3, 3), (c - 1, 4), [(muestreo(f, -3, 3), NAVY, "thick"), ([(x, c - 1), (x, f(x))], ROJO, "dashed"),
                                         ([(-3, y), (3, y)], VERDE, "dashed")],
                   puntos=[(x, f(x), f"$({x},\\,{d(f(x))})$", ROJO, "right")] + [(X, y, "", VERDE, "") for X in xs], w=2.4, h=2.4)
        filas = [f"\\text{{Subimos desde }} x = {x} \\text{{ hasta la curva: }} {res(f'y = {d(f(x))}')}",
                 f"\\text{{La recta }} y = {d(y)} \\text{{ corta en dos puntos:}}",
                 res(f"x = {d(xs[0])}") + "\\ \\text{y}\\ " + res(f"x = {d(xs[1])}")]
        return (en, filas, g2, f"${res(f'y = {d(f(x))}')}$; ${res(f'x = {d(xs[0])}')}$ y ${res(f'x = {d(xs[1])}')}$", g)
    if t == "representa":
        f, xs = e["f"], e["xs"]
        filas, ys = sol_tabla(f, xs)
        pts = list(zip(xs, ys))
        g = plano((-2, 3), (-4, 4), [([(-2, valor(f, -2)), (3, valor(f, 3))], NAVY, "thick")],
                  puntos=[(X, Y, "", ROJO, "") for X, Y in pts], w=2.0, h=2.8, paso=(1, 2))
        en = (f"Haz una tabla de valores con $x = {lista(xs)}$ y representa $y = {tex(f)}$.")
        filas.append(f"y\\text{{:}}\\ {res(lista(ys))}")
        filas.append(r"\text{Dibujamos los puntos y los unimos: es una recta.}")
        return en, filas, g, f"$y$: ${res(lista(ys))}$; recta"
    if t == "pertenece":
        f, pts = e["f"], e["pts"]
        en = ("Comprueba si los puntos " + " y ".join(f"$({d(x)},\\,{d(y)})$" for x, y in pts)
              + f" están en la gráfica de $y = {tex(f)}$.")
        filas, rr = [], []
        for x, y in pts:
            v = valor(f, x)
            ok = v == y
            filas.append(f"({d(x)},\\,{d(y)}):\\enskip y = {sust(f, x)} = {col(VERDE if ok else ROJO, d(v))}"
                         + (f" = {d(y)}\\ \\checkmark\\ \\text{{\\textbf{{sí}}}}" if ok else f" \\neq {d(y)}\\ \\text{{\\textbf{{no}}}}"))
            rr.append(f"$({d(x)},\\,{d(y)})$ \\textbf{{{'sí' if ok else 'no'}}}")
        filas.append(r"\text{Si al sustituir la $x$ sale la $y$ del punto, está en la gráfica.}")
        return en, filas, "", ", ".join(rr)
    if t == "graf_ec":
        k = e["k"]
        g = plano((0, 4), (0, 8), [([(0, 0), (4, 4 * k)], NAVY, "thick")], puntos=[(X, k * X, "", ROJO, "") for X in (1, 2, 3)],
                  w=1.9, h=2.4, paso=(1, 2))
        en = r"Completa la tabla leyendo la gráfica y escribe la ecuación de la función.\par\nobreak\vspace{3pt}" + tabla((1, 2, 3), [None] * 3)
        filas = [f"\\text{{En la gráfica, }} x = 1,\\ 2,\\ 3 \\text{{ dan }} y = {res(lista([k * X for X in (1, 2, 3)]))}",
                 f"\\text{{Cada $y$ es el doble de su $x$:}}\\enskip {res(f'y = {k}x')}"]
        return en, filas, "", f"${res(lista([k * X for X in (1, 2, 3)]))}$; ${res(f'y = {k}x')}$", g
    if t in ("crec", "extremos"):
        nudos = e["nudos"]
        xs_ = [p[0] for p in nudos]
        ys_ = [p[1] for p in nudos]
        xr, yr = (min(xs_) - 1, max(xs_) + 1), (min(ys_) - 1, max(ys_) + 1)
        curva = nudos if t == "crec" else ondas(nudos)
        g = plano(xr, yr, [(curva, NAVY, "thick")], puntos=[(nudos[0][0], nudos[0][1], "", NAVY, ""), (nudos[-1][0], nudos[-1][1], "", NAVY, "")],
                  w=2.7, h=1.75)
        tr = tramos(nudos)
        cre = [interv(a, b) for a, b, s in tr if s == "crece"]
        dec = [interv(a, b) for a, b, s in tr if s == "decrece"]
        con = [interv(a, b) for a, b, s in tr if s == "constante"]
        filas = [r"\text{Leemos la gráfica de izquierda a derecha:}"]
        resu = []
        if cre:
            filas.append(f"\\text{{Sube}}\\ \\nearrow\\ \\text{{creciente en }} {res(' \\text{ y } '.join(cre))}")
            resu.append(f"Crece: ${res(' \\text{ y } '.join(cre))}$")
        if dec:
            filas.append(f"\\text{{Baja}}\\ \\searrow\\ \\text{{decreciente en }} {res(' \\text{ y } '.join(dec))}")
            resu.append(f"Decrece: ${res(' \\text{ y } '.join(dec))}$")
        if con:
            filas.append(f"\\text{{Plana}}\\ \\rightarrow\\ \\text{{constante en }} {res(' \\text{ y } '.join(con))}")
            resu.append(f"Constante: ${res(' \\text{ y } '.join(con))}$")
        if t == "extremos":
            mx, mn = extremos(nudos)
            filas.append(r"\text{Donde deja de subir y empieza a bajar hay un máximo;}")
            filas.append(r"\text{donde deja de bajar y empieza a subir, un mínimo:}")
            filas.append(f"\\text{{máximo en }} {res(f'({d(mx[0][0])},\\,{d(mx[0][1])})')},\\quad \\text{{mínimo en }} {res(f'({d(mn[0][0])},\\,{d(mn[0][1])})')}")
            resu.append(f"Máx. ${res(f'({d(mx[0][0])},\\,{d(mx[0][1])})')}$, mín. ${res(f'({d(mn[0][0])},\\,{d(mn[0][1])})')}$")
        if t == "crec":
            en = r"¿Dónde crece, dónde decrece y dónde es constante esta función?"
        else:
            en = r"Indica dónde crece y dónde decrece esta función, y dónde tiene un máximo y un mínimo."
        g2 = g.replace(NAVY + ", thick", NAVY + ", thick")
        return en, filas, "", r"\par ".join(resu), g
    if t == "excursion":
        nudos = e["nudos"]
        g = plano((0, 5), (0, 7), [(nudos, NAVY, "thick")], w=2.6, h=1.75, nombres=(r"\text{h}", r"\text{km}"))
        dmax = max(p[1] for p in nudos)
        tr = tramos(nudos)
        (a1, b1, _), (a2, b2, _), (a3, b3, _) = tr
        en = ("La gráfica muestra la distancia a casa de Lucía en una excursión. ¿A qué distancia máxima llega? "
              "¿Cuánto tiempo descansa? ¿Cuándo se aleja y cuándo vuelve?")
        filas = [f"\\text{{Lo más alto de la gráfica: }} {res(f'{dmax}\\ \\text{{km}}')}",
                 f"\\text{{Tramo plano, de {a2} h a {b2} h: descansa }} {res(f'{b2 - a2}\\ \\text{{h}}')}",
                 f"\\text{{Crece de {a1} h a {b1} h: }} \\text{{\\textbf{{se aleja}}}}",
                 f"\\text{{Decrece de {a3} h a {b3} h: }} \\text{{\\textbf{{vuelve a casa}}}}"]
        return en, filas, "", f"${res(f'{dmax}\\ \\text{{km}}')}$; ${res(f'{b2 - a2}\\ \\text{{h}}')}$; se aleja de {a1} a {b1} h, vuelve de {a3} a {b3} h", g
    if t == "temperatura":
        hs, ts = e["horas"], e["temps"]
        nudos = list(zip(hs, ts))
        tr = tramos(nudos)
        en = (r"La tabla da la temperatura de un día. Represéntala. ¿Cuándo sube y cuándo baja? ¿Cuál es la máxima y a qué hora?"
              r"\par\nobreak\vspace{3pt}" + tabla(hs, ts, r"\text{h}", r"^{\circ}\text{C}"))
        g = plano((0, 24), (0, 18), [(nudos, NAVY, "thick")], puntos=[(X, Y, "", ROJO, "") for X, Y in nudos],
                  w=3.0, h=2.2, paso=(4, 4), nombres=(r"\text{h}", r"^{\circ}\text{C}"))
        tmax = max(ts)
        hmax = hs[ts.index(tmax)]
        sube = [f"de {a} a {b} h" for a, b, s in tr if s == "crece"]
        baja = [f"de {a} a {b} h" for a, b, s in tr if s == "decrece"]
        filas = [f"\\text{{Sube {' y '.join(sube)}; baja {' y '.join(baja)}.}}",
                 f"\\text{{Máxima: }} {res(f'{tmax}\\,^{{\\circ}}\\text{{C}}')} \\text{{ a las }} {res(f'{hmax}\\ \\text{{h}}')}"]
        return en, filas, g, f"Sube {' y '.join(sube)}; baja {' y '.join(baja)}; máx. ${res(f'{tmax}\\,^{{\\circ}}\\text{{C}}')}$ a las ${res(f'{hmax}\\ \\text{{h}}')}$"
    if t == "taxi":
        a, b, x, din = e["fijo"], e["km"], e["x"], e["dinero"]
        f = ("lin", b, a)
        km = Fr(din - a, b)
        assert km.denominator == 1
        en = (f"Un taxi cobra ${d(a)}$~€ al subir y ${d(b)}$~€ por cada kilómetro. Escribe la ecuación del precio $y$ de un viaje de $x$~km. "
              f"¿Cuánto cuesta un viaje de ${x}$~km? ¿Cuántos kilómetros puedes hacer con ${d(din)}$~€?")
        filas = [f"\\text{{Precio}} = {d(a)} + {d(b)} \\cdot \\text{{km}}:\\enskip {res(f'y = {tex(f)}')}",
                 f"x = {x}:\\enskip y = {sust(f, x)} = {res(f'{d(valor(f, x))}\\ \\text{{€}}')}",
                 f"y = {d(din)}:\\enskip {d(din)} = {tex(f)} \\Rightarrow {d(b)}x = {d(din - a)} \\Rightarrow {res(f'x = {d(km)}\\ \\text{{km}}')}"]
        return en, filas, "", f"${res(f'y = {tex(f)}')}$; ${res(f'{d(valor(f, x))}\\ \\text{{€}}')}$; ${res(f'x = {d(km)}\\ \\text{{km}}')}$"
    if t == "deposito":
        L, r, tt = e["litros"], e["ritmo"], e["t"]
        f = ("resta", L, r)
        vacio = Fr(L, r)
        assert vacio.denominator == 1
        en = (f"Un depósito tiene ${L}$ litros de agua y pierde ${r}$ litros cada minuto. Escribe la ecuación de los litros $y$ que quedan "
              f"a los $x$ minutos. ¿Cuántos quedan a los ${tt}$ minutos? ¿Cuándo se vacía? ¿La función crece o decrece?")
        filas = [f"\\text{{Quedan}} = {L} - {r} \\cdot \\text{{minutos}}:\\enskip {res(f'y = {tex(f)}')}",
                 f"x = {tt}:\\enskip y = {sust(f, tt)} = {res(f'{d(valor(f, tt))}\\ \\text{{L}}')}",
                 f"\\text{{Vacío, }} y = 0:\\enskip {L} - {r}x = 0 \\Rightarrow {res(f'x = {d(vacio)}\\ \\text{{min}}')}",
                 r"\text{Cada minuto hay menos agua: \textbf{decreciente}.}"]
        return en, filas, "", (f"${res(f'y = {tex(f)}')}$; ${res(f'{d(valor(f, tt))}\\ \\text{{L}}')}$; "
                               f"${res(f'x = {d(vacio)}\\ \\text{{min}}')}$; \\textbf{{decreciente}}")
    raise ValueError(t)


def arr(filas):
    filas = [f.replace(":\\enskip", "\\text{:}\\enskip") for f in filas]
    return (r"{\renewcommand{\arraystretch}{1.45}$\begin{array}[t]{@{}l@{}}" + r" \\[2pt] ".join(filas) + r"\end{array}$}")


def solucion(e):
    """(enunciado LaTeX, solución paso a paso, resumen). Si el ejercicio lleva gráfica en el enunciado, va a la derecha."""
    r = resolver(e)
    en, filas, graf_sol, resumen = r[:4]
    graf_en = r[4] if len(r) > 4 else ""
    if graf_en:
        en = (f"\\begin{{minipage}}[t]{{0.56\\linewidth}}\\raggedright {en}\\end{{minipage}}\\hfill"
              f"\\begin{{minipage}}[t]{{0.42\\linewidth}}\\centering {graf_en}\\end{{minipage}}")
    sol = arr(filas)
    if graf_sol:
        sol += r"\par\nobreak\vspace{3pt}{\centering " + graf_sol + r"\par}"
    return en, sol, resumen


# ---------------------------------------------------------------------------
# Recetas para el generador de exámenes
# ---------------------------------------------------------------------------
def nivel1(r):
    x = r.random()
    if x < 0.55:
        t = r.choice(["lin", "resta", "div", "cuad"])
        if t == "lin":
            f = ("lin", r.choice([1, 2, 3, 4, 5, -2, -3]), r.randint(-5, 6))
            xs = (0, 1, 2, 3) if r.random() < 0.6 else (-2, -1, 0, 1, 2)
        elif t == "resta":
            a = r.randint(2, 5)
            f = ("resta", r.randint(3 * a, 20), a)
            xs = (0, 1, 2, 3)
        elif t == "div":
            k = r.choice([2, 3, 4])
            f = ("div", k, r.randint(0, 5))
            xs = tuple(k * i for i in range(4))
        else:
            f = ("cuad", r.choice([1, 1, 2, -1]), r.randint(-4, 4))
            xs = (-2, -1, 0, 1, 2)
        return E("tabla", f=f, xs=xs)
    if x < 0.8:
        return E("enunciado", precio=r.randint(2, 9), cosa=r.choice(["manzanas", "naranjas", "patatas", "fresas", "queso"]),
                 xs=tuple(sorted(r.sample(range(1, 11), 4))))
    return E("tabla_ec", k=r.randint(2, 4), xs=tuple(sorted(r.sample(range(1, 11), 4))))


def nivel2(r):
    x = r.random()
    if x < 0.25:
        xa = tuple(sorted(r.sample(range(1, 9), 4)))
        ya = tuple(r.randint(1, 9) for _ in xa)
        xb = list(sorted(r.sample(range(1, 9), 3)))
        xb.insert(r.randint(0, 2), xb[0])
        xb = tuple(sorted(xb))
        yb = tuple(r.sample(range(1, 12), 4))
        if r.random() < 0.5:
            return E("es_tablas", a=(xa, ya), b=(xb, yb))
        return E("es_tablas", a=(xb, yb), b=(xa, ya))
    if x < 0.4:
        c = r.choice([-3, -2, -1, 0])
        y = c + r.choice([1, 4])
        return E("lee", c=c, x=r.choice([-2, -1, 1, 2]), y=y)
    if x < 0.6:
        a = r.choice([1, 2, -1, -2])
        return E("representa", f=("lin", a, r.randint(-1, 1)), xs=(-1, 0, 1, 2))
    if x < 0.85:
        f = ("lin", r.choice([2, 3, 4, -2, 5]), r.randint(-4, 4))
        p1 = r.randint(-3, 4)
        p2 = r.choice([v for v in range(-3, 5) if v != p1])
        pts = ((p1, valor(f, p1)), (p2, valor(f, p2) + r.choice([-2, -1, 1, 2])))
        return E("pertenece", f=f, pts=pts if r.random() < 0.5 else pts[::-1])
    return E("graf_ec", k=2)


def _nudos(r, con_llano):
    xs = sorted(r.sample(range(-5, 6), 5 if con_llano else 4))
    ys = [r.randint(-3, 3)]
    for i in range(1, len(xs)):
        ys.append(ys[-1] + r.choice([-1, 1]) * r.randint(2, 4))
    if con_llano:
        k = r.randint(1, len(xs) - 2)
        ys[k + 1] = ys[k]
    return tuple(zip(xs, ys))


def nivel3(r):
    t = r.choice(["crec", "extremos", "taxi", "deposito", "temperatura", "excursion"])
    if t == "crec":
        return E("crec", nudos=_nudos(r, True))
    if t == "extremos":
        while True:
            n = _nudos(r, False)
            mx, mn = extremos(n)
            if len(mx) == 1 and len(mn) == 1:
                return E("extremos", nudos=n)
    if t == "taxi":
        a, b = r.randint(2, 5), r.randint(1, 3)
        return E("taxi", fijo=a, km=b, x=r.randint(4, 20), dinero=a + b * r.randint(3, 12))
    if t == "deposito":
        rr = r.choice([2, 4, 5, 10])
        L = rr * r.randint(6, 15)
        return E("deposito", litros=L, ritmo=rr, t=r.randint(1, L // rr - 1))
    if t == "temperatura":
        ts = [r.randint(2, 8)]
        ts.append(ts[0] - r.randint(1, 3))
        ts += [ts[1] + r.randint(3, 6)]
        ts += [ts[2] + r.randint(3, 6)]
        ts += [ts[3] - r.randint(1, 3)]
        ts += [ts[4] - r.randint(2, 5)]
        ts += [ts[5] - r.randint(1, 3)]
        return E("temperatura", horas=(0, 4, 8, 12, 16, 20, 24), temps=tuple(ts))
    d1, tt = r.randint(2, 6), r.randint(1, 2)
    t1, t2 = r.randint(1, 2), r.randint(1, 2)
    return E("excursion", nudos=((0, 0), (t1, d1), (t1 + tt, d1), (min(t1 + tt + t2, 5), 0)))


RECETAS = [
    {"id": "funcion-tabla-ecuacion", "nivel": 1, "ejemplos": [1, 2, 3, 4, 5, 6],
     "descripcion": "Funciones: de la ecuación o el enunciado a la tabla, y de la tabla a la ecuación", "crear": nivel1},
    {"id": "funcion-graficas-puntos", "nivel": 2, "ejemplos": [7, 8, 9, 10, 11, 12],
     "descripcion": "¿Es función?, leer y representar gráficas, puntos de la gráfica", "crear": nivel2},
    {"id": "funcion-crecimiento-problemas", "nivel": 3, "ejemplos": [13, 14, 15, 16, 17, 18],
     "descripcion": "Crecimiento, máximos y mínimos, y problemas con funciones", "crear": nivel3},
]


def valido(receta, item, lineas=None, resultado=None):
    try:
        solucion(item)
        if item["tipo"] in ("crec", "extremos"):
            ys = [p[1] for p in item["nudos"]]
            return max(ys) - min(ys) <= 9
    except (AssertionError, ValueError, KeyError, IndexError, ZeroDivisionError):
        return False
    return True


def ejercicio(receta, item):
    if not valido(receta, item):
        return None
    e, sol, res_ = solucion(item)
    return {"enunciado": e, "solucion": sol, "resumen": res_}


FICHA_APROBADA = EJERCICIOS
