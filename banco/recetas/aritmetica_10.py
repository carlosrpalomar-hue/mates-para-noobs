"""Ejercicios de la ficha aritmetica-10 · Mínimo común múltiplo (1º ESO).

Solo con la descomposición en factores primos: cada número en su columna, sus factorizaciones con
potencias y el mcm con todos los primos, cada uno con su mayor exponente.
En las factorizaciones, la potencia elegida va en el color de su primo y las demás en gris.
"""
from math import lcm

from recetas.aritmetica_08 import num
from recetas.aritmetica_09 import COLOR, agrupa, factores

FICHA = {
    "id": "aritmetica-10",
    "titulo": "Mínimo común múltiplo",
    "curso": "1º ESO",
    "bloque": "Aritmética y Números",
    "instruccion": "Calcula",
}

EJERCICIOS = {
    # Nivel 1: parejas de números pequeños
    1: ("mcm", (4, 6)),
    2: ("mcm", (6, 8)),
    3: ("mcm", (10, 15)),
    4: ("mcm", (9, 12)),
    5: ("mcm", (8, 12)),
    6: ("mcm", (14, 21)),
    # Nivel 2: parejas de números más grandes
    7: ("mcm", (24, 36)),
    8: ("mcm", (30, 45)),
    9: ("mcm", (40, 60)),
    10: ("mcm", (18, 84)),
    11: ("mcm", (48, 72)),
    12: ("mcm", (60, 90)),
    # Nivel 3: tres, cuatro y cinco números
    13: ("mcm", (12, 18, 30)),
    14: ("mcm", (8, 12, 20)),
    15: ("mcm", (15, 20, 24)),
    16: ("mcm", (6, 8, 10, 12)),
    17: ("mcm", (12, 15, 18, 20)),
    18: ("mcm", (4, 6, 8, 9, 12)),
}

GRIS = "mpnMuted"


def columna(n):
    """La división en columna sin notas (ya se aprendió en la ficha de factores primos)."""
    filas = factores(n)
    cuerpo = r" \\ ".join(f"{num(m)} & {{\\color{{{COLOR.get(p, 'mpnNavy')}}}{p}}}" for m, p, _ in filas)
    return r"$\begin{array}[t]{@{}r|l@{}}" + cuerpo + r" \\ 1 & \end{array}$"


def potencia(p, e, color):
    """El primo y su exponente, los dos en el mismo color (se elige esa potencia entera)."""
    return f"{{\\color{{{color}}}{p}" + (f"^{{{e}}}" if e > 1 else "") + "}"


def elegidas(nums):
    """Para cada primo, el número (índice) donde tiene su mayor exponente (el primero si empatan)."""
    mejor = {}
    for i, n in enumerate(nums):
        for p, e in agrupa(factores(n)):
            if p not in mejor or e > mejor[p][1]:
                mejor[p] = (i, e)
    return dict(sorted(mejor.items()))


def partes(nums):
    """(columnas, factorizaciones, línea del mcm) para el ejemplo del repaso."""
    s = solucion("mcm", nums)[1]
    cols, resto = s.split(r"\par\vspace{3pt}", 1)
    facts, final = resto.split(r"\par\vspace{2pt}", 1)
    return cols, facts.replace(r"\par ", r",\ "), final


def solucion(tipo, nums):
    assert tipo == "mcm"
    mejor = elegidas(nums)
    m = lcm(*nums)
    cols = r"\hspace{14pt}".join(columna(n) for n in nums)
    lineas = []
    for i, n in enumerate(nums):
        partes = [potencia(p, e, COLOR.get(p, "mpnNavy") if mejor[p][0] == i else GRIS) for p, e in agrupa(factores(n))]
        lineas.append(f"${num(n)} = {' \\cdot '.join(partes)}$")
    pot = " \\cdot ".join(potencia(p, e, COLOR.get(p, "mpnNavy")) for p, (_, e) in mejor.items())
    valores = [p ** e for p, (_, e) in mejor.items()]
    calc = ""
    if len(valores) > 1:
        if any(e > 1 for _, (_, e) in mejor.items()):        # si no hay potencias, este paso repetiría lo mismo
            calc = " = " + " \\cdot ".join(map(str, valores))
        acc, resto = valores[0], valores[1:]
        while len(resto) > 1:
            acc *= resto.pop(0)
            calc += " = " + " \\cdot ".join([str(acc)] + [str(v) for v in resto])
    nombre = f"\\mathrm{{mcm}}({', '.join(map(num, nums))})"
    # el mcm en dos líneas para que las operaciones no se corten: primero las potencias, después las cuentas
    sol = (cols + r"\par\vspace{3pt}" + r"\par ".join(lineas) + r"\par\vspace{2pt}"
           + f"${nombre} = {pot}$" + r"\par " + f"${calc} = \\res{{{num(m)}}}$")
    return f"${nombre}$", sol, f"$\\res{{{num(m)}}}$"


# ---------------------------------------------------------------------------
# Recetas para el generador de exámenes: números con pocos primos pequeños, que comparten algún factor
# ---------------------------------------------------------------------------
def numero(r, primos, lo, hi):
    while True:
        n = 1
        for _ in range(r.choice((2, 3, 4))):
            n *= r.choice(primos)
        if lo <= n <= hi:
            return n


def grupo(r, k, primos, lo, hi, tope):
    while True:
        ns = tuple(sorted({numero(r, primos, lo, hi) for _ in range(k)}))
        if len(ns) == k and lcm(*ns) <= tope:
            return ("mcm", ns)


RECETAS = [
    {"id": "parejas-pequenas", "nivel": 1, "ejemplos": [1, 2, 3, 4, 5, 6], "descripcion": "Parejas de números pequeños",
     "crear": lambda r: grupo(r, 2, (2, 3, 5, 7), 4, 30, 120)},
    {"id": "parejas-grandes", "nivel": 2, "ejemplos": [7, 8, 9, 10, 11, 12], "descripcion": "Parejas de números más grandes",
     "crear": lambda r: grupo(r, 2, (2, 3, 5, 7), 18, 100, 600)},
    {"id": "tres-numeros", "nivel": 3, "ejemplos": [13, 14, 15], "descripcion": "Tres números",
     "crear": lambda r: grupo(r, 3, (2, 3, 5), 6, 40, 400)},
    {"id": "cuatro-y-cinco-numeros", "nivel": 3, "ejemplos": [16, 17, 18], "descripcion": "Cuatro o cinco números",
     "crear": lambda r: grupo(r, r.choice((4, 5)), (2, 3, 5), 4, 24, 400)},
]


def valido(receta, item, lineas=None, resultado=None):
    ns = item[1]
    if len(ns) == 2:   # en parejas, que compartan algún primo y ninguno sea múltiplo del otro
        a, b = ns
        return lcm(a, b) not in (a, b) and lcm(a, b) != a * b
    return lcm(*ns) not in ns


def ejercicio(receta, item):
    if not valido(receta, item):
        return None
    enunciado, sol, resumen = solucion(*item)
    return {"datos": list(item[1]), "enunciado": enunciado, "solucion": sol, "resumen": resumen}


MOTOR = None
FICHA_APROBADA = EJERCICIOS
