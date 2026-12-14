"""Ejercicios de la ficha aritmetica-34 · Operaciones combinadas con fracciones (3º ESO). Ficha Nº 135.

Adapta a 3º la antigua Nº 82 (aritmetica-02, de 2º) sin repetir sus ejercicios ni los de la Nº 110 (aritmetica-27, de 1º).
Novedad de 3º: potencias de exponente negativo (se da la vuelta a la base) y exponente 0; también potencias
y raíces cuadradas exactas. Motor copiado de aritmetica_27 y ampliado con los nodos "pot" y "raiz".
Orden: paréntesis y corchetes (de dentro a fuera), potencias y raíces, Orden: 
después multiplicaciones y divisiones (de izquierda a derecha) y por último sumas y restas.

Las soluciones van en vertical (como la Nº 82): una línea por paso, lo que se calcula en el color del paso
(azul, verde, ámbar, rojo) y la nota a la derecha en el mismo color. Antes se escribía: cadenas en horizontal, cada «=» con lo
que se hace encima (en línea / en cruz / m.c.m.), la expresión entera entre dos «=», lo que va arriba
en verde y lo que va abajo en azul, y se simplifica solo al final (poco a poco si los números son grandes).
Cada paso se comprueba con Fraction: vale lo mismo que el enunciado.
"""
import re
from fractions import Fraction
from math import gcd, isqrt, lcm

from recetas.aritmetica_23 import PASO, fr, nota
from recetas.aritmetica_26 import ABAJO, ARRIBA, ETIQ, OPTEX, col, simplificado

MOTOR = None

FICHA = {
    "id": "aritmetica-34",
    "titulo": "Operaciones combinadas con fracciones",
    "curso": "3º ESO",
    "bloque": "Aritmética y Números",
    "instruccion": "Calcula y simplifica",
}

EJERCICIOS = {
    # Nivel 1: exponente negativo y 0, y la jerarquía
    1: "3^-2 + 2/9",
    2: "(1/2)^-3 - 5",
    3: "(3/4)^-1 * 9/8",
    4: "(2/5)^-2 : 5/2",
    5: "(5/7)^0 - (1/2)^2",
    6: "1/2 + (2/3)^-1 * 1/3",
    # Nivel 2: paréntesis, bases negativas y raíces
    7: "(1/2 + 1/4)^-2",
    8: "(-1/2)^-3 * 3/4",
    9: "sqrt(25/36) + (3/2)^-1",
    10: "(2 - 1/3)^-1 : 3/10",
    11: "(-2/3)^-2 - (1/2)^-1",
    12: "3/4 * (1/2 - 1)^-2",
    # Nivel 3: corchetes y varios pasos
    13: "[(1/2)^-1 - 1/3]^-1 + 1/5",
    14: "2 - [(2/3)^-2 - 1/4] * 2/7",
    15: "(3/4)^-2 * [1 - (1/2)^2] - 1/3",
    16: "[(1/3 - 1/2)^-1 + 4]^2 : 2^-2",
    17: "(2/5)^-1 * [sqrt(4/9) - (3/2)^-1 + 1/2]",
    18: "[1 - (2/3)^-1]^-2 - 3/2",
}

EJEMPLO = "(1/2)^-2 - 3/4 * 2"


# ---------------------------------------------------------------------------
# Árbol de la expresión
#   ("num", p, q)                  fracción sin simplificar (q > 0; el signo en p); q = 1 es un entero
#   ("grupo", "(" o "[", nodo)     paréntesis o corchete
#   ("suma", [(signo, nodo), ...]) signo = "+" o "-" (el primero, "+")
#   ("prod", [(op, nodo), ...])    op = None, "*" o ":"
#   ("numsum", [n1, n2, ...], d)   (n1 + n2 + ...)/d, tras pasar a común denominador
#   ("pot", nodo, e)               potencia de exponente entero e (puede ser negativo o 0)
#   ("raiz", nodo)                 raíz cuadrada exacta
# ---------------------------------------------------------------------------
TOKEN = re.compile(r"\s*(\d+|sqrt|[-+*:/()\[\]^])")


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
        base = base_()
        if ver() == "^":
            tomar()
            neg = ver() == "-"
            if neg:
                tomar()
            e = int(tomar())
            base = ("pot", base, -e if neg else e)
        return base

    def base_():
        t = tomar()
        if t == "sqrt":
            assert tomar() == "("
            dentro = expr()
            assert tomar() == ")"
            return ("raiz", dentro)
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
    if k == "pot":
        return valor(n[1]) ** n[2]
    if k == "raiz":
        v = valor(n[1])
        r = Fraction(isqrt(v.numerator), isqrt(v.denominator))
        assert v >= 0 and r * r == v, "raíz no exacta"
        return r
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
    if k in ("pot", "raiz"):                       # primero, lo de dentro; después la potencia o la raíz
        if n[1][0] != "num":
            return objetivo(n[1], camino + (1,))
        return camino, ("vuelta" if k == "pot" and n[2] < 0 else k)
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
    if k == "pot":
        return ("pot", normalizar(n[1]), n[2])
    if k == "raiz":
        return ("raiz", normalizar(n[1]))
    if k in ("suma", "prod"):
        items = [(s, normalizar(x)) for s, x in n[1]]
        if len(items) == 1:
            return items[0][1]
        return (k, items)
    return n


def hacer(n, accion):
    """Hace la acción sobre el nodo n. Devuelve (nodo nuevo, nota de lo que se hace)."""
    if accion == "vuelta":                         # exponente negativo: damos la vuelta a la base
        p, q = n[1][1], n[1][2]
        inv = ("num", q if p > 0 else -q, abs(p))
        if n[2] == -1:                             # exponente −1: basta con dar la vuelta
            return inv, "exponente $-1$: damos la vuelta"
        return ("pot", inv, -n[2]), "exponente negativo: damos la vuelta"
    if accion == "pot":
        p, q, e = n[1][1], n[1][2], n[2]
        if e == 0:
            return ("num", 1, 1), "exponente 0: vale 1"
        txt = "potencia"
        if p < 0:
            txt += " (exponente par: $+$)" if e % 2 == 0 else " (exponente impar: $-$)"
        return ("num", p ** e, q ** e), txt
    if accion == "raiz":
        p, q = n[1][1], n[1][2]
        return ("num", isqrt(p), isqrt(q)), "raíz cuadrada"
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
        txt = "sumamos" if signos == {"+"} else ("restamos" if signos == {"-"} else "operamos")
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
    if k in ("pot", "raiz"):
        b = n[1]
        dentro = tex(b, marca, camino + (1,))
        if k == "raiz":
            t = f"\\sqrt{{{dentro}}}"
        else:
            if b[0] == "num" and (b[2] != 1 or b[1] < 0):
                dentro = f"\\left({dentro}\\right)"
            t = f"{dentro}^{{{n[2]}}}"
        return col(marca[1], t) if marca and marca[0] == camino else t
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
    # El enunciado (1.ª línea) acaba en «=»: así se ve que lo que sigue es su resultado.
    # Las demás líneas solo empiezan por «=».
    if len(filas) > 1:
        filas = [filas[0].replace(" & ", r" \; = & ", 1)] + filas[1:]
    # Las líneas con potencias o raíces son más altas: un poco más de aire para que no se toquen
    out = filas[0]
    for a, b in zip(filas, filas[1:]):
        alto = any(x in a + b for x in ("^{", r"\sqrt"))
        out += (r" \\[9pt] " if alto else r" \\[3pt] ") + b
    return r"{\renewcommand{\arraystretch}{1.85}$\begin{array}[t]{@{}l@{\quad}l@{}}" + out + r"\end{array}$}"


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


def _neg(r):
    return -r.choice([1, 1, 2, 2, 3])


def _sq(r):
    while True:
        a, b = r.randint(1, 7), r.randint(2, 10)
        if gcd(a, b) == 1:
            return f"sqrt({a * a}/{b * b})"


def nivel1(r):
    s, op = r.choice(["+", "-"]), r.choice(["*", ":"])
    forma = r.choice([0, 1, 2, 3, 4])
    if forma == 0:
        return f"{r.randint(2, 5)}^{_neg(r)} {s} {_f(r)}"
    if forma == 1:
        return f"({_f(r)})^{_neg(r)} {op} {_f(r)}"
    if forma == 2:
        return f"({_f(r)})^{_neg(r)} {s} {r.randint(1, 6)}"
    if forma == 3:
        return f"({_f(r)})^0 {s} ({_f(r)})^2"
    return f"{_f(r)} {s} ({_f(r)})^-1 {op} {_f(r)}"


def nivel2(r):
    s, op = r.choice(["+", "-"]), r.choice(["*", ":"])
    forma = r.choice([0, 1, 2, 3, 4])
    if forma == 0:
        return f"({_f(r)} {s} {_f(r)})^{_neg(r)}"
    if forma == 1:
        return f"(-{_f(r)})^{_neg(r)} {op} {_f(r)}"
    if forma == 2:
        return f"{_sq(r)} {s} ({_f(r, False)})^-1"
    if forma == 3:
        return f"({r.randint(1, 3)} {s} {_f(r)})^-1 {op} {_f(r)}"
    return f"{_f(r)} {op} ({_f(r)} - {r.randint(1, 2)})^{_neg(r)}"


def nivel3(r):
    s1, s2, op = r.choice(["+", "-"]), r.choice(["+", "-"]), r.choice(["*", ":"])
    forma = r.choice([0, 1, 2, 3])
    if forma == 0:
        return f"[({_f(r)})^-1 {s1} {_f(r)}]^-1 {s2} {_f(r)}"
    if forma == 1:
        return f"{r.randint(1, 3)} {s1} [({_f(r)})^{_neg(r)} {s2} {_f(r)}] {op} {_f(r)}"
    if forma == 2:
        return f"({_f(r)})^{_neg(r)} {op} [1 {s1} ({_f(r)})^2] {s2} {_sq(r)}"
    return f"[{_f(r)} {s1} ({_f(r)})^-1]^{_neg(r)} {s2} {_sq(r)} {op} ({_f(r)})^-1"


RECETAS = [
    {"id": "combinadas-exponente-negativo-3eso", "nivel": 1, "ejemplos": [1, 2, 3, 4, 5, 6],
     "descripcion": "Exponente negativo y 0 en operaciones combinadas con fracciones", "crear": nivel1},
    {"id": "combinadas-potencias-raices-3eso", "nivel": 2, "ejemplos": [7, 8, 9, 10, 11, 12],
     "descripcion": "Paréntesis, bases negativas y raíces en operaciones combinadas", "crear": nivel2},
    {"id": "combinadas-corchetes-potencias-3eso", "nivel": 3, "ejemplos": [13, 14, 15, 16, 17, 18],
     "descripcion": "Corchetes, potencias de exponente negativo y raíces en varios pasos", "crear": nivel3},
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
        cadena(arbol)
    except (ZeroDivisionError, AssertionError, ValueError):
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
