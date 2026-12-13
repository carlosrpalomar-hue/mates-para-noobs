"""Ejercicios de la ficha aritmetica-18 · Proporcionalidad directa (1º y 2º ESO).

Nueva Nº 98 (13-12-2026), con el modelo que pidió el usuario para directa e inversa:
- Nivel 1 · tabla: completar una tabla de proporcionalidad directa (huecos arriba y abajo) y dar la constante k.
- Nivel 2 · unidad: problemas sencillos por reducción a la unidad (recetas/proporcionalidad_directa.py).
- Nivel 3 · regla: problemas más difíciles con la regla de tres directa: la x arriba, escalas, cambio de unidades
  y un paso más (recetas/regla_de_tres_directa.py, motor de la primera versión de esta ficha).
"""
from fractions import Fraction as F

from recetas import proporcionalidad_directa as PD
from recetas import regla_de_tres_directa as R3
from recetas.proporcionalidad_directa import AZUL, GRIS, arr, col, d, nota, tabla

MOTOR = None

FICHA = {
    "id": "aritmetica-18",
    "titulo": "Proporcionalidad directa",
    "curso": "1º/2º ESO",
    "bloque": "Aritmética y Números",
    "instruccion": "Resuelve",
}


# ── Nivel 1: completa la tabla y halla la constante ──
def constante(xs, ys):
    """k = abajo : arriba con la primera pareja completa."""
    i = next(j for j, (x, y) in enumerate(zip(xs, ys)) if x is not None and y is not None)
    return i, F(ys[i]) / xs[i]


def sol_tabla(nombres, xs, ys):
    i, k = constante(xs, ys)
    filas = [f"k = {d(ys[i])} : {d(xs[i])} = \\res{{{d(k)}}} & {nota(AZUL, 'la constante: abajo entre arriba')}"]
    faltan = []
    for x, y in zip(xs, ys):
        if y is None:
            v = F(x) * k
            filas.append(f"{d(x)} \\cdot {col(AZUL, d(k))} = \\res{{{d(v)}}} & {nota(GRIS, 'abajo: arriba por k')}")
            faltan.append(v)
        elif x is None:
            v = F(y) / k
            filas.append(f"{d(y)} : {col(AZUL, d(k))} = \\res{{{d(v)}}} & {nota(GRIS, 'arriba: abajo entre k')}")
            faltan.append(v)
    resumen = f"$k = \\res{{{d(k)}}}$; " + ", ".join(f"$\\res{{{d(v)}}}$" for v in faltan)
    return arr(filas), resumen, k, faltan


def solucion(tipo, *dato):
    if tipo == "tabla":
        nombres, xs, ys = dato
        sol, res, _, _ = sol_tabla(nombres, xs, ys)
        return tabla(nombres, xs, ys), sol, res
    if tipo == "unidad":
        return PD.solucion("unidad", *dato)
    if tipo == "regla":
        return R3.solucion(*dato)
    raise ValueError(tipo)


CUA, BOL, HOR, PER, LIT, KIL, MET = (("Cuadernos", "Precio (€)"), ("Bolsas", "Caramelos"), ("Horas", "Kilómetros"),
                                     ("Personas", "Bocadillos"), ("Litros", "Kilómetros"), ("Kilos", "Precio (€)"),
                                     ("Metros de tela", "Precio (€)"))
EJERCICIOS = {
    # Nivel 1: completa la tabla y halla la constante
    1: ("tabla", CUA, (1, 2, None, 6), (3, None, 12, None)),
    2: ("tabla", BOL, (2, 3, None, 10), (24, None, 60, None)),
    3: ("tabla", HOR, (2, 4, None, 7), (180, None, 450, None)),
    4: ("tabla", LIT, (5, 8, None, 20), (80, None, 224, None)),
    5: ("tabla", PER, (2, 6, None, None), (5, None, 20, 30)),
    6: ("tabla", KIL, (2, None, 7, None), (3, 6, None, 15)),
    # Nivel 2: problemas sencillos (reducción a la unidad)
    7: ("unidad", "naranjas", 5, 10, 3),
    8: ("unidad", "coche", 2, 160, 5),
    9: ("unidad", "harina", 4, 600, 6),
    10: ("unidad", "cuadernos", 6, 9, 10),
    11: ("unidad", "grifo", 3, 24, 56),
    12: ("unidad", "entradas", 4, 26, 39),
    # Nivel 3: regla de tres directa, más difíciles
    13: ("regla", "mapa", 3, 12, 8),
    14: ("regla", "gasolina", 15, 375, 200),
    15: ("regla", "plano", 2, 3, 6),
    16: ("regla", "caracol", 5, 40, 1),
    17: ("regla", "libretas", 4, 10, 6),
    18: ("regla", "impresora", 3, 45, 600),
}


# ---------------------------------------------------------------------------
# Recetas para el generador de exámenes
# ---------------------------------------------------------------------------
PARES = [CUA, BOL, HOR, PER, LIT, KIL, MET, ("Entradas", "Precio (€)")]
K_TABLA = [F(n) for n in range(2, 16)] + [F(3, 2), F(5, 2), F(7, 2), F(15, 2), F(1, 2)]
NIVEL3 = ["gasolina", "grifo", "patatas", "mapa", "mapa-inverso", "plano", "caracol", "libretas", "impresora"]


def nivel1(r):
    k = r.choice(K_TABLA)
    xs = sorted(r.sample(range(1, 21), 4))
    ys = [x * k for x in xs]
    xs, ys = list(xs), list(ys)
    completa = r.randrange(2)          # la pareja entera: la primera o la segunda
    for j in range(4):
        if j == completa:
            continue
        if r.random() < 0.35:
            xs[j] = None
        else:
            ys[j] = None
    return ("tabla", r.choice(PARES), tuple(xs), tuple(ys))


def nivel2(r):
    return PD.nivel3(r)


def nivel3(r):
    return ("regla",) + R3.nuevo(r, r.choice(NIVEL3))


RECETAS = [
    {"id": "tabla-y-constante", "nivel": 1, "ejemplos": [1, 2, 3, 4, 5, 6],
     "descripcion": "Completa la tabla de proporcionalidad directa y halla la constante", "crear": nivel1},
    {"id": "problemas-sencillos", "nivel": 2, "ejemplos": [7, 8, 9, 10, 11, 12],
     "descripcion": "Problemas sencillos de proporcionalidad directa (reducción a la unidad)", "crear": nivel2},
    {"id": "regla-de-tres-directa", "nivel": 3, "ejemplos": [13, 14, 15, 16, 17, 18],
     "descripcion": "Regla de tres directa: escalas, cambio de unidades y un paso más", "crear": nivel3},
]


def valido(receta, item, lineas=None, resultado=None):
    tipo = item[0]
    try:
        if tipo == "tabla":
            _, nombres, xs, ys = item
            _, k, faltan = (lambda s: (s[0], s[2], s[3]))(sol_tabla(nombres, xs, ys))
            return k != 1 and all(v > 0 and v.denominator in (1, 2, 4, 5, 10) for v in faltan) and len(faltan) >= 3
        if tipo == "unidad":
            return PD.valido(None, item)
        return R3.valido(None, item[1:])
    except (ValueError, StopIteration):
        return False


def ejercicio(receta, item):
    if not valido(receta, item):
        return None
    try:
        enunciado, sol, resumen = solucion(*item)
    except ValueError:
        return None
    return {"enunciado": enunciado, "solucion": sol, "resumen": resumen}


FICHA_APROBADA = EJERCICIOS
