"""Ejercicios de la ficha aritmetica-27 · Operaciones combinadas con fracciones (1º ESO).

Solo sumas, restas, multiplicaciones, divisiones, paréntesis y corchetes (sin potencias ni raíces).
Adapta a 1º la antigua Nº 82 (aritmetica-02). Orden: paréntesis y corchetes (de dentro a fuera),
después multiplicaciones y divisiones (de izquierda a derecha) y por último sumas y restas.

Las soluciones van en vertical (como la Nº 82): una línea por paso, lo que se calcula en el color del paso
(azul, verde, ámbar, rojo) y la nota a la derecha en el mismo color. Antes se escribía: cadenas en horizontal, cada «=» con lo
que se hace encima (en línea / en cruz / m.c.m.), la expresión entera entre dos «=», lo que va arriba
en verde y lo que va abajo en azul, y se simplifica solo al final (poco a poco si los números son grandes).
Cada paso se comprueba con Fraction: vale lo mismo que el enunciado.
"""
import re
from fractions import Fraction
from math import gcd, lcm

from recetas.aritmetica_23 import PASO, fr, nota
from recetas.aritmetica_26 import ABAJO, ARRIBA, ETIQ, OPTEX, col, simplificado

MOTOR = None

FICHA = {
    "id": "aritmetica-27",
    "titulo": "Operaciones combinadas con fracciones",
    "curso": "1º ESO",
    "bloque": "Aritmética y Números",
    "instruccion": "Calcula y simplifica",
}

EJERCICIOS = {
    # Nivel 1: sin paréntesis; primero multiplicaciones y divisiones
    1: "2/3 + 1/2 * 1/3",
    2: "5/6 - 1/3 : 4/5",
    3: "2/3 * 9/4 + 1/2",
    4: "7/8 - 3/4 * 1/2",
    5: "3/5 : 9/10 - 1/3",
    6: "1/2 + 3/4 * 2/3 - 1/4",
    # Nivel 2: paréntesis, enteros y signos
    7: "3/4 * (2/3 + 1/6)",
    8: "(2 - 3/5) : 7/10",
    9: "5/6 - (1/2 - 1/3) * 3",
    10: "(1/2 + 1/3) : 5/4",
    11: "-1/2 + 3/4 * (-2/3)",
    12: "4 - 5/6 : (1/4 + 1/6)",
    # Nivel 3: corchetes y varios pasos
    13: "2 - [3/4 + 1/2 * 1/2] : 2/3",
    14: "(5/6 - 1/3) * 3/4 + 1/8",
    15: "3/2 * [1 - (2/3 - 1/6)] + 1/4",
    16: "2/3 : (1/3 + 1/6) - 4/9",
    17: "-1/2 * [(3/4 - 1/2) * 2 + 1/3]",
    18: "3 - [5/4 - 3/2 * (1 - 2/3)] * 2",
}


# ---------------------------------------------------------------------------
# Árbol de la expresión
#   ("num", p, q)                  fracción sin simplificar (q > 0; el signo en p); q = 1 es un entero
#   ("grupo", "(" o "[", nodo)     paréntesis o corchete
#   ("suma", [(signo, nodo), ...]) signo = "+" o "-" (el primero, "+")
#   ("prod", [(op, nodo), ...])    op = None, "*" o ":"
#   ("numsum", [n1, n2, ...], d)   (n1 + n2 + ...)/d, tras pasar a común denominador
# ---------------------------------------------------------------------------
TOKEN = re.compile(r"\s*(\d+|[-+*:/()\[\]])")


def leer(texto):
    toks = TOKEN.findall(texto)
    pos = 0

    def ver():
        return toks[pos] if pos < len(toks) else None

    def tomar():
        nonlocal pos
        pos += 1
        return toks[pos - 1]

    def factor():
        t = tomar()
        if t in "([":
            dentro = expr()
            assert tomar() == {"(": ")", "[": "]"}[t]
            return ("grupo", t, dentro)
        neg = t == "-"
        if neg:
            t = tomar()
        p, q = int(t), 1
        if ver() == "/":
            tomar()
            q = int(tomar())
        return ("num", -p if neg else p, q)

    def termino():
        items = [(None, factor())]
        while ver() in ("*", ":"):
            op = tomar()
            items.append((op, factor()))
        return items[0][1] if len(items) == 1 else ("prod", items)

    def expr():
        items = [("+", termino())]
        while ver() in ("+", "-"):
            s = tomar()
            items.append((s, termino()))
        return items[0][1] if len(items) == 1 else ("suma", items)

    arbol = expr()
    assert pos == len(toks), texto
    return arbol


def valor(n):
    k = n[0]
    if k == "num":
        return Fraction(n[1], n[2])
    if k == "grupo":
        return valor(n[2])
    if k == "numsum":
        return Fraction(sum(n[1]), n[2])
    if k == "suma":
        return sum((valor(x) if s == "+" else -valor(x)) for s, x in n[1])
    v = valor(n[1][0][1])
    for op, x in n[1][1:]:
        v = v * valor(x) if op == "*" else v / valor(x)
    return v


# ---------------------------------------------------------------------------
# Qué se calcula ahora: camino hasta el nodo y acción
# ---------------------------------------------------------------------------
def objetivo(n, camino=()):
    k = n[0]
    if k == "num":
        return None
    if k == "numsum":
        return camino, "contar"
    if k == "grupo":
        return objetivo(n[2], camino + (2,))
    items = n[1]
    for i, (_, x) in enumerate(items):           # primero, lo que hay dentro (paréntesis, productos)
        if x[0] != "num":
            return objetivo(x, camino + (1, i))
    if k == "prod":
        return camino, "prod"
    dens = {x[2] for _, x in items}
    if dens == {1}:
        return camino, "enteros"
    return camino, ("mcm" if len(dens) > 1 else "juntar")


def coger(n, camino):
    for c in camino:
        n = n[c]
    return n


def poner(n, camino, nuevo):
    if not camino:
        return nuevo
    c, resto = camino[0], camino[1:]
    if c == 1 and isinstance(n[1], list):           # (signo/op, nodo) dentro de una lista
        i, resto = resto[0], resto[1:]
        lista = list(n[1])
        s, x = lista[i]
        lista[i] = (s, poner(x, resto, nuevo))
        return (n[0], lista) + tuple(n[2:])
    lista = list(n)
    lista[c] = poner(n[c], resto, nuevo)
    return tuple(lista)


def coger_camino(n, camino):
    """Como coger, pero con los pasos (1, i) de las listas."""
    i = 0
    while i < len(camino):
        c = camino[i]
        if c == 1 and isinstance(n[1], list):
            n = n[1][camino[i + 1]][1]
            i += 2
        else:
            n = n[c]
            i += 1
    return n


def normalizar(n):
    """Quita los paréntesis que solo tienen un número y las sumas/productos de un solo elemento."""
    k = n[0]
    if k == "grupo":
        d = normalizar(n[2])
        return d if d[0] == "num" else ("grupo", n[1], d)
    if k in ("suma", "prod"):
        items = [(s, normalizar(x)) for s, x in n[1]]
        if len(items) == 1:
            return items[0][1]
        return (k, items)
    return n


def hacer(n, accion):
    """Hace la acción sobre el nodo n. Devuelve (nodo nuevo, nota de lo que se hace)."""
    items = n[1]
    if accion == "prod":
        (_, a), (op, b) = items[0], items[1]
        neg = (a[1] < 0) != (b[1] < 0)
        x, y = (abs(a[1]), abs(b[1])) if op == "*" else (abs(a[1]), b[2])
        u, v = (a[2], b[2]) if op == "*" else (a[2], abs(b[1]))
        r = ("num", -x * y if neg else x * y, u * v)
        txt = "multiplicamos en línea" if op == "*" else "dividimos en cruz"
        if a[1] < 0 or b[1] < 0:
            s0, s1 = ("-" if a[1] < 0 else "+"), ("-" if b[1] < 0 else "+")
            txt += f" (${s0} {OPTEX[op]} {s1} = {'-' if neg else '+'}$)"
        return ("prod", [(None, r)] + items[2:]), txt
    if accion == "mcm":
        # Las fracciones pasadas a común denominador (sin saltarse este paso).
        dens = [x[2] for _, x in items]
        m = lcm(*dens)
        # Siempre «m.c.m.(…)»; un entero cuenta con denominador 1: m.c.m.(1, 5) = 5.
        txt = f"m.c.m.$({', '.join(map(str, dict.fromkeys(dens)))}) = {m}$"
        return ("suma", [(s, ("num", x[1] * (m // x[2]), m)) for s, x in items]), txt
    if accion in ("juntar", "enteros"):
        d = items[0][1][2]
        total = sum((1 if s == "+" else -1) * x[1] for s, x in items)
        signos = {s for s, _ in items[1:]}
        txt = "sumamos" if signos == {"+"} else ("restamos" if signos == {"-"} else "sumamos y restamos")
        if accion == "juntar":
            txt += " los numeradores"
        return ("num", total, d), txt
    raise ValueError(accion)


# ---------------------------------------------------------------------------
# Escribir en LaTeX (con la operación que se va a hacer en color)
# ---------------------------------------------------------------------------
def fnum(p, q, cn=None, cd=None):
    s = "-" if p < 0 else ""
    if q == 1:
        return s + (col(cn, abs(p)) if cn else str(abs(p)))
    return s + fr(abs(p), q, cn, cd) if cn else s + fr(abs(p), q)


def tex(n, marca=None, camino=()):
    """marca = (camino, color): lo que se calcula en este paso va entero en el color del paso
    (en un producto, las dos primeras fracciones con su operación; en una suma, toda la suma)."""
    k = n[0]
    if k == "num":
        return fnum(n[1], n[2])
    if k == "grupo":
        a, b = (r"\left(", r"\right)") if n[1] == "(" else (r"\left[", r"\right]")
        return f"{a}{tex(n[2], marca, camino + (2,))}{b}"
    out = []
    for i, (s, x) in enumerate(n[1]):
        t = tex(x, marca, camino + (1, i))
        if i > 0 and x[0] == "num" and x[1] < 0:
            t = f"\\left({t}\\right)"
        if i == 0:
            out.append(t)
        elif k == "suma":
            out.append(f"{s} {t}")
        else:
            out.append(f"{OPTEX[s]} {t}")
    if marca and marca[0] == camino:
        n_pint = 2 if k == "prod" else len(out)
        out = [col(marca[1], " ".join(out[:n_pint]))] + out[n_pint:]
    return " ".join(out)


def _grupo(t, i):
    """Contenido de la llave que empieza en t[i] == '{' y posición después de cerrarla."""
    nivel, j = 0, i
    while True:
        if t[j] == "{":
            nivel += 1
        elif t[j] == "}":
            nivel -= 1
            if nivel == 0:
                return t[i + 1:j], j + 1
        j += 1


def medida(t):
    """Ancho aproximado (cm) de una fórmula en \\displaystyle."""
    w, i = 0.0, 0
    while i < len(t):
        c = t[i]
        if t.startswith(r"\dfrac", i):
            a, i = _grupo(t, i + 6)
            b, i = _grupo(t, i)
            w += max(medida(a), medida(b)) + 0.12
        elif t.startswith(r"\textcolor", i):
            _, i = _grupo(t, i + 10)
            a, i = _grupo(t, i)
            w += medida(a)
        elif t.startswith(r"\res", i):
            a, i = _grupo(t, i + 4)
            w += 1.1 * medida(a)
        elif t.startswith(r"\mathrel", i):
            a, i = _grupo(t, i + 8)
            if r"\xrightarrow" in a:
                w += 0.85
            else:
                txt = re.findall(r"\\text\{([^}]*)\}", a)
                abajo = re.findall(r"\\scriptstyle ([^}]*)\}", a)
                w += max([0.45] + [0.13 * len(x) for x in txt] + [0.09 * len(x) for x in abajo]) + 0.25
        elif t.startswith(r"\left", i) or t.startswith(r"\right", i):
            i += 5 if t.startswith(r"\left", i) else 6
            i += 1
            w += 0.22
        elif t.startswith(r"\cdot", i):
            i += 5
            w += 0.4
        elif c == "\\":
            m = re.match(r"\\[a-zA-Z]+", t[i:])
            i += m.end() if m else 2
        elif c in "+-=:":
            i += 1
            w += 0.42
        elif c.isdigit():
            i += 1
            w += 0.2
        else:
            i += 1
    return w


ANCHO_LINEA = 10.0  # cm de media página (calibrado con el PDF)


def cadena(arbol):
    """Solución en vertical, como una operación combinada: una línea por paso con la expresión entera
    y, a la derecha, lo que se hace en ella. Al final se simplifica. Devuelve (filas, (num, den))."""
    v0 = valor(arbol)
    n = normalizar(arbol)
    filas, igual = [], ""
    while True:
        obj = objetivo(n)
        if obj is None:
            p, q = n[1], n[2]
            filas.append(f"{igual}{simplificado(abs(p), q, p < 0)} & ")
            break
        camino, accion = obj
        nuevo, txt = hacer(coger_camino(n, camino), accion)
        c = PASO[len(filas) % len(PASO)]       # un color por paso: azul, verde, ámbar, rojo
        filas.append(f"{igual}{tex(n, (camino, c))} & {nota(c, txt)}")
        igual = "= "
        n = normalizar(poner(n, camino, nuevo))
        assert valor(n) == v0, (n, v0)
    p, q = n[1], n[2]
    g = gcd(abs(p), q)
    r = (p // g, q // g)
    assert Fraction(*r) == v0
    return filas, r


def tabla(filas):
    """Expresión a la izquierda y lo que se hace, a la derecha."""
    return (r"{\renewcommand{\arraystretch}{1.85}$\begin{array}[t]{@{}l@{\quad}l@{}}" + r" \\[3pt] ".join(filas)
            + r"\end{array}$}")


def enunciado(texto):
    return tex(normalizar(leer(texto)))


def resultado_tex(n, d):
    return fnum(n, d)


def solucion(texto):
    """(enunciado LaTeX, solución paso a paso, resultado para el cuadro resumen)."""
    filas, (n, d) = cadena(leer(texto))
    return f"${enunciado(texto)}$", tabla(filas), f"$\\res{{{resultado_tex(n, d)}}}$"


# ---------------------------------------------------------------------------
# Recetas para el generador de exámenes
# ---------------------------------------------------------------------------
DENS = [2, 3, 4, 5, 6, 8, 10, 12]


def _f(r, propia=True):
    while True:
        b = r.choice(DENS)
        a = r.randint(1, b - 1 if propia else 2 * b)
        if gcd(a, b) == 1:
            return f"{a}/{b}"


def nivel1(r):
    s = r.choice(["+", "-"])
    op = r.choice(["*", ":"])
    a, b, c = _f(r), _f(r), _f(r)
    forma = r.choice([0, 1, 2])
    if forma == 0:
        return f"{a} {s} {b} {op} {c}"
    if forma == 1:
        return f"{a} {op} {b} {s} {c}"
    return f"{a} {s} {b} {op} {c} {r.choice(['+', '-'])} {_f(r)}"


def nivel2(r):
    s = r.choice(["+", "-"])
    op = r.choice(["*", ":"])
    a, b, c = _f(r), _f(r), _f(r)
    forma = r.choice([0, 1, 2, 3])
    if forma == 0:
        return f"{a} {op} ({b} {s} {c})"
    if forma == 1:
        return f"({r.randint(1, 3)} {s} {a}) {op} {b}"
    if forma == 2:
        return f"{a} {s} ({b} {r.choice(['+', '-'])} {c}) {op} {r.randint(2, 4)}"
    return f"-{a} {s} {b} {op} (-{c})"


def nivel3(r):
    s1, s2 = r.choice(["+", "-"]), r.choice(["+", "-"])
    op1, op2 = r.choice(["*", ":"]), r.choice(["*", ":"])
    a, b, c, d = _f(r), _f(r), _f(r), _f(r)
    forma = r.choice([0, 1, 2])
    if forma == 0:
        return f"{r.randint(1, 3)} {s1} [{a} {s2} {b} {op1} {c}] {op2} {d}"
    if forma == 1:
        return f"({a} {s1} {b}) {op1} {c} {s2} {d}"
    return f"{a} {op1} [{r.randint(1, 2)} {s1} ({b} {s2} {c})] {r.choice(['+', '-'])} {d}"


RECETAS = [
    {"id": "combinadas-sin-parentesis", "nivel": 1, "ejemplos": [1, 2, 3, 4, 5, 6],
     "descripcion": "Operaciones combinadas sin paréntesis", "crear": nivel1},
    {"id": "combinadas-parentesis", "nivel": 2, "ejemplos": [7, 8, 9, 10, 11, 12],
     "descripcion": "Operaciones combinadas con paréntesis, enteros y signos", "crear": nivel2},
    {"id": "combinadas-corchetes", "nivel": 3, "ejemplos": [13, 14, 15, 16, 17, 18],
     "descripcion": "Operaciones combinadas con corchetes y varios pasos", "crear": nivel3},
]


def _maximo(n):
    """El número más grande (en valor absoluto) que aparece en el desarrollo."""
    mx = 0
    n = normalizar(n)
    while True:
        obj = objetivo(n)
        if obj is None:
            return max(mx, abs(n[1]), n[2])
        nuevo, _ = hacer(coger_camino(n, obj[0]), obj[1])
        n = normalizar(poner(n, obj[0], nuevo))
        for t in re.findall(r"\d+", repr(n)):
            mx = max(mx, int(t))


def valido(receta, item, lineas=None, resultado=None):
    try:
        arbol = leer(item)
        v = valor(arbol)
    except ZeroDivisionError:
        return False
    if v == 0 or v.denominator > 12 or abs(v.numerator) > 30:
        return False
    return _maximo(arbol) <= 200


def ejercicio(receta, item):
    if not valido(receta, item):
        return None
    e, sol, res = solucion(item)
    return {"enunciado": e, "solucion": sol, "resumen": res}


FICHA_APROBADA = EJERCICIOS
