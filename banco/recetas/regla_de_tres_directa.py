"""Regla de tres directa: el motor de la primera versión de la ficha Nº 98 (aritmetica-18, aprobada el 10-12-2026).

El 13-12-2026 la Nº 98 pasó a ser «Proporcionalidad directa» (tablas, reducción a la unidad y regla de tres) y
usa estas plantillas para su nivel 3.

Cada problema sale de una plantilla con tres datos: «a ua → b ub» y «c ua → x» (o «x → c ub» si se busca lo de la
izquierda). El esquema se escribe en dos filas; los dos números en diagonal (que se multiplican) van en azul y el
que divide, en verde. Algunas plantillas tienen un paso antes (pasar unidades) o después (lo que sobra, la hora).
"""
from fractions import Fraction as F

from recetas.aritmetica_17 import arr, col, d, nota

MOTOR = None

FICHA = {
    "id": "regla-de-tres-directa-base",
    "titulo": "Regla de tres directa",
    "curso": "1º ESO",
    "bloque": "Aritmética y Números",
    "instruccion": "Resuelve",
}

AZUL, VERDE, GRIS, AMBAR = "mpnBlue", "mpnGreen", "mpnMuted", "mpnAmberText"


def T(texto, ua, ub, nota_, gen, buscar="abajo", extra=None):
    return {"texto": texto, "ua": ua, "ub": ub, "nota": nota_, "gen": gen, "buscar": buscar, "extra": extra}


# ── Pasos extra ──
def extra_caracol(a, b, c, x):
    """c viene en horas: antes se pasa a minutos; el resultado (cm) se pasa a metros."""
    return ([f"{d(c)}\\,\\text{{h}} = {d(c * 60)}\\,\\text{{min}} & {nota(AMBAR, 'primero, todo en minutos')}"],
            c * 60, [f"{d(x)}\\,\\text{{cm}} = \\res{{{d(x / 100)}}}\\,\\text{{m}} & {nota(AMBAR, '100 cm son 1 m')}"],
            d(x / 100), "m")


def extra_sobra(a, b, c, x, tiene=50):
    return ([], c, [f"\\text{{le sobra:}}\\ {tiene} - {d(x, True)} = \\res{{{d(tiene - x, True)}}}\\,\\text{{€}} & "
                    f"{nota(AMBAR, 'lo que tenía menos lo que gasta')}"], d(tiene - x, True), "€")


def extra_hora(a, b, c, x):
    h, m = 10 + int(x) // 60, int(x) % 60
    hora = f"{h}{{:}}{m:02d}"
    return ([], c, [f"\\text{{10:00 + {d(x)} min}} = \\res{{{hora}}}\\,\\text{{h}} & {nota(AMBAR, 'se suma a la hora de empezar')}"],
            hora, "h")


PLANTILLAS = {
    # Nivel 1: compras y recetas
    "cuadernos": T("Si {a} cuadernos cuestan {b}~€, ¿cuánto cuestan {c} cuadernos?", "cuadernos", "€",
                   "más cuadernos, más euros", lambda r: (r.randrange(2, 7), None, r.randrange(2, 13))),
    "tortillas": T("Para hacer {a} tortillas se necesitan {b} huevos. ¿Cuántos huevos hacen falta para {c} tortillas?",
                   "tortillas", "huevos", "más tortillas, más huevos", None),
    "manzanas": T("Por {a}~kg de manzanas se pagan {b}~€. ¿Cuánto se paga por {c}~kg?", "kg", "€",
                  "más kilos, más euros", None),
    "arroz": T("Una receta para {a} personas lleva {b}~g de arroz. ¿Cuánto arroz hace falta para {c} personas?",
               "personas", "g", "más personas, más arroz", None),
    "entradas": T("Cinco entradas de cine cuestan {b}~€. ¿Cuánto cuestan {c} entradas?", "entradas", "€",
                  "más entradas, más euros", None),
    "galletas": T("En {a} paquetes hay {b} galletas. ¿Cuántas galletas hay en {c} paquetes?", "paquetes", "galletas",
                  "más paquetes, más galletas", None),
    # Nivel 2: velocidad, gasolina, fotocopias, grifos; decimales y la x arriba
    "coche": T("En {a} horas, un coche recorre {b}~km. A la misma velocidad, ¿cuántos kilómetros recorre en {c} horas?",
               "h", "km", "más horas, más kilómetros", None),
    "gasolina": T("Con {a} litros de gasolina, una moto recorre {b}~km. ¿Cuántos litros necesita para recorrer {c}~km?",
                  "L", "km", "más kilómetros, más litros", None, buscar="arriba"),
    "fotocopias": T("La fotocopiadora del instituto hace {b} copias en {a} minutos. ¿Cuántas copias hace en {c} minutos?",
                    "min", "copias", "más minutos, más copias", None),
    "grifo": T("Un grifo echa {b} litros en {a} minutos. ¿Cuántos minutos tarda en echar {c} litros?",
               "min", "L", "más litros, más minutos", None, buscar="arriba"),
    "boligrafos": T("Seis bolígrafos cuestan {b}~€. ¿Cuánto cuestan {c} bolígrafos?", "bolígrafos", "€",
                    "más bolígrafos, más euros", None),
    "patatas": T("Por {a}~kg de patatas se pagan {b}~€. ¿Cuántos kilos se compran con {c}~€?", "kg", "€",
                 "más euros, más kilos", None, buscar="arriba"),
    # Nivel 3: escalas, pasar unidades y un paso más
    "mapa": T("En un mapa, {a}~cm equivalen a {b}~km reales. Dos pueblos están a {c}~cm en el mapa. ¿Qué distancia real hay entre ellos?",
              "cm", "km", "más cm, más km", None),
    "mapa-inverso": T("Sobre un mapa, {a}~cm representan {b}~km. Si dos ciudades están a {c}~km, ¿a cuántos centímetros estarán en el mapa?",
                      "cm", "km", "más km, más cm", None, buscar="arriba"),
    "plano": T("Según el plano de un piso, {a}~cm son {b}~m de verdad. Una habitación mide {c}~m de largo. ¿Cuánto mide en el plano?",
               "cm", "m", "más m, más cm", None, buscar="arriba"),
    "caracol": T("Un caracol avanza {b}~cm en {a} minutos. Si sigue igual, ¿cuántos metros avanza en {c} hora?",
                 "min", "cm", "más minutos, más cm", None, extra=extra_caracol),
    "libretas": T("Ana tiene 50~€. Si {a} libretas cuestan {b}~€, ¿cuánto dinero le sobra después de comprar {c} libretas?",
                  "libretas", "€", "más libretas, más euros", None, extra=extra_sobra),
    "impresora": T("Una impresora imprime {b} páginas en {a} minutos. Empieza un trabajo de {c} páginas a las 10:00. ¿A qué hora termina?",
                   "min", "páginas", "más páginas, más minutos", None, buscar="arriba", extra=extra_hora),
}
EUROS = {"€"}


def calcula(p, a, b, c):
    t = PLANTILLAS[p]
    c2 = c * 60 if t["extra"] is extra_caracol else c
    return F(c2) * b / a if t["buscar"] == "abajo" else F(c2) * a / b


def lab(v, u):
    """Cantidad con su unidad para el esquema: «4 cuadernos», «12 €»."""
    return f"{d(v, u in EUROS)}\\,\\text{{{u}}}"


def esquema(t, a, b, c, x_sitio):
    ua, ub = t["ua"], t["ub"]
    if x_sitio == "abajo":
        filas =[(lab(a, ua).replace(d(a), col(VERDE, d(a)), 1), lab(b, ub).replace(d(b, ub in EUROS), col(AZUL, d(b, ub in EUROS)), 1)),
                 (lab(c, ua).replace(d(c), col(AZUL, d(c)), 1), "x")]
    else:
        filas = [(lab(a, ua).replace(d(a), col(AZUL, d(a)), 1), lab(b, ub).replace(d(b, ub in EUROS), col(VERDE, d(b, ub in EUROS)), 1)),
                 ("x", lab(c, ub).replace(d(c, ub in EUROS), col(AZUL, d(c, ub in EUROS)), 1))]
    return (r"\begin{array}[t]{@{}r@{\ \ \longrightarrow\ \ }l@{}}" + r" \\ ".join(f"{i} & {j}" for i, j in filas) + r"\end{array}")


def solucion_p(p, a, b, c):
    t = PLANTILLAS[p]
    eur_x = (t["ub"] if t["buscar"] == "abajo" else t["ua"]) in EUROS
    ux = t["ub"] if t["buscar"] == "abajo" else t["ua"]
    pre, c2, post, final, uf = [], c, [], None, ux
    x = calcula(p, a, b, c)
    if t["extra"]:
        pre, c2, post, final, uf = t["extra"](a, b, c, x)
    filas = list(pre)
    filas.append(esquema(t, a, b, c2, t["buscar"]) + f" & {nota(AZUL, t['nota'] + ': directa')}")
    if t["buscar"] == "abajo":
        num_, den = (c2, b), a
    else:
        num_, den = (c2, a), b
    e = lambda v: d(v, True) if (v == b and t["ub"] in EUROS) or (v == c2 and t["buscar"] == "arriba" and t["ub"] in EUROS) else d(v)
    frac = f"\\dfrac{{{col(AZUL, e(num_[0]))} \\cdot {col(AZUL, e(num_[1]))}}}{{{col(VERDE, e(den))}}}"
    prod = F(num_[0]) * num_[1]
    medio = f" = \\dfrac{{{d(prod)}}}{{{e(den)}}}" if den != 1 else ""
    xs = d(x, eur_x)
    if post:
        filas.append(f"x = {frac}{medio} = {xs}\\,\\text{{{ux}}} & {nota(GRIS, 'en cruz y se divide')}")
        filas += post
    else:
        filas.append(f"x = {frac}{medio} = \\res{{{xs}}}\\,\\text{{{ux}}} & {nota(GRIS, 'en cruz y se divide')}")
        final = xs
    return arr(filas), f"$\\res{{{final}}}\\,\\text{{{uf}}}$"


def enunciado(p, a, b, c):
    t = PLANTILLAS[p]
    eb = t["ub"] in EUROS
    return t["texto"].format(a=d(a), b=d(b, eb), c=d(c, eb and t["buscar"] == "arriba"))


def solucion(p, a, b, c):
    sol, res = solucion_p(p, a, b, c)
    return enunciado(p, a, b, c), sol, res


EJERCICIOS = {
    1: ("cuadernos", 4, 12, 7),
    2: ("tortillas", 2, 6, 5),
    3: ("manzanas", 3, 6, 8),
    4: ("arroz", 4, 200, 10),
    5: ("entradas", 5, 35, 3),
    6: ("galletas", 3, 36, 7),
    7: ("coche", 3, 240, 5),
    8: ("gasolina", 20, 500, 350),
    9: ("fotocopias", 3, 45, 8),
    10: ("grifo", 6, 15, 40),
    11: ("boligrafos", 6, F(9, 2), 10),
    12: ("patatas", 4, F(18, 5), 9),
    13: ("mapa", 2, 15, 7),
    14: ("mapa-inverso", 3, 12, 30),
    15: ("plano", 2, 3, F(9, 2)),
    16: ("caracol", 4, 30, 1),
    17: ("libretas", 3, F(15, 2), 8),
    18: ("impresora", 2, 40, 300),
}


# ---------------------------------------------------------------------------
# Recetas para el generador de exámenes: los mismos problemas con otros números
# ---------------------------------------------------------------------------
PRECIOS = [F(n) for n in range(2, 13)] + [F(3, 2), F(5, 2), F(3, 4), F(6, 5)]


def nuevo(r, p):
    if p == "entradas":
        a = 5
    elif p == "boligrafos":
        a = 6
    elif p == "caracol":
        a, c = r.randrange(2, 7), 1
    else:
        a = r.randrange(2, 7)
    k = {"coche": F(r.randrange(40, 130, 10)), "gasolina": F(r.randrange(15, 30)), "fotocopias": F(r.randrange(10, 31)),
         "grifo": F(r.choice([2, 3, F(5, 2), 4, 5])), "mapa": F(r.choice([2, 3, 4, 5, 10])), "mapa-inverso": F(r.choice([2, 4, 5, 10])),
         "plano": F(r.choice([3, 5]), 2),"caracol": F(r.choice([5, 6, 8, 10])), "arroz": F(r.choice([50, 75, 100])),
         "tortillas": F(r.choice([2, 3, 4])), "galletas": F(r.choice([8, 10, 12, 15])),
         "impresora": F(r.choice([10, 15, 20, 25]))}.get(p, r.choice(PRECIOS))   # lo que vale 1 de la izquierda
    if p == "plano":
        a = r.choice([2, 4])
    b = k * a
    if PLANTILLAS[p]["buscar"] == "arriba":
        c = k * r.randrange(2, 16)
    elif p != "caracol":
        c = r.randrange(2, 13)
    return (p, a, b, c)


NIVEL = {1: ["cuadernos", "tortillas", "manzanas", "arroz", "entradas", "galletas"],
         2: ["coche", "gasolina", "fotocopias", "grifo", "boligrafos", "patatas"],
         3: ["mapa", "mapa-inverso", "plano", "caracol", "libretas", "impresora"]}
RECETAS = [
    {"id": "regla-de-tres-compras-recetas", "nivel": 1, "ejemplos": [1, 2, 3, 4, 5, 6],
     "descripcion": "Regla de tres directa: compras y recetas", "crear": lambda r: nuevo(r, r.choice(NIVEL[1]))},
    {"id": "regla-de-tres-velocidad-grifos", "nivel": 2, "ejemplos": [7, 8, 9, 10, 11, 12],
     "descripcion": "Regla de tres directa: velocidad, gasolina, fotocopias y grifos", "crear": lambda r: nuevo(r, r.choice(NIVEL[2]))},
    {"id": "regla-de-tres-escalas-unidades", "nivel": 3, "ejemplos": [13, 14, 15, 16, 17, 18],
     "descripcion": "Regla de tres directa: escalas, cambio de unidades y un paso más", "crear": lambda r: nuevo(r, r.choice(NIVEL[3]))},
]


def valido(receta, item, lineas=None, resultado=None):
    p, a, b, c = item
    try:
        x = calcula(p, a, b, c)
        enunciado(p, a, b, c), solucion_p(p, a, b, c)
    except ValueError:
        return False
    if p == "libretas":
        return x < 50
    if p == "impresora":
        return x.denominator == 1 and x < 60
    if PLANTILLAS[p]["ua"] in ("cuadernos", "tortillas", "entradas", "paquetes", "bolígrafos", "libretas", "personas"):
        return c != a
    return x > 0 and c != a


def ejercicio(receta, item):
    if not valido(receta, item):
        return None
    e, sol, res = solucion(*item)
    return {"enunciado": e, "solucion": sol, "resumen": res}


FICHA_APROBADA = EJERCICIOS
