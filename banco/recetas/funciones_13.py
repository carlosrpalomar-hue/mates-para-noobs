"""Ejercicios de la ficha funciones-13 · Dominio y recorrido (3º ESO). Ficha Nº 143.

Adaptación a 3º de la Nº 40 (funciones-01, mismo vídeo): sobre todo dominio y recorrido leídos de una gráfica,
con fórmulas sencillas y problemas de contexto. No repite ninguna función de la Nº 40 ni de la de 2º (funciones-10).
- N1: seis gráficas (extremos rellenos o huecos, flechas que siguen).
- N2: gráficas con un hueco, la hipérbola y dos trozos; dominio de una racional y de una raíz; recorrido de una parábola.
- N3: temperatura de un día, área de un rectángulo, tarifa de taxi, racional con factor común, raíz más fracción y
  recorrido de una recta con el dominio limitado.
Los resultados se comprueban con SymPy (continuous_domain y function_range).
Gráficas en TikZ con cuadrícula; en las soluciones, el dominio en azul sobre el eje X y el recorrido en verde sobre el Y
(estilo aprobado en funciones-01).
"""
import math

from sympy import Interval, S, Symbol, Union, oo, sqrt
from sympy.calculus.util import continuous_domain, function_range

from recetas.proporcionalidad_directa import AMBAR, AZUL, ROJO, VERDE

MOTOR = None

FICHA = {
    "id": "funciones-13",
    "titulo": "Dominio y recorrido de una función",
    "curso": "3º ESO",
    "bloque": "Funciones y Límites",
    "instruccion": "Halla el dominio y el recorrido",
}

X = Symbol("x", real=True)
DOM, REC = r"\operatorname{Dom}", r"\operatorname{Rec}"


# ── pasos en color con su nota ──
def nota(c, t):
    return rf"{{\scriptstyle\color{{{c}}}\text{{{t}}}}}"


def pasos(filas):
    out = [rf"{{\color{{{c}}}{t}}} & " + (nota(c, nt) if nt else "") for c, t, nt in filas]
    s = out[0]
    for a, b in zip(out, out[1:]):
        s += (r" \\[6pt] " if ("frac" in a or "frac" in b) else r" \\[3pt] ") + b
    return r"{\renewcommand{\arraystretch}{1.1}$\begin{array}[t]{@{}l@{\enskip}l@{}}" + s + r"\end{array}$}"


def intervalo(a, b, ca, cb):
    A = r"-\infty" if a is None else str(a)
    B = r"+\infty" if b is None else str(b)
    return ("[" if ca and a is not None else "(") + f"{A}, {B}" + ("]" if cb and b is not None else ")")


def conjunto(tramos):
    if tramos == "R":
        return r"\mathbb{R}"
    if isinstance(tramos, tuple) and tramos[0] == "R-":
        return r"\mathbb{R} - \{" + ", ".join(str(v) for v in tramos[1]) + r"\}"
    return r" \cup ".join(intervalo(*t) for t in tramos)


def a_sympy(tramos):
    if tramos == "R":
        return S.Reals
    if isinstance(tramos, tuple) and tramos[0] == "R-":
        return S.Reals - S(set(tramos[1]))
    return Union(*[Interval(-oo if a is None else a, oo if b is None else b, not ca or a is None, not cb or b is None)
                   for a, b, ca, cb in tramos])


# ── gráficas ──
def grafica(g, soluciones=False):
    """g: x, y (ventana), ux, uy (cm por unidad), sx, sy (paso de la cuadrícula), piezas [(f, a, b, ini, fin)]
    con ini/fin = 'f' relleno, 'h' hueco, 'a' flecha o None; huecos [(x, y)]; tx, ty marcas con número;
    dom/rec (para las soluciones): lista de tramos (a, b, ca, cb) o 'R'."""
    x0, x1 = g["x"]
    y0, y1 = g["y"]
    ux, uy = g.get("ux", 0.34), g.get("uy", 0.34)
    sx, sy = g.get("sx", 1), g.get("sy", 1)
    t = [rf"\begin{{tikzpicture}}[x={ux}cm, y={uy}cm, baseline={{([yshift=-1.6ex]current bounding box.north)}}, >=stealth]"]
    t.append(rf"\draw[black!14, very thin] ({x0},{y0}) grid[xstep={sx}, ystep={sy}] ({x1},{y1});")
    t.append(rf"\draw[->, mpnMuted] ({x0},0) -- ({x1 + 0.6 * sx},0) node[right, inner sep=1pt] {{\tiny ${g.get('ex', 'x')}$}};")
    t.append(rf"\draw[->, mpnMuted] (0,{y0}) -- (0,{y1 + 0.6 * sy}) node[above, inner sep=1pt] {{\tiny ${g.get('ey', 'y')}$}};")
    for v in g.get("tx", ()):
        t.append(rf"\node[below, inner sep=1.2pt, text=mpnMuted] at ({v},0) {{\tiny ${v}$}};")
    for v in g.get("ty", ()):
        t.append(rf"\node[left, inner sep=1.2pt, text=mpnMuted] at (0,{v}) {{\tiny ${v}$}};")
    if soluciones:
        for eje, tramos, col in (("x", g["dom"], "mpnAmberText"), ("y", g["rec"], "mpnGreen")):
            lo, hi = (x0, x1) if eje == "x" else (y0, y1)
            if tramos == "R":
                tr = [(None, None, False, False)]
            elif isinstance(tramos, tuple) and tramos[0] == "R-":
                cortes = [None] + sorted(tramos[1]) + [None]
                tr = [(p, q, False, False) for p, q in zip(cortes, cortes[1:])]
            else:
                tr = tramos
            for a, b, ca, cb in tr:
                A, B = (lo if a is None else a), (hi if b is None else b)
                P = (lambda v: f"({v},0)") if eje == "x" else (lambda v: f"(0,{v})")
                t.append(rf"\draw[{col}, line width=2.6pt, opacity=0.55] {P(A)} -- {P(B)};")
                for v, c in ((a, ca), (b, cb)):
                    if v is not None:
                        t.append(rf"\filldraw[fill={col if c else 'white'}, draw={col}, thick] {P(v)} circle (1.8pt);")
    for f, a, b, ini, fin in g["piezas"]:
        n = 60
        pts = " -- ".join(f"({a + (b - a) * k / n:.3f},{f(a + (b - a) * k / n):.3f})" for k in range(n + 1))
        flecha = {(True, True): "<->", (True, False): "<-", (False, True): "->"}.get((ini == "a", fin == "a"), "-")
        t.append(rf"\draw[mpnNavy, thick, {flecha}] {pts};")
        for v, m in ((a, ini), (b, fin)):
            if m in ("f", "h"):
                t.append(rf"\filldraw[fill={'mpnNavy' if m == 'f' else 'white'}, draw=mpnNavy, thick] ({v},{f(v):.3f}) circle (2pt);")
    for hx, hy in g.get("huecos", ()):
        t.append(rf"\filldraw[fill=white, draw=mpnNavy, thick] ({hx},{hy}) circle (2pt);")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


def recta(puntos, tramos):
    """Recta real del dominio (estilo de funciones-01). puntos: [(etiqueta, cerrado)]; tramos: [(i, j)] con 'L'/'R'."""
    W = 3.2
    n = len(puntos)
    pos = [W * (k + 1) / (n + 1) for k in range(n)]
    P = lambda v: 0.05 if v == "L" else (W - 0.05 if v == "R" else pos[v])
    t = [r"\begin{tikzpicture}[baseline={([yshift=-1.6ex]current bounding box.north)}]", rf"\draw[<->, mpnMuted, thin] (0,0) -- ({W},0);"]
    for a, b in tramos:
        t.append(rf"\draw[mpnAmberText, line width=2.2pt] ({P(a):.2f},0) -- ({P(b):.2f},0);")
    for (lab, c), p in zip(puntos, pos):
        t.append(rf"\filldraw[fill={'mpnAmberText' if c else 'white'}, draw=mpnAmberText, thick] ({p:.2f},0) circle (2.2pt);")
        t.append(rf"\node[below=3pt, inner sep=1pt] at ({p:.2f},0) {{\scriptsize ${lab}$}};")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


def debajo(cuerpo, dibujo, sol):
    """Pasos; debajo, «Solución» a la izquierda y el dibujo a la derecha."""
    return (cuerpo + r"\par\nobreak\vspace{4pt}"
            r"\begin{minipage}[c]{0.45\linewidth}\raggedright " + sol + r"\end{minipage}\hfill"
            r"\begin{minipage}[c]{0.53\linewidth}\centering "
            + dibujo.replace("baseline={([yshift=-1.6ex]current bounding box.north)}", "baseline=(current bounding box.center)")
            + r"\end{minipage}")


def resultado(dom=None, rec=None):
    """Texto del resultado: Dom y/o Rec, cada uno en su \\res (en el resumen, uno debajo del otro)."""
    partes = []
    if dom is not None:
        partes.append(rf"$\res{{{DOM} = {conjunto(dom)}}}$")
    if rec is not None:
        partes.append(rf"$\res{{{REC} = {conjunto(rec)}}}$")
    return partes


def comprueba_dom(f, dom):
    assert continuous_domain(f, X, S.Reals) == a_sympy(dom), (f, continuous_domain(f, X, S.Reals))


def comprueba_rec(f, D, rec):
    assert function_range(f, X, D) == a_sympy(rec), (f, function_range(f, X, D))


# ── las gráficas de los enunciados ──
G = {
    1: dict(x=(-4, 5), y=(-3, 4), piezas=[(lambda v: -1 - v if v <= 0 else -2 + 1.25 * v, -3, 4, "f", "f")],
            tx=(-3, 4), ty=(-2, 3), dom=[(-3, 4, True, True)], rec=[(-2, 3, True, True)]),
    2: dict(x=(-3, 4), y=(-2, 5), piezas=[(lambda v: v + 1, -2, 3, "h", "f")],
            tx=(-2, 3), ty=(-1, 4), dom=[(-2, 3, False, True)], rec=[(-1, 4, False, True)]),
    3: dict(x=(-3, 3), y=(-3, 3), piezas=[(lambda v: v * v - 2, -2, 2, "f", "f")],
            tx=(-2, 2), ty=(-2, 2), dom=[(-2, 2, True, True)], rec=[(-2, 2, True, True)]),
    4: dict(x=(-4, 4), y=(-2, 4), piezas=[(lambda v: v / 2 + 1, -4, 4, "a", "a")],
            tx=(-2, 2), ty=(1,), dom="R", rec="R"),
    5: dict(x=(-3, 3), y=(-4, 4), piezas=[(lambda v: 3 - v * v, -2.6, 2.6, "a", "a")],
            tx=(-1, 1), ty=(3,), dom="R", rec=[(None, 3, False, True)]),
    6: dict(x=(-2, 6), y=(-1, 3), piezas=[(lambda v: math.sqrt(v + 1), -1, 6, "f", "a")],
            tx=(-1, 3), ty=(2,), dom=[(-1, None, True, False)], rec=[(0, None, True, False)]),
    7: dict(x=(-4, 5), y=(-5, 4), piezas=[(lambda v: v - 1, -3, 4, "f", "f")], huecos=[(1, 0)],
            tx=(-3, 1, 4), ty=(-4, 3), dom=[(-3, 1, True, False), (1, 4, False, True)], rec=[(-4, 0, True, False), (0, 3, False, True)]),
    8: dict(x=(-4, 4), y=(-4, 4), piezas=[(lambda v: 2 / v, -4, -0.5, "a", "a"), (lambda v: 2 / v, 0.5, 4, "a", "a")],
            tx=(-2, 2), ty=(-2, 2), dom=("R-", [0]), rec=("R-", [0])),
    9: dict(x=(-5, 5), y=(-2, 3), piezas=[(lambda v: 2, -4, -1, "f", "f"), (lambda v: v - 2, 1, 4, "h", "f")],
            tx=(-4, -1, 1, 4), ty=(-1, 2), dom=[(-4, -1, True, True), (1, 4, False, True)], rec=[(-1, 2, False, True)]),
    13: dict(x=(0, 24), y=(-4, 16), ux=0.15, uy=0.12, sx=2, sy=2, ex=r"\text{h}", ey=r"{}^{\circ}\text{C}",
             piezas=[(lambda v: 4 - v if v <= 6 else (-2 + 16 * (v - 6) / 9 if v <= 15 else 14 - 8 * (v - 15) / 9), 0, 24, "f", "f")],
             tx=(6, 12, 15, 24), ty=(-2, 14), dom=[(0, 24, True, True)], rec=[(-2, 14, True, True)]),
}


def sol_grafica(i):
    g = G[i]
    filas = [(AMBAR, rf"x: {conjunto(g['dom'])}", "en el eje X"),
             (VERDE, rf"y: {conjunto(g['rec'])}", "en el eje Y")]
    extra = {1: "los dos extremos rellenos", 2: "el hueco no entra", 4: "las flechas siguen sin fin",
             5: "el vértice es el punto más alto", 6: "empieza en $x = -1$ y sube sin fin",
             7: "el hueco quita $x = 1$ e $y = 0$", 8: "nunca toca los ejes", 9: "$y = 2$ ya está en el 2.º trozo",
             3: "el vértice da el mínimo"}
    if i in extra:
        filas.append((ROJO, r"\text{Ojo}", extra[i]))
    r = resultado(g["dom"], g["rec"])
    return "Lee en la gráfica:", debajo(pasos(filas), grafica(g, True), "Solución: " + r[0] + r"\par " + r[1] + "."), r


def sol(i):
    if i in G and i != 13:
        e, s, r = sol_grafica(i)
        return grafica(G[i]), s, r
    if i == 10:
        f = X / (3 * X + 6)
        dom = ("R-", [-2])
        comprueba_dom(f, dom)
        r = resultado(dom)
        cuerpo = pasos([(AMBAR, r"3x + 6 = 0 \;\Rightarrow\; x = -2", "lo que anula el denominador"),
                        (VERDE, r"f(0) = \tfrac{0}{6} = 0 \text{ existe}", "comprobación")])
        return (r"$f(x) = \dfrac{x}{3x + 6}$", debajo(cuerpo, recta([("-2", False)], [("L", 0), (0, "R")]), "Solución: " + r[0] + "."), r)
    if i == 11:
        f = sqrt(2 * X + 10)
        dom = [(-5, None, True, False)]
        comprueba_dom(f, dom)
        r = resultado(dom)
        cuerpo = pasos([(AMBAR, r"2x + 10 \geq 0", "el radicando no puede ser negativo"),
                        (AZUL, r"2x \geq -10 \;\Rightarrow\; x \geq -5", "despejamos"),
                        (VERDE, r"f(-5) = \sqrt{0} = 0 \text{ existe}", "comprobación")])
        return (r"$f(x) = \sqrt{2x + 10}$", debajo(cuerpo, recta([("-5", True)], [(0, "R")]), "Solución: " + r[0] + "."), r)
    if i == 12:
        f = X ** 2 - 6 * X
        dom, rec = "R", [(-9, None, True, False)]
        comprueba_dom(f, dom)
        comprueba_rec(f, S.Reals, rec)
        r = resultado(dom, rec)
        g = dict(x=(-2, 8), y=(-10, 4), ux=0.32, uy=0.2, sy=2, piezas=[(lambda v: v * v - 6 * v, -0.6, 6.6, "a", "a")],
                 tx=(3, 6), ty=(-9,), dom="R", rec=rec)
        cuerpo = pasos([(AMBAR, r"\text{Polinómica} \;\Rightarrow\; " + DOM + r" = \mathbb{R}", "sin denominadores ni raíces"),
                        (AZUL, r"x_V = \tfrac{6}{2} = 3,\;\; f(3) = 9 - 18 = -9", "vértice"),
                        (VERDE, r"a = 1 > 0: \text{ abre hacia arriba}", "el vértice es el mínimo")])
        return (r"$f(x) = x^2 - 6x$ \textit{(y recorrido)}", debajo(cuerpo, grafica(g, True), "Solución: " + r[0] + r"\par " + r[1] + "."), r)
    if i == 13:
        g = G[13]
        r = resultado(g["dom"], g["rec"])
        cuerpo = pasos([(AMBAR, r"x: \text{ de } 0 \text{ a } 24 \text{ h}", "todo el día"),
                        (VERDE, r"y: \text{ de } {-2} \text{ a } 14\,{}^{\circ}\text{C}", "mínima a las 6 h, máxima a las 15 h")])
        enun = (r"\begin{minipage}[t]{0.5\linewidth}\raggedright La gráfica muestra la temperatura de un día, desde las $0$ h hasta las $24$ h. "
                r"Halla su dominio y su recorrido, y explica qué significan.\end{minipage}\hfill"
                r"\begin{minipage}[t]{0.46\linewidth}\centering " + grafica(g) + r"\end{minipage}")
        return enun, debajo(cuerpo, grafica(g, True), "Solución: " + r[0] + r"\par " + r[1] + "."), r
    if i == 14:
        f = X * (10 - X)
        dom, rec = [(0, 10, False, False)], [(0, 25, False, True)]
        comprueba_rec(f, Interval.open(0, 10), rec)
        r = resultado(dom, rec)
        g = dict(x=(-1, 11), y=(-3, 28), ux=0.3, uy=0.09, sx=1, sy=5, piezas=[(lambda v: v * (10 - v), 0, 10, "h", "h")],
                 tx=(5, 10), ty=(25,), dom=dom, rec=rec)
        cuerpo = pasos([(AMBAR, r"x > 0 \text{ y } 10 - x > 0 \;\Rightarrow\; 0 < x < 10", "los dos lados, positivos"),
                        (AZUL, r"A(5) = 5 \cdot 5 = 25", "vértice: el área más grande"),
                        (VERDE, r"\text{Cerca de } 0 \text{ y de } 10, A \text{ casi } 0", "el 0 no se alcanza")])
        return ("Un rectángulo tiene $20$ cm de perímetro. Si un lado mide $x$ cm, el otro mide $10 - x$ y el área es $A(x) = x\\,(10 - x)$. "
                "Halla el dominio y el recorrido de $A$ (los lados tienen que medir algo).",
                debajo(cuerpo, grafica(g, True), "Solución: " + r[0] + r"\par " + r[1] + "."), r)
    if i == 15:
        f = 3 + 2 * X
        dom, rec = [(0, 50, True, True)], [(3, 103, True, True)]
        comprueba_rec(f, Interval(0, 50), rec)
        r = resultado(dom, rec)
        return ("Un taxi cobra $3$ € por la bajada de bandera y $2$ € por kilómetro, y no hace viajes de más de $50$ km. "
                "El precio es $y = 3 + 2x$. Halla el dominio y el recorrido.",
                pasos([(AMBAR, r"0 \leq x \leq 50", "kilómetros posibles"),
                       (AZUL, r"y(0) = 3,\;\; y(50) = 3 + 100 = 103", "precio en los extremos"),
                       (VERDE, r"\text{Crece} \;\Rightarrow\; 3 \leq y \leq 103", "más km, más caro")])
                + r"\par\nobreak\vspace{2pt}Solución: " + r[0] + r"\par " + r[1] + ".", r)
    if i == 16:
        f = (X + 1) / (X ** 2 - 3 * X)
        dom = ("R-", [0, 3])
        comprueba_dom(f, dom)
        r = resultado(dom)
        cuerpo = pasos([(AMBAR, r"x^2 - 3x = x\,(x - 3) = 0", "factor común"),
                        (AZUL, r"x = 0 \;\text{ o }\; x = 3", "las dos se quitan"),
                        (VERDE, r"f(3) = \tfrac{4}{0} \text{ no existe}", "comprobación")])
        return (r"$f(x) = \dfrac{x + 1}{x^2 - 3x}$",
                debajo(cuerpo, recta([("0", False), ("3", False)], [("L", 0), (0, 1), (1, "R")]), "Solución: " + r[0] + "."), r)
    if i == 17:
        f = sqrt(X + 3) + 1 / (X - 2)
        dom = [(-3, 2, True, False), (2, None, False, False)]
        comprueba_dom(f, dom)
        r = resultado(dom)
        cuerpo = pasos([(AMBAR, r"x + 3 \geq 0 \;\Rightarrow\; x \geq -3", "la raíz"),
                        (ROJO, r"x - 2 \neq 0 \;\Rightarrow\; x \neq 2", "el denominador"),
                        (VERDE, r"\text{Las dos a la vez}", "desde $-3$, sin el $2$")])
        return (r"$f(x) = \sqrt{x + 3} + \dfrac{1}{x - 2}$",
                debajo(cuerpo, recta([("-3", True), ("2", False)], [(0, 1), (1, "R")]), "Solución: " + r[0] + "."), r)
    if i == 18:
        f = 2 * X - 1
        rec = [(-3, 5, True, True)]
        comprueba_rec(f, Interval(-1, 3), rec)
        r = resultado(None, rec)
        g = dict(x=(-2, 4), y=(-4, 6), ux=0.32, uy=0.24, piezas=[(lambda v: 2 * v - 1, -1, 3, "f", "f")],
                 tx=(-1, 3), ty=(-3, 5), dom=[(-1, 3, True, True)], rec=rec)
        cuerpo = pasos([(AMBAR, r"f(-1) = -3,\;\; f(3) = 5", "valores en los extremos"),
                        (VERDE, r"\text{Recta creciente: de } {-3} \text{ a } 5", "pendiente $2 > 0$")])
        return (r"La función $f(x) = 2x - 1$ solo está definida para $-1 \leq x \leq 3$. Halla su recorrido.",
                debajo(cuerpo, grafica(g, True), "Solución: " + r[0] + "."), r)
    if i == 0:   # ejemplo resuelto: f(x) = sqrt(x - 2)
        comprueba_dom(sqrt(X - 2), [(2, None, True, False)])
        return None, None, resultado([(2, None, True, False)], [(0, None, True, False)])
    raise KeyError(i)


def solucion(tipo, i):
    e, s, r = sol(i)
    return e, s, (r"\par ".join(r) if r else r)


EJERCICIOS = {i: ("fijo", i) for i in range(1, 19)}
EJEMPLO = ("fijo", 0)

RECETAS = [
    {"id": "leer-grafica", "nivel": 1, "ejemplos": [1, 2, 3, 4, 5, 6],
     "descripcion": "Dominio y recorrido leídos de una gráfica", "crear": lambda r: ("fijo", r.randint(1, 6))},
    {"id": "huecos-y-formulas", "nivel": 2, "ejemplos": [7, 8, 9, 10, 11, 12],
     "descripcion": "Gráficas con huecos y dominio de fórmulas sencillas", "crear": lambda r: ("fijo", r.randint(7, 12))},
    {"id": "contexto-y-razonamiento", "nivel": 3, "ejemplos": [13, 14, 15, 16, 17, 18],
     "descripcion": "Dominio y recorrido en contexto y con dos condiciones", "crear": lambda r: ("fijo", r.randint(13, 18))},
]


def valido(receta, item, lineas=None, resultado=None):
    return item[0] == "fijo" and 1 <= item[1] <= 18


def ejercicio(receta, item):
    if not valido(receta, item):
        return None
    e, s, r = solucion(*item)
    return {"enunciado": e, "solucion": s, "resumen": r}


FICHA_APROBADA = EJERCICIOS
