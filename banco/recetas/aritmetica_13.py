"""Ejercicios de la ficha aritmetica-13 · Potencias de base natural (1º ESO).

Una potencia es una multiplicación repetida: la base es el número que se multiplica y el exponente,
las veces que aparece. Se calcula multiplicando de izquierda a derecha, una línea por paso, con el
resultado nuevo de cada paso en su color. Potencias de 10 y descomposición polinómica.
"""
from recetas.aritmetica_08 import num

MOTOR = None

FICHA = {
    "id": "aritmetica-13",
    "titulo": "Potencias de base natural",
    "curso": "1º ESO",
    "bloque": "Aritmética y Números",
    "instruccion": "Calcula",
}

EJERCICIOS = {
    # Nivel 1: de producto a potencia, y calcularla
    1: ("producto", (3, 4)),
    2: ("producto", (2, 5)),
    3: ("producto", (5, 3)),
    4: ("producto", (7, 2)),
    5: ("producto", (4, 3)),
    6: ("producto", (10, 4)),
    # Nivel 2: calcular potencias (también de base 1 y de base 10)
    7: ("calcula", (2, 6)),
    8: ("calcula", (3, 5)),
    9: ("calcula", (5, 4)),
    10: ("calcula", (12, 2)),
    11: ("calcula", (1, 8)),
    12: ("calcula", (10, 7)),
    # Nivel 3: descomposición polinómica con potencias de 10, y al revés
    13: ("descompon", 3450),
    14: ("descompon", 72008),
    15: ("descompon", 506300),
    16: ("recompon", ((4, 4), (2, 2), (7, 0))),
    17: ("recompon", ((9, 5), (3, 3), (6, 1))),
    18: ("recompon", ((2, 6), (5, 4), (8, 0))),
}

PASO = ["mpnBlue", "mpnGreen", "mpnAmberText", "mpnRed"]
GRIS = r"\scriptstyle\color{mpnMuted}"


def col(c, x):
    return f"{{\\color{{{c}}}{x}}}"


def pot(b, e):
    return f"{num(b)}^{{{e}}}"


def producto(b, e):
    return r" \cdot ".join([num(b)] * e)


def cadena(b, e):
    """Filas «= resultado · b · b ...» multiplicando de izquierda a derecha; el resultado nuevo en color."""
    filas, acc = [], b
    for k in range(1, e):
        acc *= b
        resto = e - k - 1
        filas.append("= " + col(PASO[(k - 1) % 4], num(acc)) + (r" \cdot " + r" \cdot ".join([num(b)] * resto) if resto else ""))
    return filas, acc


def tabla(filas):
    return (r"{\renewcommand{\arraystretch}{1.25}$\begin{array}[t]{@{}l@{}}" + r" \\ ".join(filas) + r"\end{array}$}")


def termino(c, e):
    """c · 10^e escrito como en la descomposición: 7 · 10^4, 6 · 10, 8."""
    if e == 0:
        return str(c)
    return f"{c} \\cdot 10" + (f"^{{{e}}}" if e > 1 else "")


def cifras(n):
    s = str(n)
    return [(int(d), len(s) - 1 - i) for i, d in enumerate(s) if d != "0"]


def solucion(tipo, dato):
    if tipo == "producto":
        b, e = dato
        enun = f"${producto(b, e)}$"
        filas, v = cadena(b, e)
        if b == 10:   # potencias de 10: un 1 y tantos ceros como dice el exponente
            filas = [f"= \\res{{{num(v)}}} \\quad {GRIS} \\text{{un 1 y {e} ceros}}"]
        else:
            filas[-1] = filas[-1].replace(col(PASO[(e - 2) % 4], num(v)), f"\\res{{{num(v)}}}")
        prim = f"{producto(b, e)} = {col('mpnBlue', pot(b, e))} \\quad {GRIS} \\text{{{e} factores}}"
        return enun, tabla([prim] + filas), f"${pot(b, e)} = \\res{{{num(v)}}}$"
    if tipo == "calcula":
        b, e = dato
        v = b ** e
        enun = f"${pot(b, e)}$"
        if b == 1:
            filas = [f"{pot(b, e)} = \\res{{1}} \\quad {GRIS} \\text{{1 por 1 siempre da 1}}"]   # la nota, al lado
        elif b == 10:
            filas = [f"{pot(b, e)} = \\res{{{num(v)}}} \\quad {GRIS} \\text{{un 1 y {e} ceros}}"]
        else:
            filas, _ = cadena(b, e)
            filas[-1] = filas[-1].replace(col(PASO[(e - 2) % 4], num(v)), f"\\res{{{num(v)}}}")
            filas = [f"{pot(b, e)} = {producto(b, e)}"] + filas
        return enun, tabla(filas), f"$\\res{{{num(v)}}}$"
    if tipo == "descompon":
        n = dato
        cs = cifras(n)
        sumas = " + ".join(num(c * 10 ** e) for c, e in cs)
        res = " + ".join(termino(c, e) for c, e in cs)
        filas = [f"{num(n)} = {sumas}", f"= \\res{{{res}}}"]
        return f"${num(n)}$", tabla(filas), f"$\\res{{{res}}}$"
    if tipo == "recompon":
        ts = dato
        n = sum(c * 10 ** e for c, e in ts)
        enun = " + ".join(termino(c, e) for c, e in ts)
        filas = [f"{enun} = " + " + ".join(num(c * 10 ** e) for c, e in ts), f"= \\res{{{num(n)}}}"]
        return f"${enun}$", tabla(filas), f"$\\res{{{num(n)}}}$"
    raise ValueError(tipo)


# ---------------------------------------------------------------------------
# Recetas para el generador de exámenes
# ---------------------------------------------------------------------------
def de_n(r):
    while True:
        n = r.randrange(1000, 1000000)
        s = str(n)
        if 2 <= sum(d != "0" for d in s) <= 4 and "0" in s:
            return ("descompon", n)


def recomp(r):
    e = sorted(r.sample(range(0, 7), 3), reverse=True)
    return ("recompon", tuple((r.randrange(1, 10), x) for x in e))


RECETAS = [
    {"id": "producto-a-potencia", "nivel": 1, "ejemplos": [1, 2, 3, 4, 5, 6], "descripcion": "Escribe como potencia y calcula",
     "crear": lambda r: ("producto", (r.randrange(2, 11), r.randrange(2, 6)))},
    {"id": "calcular-potencias", "nivel": 2, "ejemplos": [7, 8, 9, 10, 11, 12], "descripcion": "Calcula potencias (también de base 1 y 10)",
     "crear": lambda r: ("calcula", r.choice([(r.randrange(2, 7), r.randrange(3, 7)), (r.randrange(11, 21), 2), (1, r.randrange(4, 12)), (10, r.randrange(3, 9))]))},
    {"id": "descomponer-potencias-de-10", "nivel": 3, "ejemplos": [13, 14, 15], "descripcion": "Descomposición polinómica con potencias de 10",
     "crear": de_n},
    {"id": "recomponer-potencias-de-10", "nivel": 3, "ejemplos": [16, 17, 18], "descripcion": "Escribe el número a partir de su descomposición",
     "crear": recomp},
]


def valido(receta, item, lineas=None, resultado=None):
    tipo, dato = item
    if tipo in ("producto", "calcula"):
        b, e = dato
        return b ** e <= 10 ** 8 and (b in (1, 10) or b ** e <= 100000)
    return True


def ejercicio(receta, item):
    if not valido(receta, item):
        return None
    enunciado, sol, resumen = solucion(*item)
    return {"datos": [item[0], item[1]], "enunciado": enunciado, "solucion": sol, "resumen": resumen}


FICHA_APROBADA = EJERCICIOS
