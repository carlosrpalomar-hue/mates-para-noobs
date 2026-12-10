"""Ejercicios de la ficha aritmetica-21 · Calcular porcentajes (1º ESO).

- expresa: un porcentaje en fracción y en decimal (ya no está en la ficha; queda en el repaso).
- cabeza: porcentajes fáciles de cabeza (50 %, 25 %, 10 %, 20 %, 75 %, 5 %) a partir de la mitad, la cuarta parte o
  dividir entre 10.
- cantidad: el p % de N = p · N : 100.
- total: p % de .... = v; la cantidad es v · 100 : p.
- que: ....% de N = v; el porcentaje es v · 100 : N.
(expresa y cabeza ya no salen en la ficha: quedan en el repaso.)
"""
from fractions import Fraction as F

from recetas.aritmetica_17 import arr, col, d
from recetas.aritmetica_17 import nota as _nota


def nota(c, t):
    """Nota al lado; el % se escapa para LaTeX."""
    return _nota(c, t.replace("%", r"\%"))

MOTOR = None

FICHA = {
    "id": "aritmetica-21",
    "titulo": "Calcular porcentajes",
    "curso": "1º ESO",
    "bloque": "Aritmética y Números",
    "instruccion": "Calcula",
}

AZUL, VERDE, GRIS, AMBAR = "mpnBlue", "mpnGreen", "mpnMuted", "mpnAmberText"
PC = r"\%"


# ── Nivel 1: porcentaje, fracción y decimal ──
def sol_expresa(sentido, v):
    """sentido "pd": v es el porcentaje; "dp": v es el decimal."""
    if sentido == "pd":
        p = F(v)
        dec = p / 100
        enun = f"{d(p)}{PC}"
        sol = [f"{enun} = \\dfrac{{{col(AZUL, d(p))}}}{{100}} = \\res{{{d(dec)}}} & {nota(AZUL, d(p) + ' de cada 100')}"]
        return enun, arr(sol), f"\\dfrac{{{d(p)}}}{{100}} = \\res{{{d(dec)}}}"
    dec = F(v)
    p = dec * 100
    enun = d(dec)
    sol = [f"{enun} = \\dfrac{{{col(AZUL, d(p))}}}{{100}} = \\res{{{d(p)}}}{PC} & {nota(AZUL, 'por 100: la coma, dos lugares a la derecha')}"]
    return enun, arr(sol), f"\\res{{{d(p)}}}{PC}"


# ── Nivel 2: de cabeza ──
CABEZA = {
    50: ("la mitad", lambda n: [(f"{d(n)} : 2", F(n) / 2)]),
    25: ("la cuarta parte", lambda n: [(f"{d(n)} : 4", F(n) / 4)]),
    10: ("entre 10", lambda n: [(f"{d(n)} : 10", F(n) / 10)]),
    20: ("el 10 %, por 2", lambda n: [(f"{d(n)} : 10", F(n) / 10), (f"{d(F(n) / 10)} \\cdot 2", F(n) / 5)]),
    75: ("la cuarta parte, por 3", lambda n: [(f"{d(n)} : 4", F(n) / 4), (f"{d(F(n) / 4)} \\cdot 3", F(n) * 3 / 4)]),
    5: ("la mitad del 10 %", lambda n: [(f"{d(n)} : 10", F(n) / 10), (f"{d(F(n) / 10)} : 2", F(n) / 20)]),
}
SUB = {20: 10, 75: 25, 5: 10}   # el porcentaje del primer paso


def sol_cabeza(p, n):
    pista, pasos = CABEZA[p]
    ps = pasos(n)
    enun = f"{p}{PC} \\text{{ de }} {d(n)}"
    if len(ps) == 1:
        (op, v), = ps
        return enun, arr([f"{enun} = {op} = \\res{{{d(v)}}} & {nota(AZUL, 'el ' + str(p) + ' % es ' + pista)}"]), f"\\res{{{d(ps[-1][1])}}}"
    (op1, v1), (op2, v2) = ps
    filas = [f"{SUB[p]}{PC} \\text{{ de }} {d(n)} = {op1} = {col(AZUL, d(v1))} & {nota(AZUL, 'primero, el ' + str(SUB[p]) + ' %')}",
             f"{enun} = {op2.replace(d(v1), col(AZUL, d(v1)), 1)} = \\res{{{d(v2)}}} & {nota(GRIS, 'el ' + str(p) + ' % es ' + pista)}"]
    return enun, arr(filas), f"\\res{{{d(v2)}}}"


# ── Nivel 3: el p % de N ──
def sol_cantidad(p, n):
    enun = f"{d(p)}{PC} \\text{{ de }} {d(n)}"
    prod = F(p) * n
    v = prod / 100
    filas = [f"{enun} = \\dfrac{{{col(AZUL, d(p))} \\cdot {col(AZUL, d(n))}}}{{{col(VERDE, '100')}}} = \\dfrac{{{d(prod)}}}{{100}} = \\res{{{d(v)}}} & "
             f"{nota(GRIS, 'por el porcentaje y entre 100')}"]
    return enun, arr(filas), f"\\res{{{d(v)}}}"


HUECO = r"\ldots\ldots"


# ── Nivel 2: p % de .... = v (falta la cantidad) ──
def sol_total(p, v):
    enun = f"{d(p)}{PC} \\text{{ de }} {HUECO} = {d(v)}"
    prod = F(v) * 100
    x = prod / p
    filas = [f"\\dfrac{{{col(AZUL, d(v))} \\cdot 100}}{{{col(VERDE, d(p))}}} = \\dfrac{{{d(prod)}}}{{{d(p)}}} = \\res{{{d(x)}}} & "
             f"{nota(GRIS, 'el resultado por 100, entre el porcentaje')}"]
    return enun, arr(filas), f"\\res{{{d(x)}}}"


# ── Nivel 3: ....% de N = v (falta el porcentaje) ──
def sol_que(parte, total):
    enun = f"{HUECO}{PC} \\text{{ de }} {d(total)} = {d(parte)}"
    prod = F(parte) * 100
    v = prod / total
    filas = [f"\\dfrac{{{col(AZUL, d(parte))} \\cdot 100}}{{{col(VERDE, d(total))}}} = \\dfrac{{{d(prod)}}}{{{d(total)}}} = \\res{{{d(v)}}}{PC} & "
             f"{nota(GRIS, 'el resultado por 100, entre la cantidad')}"]
    return enun, arr(filas), f"\\res{{{d(v)}}}{PC}"


def solucion(tipo, a, b):
    enun, sol, res = {"expresa": sol_expresa, "cabeza": sol_cabeza, "cantidad": sol_cantidad, "total": sol_total, "que": sol_que}[tipo](a, b)
    return f"${enun}$", sol, f"${res}$"


EJERCICIOS = {
    # Nivel 1: el porcentaje de una cantidad
    1: ("cantidad", 15, 80),
    2: ("cantidad", 35, 60),
    3: ("cantidad", 12, 250),
    4: ("cantidad", 8, 75),
    5: ("cantidad", 45, 120),
    6: ("cantidad", 18, 35),
    # Nivel 2: falta la cantidad
    7: ("total", 15, 30),
    8: ("total", 25, 12),
    9: ("total", 40, 18),
    10: ("total", 8, 6),
    11: ("total", 60, 42),
    12: ("total", 35, 14),
    # Nivel 3: falta el porcentaje
    13: ("que", 20, 100),
    14: ("que", 12, 48),
    15: ("que", 18, 60),
    16: ("que", 7, 20),
    17: ("que", 54, 120),
    18: ("que", 9, 12),
}


# ---------------------------------------------------------------------------
# Recetas para el generador de exámenes
# ---------------------------------------------------------------------------
def nivel_cabeza(r):
    p = r.choice(list(CABEZA))
    paso = {50: 2, 25: 4, 10: 10, 20: 10, 75: 4, 5: 20}[p]
    return ("cabeza", p, paso * r.randrange(2, 41))


def nivel_que(r):
    total = r.choice([4, 5, 8, 10, 12, 16, 20, 24, 25, 30, 32, 40, 48, 50, 60, 75, 80, 120, 150, 200, 250])
    p = r.choice([5, 10, 15, 20, 25, 30, 35, 40, 45, 50, 60, 70, 75, 80, 90])
    return ("que", total * p // 100, total)


def nivel_total(r):
    p = r.choice([2, 4, 5, 8, 10, 12, 15, 20, 25, 30, 35, 40, 45, 50, 60, 75, 80])
    x = r.choice([n for n in range(10, 501, 5) if p * n % 100 == 0])
    return ("total", p, p * x // 100)


def nivel_cantidad(r):
    return ("cantidad", r.choice([2, 3, 4, 6, 8, 12, 15, 16, 18, 30, 35, 40, 45, 60, 65, 80, 85, 90]), r.randrange(10, 501, 5))


RECETAS = [
    {"id": "porcentaje-de-una-cantidad", "nivel": 1, "ejemplos": [1, 2, 3, 4, 5, 6],
     "descripcion": "El porcentaje de una cantidad", "crear": nivel_cantidad},
    {"id": "cantidad-a-partir-del-porcentaje", "nivel": 2, "ejemplos": [7, 8, 9, 10, 11, 12],
     "descripcion": "Calcular la cantidad conociendo el porcentaje y el resultado", "crear": nivel_total},
    {"id": "que-porcentaje-es", "nivel": 3, "ejemplos": [13, 14, 15, 16, 17, 18],
     "descripcion": "Calcular el porcentaje conociendo la cantidad y el resultado", "crear": nivel_que},
]


def valido(receta, item, lineas=None, resultado=None):
    if item[0] == "que" and not 0 < item[1] < item[2]:
        return False
    try:
        solucion(*item)
    except ValueError:
        return False
    return True


def ejercicio(receta, item):
    if not valido(receta, item):
        return None
    e, sol, res = solucion(*item)
    return {"enunciado": e, "solucion": sol, "resumen": res}


FICHA_APROBADA = EJERCICIOS
