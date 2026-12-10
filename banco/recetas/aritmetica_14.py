"""Ejercicios de la ficha aritmetica-14 · Propiedades de las potencias (1º ESO).

Un pequeño motor reduce la expresión a una sola potencia, un paso por línea:
  primero lo de dentro de los paréntesis y corchetes (de dentro hacia fuera), después de izquierda a derecha.
Cada paso lleva al lado la propiedad usada; el trozo nuevo y su nota van en el mismo color.
Expresiones: P(base, exp), S([(op, nodo), ...]) para una cadena de · y :, G(nodo, exp, "(" o "[") para un grupo.
"""
from dataclasses import dataclass, field

MOTOR = None

FICHA = {
    "id": "aritmetica-14",
    "titulo": "Propiedades de las potencias",
    "curso": "1º ESO",
    "bloque": "Aritmética y Números",
    "instruccion": "Expresa como una sola potencia",
}

PASO = ["mpnBlue", "mpnGreen", "mpnAmberText", "mpnRed"]


@dataclass(frozen=True)
class P:
    b: int
    e: int
    c: str = ""          # color si es el trozo nuevo de este paso


@dataclass(frozen=True)
class S:
    items: tuple         # ((op, nodo), ...), op del primero = None


@dataclass(frozen=True)
class G:
    x: object
    e: int = 1
    k: str = "("


def M(*partes):
    """M(a, "·", b, ":", c) → cadena S."""
    items, op = [], None
    for p in partes:
        if isinstance(p, str):
            op = p
        else:
            items.append((op, p))
    return S(tuple(items))


# ── Texto LaTeX ──
def tex(n, top=True):
    if isinstance(n, P):
        base = f"\\left({n.b}\\right)" if n.b < 0 else str(n.b)   # base negativa siempre entre paréntesis (ficha 16)
        s = base + (f"^{{{n.e}}}" if n.e != 1 else "")
        return f"{{\\color{{{n.c}}}{s}}}" if n.c else s
    if isinstance(n, S):
        out = ""
        for op, x in n.items:
            out += ("" if op is None else (r" \cdot " if op == "·" else " : ")) + tex(x, False)
        return out
    if isinstance(n, G):
        a, b = (r"\left(", r"\right)") if n.k == "(" else (r"\left[", r"\right]")
        return a + tex(n.x, False) + b + (f"^{{{n.e}}}" if n.e != 1 else "")
    raise TypeError(n)


def limpia(n, color=False):
    """Quita colores viejos, grupos sin exponente con una sola potencia dentro y cadenas de un solo elemento."""
    if isinstance(n, P):
        return P(n.b, n.e, n.c if color else "")
    if isinstance(n, S):
        items = [(op, limpia(x, color)) for op, x in n.items]
        return items[0][1] if len(items) == 1 else S(tuple(items))
    if isinstance(n, G):
        x = limpia(n.x, color)
        if isinstance(x, P) and n.e == 1:
            return x
        return G(x, n.e, n.k)


def paso(n, c):
    """Un paso de simplificación: (nodo nuevo, nota) o None si ya es una sola potencia."""
    if isinstance(n, P):
        if n.e == 0 and n.b != 1:
            return P(1, 1, c), "todo número elevado a 0 es 1"
        return None
    if isinstance(n, G):
        if isinstance(n.x, P):   # potencia de una potencia
            return P(n.x.b, n.x.e * n.e, c), "potencia de potencia: se multiplican los exponentes"
        r = paso(n.x, c)
        return G(r[0], n.e, n.k), r[1]
    if isinstance(n, S):
        for i, (op, x) in enumerate(n.items):          # primero lo que está entre paréntesis
            if not isinstance(x, P):
                r = paso(x, c)
                items = list(n.items)
                items[i] = (op, r[0])
                return S(tuple(items)), r[1]
        (_, a), (op, b) = n.items[0], n.items[1]
        if a.b == b.b:
            if op == "·":
                nuevo, nota = P(a.b, a.e + b.e, c), "misma base: se suman los exponentes"
            else:
                assert a.e >= b.e
                nuevo, nota = P(a.b, a.e - b.e, c), "misma base: se restan los exponentes"
        elif a.e == b.e:
            if op == "·":
                nuevo, nota = P(a.b * b.b, a.e, c), "mismo exponente: se multiplican las bases"
            else:
                assert a.b % b.b == 0
                nuevo, nota = P(a.b // b.b, a.e, c), "mismo exponente: se dividen las bases"
        else:
            raise AssertionError("no se puede juntar en una potencia")
        return S(((None, nuevo),) + n.items[2:]), nota
    raise TypeError(n)


def resolver(n):
    """Lista de (texto de la línea, nota, color) y la potencia final."""
    lineas, k = [], 0
    while True:
        r = paso(n, PASO[k % 4])
        if r is None:
            return lineas, n
        nuevo, nota = r
        lineas.append((tex(limpia(nuevo, True)), nota, PASO[k % 4]))   # sin grupos de una sola potencia
        n = limpia(nuevo)
        k += 1


def solucion(tipo, n):
    lineas, final = resolver(n)
    enun = tex(n)
    # con un solo paso cabe en una línea; si no, el enunciado arriba y cada paso debajo empezando por «=»
    filas = [] if len(lineas) == 1 else [enun + " &"]
    for k, (t, nota, c) in enumerate(lineas):
        if k == len(lineas) - 1:
            t = f"\\res{{{tex(P(final.b, final.e))}}}"
        filas.append((enun + " " if len(lineas) == 1 else "") + f"= {t} & {{\\scriptstyle\\color{{{c}}}\\text{{{nota}}}}}")
    sol = (r"{\renewcommand{\arraystretch}{1.3}$\begin{array}[t]{@{}l@{\quad}l@{}}" + r" \\ ".join(filas) + r"\end{array}$}")
    return f"${enun}$", sol, f"$\\res{{{tex(P(final.b, final.e))}}}$"


# ── Los 18 ejercicios ──
EJERCICIOS = {
    # Nivel 1: una propiedad
    1: ("una", M(P(2, 3), "·", P(2, 4))),
    2: ("una", M(P(5, 6), ":", P(5, 2))),
    3: ("una", G(P(3, 2), 4)),
    4: ("una", M(P(2, 3), "·", P(5, 3))),
    5: ("una", M(P(12, 4), ":", P(3, 4))),
    6: ("una", M(P(9, 4), ":", P(9, 4))),
    # Nivel 2: tres potencias o un paréntesis
    7: ("tres-o-parentesis", M(P(3, 2), "·", P(3, 4), "·", P(3, 1))),
    8: ("tres-o-parentesis", M(P(2, 4), "·", P(3, 4), "·", P(5, 4))),
    9: ("tres-o-parentesis", M(G(P(5, 3), 2), "·", P(5, 4))),
    10: ("tres-o-parentesis", M(G(M(P(10, 6), ":", P(5, 6))), "·", P(2, 3))),
    11: ("tres-o-parentesis", M(P(4, 7), ":", G(P(4, 2), 3))),
    12: ("tres-o-parentesis", G(M(P(6, 2), "·", P(6, 3)), 2)),
    # Nivel 3: paréntesis y corchetes
    13: ("corchetes", M(G(M(G(P(4, 3), 2), "·", P(3, 6)), 1, "["), ":", P(6, 6))),
    14: ("corchetes", G(M(P(3, 7), ":", G(P(3, 2), 3)), 4, "[")),
    15: ("corchetes", G(M(G(P(2, 2), 3), "·", P(5, 6)), 2, "[")),
    16: ("corchetes", M(G(M(P(6, 4), "·", G(P(6, 2), 3)), 1, "["), ":", G(P(6, 3), 2))),
    17: ("corchetes", M(G(M(G(P(10, 3), 4), ":", P(10, 5)), 1, "["), "·", P(10, 1))),
    18: ("corchetes", G(M(G(M(P(2, 5), ":", P(2, 3)), 3), "·", P(2, 4)), 2, "[")),
}


# ---------------------------------------------------------------------------
# Recetas para el generador de exámenes: los mismos esquemas con otras bases y exponentes
# ---------------------------------------------------------------------------
def nivel1(r):
    b, e1, e2 = r.randrange(2, 11), r.randrange(2, 9), r.randrange(1, 7)
    x, y = r.choice([2, 3, 4, 5]), r.choice([2, 3, 5])
    return ("una", r.choice([M(P(b, e1), "·", P(b, e2)), M(P(b, e1 + e2), ":", P(b, e2)), G(P(b, e1), e2 + 1),
                              M(P(x, e1), "·", P(y, e1)), M(P(x * y, e1), ":", P(y, e1)),   # mismo exponente
                              M(P(b, e1), ":", P(b, e1))]))


def nivel2(r):
    b = r.randrange(2, 11)
    e = [r.randrange(1, 7) for _ in range(3)]
    return ("tres-o-parentesis", r.choice([
        M(P(b, e[0]), "·", P(b, e[1]), "·", P(b, e[2])),
        M(P(b, e[0] + e[1] + e[2] + 1), ":", P(b, e[1]), ":", P(b, e[2])),
        M(G(P(b, e[0]), e[1] + 1), "·", P(b, e[2])),
        M(G(M(P(b, e[0] + e[1]), ":", P(b, e[1]))), "·", P(b, e[2])),
        M(P(b, e[0] * (e[1] + 1) + e[2]), ":", G(P(b, e[0]), e[1] + 1)),
        G(M(P(b, e[0]), "·", P(b, e[1])), e[2] + 1),
        M(P(2, e[0] + 1), "·", P(3, e[0] + 1), "·", P(5, e[0] + 1)),            # mismo exponente con tres bases
        M(G(M(P(b * 2, e[0] + 1), ":", P(b, e[0] + 1))), "·", P(2, e[1])),    # mismo exponente y misma base
    ]))


def nivel3(r):
    b = r.randrange(2, 11)
    a, c, d = r.randrange(2, 5), r.randrange(2, 4), r.randrange(1, 5)
    return ("corchetes", r.choice([
        M(G(M(G(P(b, a), c), "·", P(b, d)), 1, "["), ":", P(b, r.randrange(1, a * c + d))),
        G(M(P(b, a * c + d), ":", G(P(b, a), c)), r.randrange(2, 5), "["),
        M(G(G(M(P(b, a), "·", P(b, d)), c), 1, "["), ":", P(b, r.randrange(1, (a + d) * c))),
        G(M(G(M(P(b, a + d), ":", P(b, d)), c), "·", P(b, d)), 2, "["),
        # mismo exponente: [(x^a)^c · y^(a·c)] : z^(a·c), con z divisor de x·y
        M(G(M(G(P(x := r.choice([2, 3, 4]), a), c), "·", P(y := r.choice([3, 5, 6]), a * c)), 1, "["), ":",
          P(r.choice([k for k in (2, 3, 4, 5, 6) if (x * y) % k == 0 and k != x * y]), a * c)),
        G(M(G(P(2, a), c), "·", P(5, a * c)), r.randrange(2, 4), "["),
    ]))


RECETAS = [
    {"id": "una-propiedad", "nivel": 1, "ejemplos": [1, 2, 3, 4, 5, 6], "descripcion": "Una propiedad", "crear": nivel1},
    {"id": "tres-potencias-o-parentesis", "nivel": 2, "ejemplos": [7, 8, 9, 10, 11, 12],
     "descripcion": "Tres potencias o un paréntesis", "crear": nivel2},
    {"id": "parentesis-y-corchetes", "nivel": 3, "ejemplos": [13, 14, 15, 16, 17, 18],
     "descripcion": "Paréntesis y corchetes", "crear": nivel3},
]


def valido(receta, item, lineas=None, resultado=None):
    try:
        _, final = resolver(item[1])
    except AssertionError:
        return False
    return final.e <= 40


def ejercicio(receta, item):
    if not valido(receta, item):
        return None
    enunciado, sol, resumen = solucion(*item)
    return {"enunciado": enunciado, "solucion": sol, "resumen": resumen}


FICHA_APROBADA = {i: e for i, e in EJERCICIOS.items()}
