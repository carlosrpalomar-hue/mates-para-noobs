"""Ejercicios de la ficha funciones-11 · Proporcionalidad directa y pendiente (2º ESO). Ficha Nº 124.

La función de proporcionalidad directa es y = m·x: su gráfica es una recta que pasa por el origen y m es la pendiente
(la constante de proporcionalidad): lo que sube (o baja) la y cada vez que la x avanza 1. Con cualquier punto
(x, y) que no sea el origen, m = y : x. Si m > 0 la función crece; si m < 0, decrece; cuanto mayor es |m|, más
inclinada es la recta.
- Nivel 1: de la ecuación a la pendiente, el crecimiento y la gráfica (con el «escalón» avanza 1, sube m).
- Nivel 2: de la tabla, la gráfica o un punto a la ecuación; ¿es de proporcionalidad directa?
- Nivel 3: qué recta es más inclinada, problemas (la pendiente es el precio, la velocidad, el caudal…) y un parámetro.
Las gráficas reutilizan plano() de la Nº 123 (recetas/funciones_10.py).
"""
from fractions import Fraction as Fr

from recetas.proporcionalidad_directa import d, col
from recetas.funciones_10 import plano, tabla

MOTOR = None

FICHA = {
    "id": "funciones-11",
    "titulo": "Proporcionalidad directa y pendiente",
    "curso": "2º ESO",
    "bloque": "Funciones y Límites",
    "instruccion": "Di la pendiente, si crece o decrece, y represéntala",
}

AZUL, VERDE, ROJO, AMBAR, GRIS, NAVY = "mpnBlue", "mpnGreen", "mpnRed", "mpnAmberText", "mpnMuted", "mpnNavy"


def E(tipo, **datos):
    return {"tipo": tipo, **datos, "enunciado": f"{tipo} " + " ".join(f"{k}={v}" for k, v in datos.items())}


# ---------------------------------------------------------------------------
# Números y ecuaciones
# ---------------------------------------------------------------------------
def fr(m):
    """Fracción o entero en LaTeX: 3, -2, \\tfrac{1}{2}, -\\tfrac{2}{3}."""
    m = Fr(m)
    if m.denominator == 1:
        return d(m)
    s = "-" if m < 0 else ""
    return f"{s}\\tfrac{{{abs(m.numerator)}}}{{{m.denominator}}}"


def num(v):
    """Para problemas: decimales con coma si son exactos (1,5); si no, fracción."""
    v = Fr(v)
    try:
        return d(v)
    except ValueError:
        return fr(v)


def ec(m):
    m = Fr(m)
    if m == 1:
        return "y = x"
    if m == -1:
        return "y = -x"
    return f"y = {fr(m)}x"


def par(v):
    return f"({fr(v)})" if v < 0 else fr(v)


def P(x, y):
    return f"({fr(x)},\\,{fr(y)})"


def res(t):
    return f"\\res{{{t}}}"


def arr(filas):
    filas = [f.replace(":\\enskip", "\\text{:}\\enskip") for f in filas]
    return r"{\renewcommand{\arraystretch}{1.45}$\begin{array}[t]{@{}l@{}}" + r" \\[2pt] ".join(filas) + r"\end{array}$}"


def crece(m):
    return r"\textbf{creciente}" if m > 0 else r"\textbf{decreciente}"


# ---------------------------------------------------------------------------
# Gráficas
# ---------------------------------------------------------------------------
def grafica(rectas, xr=(-3, 3), escalon=None, puntos=(), w=2.4, h=2.4, nombres=("x", "y")):
    """rectas: [(m, color)]. escalon: m de la recta en la que se dibuja «avanza q, sube p» desde el origen."""
    x0, x1 = xr
    ys = [m * x for m, _ in rectas for x in (x0, x1)]
    y0, y1 = int(min(min(ys), -1) // 1), int(-(-max(max(ys), 1) // 1))
    y0, y1 = max(y0, -12), min(y1, 12)
    paso_y = 1 if y1 - y0 <= 8 else (2 if y1 - y0 <= 16 else 4)
    y0 = (y0 // paso_y) * paso_y
    y1 = -(-y1 // paso_y) * paso_y
    curvas = [([(x0, m * x0), (x1, m * x1)], c, "thick") for m, c in rectas]
    pts = list(puntos)
    extra = ""
    if escalon is not None:
        m = Fr(escalon)
        q = m.denominator
        p = m * q
        cs = VERDE if p > 0 else ROJO
        def extra(Pf, q=q, p=p, cs=cs):
            return (rf"\draw[{GRIS}, thick] {Pf(0, 0)} -- {Pf(q, 0)};"
                    rf"\draw[{cs}, very thick] {Pf(q, 0)} -- {Pf(q, p)} node[midway, right=1pt, font=\tiny] {{\color{{{cs}}}${'+' if p > 0 else ''}{d(p)}$}};")
        pts += [(0, 0, "", NAVY, ""), (q, p, "", ROJO, "")]
    return plano((x0, x1), (y0, y1), curvas, puntos=pts, w=w, h=h, paso=(1 if x1 - x0 <= 7 else 2, paso_y),
                 nombres=nombres, extra=extra)


# ---------------------------------------------------------------------------
# Ejercicios de la ficha
# ---------------------------------------------------------------------------
EJERCICIOS = {
    # Nivel 1: de la ecuación a la pendiente y la gráfica
    1: E("pend", m=2),
    2: E("pend", m=-3),
    3: E("pend", m=1),
    4: E("pend", m=Fr(1, 2)),
    5: E("pend", m=-1),
    6: E("pend", m=Fr(-2, 3)),
    # Nivel 2: de la tabla, la gráfica o un punto a la ecuación
    7: E("tabla", xs=(2, 4, 6), ys=(5, 10, 15)),
    8: E("tabla", xs=(-1, 2, 3), ys=(3, -6, -9)),
    9: E("es", xs=(1, 2, 4), ys=(3, 6, 10)),
    10: E("graf", px=2, py=6),
    11: E("graf", px=3, py=-2),
    12: E("punto", p=(4, -8), q=(-3, 6)),
    # Nivel 3: inclinación, problemas y un parámetro
    13: E("inclinacion", ms=(2, -5, Fr(1, 3))),
    14: E("gasolina", precio=Fr(3, 2), litros=40, dinero=45),
    15: E("coche", xs=(1, 2, 3), v=80, t=Fr(9, 2)),
    16: E("grifo", caudal=12, total=300),
    17: E("dos", a=(3, 12), b=(2, 6), t=5),
    18: E("param", p=(-2, 10), x=3),
}


def resolver(e):
    """(enunciado, filas, gráfica de la solución, resumen, gráfica del enunciado)."""
    t = e["tipo"]
    if t == "pend":
        m = Fr(e["m"])
        q, p = m.denominator, m * m.denominator
        en = f"${ec(m)}$"
        avanza = "avanza 1" if q == 1 else f"avanza {q}"
        sube = ("sube" if p > 0 else "baja") + f" {d(abs(p))}"
        filas = [f"{ec(m).replace('y = ', 'y = ')} \\Rightarrow {res(f'm = {fr(m)}')}",
                 f"m {'>' if m > 0 else '<'} 0:\\enskip {crece(m)}",
                 f"\\text{{Pasa por }} (0,\\,0) \\text{{ y por }} {P(q, p)}",
                 f"\\text{{Escalón: {avanza}, {sube}}}"]
        g = grafica([(m, NAVY)], xr=((-3, 3) if abs(m) <= 1 else (-2, 2)) if q <= 2 else (-3, max(4, q + 1)), escalon=m, w=2.2, h=2.2)
        resumen = f"${res(f'm = {fr(m)}')}$, {crece(m)}"
        if e.get("x") is not None:          # solo en el banco: además, calcula y para un valor de x
            x = e["x"]
            en += f" \\enskip\\textit{{(y el valor de $y$ si $x = {x}$)}}"
            filas.append(f"x = {x}:\\enskip y = {fr(m)} \\cdot {par(x)} = {res(f'y = {fr(m * x)}')}")
            resumen += f"; ${res(f'y = {fr(m * x)}')}$"
        return en, filas, g, resumen, ""
    if t in ("tabla", "es"):
        xs, ys = e["xs"], e["ys"]
        qs = [Fr(y, x) for x, y in zip(xs, ys)]
        ok = len(set(qs)) == 1
        if t == "tabla":
            en = r"Escribe la ecuación de la función de esta tabla.\par\nobreak\vspace{3pt}" + tabla(xs, ys)
        else:
            en = r"¿Es de proporcionalidad directa? Si lo es, escribe su ecuación.\par\nobreak\vspace{3pt}" + tabla(xs, ys)
        partes = [f"{d(y)} : {par(x)} = " + col(VERDE if q == qs[0] else ROJO, fr(q)) for x, y, q in zip(xs, ys, qs)]
        filas = [r"\text{Dividimos cada $y$ entre su $x$:}", ",\\ \\ ".join(partes)]
        if ok:
            m = qs[0]
            filas.append(f"\\text{{Siempre sale }} m = {fr(m)}:\\enskip {res(ec(m))}")
            resumen = f"${res(ec(m))}$"
            if t == "es":
                filas[-1] = f"\\text{{\\textbf{{Sí}}: siempre }} m = {fr(m)}:\\enskip {res(ec(m))}"
                resumen = f"\\textbf{{Sí}}, ${res(ec(m))}$"
        else:
            filas.append(r"\text{No sale siempre lo mismo: \textbf{No}}")
            resumen = r"\textbf{No}"
        return en, filas, "", resumen, ""
    if t == "graf":
        px, py = e["px"], e["py"]
        m = Fr(py, px)
        g = grafica([(m, NAVY)], xr=(-1, 4), puntos=[(px, py, "", ROJO, "")], w=2.2, h=2.2)
        en = r"Escribe la ecuación de la recta de la gráfica."
        filas = [f"\\text{{Pasa por }} (0,\\,0) \\text{{ y por el punto rojo }} {P(px, py)}",
                 f"m = {d(py)} : {d(px)} = {fr(m)}",
                 res(ec(m))]
        return en, filas, "", f"${res(ec(m))}$", g
    if t == "punto":
        (a, b), (c, dd) = e["p"], e["q"]
        m = Fr(b, a)
        ok = m * c == dd
        en = (f"Una recta pasa por el origen y por ${P(a, b)}$. Escribe su ecuación. ¿Pasa también por ${P(c, dd)}$?")
        filas = [f"m = {d(b)} : {d(a)} = {fr(m)}\\enskip\\Rightarrow\\enskip {res(ec(m))}",
                 f"x = {d(c)}:\\enskip y = {fr(m)} \\cdot {par(c)} = {col(VERDE if ok else ROJO, fr(m * c))}"
                 + (f" = {d(dd)}\\ \\checkmark\\ \\text{{\\textbf{{sí}}}}" if ok else f" \\neq {d(dd)}\\ \\text{{\\textbf{{no}}}}")]
        return en, filas, "", f"${res(ec(m))}$; \\textbf{{{'sí' if ok else 'no'}}}", ""
    if t == "inclinacion":
        ms = [Fr(m) for m in e["ms"]]
        orden = sorted(ms, key=lambda m: -abs(m))
        en = ("¿Cuál de estas rectas es la más inclinada? ¿Y la menos? ¿Cuáles crecen? "
              + ",\\ ".join(f"${ec(m)}$" for m in ms))
        filas = [r"\text{Lo que manda es el tamaño de $m$, sin mirar el signo:}",
                 ",\\ \\ ".join(f"{col(c, ec(m))}:\\ |m| = {fr(abs(m))}" for m, c in zip(ms, (AZUL, ROJO, VERDE))),
                 f"\\text{{Más inclinada: }} {res(ec(orden[0]))}\\quad \\text{{menos: }} {res(ec(orden[-1]))}",
                 "\\text{Crecen (}m > 0\\text{): }" + ",\\ ".join(ec(m) for m in ms if m > 0)]
        g = grafica([(m, c) for m, c in zip(ms, (AZUL, ROJO, VERDE))], xr=(-2, 2), w=2.2, h=2.2)
        return en, filas, g, f"Más: ${res(ec(orden[0]))}$; menos: ${res(ec(orden[-1]))}$", ""
    if t == "gasolina":
        p, L, din = Fr(e["precio"]), e["litros"], e["dinero"]
        lit = Fr(din) / p
        assert lit.denominator == 1
        en = (f"La gasolina cuesta ${num(p)}$~€ el litro. Escribe la ecuación del precio $y$ de $x$ litros. "
              f"¿Cuánto cuestan ${L}$ litros? ¿Cuántos litros te dan por ${din}$~€? ¿Qué significa la pendiente?")
        filas = [f"\\text{{Cada litro, {num(p)} €:}}\\enskip {res(f'y = {num(p)}x')}",
                 f"x = {L}:\\enskip y = {num(p)} \\cdot {L} = {res(f'{num(p * L)}\\ \\text{{€}}')}",
                 f"y = {din}:\\enskip {num(p)}x = {din} \\Rightarrow x = {din} : {num(p)} = {res(f'{d(lit)}\\ \\text{{L}}')}",
                 r"\text{La pendiente es el precio de \textbf{un litro}.}"]
        return en, filas, "", (f"${res(f'y = {num(p)}x')}$; ${res(f'{num(p * L)}\\ \\text{{€}}')}$; "
                               f"${res(f'{d(lit)}\\ \\text{{L}}')}$"), ""
    if t == "coche":
        xs, v, tt = e["xs"], e["v"], Fr(e["t"])
        ys = [v * x for x in xs]
        en = (r"Un coche va siempre a la misma velocidad. La tabla da la distancia que recorre. Escribe la ecuación, "
              f"di qué significa la pendiente y calcula la distancia en ${num(tt)}$ horas.\\par\\nobreak\\vspace{{3pt}}"
              + tabla(xs, ys, r"\text{h}", r"\text{km}"))
        filas = [",\\ \\ ".join(f"{d(y)} : {d(x)} = {col(VERDE, d(v))}" for x, y in zip(xs, ys)) + f"\\enskip\\Rightarrow\\enskip {res(f'y = {v}x')}",
                 f"\\text{{La pendiente es la velocidad: }} {res(f'{v}\\ \\text{{km/h}}')}",
                 f"x = {num(tt)}:\\enskip y = {v} \\cdot {num(tt)} = {res(f'{num(v * tt)}\\ \\text{{km}}')}"]
        return en, filas, "", f"${res(f'y = {v}x')}$; ${res(f'{v}\\ \\text{{km/h}}')}$; ${res(f'{num(v * tt)}\\ \\text{{km}}')}$", ""
    if t == "grifo":
        c, T = e["caudal"], e["total"]
        mins = Fr(T, c)
        assert mins.denominator == 1
        en = (f"Un grifo echa ${c}$ litros de agua por minuto en una piscina vacía. Escribe la ecuación de los litros $y$ "
              f"que hay a los $x$ minutos. ¿Cuánto tarda en llenar ${T}$ litros?")
        filas = [f"\\text{{Cada minuto, {c} L:}}\\enskip {res(f'y = {c}x')}",
                 f"y = {T}:\\enskip {c}x = {T} \\Rightarrow x = {T} : {c} = {res(f'{d(mins)}\\ \\text{{min}}')}",
                 r"\text{La pendiente es lo que echa el grifo en un minuto.}"]
        return en, filas, "", f"${res(f'y = {c}x')}$; ${res(f'{d(mins)}\\ \\text{{min}}')}$", ""
    if t == "dos":
        (ax, ay), (bx, by), tt = e["a"], e["b"], e["t"]
        ma, mb = Fr(ay, ax), Fr(by, bx)
        g = plano((0, 5), (0, 20), [([(0, 0), (5, 5 * ma)], AZUL, "thick"), ([(0, 0), (5, 5 * mb)], AMBAR, "thick")],
                  puntos=[(ax, ay, r"\scriptsize Ana", AZUL, "above left"), (bx, by, r"\scriptsize Luis", AMBAR, "below right")],
                  w=2.6, h=2.0, paso=(1, 4), nombres=(r"\text{h}", r"\text{km}"))
        en = ("Ana y Luis salen a caminar a la vez, cada uno a su ritmo. La gráfica da los kilómetros que recorren. "
              f"¿Quién va más rápido? ¿Cuántos kilómetros le saca a los ${tt}$ horas?")
        mas = "Ana" if ma > mb else "Luis"
        filas = [f"\\text{{Ana: }} m = {ay} : {ax} = {d(ma)} \\text{{ km/h}},\\quad \\text{{Luis: }} m = {by} : {bx} = {d(mb)} \\text{{ km/h}}",
                 f"\\text{{Más pendiente, más rápido: \\textbf{{{mas}}}}}",
                 f"x = {tt}:\\enskip {d(ma)} \\cdot {tt} - {d(mb)} \\cdot {tt} = {d(ma * tt)} - {d(mb * tt)} = {res(f'{d((ma - mb) * tt)}\\ \\text{{km}}')}"]
        return en, filas, "", f"\\textbf{{{mas}}}; ${res(f'{d((ma - mb) * tt)}\\ \\text{{km}}')}$", g
    if t == "param":
        (a, b), x = e["p"], e["x"]
        m = Fr(b, a)
        en = (f"¿Qué valor tiene que tener $m$ para que $y = mx$ pase por ${P(a, b)}$? Con ese valor, ¿cuánto vale $y$ si $x = {x}$? "
              f"¿La función crece o decrece?")
        filas = [f"{d(b)} = m \\cdot {par(a)} \\Rightarrow m = {d(b)} : {par(a)} = {res(f'm = {fr(m)}')}",
                 f"x = {x}:\\enskip y = {fr(m)} \\cdot {x} = {res(f'y = {fr(m * x)}')}",
                 f"m {'>' if m > 0 else '<'} 0:\\enskip {crece(m)}"]
        return en, filas, "", f"${res(f'm = {fr(m)}')}$; ${res(f'y = {fr(m * x)}')}$; {crece(m)}", ""
    raise ValueError(t)


def solucion(e):
    en, filas, graf_sol, resumen, graf_en = resolver(e)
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
MS = [2, 3, 4, -2, -3, -4, 1, -1, Fr(1, 2), Fr(-1, 2), Fr(1, 3), Fr(-1, 3), Fr(2, 3), Fr(-2, 3), Fr(3, 2), Fr(-3, 2)]


MS1 = sorted({Fr(p, q) for q in (1, 2, 3, 4, 5) for p in range(-6, 7) if p and abs(Fr(p, q).numerator) <= 6
              and Fr(p, q).denominator == q}, key=float)


def nivel1(r):
    return E("pend", m=r.choice(MS1), x=r.choice([None, -4, -3, -2, -1, 1, 2, 3, 4, 5, 6]))


def nivel2(r):
    t = r.choice(["tabla", "tabla", "es", "graf", "punto"])
    if t in ("tabla", "es"):
        m = r.choice(MS)
        q = m.denominator
        xs = tuple(sorted(q * k for k in r.sample([-3, -2, -1, 1, 2, 3, 4], 3)))
        ys = [m * x for x in xs]
        if t == "es" and r.random() < 0.5:
            i = r.randint(0, 2)
            ys[i] += r.choice([-1, 1])
        return E(t, xs=xs, ys=tuple(ys))
    if t == "graf":
        px = r.randint(1, 4)
        py = r.choice([v for v in range(-6, 7) if v])
        return E("graf", px=px, py=py)
    m = r.choice([2, 3, -2, -3, 4, Fr(1, 2), Fr(-1, 2)])
    a = m.denominator * r.choice([1, 2, 3, -1, -2])
    c = m.denominator * r.choice([v for v in (1, 2, 3, -1, -2, -3) if m.denominator * v != a])
    dd = m * c + (0 if r.random() < 0.5 else r.choice([-1, 1]))
    return E("punto", p=(a, m * a), q=(c, dd))


def nivel3(r):
    t = r.choice(["inclinacion", "gasolina", "coche", "grifo", "dos", "param"])
    if t == "inclinacion":
        ms = r.sample(MS, 3)
        while len({abs(Fr(m)) for m in ms}) < 3:
            ms = r.sample(MS, 3)
        return E(t, ms=tuple(ms))
    if t == "gasolina":
        p = r.choice([Fr(3, 2), Fr(7, 5), Fr(8, 5), Fr(6, 5), 2])
        return E(t, precio=p, litros=r.choice([10, 20, 30, 40, 50]), dinero=int(p * r.choice([10, 15, 20, 25, 30, 35])))
    if t == "coche":
        return E(t, xs=(1, 2, 3), v=r.choice([60, 70, 80, 90, 100, 120]), t=r.choice([Fr(3, 2), Fr(5, 2), 4, Fr(9, 2), 5]))
    if t == "grifo":
        c = r.choice([5, 8, 10, 12, 15, 20, 25])
        return E(t, caudal=c, total=c * r.randint(5, 40))
    if t == "dos":
        va, vb = r.sample([2, 3, 4], 2)
        ta, tb = r.choice([1, 2, 3, 4]), r.choice([1, 2, 3, 4])
        if va * ta > 20 or vb * tb > 20:
            ta, tb = 2, 2
        return E(t, a=(ta, va * ta), b=(tb, vb * tb), t=r.randint(3, 5))
    m = r.choice([2, 3, 4, 5, -2, -3, -4, -5])
    a = r.choice([1, 2, 3, -1, -2, -3])
    return E(t, p=(a, m * a), x=r.randint(-4, 5))


RECETAS = [
    {"id": "proporcionalidad-pendiente-grafica", "nivel": 1, "ejemplos": [1, 2, 3, 4, 5, 6],
     "descripcion": "y = mx: pendiente, crecimiento y gráfica", "crear": nivel1},
    {"id": "proporcionalidad-a-ecuacion", "nivel": 2, "ejemplos": [7, 8, 9, 10, 11, 12],
     "descripcion": "De la tabla, la gráfica o un punto a la ecuación y = mx", "crear": nivel2},
    {"id": "proporcionalidad-problemas", "nivel": 3, "ejemplos": [13, 14, 15, 16, 17, 18],
     "descripcion": "Inclinación, problemas de proporcionalidad directa y parámetro", "crear": nivel3},
]


def valido(receta, item, lineas=None, resultado=None):
    try:
        solucion(item)
    except (AssertionError, ValueError, KeyError, IndexError, ZeroDivisionError):
        return False
    return True


def ejercicio(receta, item):
    if not valido(receta, item):
        return None
    e, sol, res_ = solucion(item)
    return {"enunciado": e, "solucion": sol, "resumen": res_}


FICHA_APROBADA = EJERCICIOS
