"""Ejercicios de la ficha aritmetica-15 · Raíz cuadrada (1º ESO).

Raíz exacta: el número que elevado al cuadrado da el radicando (√49 = 7 porque 7² = 49).
Para números grandes, por tanteo: decenas primero (20² = 400, 30² = 900) y después el número exacto.
Raíz entera: el mayor número cuyo cuadrado no pasa del radicando; resto = radicando − raíz².
"""
from math import isqrt

from recetas.aritmetica_08 import num

MOTOR = None

FICHA = {
    "id": "aritmetica-15",
    "titulo": "Raíz cuadrada",
    "curso": "1º ESO",
    "bloque": "Aritmética y Números",
    "instruccion": "Calcula",
}

EJERCICIOS = {
    # Nivel 1: cuadrados perfectos pequeños
    1: ("exacta", 25),
    2: ("exacta", 49),
    3: ("exacta", 64),
    4: ("exacta", 81),
    5: ("exacta", 100),
    6: ("exacta", 144),
    # Nivel 2: cuadrados perfectos más grandes, por tanteo
    7: ("exacta", 196),
    8: ("exacta", 225),
    9: ("exacta", 400),
    10: ("exacta", 625),
    11: ("exacta", 900),
    12: ("exacta", 1600),
    # Nivel 3: raíz entera y resto
    13: ("entera", 50),
    14: ("entera", 90),
    15: ("entera", 130),
    16: ("entera", 200),
    17: ("entera", 300),
    18: ("entera", 500),
}

AZUL, VERDE, AMBAR, ROJO = "mpnBlue", "mpnGreen", "mpnAmberText", "mpnRed"
NOTA = r"\scriptstyle\color{mpnMuted}"


def col(c, x):
    return f"{{\\color{{{c}}}{x}}}"


def cuad(a):
    return f"{a}^2 = {num(a * a)}"


def tabla(filas):
    return r"{\renewcommand{\arraystretch}{1.25}$\begin{array}[t]{@{}l@{}}" + r" \\ ".join(filas) + r"\end{array}$}"


# Última cifra de un cuadrado perfecto → últimas cifras posibles de su raíz
ULTIMA = {0: [0], 1: [1, 9], 4: [2, 8], 5: [5], 6: [4, 6], 9: [3, 7]}


def tanteo(n):
    """Pruebas hasta dar con la raíz: decena de abajo, decena de arriba (si hace falta) y el número exacto."""
    r = isqrt(n)
    if r <= 12:
        return []
    d = r // 10 * 10
    pruebas = [d] if d != r else []
    if d != r and d + 10 != r:
        pruebas.append(d + 10)
    filas = []
    for a in pruebas:
        filas.append(f"{cuad(a)} \\quad {NOTA} \\text{{{'se queda corto' if a * a < n else 'se pasa'}}}")
    return filas


def solucion(tipo, n):
    r = isqrt(n)
    enun = f"$\\sqrt{{{num(n)}}}$"
    if tipo == "exacta":
        assert r * r == n
        if r <= 12:   # se sabe de la tabla: una línea con la comprobación al lado
            filas = [f"\\sqrt{{{num(n)}}} = \\res{{{r}}} \\quad {NOTA} \\text{{porque }} {col(VERDE, cuad(r))}"]
        else:         # por tanteo: decenas, la pista de la última cifra y después el número exacto
            filas = tanteo(n)
            d = r // 10 * 10
            if r != d:
                cands = [d + u for u in ULTIMA[n % 10] if 0 < u < 10]
                filas.append(f"{NOTA} \\text{{acaba en {n % 10}: será }} " + r" \text{ o } ".join(map(str, cands)))
                for c in cands:
                    if c == r:
                        break
                    filas.append(f"{cuad(c)} \\quad {NOTA} \\text{{{'se queda corto' if c * c < n else 'se pasa'}}}")
            filas += [col(VERDE, cuad(r)) + f" \\quad {NOTA} \\text{{¡justo!}}", f"\\sqrt{{{num(n)}}} = \\res{{{r}}}"]
        return enun, tabla(filas), f"$\\res{{{r}}}$"
    if tipo == "entera":
        assert r * r != n
        resto = n - r * r
        medio = []
        m = r // 10 * 10 + 5   # entre las dos decenas, se prueba con el que acaba en 5
        if r > 12 and m not in (r, r + 1):
            medio = [f"{cuad(m)} \\quad {NOTA} \\text{{{'se queda corto' if m * m < n else 'se pasa'}}}"]
        filas = tanteo(n) + medio + [f"{col(AZUL, cuad(r))} < {num(n)} < {col(ROJO, cuad(r + 1))}",
                 f"\\text{{raíz entera}} = \\res{{{r}}}, \\ \\text{{resto}} = {num(n)} - {num(r * r)} = \\res{{{resto}}}",
                 f"{NOTA} \\text{{comprobación: }} {num(r * r)} + {resto} = {num(n)}"]
        return enun, tabla(filas), f"raíz $\\res{{{r}}}$, resto $\\res{{{resto}}}$"
    raise ValueError(tipo)


# ---------------------------------------------------------------------------
# Recetas para el generador de exámenes
# ---------------------------------------------------------------------------
RECETAS = [
    {"id": "exacta-pequena", "nivel": 1, "ejemplos": [1, 2, 3, 4, 5, 6], "descripcion": "Raíz exacta de un cuadrado perfecto pequeño",
     "crear": lambda r: ("exacta", r.randrange(2, 13) ** 2)},
    {"id": "exacta-por-tanteo", "nivel": 2, "ejemplos": [7, 8, 9, 10, 11, 12], "descripcion": "Raíz exacta de un número más grande, por tanteo",
     "crear": lambda r: ("exacta", r.randrange(13, 51) ** 2)},
    {"id": "raiz-entera", "nivel": 3, "ejemplos": [13, 14, 15, 16, 17, 18], "descripcion": "Raíz entera y resto",
     "crear": lambda r: ("entera", r.randrange(10, 1000))},
]


def valido(receta, item, lineas=None, resultado=None):
    tipo, n = item
    return (isqrt(n) ** 2 == n) == (tipo == "exacta")


def ejercicio(receta, item):
    if not valido(receta, item):
        return None
    enunciado, sol, resumen = solucion(*item)
    return {"datos": [item[0], item[1]], "enunciado": enunciado, "solucion": sol, "resumen": resumen}


FICHA_APROBADA = EJERCICIOS
