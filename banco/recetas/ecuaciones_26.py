"""Ejercicios de la ficha ecuaciones-26 · Problemas de depósitos con fracciones (1º ESO).

Adaptación a 1º de la ficha Nº 19 (ecuaciones-06), con el modelo de las Nº 105 y 114:
«Datos» (qué es la x y qué es cada fracción), la ecuación resuelta con los pasos de la Nº 113 y la «Respuesta».
Solo fracciones del total (la capacidad): las fracciones «de lo que queda» van en la Nº 116.
Ningún problema repite los datos de la Nº 19.
Los a/b de x se escriben a·x/b: Q(1, b, X(a)).
"""
import re
from fractions import Fraction as F
from math import lcm

from recetas.aritmetica_17 import d
from recetas.ecuaciones_21 import N, X
from recetas.ecuaciones_24 import Q, resolver as resolver_q
from recetas.ecuaciones_24 import solucion as sol_113

MOTOR = None

FICHA = {
    "id": "ecuaciones-26",
    "titulo": "Problemas de depósitos con fracciones",
    "curso": "1º ESO",
    "bloque": "Ecuaciones y Sistemas",
    "instruccion": "Plantea y resuelve",
}


def fx(a, b):
    """a/b de x, para el motor: a·x/b."""
    return Q(1, b, X(a))


def tfx(a, b):
    """a/b de x, para el texto: a·x/b (o x/b)."""
    return rf"\tfrac{{{'' if a == 1 else a}x}}{{{b}}}"


def fr(a, b):
    return rf"$\frac{{{a}}}{{{b}}}$"


def datos(*partes):
    return r"{\footnotesize " + r" \quad ".join(partes) + "}"


# Cada función recibe los parámetros y devuelve:
#   texto, datos (TeX), izq, der, respuesta [(texto, valor en función de x)]
# ── Nivel 1 ──
def parte_es(a, b, n):
    return (f"En una garrafa hay {n} L de aceite, que son los {fr(a, b)} de lo que cabe. ¿Cuántos litros caben en la garrafa?",
            datos("Capacidad: $x$", f"los {fr(a, b)} de $x$: ${tfx(a, b)}$"),
            (fx(a, b),), (N(n),), [("caben", lambda x: x)])


def gasta_quedan(a, b, q, cosa="depósito"):
    textos = {
        "depósito": f"De un depósito lleno de agua se gastan los {fr(a, b)} y quedan {q} L. ¿Cuál es la capacidad del depósito?",
        "caravana": f"En un viaje en caravana se gastan los {fr(a, b)} del depósito de agua, que estaba lleno, y quedan {q} L. "
                    f"¿Cuántos litros caben en el depósito?",
    }
    return (textos[cosa],
            datos("Capacidad: $x$", f"se gasta ${tfx(a, b)}$", f"queda $x - {tfx(a, b)}$"),
            (X(1), Q(-1, b, X(a))), (N(q),), [("capacidad", lambda x: x)])


def le_faltan(a, b, f):
    return (f"Un depósito de gasóleo está lleno hasta los {fr(a, b)} y le faltan {f} L para llenarse. ¿Cuál es su capacidad?",
            datos("Capacidad: $x$", f"hay ${tfx(a, b)}$", f"lo que hay $+$ lo que falta $= x$"),
            (fx(a, b), N(f)), (X(1),), [("capacidad", lambda x: x)])


def echamos_llena(a, b, e):
    return (f"Una piscina hinchable tiene agua hasta {('la mitad' if (a, b) == (1, 2) else 'los ' + fr(a, b))}. "
            f"Si echamos {e} L más, se llena. ¿Cuántos litros caben en la piscina?",
            datos("Capacidad: $x$", f"hay ${tfx(a, b)}$", f"${tfx(a, b)} + {e}$ la llena"),
            (fx(a, b), N(e)), (X(1),), [("caben", lambda x: x)])


def parte_falta(a, b, n):
    return (f"Un bidón tiene {n} L de agua, que son los {fr(a, b)} de su capacidad. ¿Cuántos litros caben y cuántos le faltan "
            f"para llenarse?",
            datos("Capacidad: $x$", f"los {fr(a, b)} de $x$: ${tfx(a, b)}$"),
            (fx(a, b),), (N(n),), [("caben", lambda x: x), ("le faltan", lambda x: x - n)])


# ── Nivel 2 ──
def dos_gastos(a1, b1, a2, b2, q):
    return (f"De un tanque lleno se gasta {fr(a1, b1)} de su capacidad por la mañana y {fr(a2, b2)} por la tarde. "
            f"Si quedan {q} L, ¿qué capacidad tiene el tanque?",
            datos("Capacidad: $x$", f"mañana ${tfx(a1, b1)}$", f"tarde ${tfx(a2, b2)}$"),
            (X(1), Q(-1, b1, X(a1)), Q(-1, b2, X(a2))), (N(q),), [("capacidad", lambda x: x)])


def sube(a1, b1, e, a2, b2):
    m1 = "la mitad" if (a1, b1) == (1, 2) else "los " + fr(a1, b1)
    return (f"Un depósito está lleno hasta {m1}. Si echamos {e} L, llega hasta los {fr(a2, b2)}. "
            f"¿Cuál es la capacidad del depósito?",
            datos("Capacidad: $x$", f"antes ${tfx(a1, b1)}$", f"después ${tfx(a2, b2)}$"),
            (fx(a1, b1), N(e)), (fx(a2, b2),), [("capacidad", lambda x: x)])


def baja(a1, b1, s, a2, b2):
    m2 = "la mitad" if (a2, b2) == (1, 2) else "los " + fr(a2, b2)
    return (f"Una cisterna está llena hasta los {fr(a1, b1)}. Al sacar {s} L, queda llena hasta {m2}. "
            f"¿Cuántos litros caben en la cisterna?",
            datos("Capacidad: $x$", f"antes ${tfx(a1, b1)}$", f"después ${tfx(a2, b2)}$"),
            (fx(a1, b1), N(-s)), (fx(a2, b2),), [("caben", lambda x: x)])


def dos_dias(a1, b1, a2, b2, q):
    return (f"De un aljibe lleno se saca {fr(a1, b1)} del agua el lunes y {fr(a2, b2)} el martes, siempre del total. "
            f"Si aún quedan {q} L, ¿cuántos litros caben en el aljibe?",
            datos("Capacidad: $x$", f"lunes ${tfx(a1, b1)}$", f"martes ${tfx(a2, b2)}$"),
            (X(1), Q(-1, b1, X(a1)), Q(-1, b2, X(a2))), (N(q),), [("caben", lambda x: x)])


def echamos_falta(a1, b1, e, a2, b2):
    return (f"Un barril tiene vino hasta los {fr(a1, b1)}. Echamos {e} L y todavía le faltan los {fr(a2, b2)} para "
            f"llenarse. ¿Cuántos litros caben en el barril?",
            datos("Capacidad: $x$", f"hay ${tfx(a1, b1)}$", f"falta ${tfx(a2, b2)}$"),
            (fx(a1, b1), N(e)), (X(1), Q(-1, b2, X(a2))), [("caben", lambda x: x)])


def gastado_total(a1, b1, a2, b2, g):
    return (f"Del depósito de una granja se gasta {fr(a1, b1)} en regar y {fr(a2, b2)} en los animales, las dos cosas "
            f"del total. En total se gastan {g} L. ¿Qué capacidad tiene el depósito y cuántos litros quedan?",
            datos("Capacidad: $x$", f"regar ${tfx(a1, b1)}$", f"animales ${tfx(a2, b2)}$"),
            (fx(a1, b1), fx(a2, b2)), (N(g),), [("capacidad", lambda x: x), ("quedan", lambda x: x - g)])


# ── Nivel 3 ──
def gasta_y_mas(a, b, m, c, dd):
    mc = "la mitad" if (c, dd) == (1, 2) else "los " + fr(c, dd)
    return (f"De un depósito lleno se gasta {fr(a, b)} de su capacidad y después {m} L más. Si queda {mc} del "
            f"depósito, ¿cuál es su capacidad?",
            datos("Capacidad: $x$", f"queda $x - {tfx(a, b)} - {m}$", f"y eso es ${tfx(c, dd)}$"),
            (X(1), Q(-1, b, X(a)), N(-m)), (fx(c, dd),), [("capacidad", lambda x: x)])


def doble_capacidad(a2, b2, s):
    """La garrafa grande (2x) está a la mitad (x); la pequeña (x), a los a2/b2."""
    return (f"Una garrafa grande tiene el doble de capacidad que una pequeña. La grande está a la mitad y la pequeña, "
            f"llena hasta los {fr(a2, b2)}. Entre las dos tienen {s} L. ¿Qué capacidad tiene cada garrafa?",
            datos("Pequeña: $x$", "grande: $2x$, a la mitad: $x$", f"pequeña: ${tfx(a2, b2)}$"),
            (X(1), fx(a2, b2)), (N(s),), [("pequeña", lambda x: x), ("grande", lambda x: 2 * x)])


def gasta_mas_cuarto(a, b, m, c, dd):
    return (f"En una fuente se gastan los {fr(a, b)} del agua del depósito, que estaba lleno, y después {m} L más. "
            f"Entonces queda {fr(c, dd)} del depósito. ¿Cuántos litros caben?",
            datos("Capacidad: $x$", f"queda $x - {tfx(a, b)} - {m}$", f"y eso es ${tfx(c, dd)}$"),
            (X(1), Q(-1, b, X(a)), N(-m)), (fx(c, dd),), [("caben", lambda x: x)])


def iguales_diferencia(a1, b1, a2, b2, dif):
    return (f"Dos depósitos tienen la misma capacidad. Uno está lleno hasta los {fr(a1, b1)} y el otro hasta "
            f"{fr(a2, b2)}. El primero tiene {dif} L más que el segundo. ¿Qué capacidad tiene cada depósito?",
            datos("Capacidad: $x$", f"1.º ${tfx(a1, b1)}$", f"2.º ${tfx(a2, b2)}$"),
            (fx(a1, b1), Q(-1, b2, X(a2))), (N(dif),), [("cada depósito", lambda x: x)])


def tres_dias(a1, b1, a2, b2, m, q):
    return (f"De una cisterna llena se gasta {fr(a1, b1)} el lunes, {fr(a2, b2)} el martes (los dos, del total) y "
            f"{m} L el miércoles. Si quedan {q} L, ¿cuál es la capacidad de la cisterna?",
            datos("Capacidad: $x$", f"lunes ${tfx(a1, b1)}$", f"martes ${tfx(a2, b2)}$", f"miércoles ${m}$"),
            (X(1), Q(-1, b1, X(a1)), Q(-1, b2, X(a2)), N(-m)), (N(q),), [("capacidad", lambda x: x)])


def sube_falta(a1, b1, e, a2, b2):
    return (f"Un depósito está lleno hasta los {fr(a1, b1)}. Echamos {e} L y llega hasta los {fr(a2, b2)}. "
            f"¿Cuál es su capacidad y cuántos litros le faltan ahora para llenarse?",
            datos("Capacidad: $x$", f"antes ${tfx(a1, b1)}$", f"después ${tfx(a2, b2)}$"),
            (fx(a1, b1), N(e)), (fx(a2, b2),),
            [("capacidad", lambda x: x), ("le faltan", lambda x: x - F(a2, b2) * x)])


PROBLEMAS = {f.__name__: f for f in (parte_es, gasta_quedan, le_faltan, echamos_llena, parte_falta, dos_gastos, sube,
                                    baja, dos_dias, echamos_falta, gastado_total, gasta_y_mas, doble_capacidad,
                                    gasta_mas_cuarto, iguales_diferencia, tres_dias, sube_falta)}


def resolver(izq, der):
    x, *_ = resolver_q(izq, der)
    return x


DICHO = {"capacidad": "la capacidad es de", "pequeña": "la pequeña tiene", "grande": "la grande,",
         "cada depósito": "cada depósito tiene"}


def respuesta(resp, x):
    return ", ".join(f"{DICHO.get(t, t)} $\\res{{{d(f(x))}}}\\text{{ L}}$" for t, f in resp)


def solucion(clave, *params):
    texto, dat, izq, der, resp = PROBLEMAS[clave](*params)
    texto = re.sub(r"(\d) L\b", r"\1~L", texto)          # «15 L» nunca se parte entre dos líneas
    x = resolver(izq, der)
    _, sol, _ = sol_113(izq, der)
    sol = sol.split(r"\par\nobreak{\footnotesize\textit{Comprobación:}")[0]
    cuerpo = (r"{\footnotesize\textit{Datos:}} " + dat + r"\par\vspace{3pt}" + sol
              + r"\par\nobreak{\footnotesize\textit{Respuesta:} " + respuesta(resp, x) + "}")
    return texto, cuerpo, respuesta(resp, x)


EJERCICIOS = {
    # Nivel 1: una fracción del total y un número
    1: ("parte_es", 2, 3, 12),
    2: ("gasta_quedan", 2, 5, 30, "depósito"),
    3: ("le_faltan", 3, 4, 10),
    4: ("echamos_llena", 1, 3, 40),
    5: ("gasta_quedan", 3, 8, 25, "caravana"),
    6: ("parte_falta", 3, 5, 18),
    # Nivel 2: dos fracciones del total
    7: ("dos_gastos", 1, 5, 1, 2, 15),
    8: ("sube", 1, 2, 12, 3, 4),
    9: ("baja", 5, 6, 10, 1, 2),
    10: ("dos_dias", 1, 3, 1, 6, 30),
    11: ("echamos_falta", 3, 8, 40, 1, 8),
    12: ("gastado_total", 1, 4, 2, 5, 26),
    # Nivel 3: fracciones y litros a la vez, dos depósitos
    13: ("gasta_y_mas", 1, 3, 8, 1, 2),
    14: ("doble_capacidad", 3, 4, 70),
    15: ("gasta_mas_cuarto", 2, 5, 7, 1, 4),
    16: ("iguales_diferencia", 2, 3, 1, 4, 15),
    17: ("tres_dias", 1, 4, 1, 6, 10, 25),
    18: ("sube_falta", 2, 5, 27, 7, 10),
}


# ---------------------------------------------------------------------------
# Recetas para el generador de exámenes: se elige la capacidad x y se calculan los litros
# ---------------------------------------------------------------------------
FRAC = [(1, 2), (1, 3), (2, 3), (1, 4), (3, 4), (1, 5), (2, 5), (3, 5), (4, 5), (1, 6), (5, 6), (3, 8), (5, 8), (3, 10), (7, 10)]


def _x(r, *dens, hasta=120):
    m = lcm(*dens)
    return m * r.randint(1, max(1, hasta // m))


def _f(r, menor_que=None):
    op = [f for f in FRAC if menor_que is None or F(*f) < menor_que]
    return r.choice(op)


def nivel1(r):
    a, b = _f(r)
    x = _x(r, b)
    forma = r.choice(["parte_es", "gasta_quedan", "le_faltan", "echamos_llena", "parte_falta"])
    if forma in ("parte_es", "parte_falta"):
        return (forma, a, b, a * x // b)
    if forma == "gasta_quedan":
        return (forma, a, b, x - a * x // b, r.choice(["depósito", "caravana"]))
    return (forma, a, b, x - a * x // b)


def nivel2(r):
    forma = r.choice(["dos_gastos", "sube", "baja", "dos_dias", "echamos_falta", "gastado_total"])
    (a1, b1), (a2, b2) = _f(r), _f(r)
    x = _x(r, b1, b2)
    p1, p2 = a1 * x // b1, a2 * x // b2
    if forma in ("dos_gastos", "dos_dias"):
        return (forma, a1, b1, a2, b2, x - p1 - p2)
    if forma == "sube":
        return (forma, a1, b1, p2 - p1, a2, b2)
    if forma == "baja":
        return (forma, a1, b1, p1 - p2, a2, b2)
    if forma == "echamos_falta":
        return (forma, a1, b1, x - p1 - p2, a2, b2)
    return (forma, a1, b1, a2, b2, p1 + p2)


def nivel3(r):
    forma = r.choice(["gasta_y_mas", "doble_capacidad", "gasta_mas_cuarto", "iguales_diferencia", "tres_dias", "sube_falta"])
    (a1, b1), (a2, b2) = _f(r), _f(r)
    x = _x(r, b1, b2)
    p1, p2 = a1 * x // b1, a2 * x // b2
    if forma in ("gasta_y_mas", "gasta_mas_cuarto"):
        return (forma, a1, b1, x - p1 - p2, a2, b2)
    if forma == "doble_capacidad":
        return (forma, a2, b2, x + p2)
    if forma == "iguales_diferencia":
        return (forma, a1, b1, a2, b2, p1 - p2)
    if forma == "tres_dias":
        m = r.randint(2, 20)
        return (forma, a1, b1, a2, b2, m, x - p1 - p2 - m)
    return (forma, a1, b1, p2 - p1, a2, b2)


RECETAS = [
    {"id": "deposito-una-fraccion", "nivel": 1, "ejemplos": [1, 2, 3, 4, 5, 6],
     "descripcion": "Depósitos con una fracción de la capacidad y un número de litros", "crear": nivel1},
    {"id": "deposito-dos-fracciones", "nivel": 2, "ejemplos": [7, 8, 9, 10, 11, 12],
     "descripcion": "Depósitos con dos fracciones de la capacidad", "crear": nivel2},
    {"id": "deposito-fracciones-y-litros", "nivel": 3, "ejemplos": [13, 14, 15, 16, 17, 18],
     "descripcion": "Depósitos con fracciones y litros a la vez, o dos depósitos", "crear": nivel3},
]


def valido(receta, item, lineas=None, resultado=None):
    try:
        texto, dat, izq, der, resp = PROBLEMAS[item[0]](*item[1:])
        x = resolver(izq, der)
    except (ValueError, KeyError, TypeError, ZeroDivisionError):
        return False
    if x.denominator != 1 or not 0 < x <= 240:
        return False
    nums = [p for p in item[1:] if isinstance(p, int)]
    if any(p <= 0 for p in nums):
        return False
    # en cada paso, una cantidad positiva y entera de litros
    for lado in (izq, der):
        for t in lado:
            if t[0] == "q" and F(t[2][0][1] * x, t[3]).denominator != 1:
                return False
    fr_ = [(item[i], item[i + 1]) for i in range(1, len(item) - 1) if isinstance(item[i], int) and isinstance(item[i + 1], int)
           and 0 < item[i] < item[i + 1] <= 10]
    return all(0 < f(x) for _, f in resp) and len(set(fr_)) == len(fr_)


def ejercicio(receta, item):
    if not valido(receta, item):
        return None
    e, sol, res = solucion(*item)
    return {"enunciado": e, "solucion": sol, "resumen": res}


FICHA_APROBADA = EJERCICIOS
