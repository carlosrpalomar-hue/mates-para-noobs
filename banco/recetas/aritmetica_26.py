"""Ejercicios de la ficha aritmetica-26 · Multiplicación y división de fracciones (1º ESO).

Multiplicar en línea (arriba por arriba, abajo por abajo) y dividir en cruz (numerador de la 1.ª por
denominador de la 2.ª arriba; denominador de la 1.ª por numerador de la 2.ª abajo). Un entero es una
fracción con denominador 1. El signo, con la regla de los signos. Con varias operaciones, de izquierda
a derecha. Al final de cada operación se simplifica.

Cada línea reescribe la expresión entera; lo que se calcula va en el color de su paso, con una nota a
la derecha, y se comprueba con Fraction que vale lo mismo que el enunciado.
"""
import re
from fractions import Fraction
from math import gcd

from recetas.aritmetica_23 import fr, nota, PASO

MOTOR = None
MENOS = "$-$"   # dentro de \text{} de las notas: el «−» Unicode no sale en la fuente

FICHA = {
    "id": "aritmetica-26",
    "titulo": "Multiplicación y división de fracciones",
    "curso": "1º ESO",
    "bloque": "Aritmética y Números",
    "instruccion": "Calcula y simplifica",
}

EJERCICIOS = {
    # Nivel 1: multiplicar en línea y dividir en cruz
    1: "1/2 * 3/5",
    2: "3/4 * 1/2",
    3: "4/5 * 5/6",
    4: "2/3 : 3/5",
    5: "3/4 : 5/8",
    6: "5/6 : 2/3",
    # Nivel 2: con enteros y con signos
    7: "3 * 2/9",
    8: "4/7 : 2",
    9: "-2/3 * 9/10",
    10: "6 : 3/4",
    11: "-5/8 : (-15/4)",
    12: "3/10 * (-5/6)",
    # Nivel 3: varias operaciones, de izquierda a derecha (hasta cuatro fracciones)
    13: "2/3 * 3/4 * 4/5",
    14: "5/6 : 5/9 * 2/3",
    15: "-3/4 * 2/9 : 1/2",
    16: "3/5 * 10/9 * (-3/4)",
    17: "4 * 3/8 : 9/10",
    18: "2/3 * 9/4 : 3/5 * (-1/10)",
}


# ---------------------------------------------------------------------------
# Expresiones: primera fracción (a, b) y lista de (op, a, b, par); op = '*' o ':'.
# a puede ser negativo; par = True si va entre paréntesis (negativa que no es la primera).
# ---------------------------------------------------------------------------
TOK = re.compile(r"\s*([*:])?\s*(\()?\s*(-)?\s*(\d+)(?:/(\d+))?\s*(\))?")


def leer(texto):
    terms, pos = [], 0
    while pos < len(texto.rstrip()):
        m = TOK.match(texto, pos)
        if not m or m.end() == pos:
            raise ValueError(texto)
        op, par, neg, a, b, _ = m.groups()
        a, b = int(a), int(b or 1)
        terms.append((op, -a if neg else a, b, bool(par)))
        pos = m.end()
    return terms


def valor(terms):
    v = Fraction(terms[0][1], terms[0][2])
    for op, a, b, _ in terms[1:]:
        v = v * Fraction(a, b) if op == "*" else v / Fraction(a, b)
    return v


def ftex(a, b):
    s = "-" if a < 0 else ""
    return f"{s}{abs(a)}" if b == 1 else f"{s}{fr(abs(a), b)}"


OPTEX = {"*": r"\cdot", ":": ":"}


def termino(i, t):
    op, a, b, par = t
    f = ftex(a, b)
    if par or (i > 0 and a < 0):
        f = f"\\left({f}\\right)"
    return f if i == 0 else f"{OPTEX[op]} {f}"


def escribir(terms):
    return " ".join(termino(i, t) for i, t in enumerate(terms))


def col(c, x):
    return f"\\textcolor{{{c}}}{{{x}}}"


def tabla(filas):
    """Una fila por operación, en horizontal (la solución ocupa poco alto)."""
    return (r"{\renewcommand{\arraystretch}{2.2}$\begin{array}[t]{@{}l@{}}" + r" \\[4pt] ".join(filas)
            + r"\end{array}$}")


def resto(terms):
    """Lo que queda detrás de las dos primeras: ' \\cdot \\dfrac{4}{5}'."""
    return "".join(" " + termino(i + 2, t) for i, t in enumerate(terms[2:]))


def etiqueta(c, arriba, abajo=None):
    """Un «=» con el método encima (y la regla de los signos debajo), en el color del paso."""
    eq = f"\\overset{{\\textcolor{{{c}}}{{\\scriptstyle\\text{{{arriba}}}}}}}{{=}}"
    if abajo:
        eq = f"\\underset{{\\textcolor{{{c}}}{{\\scriptstyle {abajo}}}}}{{{eq}}}"
    return f"\\mathrel{{{eq}}}"


def signos(t0, t1):
    """La regla de los signos de la operación, o None si las dos son positivas."""
    if t0[1] > 0 and t1[1] > 0:
        return None
    s0, s1 = ("+" if t0[1] > 0 else "-"), ("+" if t1[1] > 0 else "-")
    sr = "+" if (t0[1] > 0) == (t1[1] > 0) else "-"
    return f"{s0} {OPTEX[t1[0]]} {s1} = {sr}"


ARRIBA, ABAJO, ETIQ = "mpnGreen", "mpnBlue", "mpnAmberText"


def par_color(t0, t1):
    """La operación que se hace, con lo que va arriba en verde y lo que va abajo en azul.
    En línea: numeradores arriba y denominadores abajo. En cruz: numerador de la 1.ª y denominador
    de la 2.ª arriba; denominador de la 1.ª y numerador de la 2.ª abajo."""
    def frac(a, b, cn, cd):
        if b == 1:
            return f"{'-' if a < 0 else ''}{col(cn, abs(a))}"
        return f"{'-' if a < 0 else ''}{fr(abs(a), b, cn, cd)}"
    (_, a, b, _), (op, c, d, par) = t0, t1
    f0 = frac(a, b, ARRIBA, ABAJO)
    f1 = frac(c, d, ARRIBA, ABAJO) if op == "*" else frac(c, d, ABAJO, ARRIBA)
    if par or c < 0:
        f1 = f"\\left({f1}\\right)"
    return f"{f0} {OPTEX[op]} {f1}"


def flechas_simplificar(g):
    """Simplificar con flechas, como el método de aritmetica-24: «: g» arriba y abajo (en ámbar)."""
    flecha = f"{{\\color{{{ETIQ}}}\\xrightarrow{{\\;: {g}\\;}}}}"
    return (r"\mathrel{{\renewcommand{\arraystretch}{0.62}\begin{array}{@{}c@{}}"
            f"{flecha} \\\\ = \\\\ {flecha}" r"\end{array}}}")


def divisores_simplificar(p, q):
    """Entre qué números se va dividiendo para simplificar p/q. Con números pequeños, de una vez (m.c.d.);
    con números grandes (más de 60), poco a poco: entre 10 si se puede y, si no, entre 2, 3, 5 o 7."""
    pasos = []
    while gcd(p, q) > 1:
        if max(p, q) <= 60:
            k = gcd(p, q)
        elif p % 10 == 0 and q % 10 == 0:
            k = 10
        else:
            k = next(x for x in (2, 3, 5, 7) if p % x == 0 and q % x == 0) if any(
                p % x == 0 and q % x == 0 for x in (2, 3, 5, 7)) else gcd(p, q)
        pasos.append(k)
        p, q = p // k, q // k
    return pasos


def simplificado(p, q, neg):
    """«p/q ⇉ … ⇉ irreducible» (con su signo), con el resultado destacado. Un entero acaba en «n/1 = n»."""
    s = "-" if neg else ""
    out = f"{s}\\dfrac{{{p}}}{{{q}}}"
    pasos = divisores_simplificar(p, q)
    for i, k in enumerate(pasos):
        p, q = p // k, q // k
        ultimo = i == len(pasos) - 1
        destino = f"{s}\\dfrac{{{p}}}{{{q}}}"
        if ultimo:
            destino = (f"\\res{{{destino}}}" if q != 1 else destino + f" = \\res{{{ftex(-p if neg else p, 1)}}}")
        out += f" {flechas_simplificar(k)} {destino}"
    if not pasos:
        out = f"\\res{{{ftex(-p if neg else p, q)}}}"
    return out


def cadena(terms):
    """Con dos fracciones: operación =[en línea / en cruz] producto escrito = resultado ⇉ simplificado.
    Con varias operaciones, de izquierda a derecha, sin escribir el producto y SIN simplificar por el camino:
    una línea por operación, que empieza por el método, y se simplifica solo al final (con números grandes,
    poco a poco). Entre dos «=» siempre va la expresión entera:
        2/3 · 3/4 · 4/5 =[en línea] 6/12 · 4/5
                        =[en línea] 24/60 ⇉ 2/5
    Lo que va arriba, en verde; lo que va abajo, en azul; las etiquetas y las flechas, en ámbar.
    Devuelve (filas, (num, den))."""
    v0 = valor(terms)
    filas = []
    cadena_larga = len(terms) > 2
    actual = par_color(terms[0], terms[1]) + resto(terms)
    if len(terms) > 3:            # con cuatro fracciones, la operación entera va sola en la primera línea
        filas.append(actual)
        actual = ""
    while len(terms) > 1:
        t0, t1 = terms[0], terms[1]
        (_, a, b, _), (op, c_, d, _) = t0, t1
        neg = (a < 0) != (c_ < 0)
        a, c_ = abs(a), abs(c_)
        x, y = (a, c_) if op == "*" else (a, d)        # arriba
        u, v = (b, d) if op == "*" else (b, c_)         # abajo
        s = "-" if neg else ""
        p, q = x * y, u * v
        metodo = etiqueta(ETIQ, "en línea" if op == "*" else "en cruz", signos(t0, t1))
        sig = [(None, -p if neg else p, q, False)] + terms[2:]     # sin simplificar
        linea = [actual, metodo]
        if not cadena_larga:
            linea += [f"{s}\\dfrac{{{col(ARRIBA, f'{x} \\cdot {y}')}}}{{{col(ABAJO, f'{u} \\cdot {v}')}}}", "="]
        if len(terms) == 2:
            linea.append(simplificado(p, q, neg))
        else:
            linea.append(par_color(sig[0], sig[1]) + resto(sig))
        filas.append(" ".join(x for x in linea if x))
        actual = ""
        terms = sig
        assert valor(terms) == v0
    (_, p, q, _), = terms
    g = gcd(p, q)
    n, dd = p // g, q // g
    assert Fraction(n, dd) == v0
    return juntar(filas), (n, dd)


ANCHO_COLUMNA = 10.5  # en las unidades de ancho(): calibrado con el PDF (media página)


def ancho(tex):
    """Ancho aproximado (cm) de un trozo de fórmula: fracciones según sus cifras, operaciones,
    paréntesis, flechas de simplificar y etiquetas de los «=»."""
    cm = 0.0
    for num, den in re.findall(r"\\dfrac\{((?:[^{}]|\{[^{}]*\})*)\}\{((?:[^{}]|\{[^{}]*\})*)\}", tex):
        cifras = max(len(re.sub(r"\\[a-zA-Z]+|[{}\s]", "", re.sub(r"\{\\color\{\w+\}", "{", x))) for x in (num, den))
        cm += 0.15 + 0.19 * cifras
    sin_frac = re.sub(r"\\dfrac\{((?:[^{}]|\{[^{}]*\})*)\}\{((?:[^{}]|\{[^{}]*\})*)\}", "", tex)
    cm += 0.35 * (sin_frac.count(r"\cdot") + sin_frac.count(" : ") + sin_frac.count("= ") + sin_frac.count("-"))
    cm += 0.35 * tex.count(r"\left(")
    cm += 0.75 * tex.count(r"\xrightarrow") / 2
    cm += 1.05 * tex.count(r"\overset")
    cm += 0.2 * len(re.findall(r"(?<![\w{])\d+(?![\w}])", sin_frac))
    return cm


def juntar(filas, maximo=None, medida=None):
    """Pone seguidas en la misma línea las operaciones que caben en media página."""
    medida = medida or ancho
    out = []
    for f in filas:
        if out and medida(out[-1]) + medida(f) <= (maximo or ANCHO_COLUMNA):
            out[-1] += " " + f
        else:
            out.append(f)
    return out


def enunciado(texto):
    return escribir(leer(texto))


def solucion(texto):
    """(enunciado LaTeX, solución paso a paso, resultado para el cuadro resumen)."""
    filas, (n, d) = cadena(leer(texto))
    return f"${enunciado(texto)}$", tabla(filas), f"$\\res{{{ftex(n, d)}}}$"


# ---------------------------------------------------------------------------
# Recetas para el generador de exámenes
# ---------------------------------------------------------------------------
def _frac(r, dens, propia=None):
    while True:
        b = r.choice(dens)
        a = r.randint(1, 2 * b)
        if a != b and gcd(a, b) == 1 and (propia is None or (a < b) == propia):
            return a, b


def _txt(terms):
    out = []
    for i, (op, a, b, par) in enumerate(terms):
        f = f"{abs(a)}" if b == 1 else f"{abs(a)}/{b}"
        f = ("-" if a < 0 else "") + f
        if par:
            f = f"({f})"
        out.append(f if i == 0 else f"{'*' if op == '*' else ':'} {f}")
    return " ".join(out)


DENS = [2, 3, 4, 5, 6, 8, 9, 10]


def nivel1(r):
    op = r.choice(["*", ":"])
    (a, b), (c, d) = _frac(r, DENS, True), _frac(r, DENS)
    return _txt([(None, a, b, False), (op, c, d, False)])


def nivel2(r):
    tipo = r.choice(["entero", "entero", "signo", "signo"])
    op = r.choice(["*", ":"])
    a, b = _frac(r, DENS)
    if tipo == "entero":
        n = r.randint(2, 6)
        t = [(None, n, 1, False), (op, a, b, False)] if r.random() < 0.5 else [(None, a, b, False), (op, n, 1, False)]
        return _txt(t)
    c, d = _frac(r, DENS)
    if r.random() < 0.5:
        return _txt([(None, -a, b, False), (op, c, d, False)])
    return _txt([(None, r.choice([1, -1]) * a, b, False), (op, -c, d, True)])


def nivel3(r):
    k = r.choice([3, 3, 4])
    t = []
    for i in range(k):
        a, b = _frac(r, DENS)
        op = None if i == 0 else r.choice(["*", ":"])
        neg = r.random() < 0.25
        t.append((op, -a if neg else a, b, neg and i > 0))
    return _txt(t)


RECETAS = [
    {"id": "multiplicar-dividir", "nivel": 1, "ejemplos": [1, 2, 3, 4, 5, 6],
     "descripcion": "Multiplicar en línea y dividir en cruz", "crear": nivel1},
    {"id": "multiplicar-dividir-enteros-signos", "nivel": 2, "ejemplos": [7, 8, 9, 10, 11, 12],
     "descripcion": "Multiplicar y dividir con enteros y con signos", "crear": nivel2},
    {"id": "multiplicar-dividir-cadena", "nivel": 3, "ejemplos": [13, 14, 15, 16, 17, 18],
     "descripcion": "Varias multiplicaciones y divisiones, de izquierda a derecha", "crear": nivel3},
]


def valido(receta, item, lineas=None, resultado=None):
    terms = leer(item)
    v = valor(terms)
    if v.denominator > 12 or abs(v.numerator) > 30:
        return False
    # Sin simplificar por el camino, los números crecen: nada por encima de 400 arriba ni abajo.
    p, q = abs(terms[0][1]), terms[0][2]
    for op, a, b, _ in terms[1:]:
        p, q = (p * abs(a), q * b) if op == "*" else (p * b, q * abs(a))
        if p > 400 or q > 400:
            return False
    return True


def ejercicio(receta, item):
    if not valido(receta, item):
        return None
    e, sol, res = solucion(item)
    return {"enunciado": e, "solucion": sol, "resumen": res}


FICHA_APROBADA = EJERCICIOS
