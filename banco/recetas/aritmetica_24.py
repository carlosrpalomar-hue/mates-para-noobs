"""Ejercicios de la ficha aritmetica-24 · Reducir a común denominador y comparar fracciones (1º ESO).

El común denominador es el m.c.m. de los denominadores. Cada fracción: m.c.m. : denominador = número
por el que se multiplica arriba y abajo (cada fracción en su color, con su nota). Con el mismo
denominador, es mayor la de mayor numerador. Un entero se escribe como fracción: 2 = 6/3.
"""
from fractions import Fraction
from math import lcm

from recetas.aritmetica_23 import fr, nota, PASO

MOTOR = None

FICHA = {
    "id": "aritmetica-24",
    "titulo": "Reducir a común denominador y comparar fracciones",
    "curso": "1º ESO",
    "bloque": "Aritmética y Números",
    "instruccion": "Resuelve",
}

EJERCICIOS = {
    # Nivel 1: comparar con el mismo denominador; reducir cuando un denominador es múltiplo del otro
    1: ("compara", ((5, 9), (7, 9))),
    2: ("compara", ((11, 12), (7, 12))),
    3: ("reduce", ((1, 2), (3, 4))),
    4: ("reduce", ((2, 3), (5, 6))),
    5: ("reduce", ((3, 5), (7, 10))),
    6: ("reduce", ((1, 4), (5, 8))),
    # Nivel 2: reducir con el m.c.m. (dos o tres fracciones) y comparar
    7: ("reduce", ((2, 3), (3, 4))),
    8: ("reduce", ((1, 4), (5, 6))),
    9: ("reduce", ((1, 2), (2, 3), (5, 6))),
    10: ("compara", ((3, 4), (5, 6))),
    11: ("compara", ((2, 5), (1, 2))),
    12: ("compara", ((2, 3), (3, 5))),
    # Nivel 3: ordenar de menor a mayor (alguna mayor que 1) y comparar con un entero
    13: ("ordena", ((5, 6), (3, 4), (2, 3))),
    14: ("ordena", ((7, 4), (3, 2), (5, 3))),
    15: ("ordena", ((1, 2), (3, 8), (3, 4), (5, 6))),
    16: ("compara", ((7, 3), (2, 1))),
    17: ("compara", ((3, 1), (11, 4))),
    18: ("ordena", ((4, 3), (1, 1), (5, 6))),
}


def ftex(a, b):
    """Una fracción, o el entero si el denominador es 1."""
    return str(a) if b == 1 else fr(a, b)


def tabla(filas):
    return (r"{\renewcommand{\arraystretch}{1.7}$\begin{array}[t]{@{}l@{\quad}l@{}}" + r" \\[2pt] ".join(filas)
            + r"\end{array}$}")


def flechas(a, b, m):
    """a/b = (a·k)/m dibujado con flechas: abajo, m : b = k (azul, de m hacia b); arriba, a · k (verde, de a hacia a·k).
    Sin TikZ: un array con \\xleftarrow y \\xrightarrow, así sirve también en el «En un vistazo»."""
    k = m // b
    medio = (r"\mathrel{{\renewcommand{\arraystretch}{0.62}\begin{array}{@{}c@{}}"
             f"{{\\color{{mpnGreen}}\\xrightarrow{{\\;\\cdot {k}\\;}}}} \\\\ = \\\\ "
             f"{{\\color{{mpnBlue}}\\xleftarrow{{\\;: {b}\\;}}}}"
             r"\end{array}}}")
    derecha = fr(f"{{\\color{{mpnGreen}}{a * k}}}", f"{{\\color{{mpnBlue}}{m}}}")
    return f"{fr(a, b)} {medio} {derecha}"


def reducir(fs, marcar=False):
    """Filas: el m.c.m. y cada fracción transformada (un color por fracción). Devuelve (filas, m, nuevas).
    marcar: la fracción nueva va destacada como resultado."""
    dens = [b for _, b in fs]
    m = lcm(*dens)
    lista = ", ".join(str(b) for b in dens if b != 1)
    filas = []
    if len([b for b in dens if b != 1]) > 1:
        filas.append(f"\\text{{m.c.m.}}({lista}) = {m} & {nota('mpnMuted', 'común denominador')}")
    else:
        filas.append(f"\\text{{denominador común}} = {m} & ")
    nuevas = []
    for i, (a, b) in enumerate(fs):
        c, k = PASO[i % 4], m // b
        nuevas.append((a * k, m))
        nf = f"\\res{{{fr(a * k, m)}}}" if marcar else fr(a * k, m)
        # Método con flechas: abajo, el m.c.m. dividido entre el denominador (azul);
        # arriba, ese número multiplica al numerador (verde).
        if k == 1 and b != 1:
            filas.append(f"{fr(a, b)} = {nf} & {nota('mpnMuted', 'ya tiene el denominador')}")
        else:
            pre = f"{a} = " if b == 1 else ""
            filas.append(f"{pre}{flechas(a, b, m)}" + (f" \\to {nf} & " if marcar else " & "))
    return filas, m, nuevas


def col_n(x):
    return f"{{\\color{{mpnRed}}{x}}}"


def signo(x, y):
    return "<" if x < y else (">" if x > y else "=")


def solucion(tipo, fs):
    if tipo == "reduce":
        filas, m, nuevas = reducir(fs, marcar=True)
        res =", ".join(f"$\\res{{{fr(a, b)}}}$" for a, b in nuevas)
        enun = "Reduce a común denominador: $" + ", ".join(ftex(a, b) for a, b in fs) + "$"
        return enun, tabla(filas), res
    if tipo == "compara":
        (a, b), (c, d) = fs
        s = signo(Fraction(a, b), Fraction(c, d))
        final = f"{ftex(a, b)} {s} {ftex(c, d)}"
        enun = f"Compara: ${ftex(a, b)}$ y ${ftex(c, d)}$"
        if b == d:
            filas = [f"{col_n(a)} {s} {col_n(c)} & {nota('mpnRed', 'mismo denominador: miramos los numeradores')}",
                     f"\\res{{{final}}} & "]
        else:
            filas, m, ((x, _), (y, _)) = reducir(fs)
            filas.append(f"{fr(x, m)} {s} {fr(y, m)} \\to \\res{{{final}}} & {nota('mpnMuted', f'{x} {s} {y}')}")
        return enun, tabla(filas), f"$\\res{{{final}}}$"
    if tipo == "ordena":
        filas, m, nuevas = reducir(fs)
        orden = sorted(range(len(fs)), key=lambda i: nuevas[i][0])
        final = " < ".join(ftex(*fs[i]) for i in orden)
        numeradores = " < ".join(str(nuevas[i][0]) for i in orden)
        filas.append(f"\\res{{{final}}} & " + nota("mpnMuted", f"numeradores: {numeradores}"))
        enun = "Ordena de menor a mayor: $" + ", ".join(ftex(a, b) for a, b in fs) + "$"
        return enun, tabla(filas), f"$\\res{{{final}}}$"
    raise ValueError(tipo)


# ---------------------------------------------------------------------------
# Recetas para el generador de exámenes
# ---------------------------------------------------------------------------
def _fraccion(r, dens, propia=True):
    from math import gcd
    while True:
        b = r.choice(dens)
        a = r.randint(1, b - 1) if propia else r.randint(b + 1, 2 * b + 2)
        if gcd(a, b) == 1:
            return (a, b)


PAREJAS = [(2, 4), (2, 6), (3, 6), (2, 8), (4, 8), (5, 10), (3, 9), (4, 12), (6, 12), (3, 12)]


def nivel1(r):
    if r.random() < 0.4:
        b = r.randint(5, 12)
        a, c = r.sample(range(1, b), 2)
        return ("compara", ((a, b), (c, b)))
    b1, b2 = r.choice(PAREJAS)
    return ("reduce", (_fraccion(r, [b1]), _fraccion(r, [b2])))


def nivel2(r):
    tipo = r.choice(["reduce", "reduce3", "compara"])
    dens = [2, 3, 4, 5, 6]
    if tipo == "reduce3":
        b = r.sample([2, 3, 4, 6], 3)
        return ("reduce", tuple(_fraccion(r, [x]) for x in b))
    b1, b2 = r.sample(dens, 2)
    return ("reduce" if tipo == "reduce" else "compara", (_fraccion(r, [b1]), _fraccion(r, [b2])))


def nivel3(r):
    tipo = r.choice(["ordena", "ordena", "entero"])
    if tipo == "entero":
        b = r.choice([2, 3, 4, 5])
        n = r.randint(1, 3)
        a = n * b + r.choice([-1, 1])
        par = [(a, b), (n, 1)]
        r.shuffle(par)
        return ("compara", tuple(par))
    k = r.choice([3, 3, 4])
    b = r.sample([2, 3, 4, 6, 8], k)
    fs = [_fraccion(r, [x], propia=r.random() < 0.7) for x in b]
    return ("ordena", tuple(fs))


RECETAS = [
    {"id": "comparar-y-reducir-facil", "nivel": 1, "ejemplos": [1, 2, 3, 4, 5, 6],
     "descripcion": "Comparar con el mismo denominador; reducir cuando un denominador es múltiplo del otro", "crear": nivel1},
    {"id": "reducir-y-comparar", "nivel": 2, "ejemplos": [7, 8, 9, 10, 11, 12],
     "descripcion": "Reducir a común denominador con el m.c.m. y comparar", "crear": nivel2},
    {"id": "ordenar-fracciones", "nivel": 3, "ejemplos": [13, 14, 15, 16, 17, 18],
     "descripcion": "Ordenar fracciones y compararlas con un entero", "crear": nivel3},
]


def valido(receta, item, lineas=None, resultado=None):
    tipo, fs = item
    vals = [Fraction(a, b) for a, b in fs]
    if len(set(vals)) != len(vals):
        return False
    m = lcm(*[b for _, b in fs])
    return m <= 12 if tipo == "reduce" else m <= 24


def ejercicio(receta, item):
    if not valido(receta, item):
        return None
    e, sol, res = solucion(*item)
    return {"enunciado": e, "solucion": sol, "resumen": res}


FICHA_APROBADA = EJERCICIOS
