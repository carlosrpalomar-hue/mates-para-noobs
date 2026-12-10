"""Ejercicios de la ficha ecuaciones-22 · Ecuaciones de primer grado con paréntesis (1º ESO).

Usa el motor de recetas/ecuaciones_21.py (quitar paréntesis, transponer, reducir y despejar, con la comprobación).
Niveles: un paréntesis sencillo; un menos delante o dos paréntesis; paréntesis en los dos lados y negativos.
"""
from recetas.ecuaciones_21 import N, P, X, resolver, valor
from recetas.ecuaciones_21 import solucion as _solucion


def solucion(izq, der):
    """La del motor, con notas más cortas (aquí las ecuaciones son más largas)."""
    e, sol, res = _solucion(izq, der)
    sol = (sol.replace("transponemos: cambia de lado, cambia de signo", "transponemos: cambia el signo")
              .replace("reducimos términos semejantes", "reducimos")
              .replace("quitamos los paréntesis", "quitamos paréntesis")
              .replace("quitamos el paréntesis", "quitamos paréntesis")
              .replace(", con su signo", " con su signo")
              .replace("despejamos: el ", "el ")
              .replace("despejamos: cambiamos el signo a los dos lados", "cambiamos los signos")
              .replace(r"; \quad ", r"$\par\hspace*{4.6em}$"))   # cada lado de la comprobación en su línea
    return e, sol, res

MOTOR = None

FICHA = {
    "id": "ecuaciones-22",
    "titulo": "Ecuaciones de primer grado con paréntesis",
    "curso": "1º ESO",
    "bloque": "Ecuaciones y Sistemas",
    "instruccion": "Resuelve",
}

EJERCICIOS = {
    # Nivel 1: un paréntesis sencillo
    1: ((P(3, X(1), N(2)),), (N(15),)),
    2: ((P(2, X(1), N(-4)), N(6)), (N(8),)),
    3: ((P(4, X(1), N(1)),), (X(2), N(10))),
    4: ((P(5, X(1), N(-2)),), (X(3), N(4))),
    5: ((P(6, X(1), N(-1)),), (X(4), N(10))),
    6: ((P(2, X(3), N(1)),), (N(20),)),
    # Nivel 2: un menos delante o dos paréntesis
    7: ((N(5), P(-2, X(1), N(-3))), (N(7),)),
    8: ((P(3, X(1), N(1)), P(-1, X(1), N(-5))), (N(12),)),
    9: ((P(2, X(1), N(3)),), (P(3, X(1), N(-1)),)),
    10: ((P(4, X(1), N(-2)), P(-2, X(1), N(-5))), (N(10),)),
    11: ((N(7), P(-1, X(2), N(-3))), (X(1), N(1))),
    12: ((P(5, X(1), N(2)), P(-3, X(1), N(4))), (N(6),)),
    # Nivel 3: paréntesis en los dos lados, más términos y negativos
    13: ((P(4, X(2), N(-1)), P(-3, X(1), N(2))), (P(2, X(1), N(-8)),)),
    14: ((P(3, X(1), N(-4)),), (P(5, X(1), N(2)), N(-4))),
    15: ((P(-2, X(1), N(5)),), (P(3, X(1), N(-5)),)),
    16: ((N(6), P(-3, X(2), N(-1))), (P(2, X(1), N(8)), N(1))),
    17: ((P(2, X(3), N(-4)), P(-1, X(1), N(7))), (P(4, X(1), N(-5)),)),
    18: ((P(5, X(1), N(-1)), P(-2, X(3), N(2))), (P(3, X(1), N(-7)),)),
}


# ---------------------------------------------------------------------------
# Recetas para el generador de exámenes
# ---------------------------------------------------------------------------
def _ri(r, a, b, sin0=True):
    while True:
        v = r.randint(a, b)
        if not (sin0 and v == 0):
            return v


def _par(r, ks):
    return P(r.choice(ks), X(r.choice([1, 1, 2, 3])), N(_ri(r, -6, 6)))


def _cierra(izq, der, x):
    """Añade a la derecha el número que hace que la solución sea x."""
    dd = valor(izq, x) - valor(der, x)
    if dd == 0:
        return izq, der
    return izq, der + (N(int(dd)),)


def nivel1(r):
    x = _ri(r, 1, 10)
    izq = (_par(r, [2, 3, 4, 5, 6]),)
    if r.random() < 0.3:
        izq += (N(_ri(r, -9, 9)),)
    der = (X(_ri(r, 1, 4)),) if r.random() < 0.5 else ()
    return _cierra(izq, der, x)


def nivel2(r):
    x = _ri(r, 1, 10)
    forma = r.choice(["menos", "dos", "lados"])
    if forma == "menos":
        izq = (N(_ri(r, 2, 12)), _par(r, [-1, -2, -3]))
        der = (X(_ri(r, 1, 3)),) if r.random() < 0.5 else ()
    elif forma == "dos":
        izq = (_par(r, [2, 3, 4, 5]), _par(r, [-1, -2, -3]))
        der = ()
    else:
        izq, der = (_par(r, [2, 3, 4]),), (_par(r, [2, 3, 5]),)
    return _cierra(izq, der, x)


def nivel3(r):
    x = _ri(r, -8, 8)
    izq = (_par(r, [2, 3, 4, 5]), _par(r, [-1, -2, -3]))
    der = (_par(r, [2, 3, 4, -2]),)
    return _cierra(izq, der, x)


RECETAS = [
    {"id": "ecuaciones-un-parentesis", "nivel": 1, "ejemplos": [1, 2, 3, 4, 5, 6],
     "descripcion": "Ecuaciones con un paréntesis sencillo", "crear": nivel1},
    {"id": "ecuaciones-menos-o-dos-parentesis", "nivel": 2, "ejemplos": [7, 8, 9, 10, 11, 12],
     "descripcion": "Ecuaciones con un menos delante del paréntesis o con dos paréntesis", "crear": nivel2},
    {"id": "ecuaciones-parentesis-dos-lados", "nivel": 3, "ejemplos": [13, 14, 15, 16, 17, 18],
     "descripcion": "Ecuaciones con paréntesis en los dos lados y negativos", "crear": nivel3},
]


def valido(receta, item, lineas=None, resultado=None):
    try:
        x, a, b = resolver(*item)
    except ValueError:
        return False
    if x.denominator != 1:
        return False
    return all(abs(t[1]) <= 60 for lado in item for t in lado if t[0] == "n")


def ejercicio(receta, item):
    if not valido(receta, item):
        return None
    e, sol, res = solucion(*item)
    return {"enunciado": e, "solucion": sol, "resumen": res}


FICHA_APROBADA = EJERCICIOS
