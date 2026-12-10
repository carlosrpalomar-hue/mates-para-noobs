"""Recetas de la ficha aritmetica-03 · Sumas y restas de números enteros (1º ESO).

Cada receta es un TIPO de ejercicio de la ficha: una regla que inventa números nuevos.
- 'forma': cómo es el ejercicio (n = número, o = + o -). Los de la ficha aprobada cumplen su forma.
- 'crear(r)': devuelve un enunciado nuevo con números al azar (r = random.Random).
El motor (motor_enteros.py) lo resuelve paso a paso y lo comprueba; si algo no cumple las
condiciones de 'valido', se descarta y se prueba con otros números.
"""
import re

FICHA = {
    "id": "aritmetica-03",
    "titulo": "Sumas y restas de números enteros",
    "curso": "1º ESO",
    "bloque": "Aritmética y Números",
    "instruccion": "Calcula",
}


# Los 18 ejercicios de la ficha aprobada (10-12-2026). Cada uno es un ejemplo de su receta.
FICHA_APROBADA = {
    1: "5 - 9", 2: "-6 - 7", 3: "-8 + 15",
    4: "(+6) + (-11)", 5: "(-4) - (-9)", 6: "(-7) - (+5)",
    7: "8 - 12 + 5", 8: "-3 + 7 - 10 + 2", 9: "-15 + 6 - 4 + 20",
    10: "(+9) + (-4) - (+7)", 11: "(-5) - (-8) + (-6)", 12: "(-2) - (+9) - (-14) + (-1)",
    13: "10 - (4 - 9)", 14: "(-6 + 2) - (3 - 8)", 15: "-(7 - 12) + (-3 - 4) + 6",
    16: "8 - [5 - (2 - 7)]", 17: "-[-4 + (6 - 9)] - 5", 18: "(-3 - 5) - [2 - (-6 + 1)] + 10",
}


def o(r):
    return r.choice("+-")


def n(r, a=2, b=15):
    return r.randint(a, b)


def sn(r, a=2, b=15):
    """Número con signo a la vista, para poner entre paréntesis: (+6), (-11)."""
    return f"({o(r)}{n(r, a, b)})"


def primero(r, a=2, b=15):
    """Primer número de una expresión o de un paréntesis: puede ser negativo."""
    return f"{'-' if r.random() < 0.5 else ''}{n(r, a, b)}"


def cadena(r, k, a=2, b=15):
    return primero(r, a, b) + "".join(f" {o(r)} {n(r, a, b)}" for _ in range(k - 1))


RECETAS = [
    # ── Nivel 1 ──
    {"id": "dos-numeros", "nivel": 1, "ejemplos": [1, 2, 3],
     "descripcion": "Sumar o restar dos enteros sin paréntesis",
     "forma": ["n o n"],
     "crear": lambda r: r.choice([f"{n(r)} - {n(r)}", f"-{n(r)} - {n(r)}", f"-{n(r)} + {n(r)}"])},
    {"id": "dos-numeros-parentesis", "nivel": 1, "ejemplos": [4, 5, 6],
     "descripcion": "Sumar o restar dos enteros entre paréntesis",
     "forma": ["(n) o (n)"],
     "crear": lambda r: f"{sn(r)} {o(r)} {sn(r)}"},
    # ── Nivel 2 ──
    {"id": "cadena", "nivel": 2, "ejemplos": [7, 8],
     "descripcion": "Varios números seguidos, de izquierda a derecha",
     "forma": ["n o n o n", "n o n o n o n"],
     "crear": lambda r: cadena(r, r.choice([3, 4]))},
    {"id": "cadena-agrupando", "nivel": 2, "ejemplos": [9], "agrupar": True,
     "descripcion": "Varios números seguidos, juntando positivos y negativos",
     "forma": ["n o n o n o n"],
     "crear": lambda r: cadena(r, 4, 2, 20)},
    {"id": "cadena-parentesis", "nivel": 2, "ejemplos": [10, 11],
     "descripcion": "Tres enteros entre paréntesis: quitar paréntesis y operar",
     "forma": ["(n) o (n) o (n)"],
     "crear": lambda r: f"{sn(r)} {o(r)} {sn(r)} {o(r)} {sn(r)}"},
    {"id": "cadena-parentesis-agrupando", "nivel": 2, "ejemplos": [12], "agrupar": True,
     "descripcion": "Cuatro enteros entre paréntesis: quitar paréntesis y juntar",
     "forma": ["(n) o (n) o (n) o (n)"],
     "crear": lambda r: f"{sn(r)} {o(r)} {sn(r)} {o(r)} {sn(r, 2, 20)} {o(r)} {sn(r)}"},
    # ── Nivel 3 ──
    {"id": "numero-y-parentesis", "nivel": 3, "ejemplos": [13],
     "descripcion": "Un número y un paréntesis con una operación dentro",
     "forma": ["n o (n o n)"],
     "crear": lambda r: f"{n(r)} {o(r)} ({cadena(r, 2)})"},
    {"id": "dos-parentesis", "nivel": 3, "ejemplos": [14],
     "descripcion": "Dos paréntesis con una operación dentro de cada uno",
     "forma": ["(n o n) o (n o n)"],
     "crear": lambda r: f"({cadena(r, 2)}) {o(r)} ({cadena(r, 2)})"},
    {"id": "menos-parentesis", "nivel": 3, "ejemplos": [15],
     "descripcion": "Un menos delante de un paréntesis, otro paréntesis y un número",
     "forma": ["-(n o n) o (n o n) o n"],
     "crear": lambda r: f"-({cadena(r, 2)}) {o(r)} ({cadena(r, 2)}) {o(r)} {n(r)}"},
    {"id": "corchete", "nivel": 3, "ejemplos": [16],
     "descripcion": "Un número y un corchete con un paréntesis dentro",
     "forma": ["n o [n o (n o n)]"],
     "crear": lambda r: f"{n(r)} {o(r)} [{n(r)} {o(r)} ({cadena(r, 2)})]"},
    {"id": "menos-corchete", "nivel": 3, "ejemplos": [17],
     "descripcion": "Un menos delante de un corchete con un paréntesis dentro",
     "forma": ["-[n o (n o n)] o n"],
     "crear": lambda r: f"-[{primero(r)} {o(r)} ({cadena(r, 2)})] {o(r)} {n(r)}"},
    {"id": "parentesis-y-corchete", "nivel": 3, "ejemplos": [18],
     "descripcion": "Un paréntesis, un corchete con otro paréntesis dentro y un número",
     "forma": ["(n o n) o [n o (n o n)] o n"],
     "crear": lambda r: f"({cadena(r, 2)}) {o(r)} [{n(r)} {o(r)} ({cadena(r, 2)})] {o(r)} {n(r)}"},
]


def forma(texto):
    """'(-3 - 5) - [2 - (-6 + 1)] + 10' -> '(n o n) o [n o (n o n)] o n'"""
    s = re.sub(r"(?<=[(\[])[+-](?=\d)", "", texto.replace(" ", ""))   # signo pegado tras ( o [
    s = re.sub(r"^-(?=\d)", "", s)                                      # primer número negativo
    s = re.sub(r"\d+", "n", s)
    s = re.sub(r"(?<=[n)\]])[+-]", " o ", s)
    return s


def valido(receta, texto, lineas, resultado):
    """Condiciones de una variante: resultado limpio y pasos sin números grandes ni ceros."""
    if resultado == 0 or abs(resultado) > 20:
        return False
    # Que practique enteros: algún número negativo en el enunciado, en un paso o en el resultado
    # (fuera «3 - 2», «11 + 9 - 2» o «(+9) + (+8) + (+3)»; vale «8 - 12 + 5», que pasa por -4)
    textos = [texto] + [re.sub("[\x01-\x04]", "", t) for t, _ in lineas]
    if resultado > 0 and not any(re.search(r"(^|[(\[])-\d", t.replace(" ", "")) for t in textos):
        return False
    numeros = [int(x) for texto, _ in lineas for x in re.findall(r"\d+", texto)]
    if any(x == 0 or x > 30 for x in numeros):
        return False
    # Niveles 2 y 3 con paréntesis: tiene que haber que quitar alguno con la regla de los signos
    # (si todos los paréntesis salen positivos, el ejercicio no practica lo importante)
    if "(" in receta["forma"][0] and not any(nt.startswith("$") or nt == "quitamos paréntesis" for _, nt in lineas):
        return False
    return True
