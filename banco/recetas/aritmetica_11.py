"""Ejercicios de la ficha aritmetica-11 · Máximo común divisor (1º ESO).

Igual que el mcm (aritmetica-10), con la descomposición en factores primos: cada número en su columna,
sus factorizaciones con potencias y el mcd con solo los primos comunes, cada uno con su menor exponente.
En las factorizaciones, la potencia elegida (primo y exponente) va en el color de su primo y las demás en gris.
Si no hay primos comunes, el mcd es 1 (números primos entre sí).
"""
from math import gcd

from recetas.aritmetica_08 import num
from recetas.aritmetica_09 import COLOR, agrupa, factores
from recetas.aritmetica_10 import GRIS, columna, potencia

FICHA = {
    "id": "aritmetica-11",
    "titulo": "Máximo común divisor",
    "curso": "1º ESO",
    "bloque": "Aritmética y Números",
    "instruccion": "Calcula",
}

EJERCICIOS = {
    # Nivel 1: parejas de números pequeños
    1: ("mcd", (6, 9)),
    2: ("mcd", (8, 12)),
    3: ("mcd", (10, 15)),
    4: ("mcd", (12, 16)),
    5: ("mcd", (18, 24)),
    6: ("mcd", (14, 21)),
    # Nivel 2: parejas de números más grandes (una sin primos comunes)
    7: ("mcd", (36, 48)),
    8: ("mcd", (60, 90)),
    9: ("mcd", (72, 108)),
    10: ("mcd", (84, 126)),
    11: ("mcd", (150, 225)),
    12: ("mcd", (28, 45)),
    # Nivel 3: tres, cuatro y cinco números
    13: ("mcd", (12, 18, 30)),
    14: ("mcd", (24, 36, 60)),
    15: ("mcd", (30, 45, 75)),
    16: ("mcd", (12, 18, 24, 30)),
    17: ("mcd", (40, 60, 80, 100)),
    18: ("mcd", (24, 36, 48, 60, 72)),
}


def elegidas(nums):
    """Para cada primo común, el número (índice) donde tiene su menor exponente (el primero si empatan)."""
    tablas = [dict(agrupa(factores(n))) for n in nums]
    comunes = set(tablas[0]).intersection(*tablas[1:])
    menor = {}
    for p in sorted(comunes):
        i = min(range(len(nums)), key=lambda k: (tablas[k][p], k))
        menor[p] = (i, tablas[i][p])
    return menor


def partes(nums):
    """(columnas, factorizaciones, línea del mcd) para el ejemplo del repaso."""
    s = solucion("mcd", nums)[1]
    cols, resto = s.split(r"\par\vspace{3pt}", 1)
    facts, final = resto.split(r"\par\vspace{2pt}", 1)
    return cols, facts.replace(r"\par ", r",\ "), final


def solucion(tipo, nums):
    assert tipo == "mcd"
    menor = elegidas(nums)
    m = gcd(*nums)
    cols = r"\hspace{14pt}".join(columna(n) for n in nums)
    lineas = []
    for i, n in enumerate(nums):
        trozos = [potencia(p, e, COLOR.get(p, "mpnNavy") if p in menor and menor[p][0] == i else GRIS)
                  for p, e in agrupa(factores(n))]
        lineas.append(f"${num(n)} = {' \\cdot '.join(trozos)}$")
    nombre = f"\\mathrm{{mcd}}({', '.join(map(num, nums))})"
    cabeza = cols + r"\par\vspace{3pt}" + r"\par ".join(lineas) + r"\par\vspace{2pt}"
    if not menor:   # sin primos comunes
        return (f"${nombre}$",
                cabeza + r"{\scriptsize\color{mpnMuted} no tienen ningún primo común}\par " + f"${nombre} = \\res{{1}}$",
                r"$\res{1}$")
    pot = " \\cdot ".join(potencia(p, e, COLOR.get(p, "mpnNavy")) for p, (_, e) in menor.items())
    valores = [p ** e for p, (_, e) in menor.items()]
    calc = ""
    if len(valores) > 1:
        if any(e > 1 for _, (_, e) in menor.items()):        # si no hay potencias, este paso repetiría lo mismo
            calc = " = " + " \\cdot ".join(map(str, valores))
        acc, resto = valores[0], valores[1:]
        while len(resto) > 1:
            acc *= resto.pop(0)
            calc += " = " + " \\cdot ".join([str(acc)] + [str(v) for v in resto])
    if len(valores) == 1:   # un solo primo común: mcd = 2^3 = 8, o directamente mcd = 5
        final = f"${nombre} = {pot} = \\res{{{num(m)}}}$" if m not in menor else f"${nombre} = \\res{{{m}}}$"
    else:
        # en una línea si cabe entera; si no, en dos (potencias y cuentas) para que no se corte.
        # Ancho aproximado en caracteres: parejas en 3 columnas, el nivel 3 en 2 columnas.
        plano = (f"mcd({', '.join(map(str, nums))}) = "
                 + "·".join(f"{p}{e if e > 1 else ''}" for p, (_, e) in menor.items()) + calc.replace(" \\cdot ", "·") + f" = {m}")
        if len(plano) <= (34 if len(nums) == 2 else 55):
            final = f"${nombre} = {pot}{calc} = \\res{{{num(m)}}}$"
        else:
            final = f"${nombre} = {pot}$" + r"\par " + f"${calc} = \\res{{{num(m)}}}$"
    return f"${nombre}$", cabeza + final, f"$\\res{{{num(m)}}}$"


# ---------------------------------------------------------------------------
# Recetas para el generador de exámenes: números con pocos primos pequeños
# ---------------------------------------------------------------------------
def numero(r, primos, lo, hi):
    while True:
        n = 1
        for _ in range(r.choice((2, 3, 4, 5))):
            n *= r.choice(primos)
        if lo <= n <= hi:
            return n


def grupo(r, k, primos, lo, hi):
    while True:
        ns = tuple(sorted({numero(r, primos, lo, hi) for _ in range(k)}))
        if len(ns) == k and (gcd(*ns) > 1 or (k == 2 and r.random() < 0.1)):   # alguna vez, primos entre sí
            return ("mcd", ns)


RECETAS = [
    {"id": "parejas-pequenas", "nivel": 1, "ejemplos": [1, 2, 3, 4, 5, 6], "descripcion": "Parejas de números pequeños",
     "crear": lambda r: grupo(r, 2, (2, 3, 5, 7), 4, 30)},
    {"id": "parejas-grandes", "nivel": 2, "ejemplos": [7, 8, 9, 10, 11, 12], "descripcion": "Parejas de números más grandes",
     "crear": lambda r: grupo(r, 2, (2, 3, 5, 7), 24, 240)},
    {"id": "tres-numeros", "nivel": 3, "ejemplos": [13, 14, 15], "descripcion": "Tres números",
     "crear": lambda r: grupo(r, 3, (2, 3, 5), 12, 120)},
    {"id": "cuatro-y-cinco-numeros", "nivel": 3, "ejemplos": [16, 17, 18], "descripcion": "Cuatro o cinco números",
     "crear": lambda r: grupo(r, r.choice((4, 5)), (2, 3, 5), 12, 120)},
]


def valido(receta, item, lineas=None, resultado=None):
    return gcd(*item[1]) not in item[1]   # que ninguno divida a todos los demás (sería trivial)


def ejercicio(receta, item):
    if not valido(receta, item):
        return None
    enunciado, sol, resumen = solucion(*item)
    return {"datos": list(item[1]), "enunciado": enunciado, "solucion": sol, "resumen": resumen}


MOTOR = None
FICHA_APROBADA = EJERCICIOS
