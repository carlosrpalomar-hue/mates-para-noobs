"""Ejercicios de la ficha aritmetica-19 · Proporcionalidad inversa (1º y 2º ESO).

Nueva Nº 99 (13-12-2026), con el mismo modelo que la Nº 98 (directa):
- Nivel 1 · tabla: completar una tabla de proporcionalidad inversa (huecos arriba y abajo) y dar la constante k,
  que es el producto de cada pareja.
- Nivel 2 · unidad: problemas sencillos por reducción a la unidad: primero lo que corresponde a 1 (se multiplica)
  y después se divide.
- Nivel 3 · problema: regla de tres inversa más difícil: la x a la izquierda o un paso más
  (recetas/regla_de_tres_inversa.py, motor de la primera versión de esta ficha).
"""
from fractions import Fraction as F

from recetas import regla_de_tres_inversa as R3
from recetas.proporcionalidad_directa import AZUL, GRIS, arr, col, d, nota, tabla

MOTOR = None

FICHA = {
    "id": "aritmetica-19",
    "titulo": "Proporcionalidad inversa",
    "curso": "1º/2º ESO",
    "bloque": "Aritmética y Números",
    "instruccion": "Resuelve",
}


# ── Nivel 1: completa la tabla y halla la constante ──
def constante(xs, ys):
    i = next(j for j, (x, y) in enumerate(zip(xs, ys)) if x is not None and y is not None)
    return i, F(xs[i]) * ys[i]


def sol_tabla(nombres, xs, ys):
    i, k = constante(xs, ys)
    filas = [f"k = {d(xs[i])} \\cdot {d(ys[i])} = \\res{{{d(k)}}} & {nota(AZUL, 'la constante: arriba por abajo')}"]
    faltan = []
    for x, y in zip(xs, ys):
        if y is None:
            v = k / x
            filas.append(f"{col(AZUL, d(k))} : {d(x)} = \\res{{{d(v)}}} & {nota(GRIS, 'k entre el de arriba')}")
            faltan.append(v)
        elif x is None:
            v = k / y
            filas.append(f"{col(AZUL, d(k))} : {d(y)} = \\res{{{d(v)}}} & {nota(GRIS, 'k entre el de abajo')}")
            faltan.append(v)
    resumen = f"$k = \\res{{{d(k)}}}$; " + ", ".join(f"$\\res{{{d(v)}}}$" for v in faltan)
    return arr(filas), resumen, k, faltan


# ── Nivel 2: reducción a la unidad (inversa) ──
# (enunciado con {a} {b} {c}, lo que es «1», plural de la magnitud de arriba, unidad del resultado, euros, a fijo)
UNIDAD = {
    "obreros": ("Cuatro obreros construyen un muro en {b} días. ¿Cuántos días tardarían {c} obreros?",
                "1 obrero", "obreros", "días", False, 4),
    "grifos": ("Con {a} grifos iguales, un depósito se llena en {b} horas. ¿Cuántas horas tarda en llenarse con {c} grifos?",
               "1 grifo", "grifos", "h", False, None),
    "pintores": ("Tres pintores tardan {b} días en pintar un colegio. ¿Cuántos días tardarían {c} pintores?",
                 "1 pintor", "pintores", "días", False, 3),
    "vacas": ("El pienso de una granja alcanza para {a} vacas durante {b} días. ¿Para cuántos días alcanza si hay {c} vacas?",
              "1 vaca", "vacas", "días", False, None),
    "regalo": ("Seis amigos pagan {b}~€ cada uno por un regalo. Si fueran {c} amigos, ¿cuánto pagaría cada uno?",
               "1 amigo", "amigos", "€", True, 6),
    "bizcocho": ("Un bizcocho se parte en {a} trozos iguales de {b}~g. ¿Cuánto pesaría cada trozo si se partiera en {c} trozos?",
                 "1 trozo", "trozos", "g", False, None),
}


def calc_unidad(p, a, b, c):
    uno = F(a) * b
    return uno, uno / c


def enunciado_unidad(p, a, b, c):
    t = UNIDAD[p]
    assert t[5] in (None, a)
    return t[0].format(a=d(a), b=d(b, t[4]), c=d(c))


def sol_unidad(p, a, b, c):
    _, uno_txt, plural, u, eur, _ = UNIDAD[p]
    uno, res = calc_unidad(p, a, b, c)
    filas = [f"\\text{{{uno_txt}:}}\\ {d(a)} \\cdot {d(b, eur)} = {col(AZUL, d(uno, eur))}\\,\\text{{{u}}} & "
             f"{nota(AZUL, 'primero, 1: se multiplica')}",
             f"\\text{{{d(c)} {plural}:}}\\ {col(AZUL, d(uno, eur))} : {d(c)} = \\res{{{d(res, eur)}}}\\,\\text{{{u}}} & "
             f"{nota(GRIS, 'después, se divide')}"]
    return arr(filas), f"$\\res{{{d(res, eur)}}}\\,\\text{{{u}}}$"


def solucion(tipo, *dato):
    if tipo == "tabla":
        nombres, xs, ys = dato
        sol, res, _, _ = sol_tabla(nombres, xs, ys)
        return tabla(nombres, xs, ys), sol, res
    if tipo == "unidad":
        sol, res = sol_unidad(*dato)
        return enunciado_unidad(*dato), sol, res
    if tipo == "problema":
        return R3.solucion("problema", *dato)
    raise ValueError(tipo)


OBR, GRI, PER, VEL, AMI, LIB = (("Obreros", "Días"), ("Grifos", "Horas"), ("Personas", "Días"),
                                ("Velocidad (km/h)", "Tiempo (h)"), ("Amigos", "Euros cada uno"), ("Libros por caja", "Cajas"))
EJERCICIOS = {
    # Nivel 1: completa la tabla y halla la constante
    1: ("tabla", OBR, (1, 2, None, 8), (24, None, 6, None)),
    2: ("tabla", GRI, (2, 3, None, 9), (18, None, 6, None)),
    3: ("tabla", PER, (3, 4, None, 12), (20, None, 10, None)),
    4: ("tabla", VEL, (40, 60, None, 120), (6, None, 3, None)),
    5: ("tabla", AMI, (2, None, 5, None), (30, 20, None, 10)),
    6: ("tabla", LIB, (None, 10, 15, None), (18, None, 6, 3)),
    # Nivel 2: problemas sencillos (reducción a la unidad)
    7: ("unidad", "obreros", 4, 9, 6),
    8: ("unidad", "grifos", 2, 12, 3),
    9: ("unidad", "pintores", 3, 12, 4),
    10: ("unidad", "vacas", 20, 30, 24),
    11: ("unidad", "regalo", 6, 10, 4),
    12: ("unidad", "bizcocho", 8, 60, 12),
    # Nivel 3: regla de tres inversa, más difíciles
    13: ("problema", "caudal", 15, 20, 12),
    14: ("problema", "cajas", 24, 10, 20),
    15: ("problema", "ciclista", 18, 5, 6),
    16: ("problema", "se-van", 5, 6, 2),
    17: ("problema", "excursion", 8, 15, 4),
    18: ("problema", "tren", 80, 3, 120),
}


# ---------------------------------------------------------------------------
# Recetas para el generador de exámenes
# ---------------------------------------------------------------------------
PARES = [OBR, GRI, PER, VEL, AMI, LIB, ("Vacas", "Días")]


def nivel1(r):
    k = r.choice([12, 18, 24, 30, 36, 40, 48, 60, 72, 90, 120])
    divs = [n for n in range(1, k + 1) if k % n == 0 and n <= 30]
    xs = sorted(r.sample(divs, 4))
    ys = [k // x for x in xs]
    xs, ys = list(xs), list(ys)
    completa = r.randrange(3)
    for j in range(4):
        if j == completa:
            continue
        if r.random() < 0.35:
            xs[j] = None
        else:
            ys[j] = None
    return ("tabla", r.choice(PARES), tuple(xs), tuple(ys))


def nivel2(r):
    p = r.choice(list(UNIDAD))
    a = UNIDAD[p][5] or {"vacas": r.randrange(10, 65, 5), "bizcocho": r.choice([6, 8, 10, 12])}.get(p, r.randrange(2, 7))
    b = {"bizcocho": r.choice(range(20, 101, 10)), "regalo": r.randrange(5, 31)}.get(p, r.randrange(2, 31))
    c = r.randrange(2, 13) if p != "vacas" else r.randrange(10, 65, 5)
    return ("unidad", p, a, b, c)


def nivel3(r):
    return R3.problema(r, 3)


RECETAS = [
    {"id": "tabla-inversa-y-constante", "nivel": 1, "ejemplos": [1, 2, 3, 4, 5, 6],
     "descripcion": "Completa la tabla de proporcionalidad inversa y halla la constante", "crear": nivel1},
    {"id": "problemas-sencillos-inversa", "nivel": 2, "ejemplos": [7, 8, 9, 10, 11, 12],
     "descripcion": "Problemas sencillos de proporcionalidad inversa (reducción a la unidad)", "crear": nivel2},
    {"id": "regla-de-tres-inversa", "nivel": 3, "ejemplos": [13, 14, 15, 16, 17, 18],
     "descripcion": "Regla de tres inversa: la x a la izquierda o un paso más", "crear": nivel3},
]


def valido(receta, item, lineas=None, resultado=None):
    tipo = item[0]
    try:
        if tipo == "tabla":
            _, nombres, xs, ys = item
            _, _, k, faltan = sol_tabla(nombres, xs, ys)
            return len(faltan) >= 3 and all(v.denominator == 1 and v > 0 for v in faltan)
        if tipo == "unidad":
            _, p, a, b, c = item
            uno, res = calc_unidad(p, a, b, c)
            d(res, True)
            if c == a or res <= 1:
                return False
            if UNIDAD[p][3] in ("días", "h"):
                return (2 * res).denominator == 1
            return res.denominator == 1 or UNIDAD[p][4]
        return R3.valido(None, item)
    except (ValueError, StopIteration, ZeroDivisionError):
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
