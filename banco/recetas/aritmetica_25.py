"""Ejercicios de la ficha aritmetica-25 · Suma y resta de fracciones (1º ESO).

Mismo denominador: se operan los numeradores. Distinto denominador: común denominador con el m.c.m. y
el método de las flechas de aritmetica-24 (abajo, m.c.m. : denominador; arriba, · numerador). Un entero
es una fracción con denominador 1. Los paréntesis con una fracción negativa se quitan con la regla de
los signos, como en los enteros. Al final se simplifica.

Cada línea de la cadena reescribe la expresión entera en el color de su paso, con una nota a la derecha,
y se comprueba con Fraction que vale lo mismo que el enunciado.
"""
import re
from fractions import Fraction
from math import gcd, lcm

from recetas.aritmetica_23 import fr, nota, PASO
from recetas.aritmetica_24 import flechas
from recetas.aritmetica_26 import ANCHO_COLUMNA, ETIQ, ancho, etiqueta, juntar, simplificado

MOTOR = None
MENOS = "$-$"   # dentro de \text{} de las notas: el «−» Unicode no sale en la fuente

FICHA = {
    "id": "aritmetica-25",
    "titulo": "Suma y resta de fracciones",
    "curso": "1º ESO",
    "bloque": "Aritmética y Números",
    "instruccion": "Calcula y simplifica",
}

EJERCICIOS = {
    # Nivel 1: mismo denominador; un denominador es múltiplo del otro
    1: ("opera", "2/7 + 3/7"),
    2: ("opera", "8/9 - 5/9"),
    3: ("opera", "3/11 + 5/11 - 2/11"),
    4: ("opera", "1/2 + 1/4"),
    5: ("opera", "5/6 - 1/3"),
    6: ("opera", "3/10 + 2/5"),
    # Nivel 2: m.c.m., un entero, tres o cuatro fracciones y resultados negativos
    7: ("opera", "2/3 + 1/4"),
    8: ("opera", "5/6 - 3/4"),
    9: ("opera", "2 - 3/5"),
    10: ("opera", "3/4 + 1/3 - 1/2 - 1/6"),
    11: ("opera", "1/3 - 5/6"),
    12: ("opera", "1/2 - 3/4 + 1/6"),
    # Nivel 3: fracciones negativas, paréntesis con la regla de los signos y cuatro fracciones
    13: ("opera", "-3/4 + 5/6"),
    14: ("opera", "-1/2 - 2/3"),
    15: ("opera", "5/6 + (-1/4)"),
    16: ("opera", "1/4 - (-2/3)"),
    17: ("opera", "-2/5 + 3/10 - 1/2"),
    18: ("opera", "-1/2 + 2/3 - (-3/4) - 1/6"),
}


# ---------------------------------------------------------------------------
# Expresiones: lista de términos (op, a, b, par). op = +1 / -1 (el primero +1);
# a puede ser negativo (primer término o paréntesis); b = 1 para los enteros.
# ---------------------------------------------------------------------------
TOK = re.compile(r"\s*([+-])?\s*(\()?\s*(-)?\s*(\d+)(?:/(\d+))?\s*(\))?")


def leer(texto):
    terms, pos = [], 0
    while pos < len(texto.rstrip()):
        m = TOK.match(texto, pos)
        if not m or m.end() == pos:
            raise ValueError(texto)
        op, par, neg, a, b, _ = m.groups()
        a, b = int(a), int(b or 1)
        if not terms:          # primer término: el signo es del número
            terms.append((1, -a if op == "-" or neg else a, b, False))
        else:
            terms.append((-1 if op == "-" else 1, -a if neg else a, b, bool(par)))
        pos = m.end()
    return terms


def valor(terms):
    return sum(Fraction(op * a, b) for op, a, b, _ in terms)


def ftex(a, b):
    """Fracción con su signo delante, o el entero."""
    s = "-" if a < 0 else ""
    return f"{s}{abs(a)}" if b == 1 else f"{s}{fr(abs(a), b)}"


def ftex_res(a, b):
    """Para \\res: igual que ftex."""
    return ftex(a, b)


def escribir(terms, marca_signos=None):
    """La expresión en LaTeX. marca_signos: color para los signos de los paréntesis que se quitan."""
    out = []
    for i, (op, a, b, par) in enumerate(terms):
        if i == 0:
            out.append(ftex(a, b))
            continue
        s = "+" if op > 0 else "-"
        if par:
            dentro = ftex(a, b)
            if marca_signos:
                s = f"{{\\color{{{marca_signos}}}{s}}}"
                dentro = f"{{\\color{{{marca_signos}}}-}}" + dentro[1:]
            out.append(f"{s} \\left({dentro}\\right)")
        else:
            out.append(f"{s} {ftex(a, b)}")
    return " ".join(out)


def col(c, x):
    return f"\\textcolor{{{c}}}{{{x}}}"


def tabla(filas):
    """En horizontal, como aritmetica-26: pocas líneas, sin columna de notas."""
    return (r"{\renewcommand{\arraystretch}{2.2}$\begin{array}[t]{@{}l@{}}" + r" \\[4pt] ".join(filas)
            + r"\end{array}$}")


def numeradores(terms):
    """Texto de la cuenta de los numeradores para la nota: '-9 + 10 = 1'."""
    partes = []
    for i, (op, a, _, _) in enumerate(terms):
        v = op * a
        partes.append(str(v) if i == 0 else (f"+ {v}" if v >= 0 else f"- {-v}"))
    total = sum(op * a for op, a, _, _ in terms)
    return (" ".join(partes) + f" = {total}").replace("-", MENOS)


def suma_numeradores(terms, m):
    """(-9 + 10)/12: los numeradores con su signo, sobre el denominador común."""
    partes = []
    for i, (op, a, _, _) in enumerate(terms):
        v = op * a
        partes.append(str(v) if i == 0 else (f"+ {v}" if v >= 0 else f"- {-v}"))
    return f"\\dfrac{{{' '.join(partes)}}}{{{m}}}"


def cadena(terms):
    """Resolución en horizontal (como aritmetica-26):
        m.c.m.(6, 4) = 12:   5/6 ⇄ 10/12   1/4 ⇄ 3/12        (las flechas, en su propia línea)
        5/6 + 1/4 = 10/12 + 3/12 = (10 + 3)/12 = 13/12
    Los paréntesis se quitan con la regla de los signos encima del «=»; al final se simplifica con
    flechas (poco a poco si los números son grandes). Entre dos «=», siempre la expresión entera.
    Devuelve (filas, (num, den))."""
    v0 = valor(terms)
    trozos = [escribir(terms)]
    flech_fila = None
    # 1. Paréntesis: regla de los signos
    if any(par for *_, par in terms):
        reglas, nuevos = [], []
        for op, a, b, par in terms:
            if par:
                nop = op * (1 if a > 0 else -1)
                reglas.append(f"{'+' if op > 0 else '-'} \\cdot - = {'+' if nop > 0 else '-'}")
                nuevos.append((nop, abs(a), b, False))
            else:
                nuevos.append((op, a, b, par))
        terms = nuevos
        assert valor(terms) == v0
        trozos.append(etiqueta(ETIQ, "paréntesis", r",\; ".join(reglas)) + " " + escribir(terms))
    # 2. Común denominador, con las flechas en su propia línea
    dens = [t[2] for t in terms]
    m = lcm(*dens)
    if len(set(dens)) > 1:
        reales = [b for b in dens if b != 1]
        if len(set(reales)) > 1:
            txt = f"\\text{{m.c.m.}}({', '.join(str(b) for b in dict.fromkeys(reales))}) = {m}"
        else:
            txt = f"\\text{{denominador común}} = {m}"
        flech = []
        for op, a, b, _ in terms:
            if b == m:
                continue
            flech.append((f"{abs(a)} = " if b == 1 else "") + flechas(abs(a), b, m))
        # Caben dos grupos de flechas detrás del m.c.m.; si hay más, siguen debajo, de dos en dos.
        flech_fila = [txt + r":\;\; " + r" \qquad ".join(flech[:2])]
        for i in range(2, len(flech), 2):
            flech_fila.append(r"\qquad " + r" \qquad ".join(flech[i:i + 2]))
        terms = [(op, a * (m // b), m, False) for op, a, b, _ in terms]
        assert valor(terms) == v0
        trozos.append("= " + escribir(terms))
    # 3. Operamos los numeradores y 4. simplificamos al final
    num = sum(op * a for op, a, _, _ in terms)
    trozos.append("= " + suma_numeradores(terms, m))
    trozos.append("= " + simplificado(abs(num), m, num < 0))
    g = gcd(abs(num), m)
    n, d = num // g, m // g
    assert Fraction(n, d) == v0
    return (flech_fila or []) + juntar(trozos, ANCHO_COLUMNA - 1.5), (n, d)


def enunciado(tipo, dato):
    if tipo == "opera":
        return escribir(leer(dato))
    x, op, z = dato
    a, b = leer(x)[0][1:3]
    c, d = leer(z)[0][1:3]
    return f"{ftex(a, b)} {op} \\square = {ftex(c, d)}"


def solucion(tipo, dato):
    """(enunciado LaTeX, solución paso a paso, resultado para el cuadro resumen)."""
    if tipo == "opera":
        filas, (n, d) = cadena(leer(dato))
        return f"${enunciado(tipo, dato)}$", tabla(filas), f"$\\res{{{ftex_res(n, d)}}}$"
    if tipo == "completa":
        x, op, z = dato
        (_, a, b, _), (_, c, d, _) = leer(x)[0], leer(z)[0]
        # x - □ = z  →  □ = x - z ;  x + □ = z  →  □ = z - x
        expr = f"{x} - {z}" if op == "-" else f"{z} - {x}"
        terms = leer(expr)
        filas, (n, e) = cadena(terms)
        filas[0] = r"\square = " + filas[0]
        q = Fraction(n, e)
        X, Z = Fraction(a, b), Fraction(c, d)
        assert (X - q if op == "-" else X + q) == Z
        intro = ("Lo que falta es lo que hay que quitarle a $" + ftex(a, b) + "$ para llegar a $" + ftex(c, d) + "$:"
                 if op == "-" else "Lo que falta es la diferencia:")
        m = lcm(b, e)
        comp = (f"Comprobación: ${ftex(a, b)} {op} {ftex(n, e)} = {fr(a * m // b, m)} {op} {fr(n * m // e, m)}"
                f" = {fr(a * m // b - n * m // e if op == '-' else a * m // b + n * m // e, m)} = {ftex(c, d)}$.")
        return (f"Completa: ${enunciado(tipo, dato)}$", intro + r"\par\nobreak " + tabla(filas) + r"\par\nobreak " + comp,
                f"$\\res{{{ftex_res(n, e)}}}$")
    raise ValueError(tipo)


# ---------------------------------------------------------------------------
# Recetas para el generador de exámenes
# ---------------------------------------------------------------------------
def _frac(r, b, propia=True):
    while True:
        a = r.randint(1, b - 1) if propia else r.randint(b + 1, 2 * b - 1)
        if gcd(a, b) == 1:
            return a


def _txt(terms):
    out = []
    for i, (op, a, b, par) in enumerate(terms):
        f = f"{abs(a)}" if b == 1 else f"{abs(a)}/{b}"
        if i == 0:
            out.append(("-" if a < 0 else "") + f)
        else:
            s = "+" if op > 0 else "-"
            out.append(f"{s} (-{f})" if par else f"{s} {f}")
    return " ".join(out)


MULTIPLOS = [(2, 4), (2, 6), (3, 6), (2, 8), (4, 8), (5, 10), (3, 9), (4, 12), (6, 12), (3, 12), (2, 10)]


def nivel1(r):
    if r.random() < 0.5:
        b = r.randint(5, 12)
        k = r.choice([2, 2, 3])
        nums = r.sample(range(1, b), k)
        ops = [1] + [r.choice([1, -1]) for _ in range(k - 1)]
        return ("opera", _txt([(o, n, b, False) for o, n in zip(ops, nums)]))
    b1, b2 = r.choice(MULTIPLOS)
    if r.random() < 0.5:
        b1, b2 = b2, b1
    return ("opera", _txt([(1, _frac(r, b1), b1, False), (r.choice([1, -1]), _frac(r, b2), b2, False)]))


def nivel2(r):
    tipo = r.choice(["dos", "dos", "entero", "tres", "cuatro"])
    if tipo == "entero":
        b = r.choice([2, 3, 4, 5, 6])
        n = r.randint(1, 3)
        t = [(1, n, 1, False), (-1, _frac(r, b), b, False)]
        if r.random() < 0.5:
            t = [(1, _frac(r, b), b, False), (r.choice([1, -1]), n, 1, False)]
        return ("opera", _txt(t))
    if tipo in ("tres", "cuatro"):
        bs = r.sample([2, 3, 4, 6], 3 if tipo == "tres" else 4)
        return ("opera", _txt([(1 if i == 0 else r.choice([1, -1]), _frac(r, b), b, False) for i, b in enumerate(bs)]))
    b1, b2 = r.sample([2, 3, 4, 5, 6], 2)
    return ("opera", _txt([(1, _frac(r, b1), b1, False), (r.choice([1, -1]), _frac(r, b2), b2, False)]))


def nivel3(r):
    tipo = r.choice(["negativa", "parentesis", "tres", "cuatro"])
    b1, b2 = r.sample([2, 3, 4, 5, 6], 2)
    a1, a2 = _frac(r, b1), _frac(r, b2)
    if tipo == "negativa":
        return ("opera", _txt([(1, -a1, b1, False), (r.choice([1, -1]), a2, b2, False)]))
    if tipo == "parentesis":
        return ("opera", _txt([(1, a1, b1, False), (r.choice([1, -1]), -a2, b2, True)]))
    if tipo == "tres":
        bs = r.sample([2, 3, 4, 5, 6, 10], 3)
        t = [(1, -_frac(r, bs[0]), bs[0], False)] + [(r.choice([1, -1]), _frac(r, b), b, False) for b in bs[1:]]
        return ("opera", _txt(t))
    if tipo == "cuatro":
        bs = r.sample([2, 3, 4, 6, 12], 4)
        t = [(1, -_frac(r, bs[0]), bs[0], False)] + [(r.choice([1, -1]), _frac(r, b), b, False) for b in bs[1:]]
        k = r.randint(1, 3)
        op, a, b, _ = t[k]
        t[k] = (op, -a, b, True)    # una fracción negativa entre paréntesis
        return ("opera", _txt(t))
    x = Fraction(a1, b1)
    q = Fraction(a2, b2)
    if r.random() < 0.5:
        z = x - q
        op = "-"
    else:
        z = x + q
        op = "+"
    if z <= 0:
        return nivel3(r)
    return ("completa", (f"{x.numerator}/{x.denominator}", op, f"{z.numerator}/{z.denominator}"))


RECETAS = [
    {"id": "sumar-restar-facil", "nivel": 1, "ejemplos": [1, 2, 3, 4, 5, 6],
     "descripcion": "Sumar y restar con el mismo denominador o cuando un denominador es múltiplo del otro", "crear": nivel1},
    {"id": "sumar-restar-mcm", "nivel": 2, "ejemplos": [7, 8, 9, 10, 11, 12],
     "descripcion": "Sumar y restar con el m.c.m. (hasta cuatro fracciones), con enteros y con resultado negativo", "crear": nivel2},
    {"id": "sumar-restar-signos", "nivel": 3, "ejemplos": [13, 14, 15, 16, 17, 18],
     "descripcion": "Fracciones negativas, paréntesis con la regla de los signos y cuatro fracciones", "crear": nivel3},
]


def valido(receta, item, lineas=None, resultado=None):
    tipo, dato = item
    if tipo == "completa":
        x, _, z = dato
        terms = leer(x) + leer(z)
    else:
        terms = leer(dato)
    dens = [t[2] for t in terms]
    if lcm(*dens) > 24:
        return False
    try:
        e, sol, res = solucion(*item)
    except (AssertionError, ValueError):
        return False
    v = valor(leer(dato)) if tipo == "opera" else None
    return v is None or (v != 0 and v.denominator <= 12)


def ejercicio(receta, item):
    if not valido(receta, item):
        return None
    e, sol, res = solucion(*item)
    return {"enunciado": e, "solucion": sol, "resumen": res}


FICHA_APROBADA = EJERCICIOS
