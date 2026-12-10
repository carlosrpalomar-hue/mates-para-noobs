"""Ejercicios de la ficha aritmetica-09 · Descomposición en factores primos (1º ESO).

Cada ejercicio es (tipo, datos). solucion() escribe el enunciado, la solución paso a paso y el resultado
corto del cuadro resumen, y calcula todo (nada se escribe a mano).
La descomposición se hace en columna, como en el cuaderno: el número y sus cocientes a la izquierda de la raya
y los primos a la derecha. Al lado, en gris, por qué se puede dividir (el criterio, o la multiplicación para el 7, 13...).
"""
from recetas.aritmetica_08 import es_primo, num

FICHA = {
    "id": "aritmetica-09",
    "titulo": "Descomposición en factores primos",
    "curso": "1º ESO",
    "bloque": "Aritmética y Números",
    "instruccion": "Descompón en factores primos",
}

EJERCICIOS = {
    # Nivel 1: números pequeños
    1: ("factoriza", 12),
    2: ("factoriza", 20),
    3: ("factoriza", 18),
    4: ("factoriza", 28),
    5: ("factoriza", 45),
    6: ("factoriza", 50),
    # Nivel 2: números de dos y tres cifras
    7: ("factoriza", 72),
    8: ("factoriza", 90),
    9: ("factoriza", 120),
    10: ("factoriza", 150),
    11: ("factoriza", 196),
    12: ("factoriza", 225),
    # Nivel 3: números más grandes, con 7 y 11
    13: ("factoriza", 360),
    14: ("factoriza", 504),
    15: ("factoriza", 1000),
    16: ("factoriza", 1155),
    17: ("factoriza", 630),
    18: ("factoriza", 462),
}

COLOR = {2: "mpnBlue", 3: "mpnGreen", 5: "mpnAmberText", 7: "mpnRed"}
pc = lambda p: "{\\color{" + COLOR.get(p, "mpnNavy") + "}" + str(p) + "}"


def factores(n):
    """Lista de (número, primo, motivo) de cada fila de la columna."""
    filas, p = [], 2
    while n > 1:
        while n % p:
            p += 1
            while not es_primo(p):
                p += 1
        q = n // p
        if q == 1:
            motivo = "es primo"
        elif p == 2:
            motivo = "par"
        elif p == 3:
            s = str(n)
            motivo = f"${' + '.join(s)} = {sum(map(int, s))}$" if len(s) > 1 else f"$3 \\cdot {q} = {n}$"
        elif p == 5:
            motivo = f"acaba en ${n % 10}$"
        elif p == 11:
            motivo = "criterio del $11$"
        else:
            motivo = f"${p} \\cdot {q} = {num(n)}$"
        filas.append((n, p, motivo))
        n = q
    return filas


def potencias(fs, color=True):
    """[(primo, exponente)] → 2^3 · 3 · 5^2."""
    out = []
    for p, e in fs:
        b = pc(p) if color else str(p)
        out.append(b + (f"^{{{e}}}" if e > 1 else ""))
    return " \\cdot ".join(out)


def agrupa(filas):
    fs = []
    for _, p, _ in filas:
        if fs and fs[-1][0] == p:
            fs[-1][1] += 1
        else:
            fs.append([p, 1])
    return [tuple(x) for x in fs]


def columna(n):
    filas = factores(n)
    cuerpo = r" \\ ".join(f"{num(m)} & {pc(p)} & {{\\scriptstyle\\color{{mpnMuted}}\\text{{{mot}}}}}"
                          for m, p, mot in filas)
    return (r"$\begin{array}[t]{@{}r|l@{\hspace{10pt}}l@{}}" + cuerpo + r" \\ 1 & & \end{array}$", filas)


def solucion(tipo, *a):
    if tipo == "factoriza":
        n, = a
        col, filas = columna(n)
        fs = agrupa(filas)
        largo = " \\cdot ".join(pc(p) for _, p, _ in filas)
        res = potencias(fs, color=False)
        sol = (col + r"\par\vspace{3pt}" + f"${num(n)} = {largo}$" + r"\par "
               + f"${num(n)} = \\res{{{res}}}$")
        return f"${num(n)}$", sol, f"$\\res{{{res}}}$"
    raise ValueError(tipo)


# ── Banco de exámenes ──
# Sin motor de operaciones: solucion() calcula y escribe cada ejercicio.
MOTOR = None
FICHA_APROBADA = EJERCICIOS


def numero(r, primos, nfac, lo, hi):
    """Un número entre lo y hi que sea producto de nfac primos (con repetición) de la lista."""
    while True:
        n = 1
        for _ in range(nfac):
            n *= r.choice(primos)
        if lo <= n <= hi:
            return ("factoriza", n)


RECETAS = [
    {"id": "numeros-pequenos", "nivel": 1, "ejemplos": [1, 2, 3, 4, 5, 6], "descripcion": "Números pequeños",
     "crear": lambda r: numero(r, (2, 3, 5, 7), r.choice((2, 3, 4)), 12, 60)},
    {"id": "dos-y-tres-cifras", "nivel": 2, "ejemplos": [7, 8, 9, 10, 11, 12],
     "descripcion": "Números de dos y tres cifras", "crear": lambda r: numero(r, (2, 3, 5, 7), r.choice((3, 4, 5, 6)), 60, 300)},
    {"id": "numeros-grandes", "nivel": 3, "ejemplos": [13, 14, 15, 16, 17, 18],
     "descripcion": "Números más grandes, con los primos 7 y 11",
     "crear": lambda r: numero(r, (2, 3, 5, 7, 11), r.choice((4, 5, 6)), 300, 1200)},
]


def valido(receta, item, lineas=None, resultado=None):
    n = item[1]
    distintos = len(agrupa(factores(n)))
    return distintos >= 2


def ejercicio(receta, item):
    if not valido(receta, item):
        return None
    enunciado, sol, resumen = solucion(*item)
    return {"datos": list(item), "enunciado": enunciado, "solucion": sol, "resumen": resumen}
