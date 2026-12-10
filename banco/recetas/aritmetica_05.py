"""Recetas de la ficha aritmetica-05 · Operaciones combinadas con números enteros (1º ESO).

Cada receta es un TIPO de ejercicio de la ficha aprobada. Sus 'forma' son los esquemas de los
ejercicios de la ficha (n = número, p = número con signo entre paréntesis); 'crear' elige un
esquema y lo rellena con números al azar. El motor (motor_combinadas.py) lo resuelve y comprueba,
y se descartan las variantes con divisiones no exactas, pasos que dan 0 o números grandes.
"""
import re

MOTOR = "motor_combinadas"

FICHA = {
    "id": "aritmetica-05",
    "titulo": "Operaciones combinadas con números enteros",
    "curso": "1º ESO",
    "bloque": "Aritmética y Números",
    "instruccion": "Calcula",
}

# Los 18 ejercicios de la ficha aprobada (10-12-2026)
FICHA_APROBADA = {
    1: "5 + 3 · (-2)", 2: "12 - 4 · 5", 3: "(-18) : 3 + 7",
    4: "-9 - 20 : (-4)", 5: "2 · (-7) - (-3)", 6: "(-24) : (-6) - 9",
    7: "3 · (-4) + 15 : (-5)", 8: "-8 + 6 · (-2) - 10", 9: "20 : (-4) - 3 · (-6)",
    10: "7 - 2 · (-3) · (-1) + 8", 11: "(-36) : 4 : (-3) - 5", 12: "(-4) · 5 + 30 : (-6) - (-12)",
    13: "6 - 2 · (5 - 9)", 14: "(-3) · (4 - 7) + (8 - 20) : 4", 15: "15 : (-3 - 2) - 4 · (-2 + 6)",
    16: "10 - [3 · (-2) + 4]", 17: "(-2) · [5 - (1 - 4)]", 18: "[12 - 3 · (-2)] : (-6) + (-4) · (3 - 5)",
}


def forma(texto):
    return re.sub(r"\d+", "n", re.sub(r"\([+-]\d+\)", "p", texto))


def rellenar(r, esquema):
    """Pone números al azar en un esquema. Un número que va a dividirse es más grande."""
    out, i = "", 0
    while i < len(esquema):
        ch = esquema[i]
        if ch in "np":
            dividendo = esquema[i + 1:].lstrip().startswith(":")
            # junto a · o : nunca un 1 (multiplicar o dividir por 1 no practica nada)
            con_md = dividendo or esquema[i + 1:].lstrip()[:1] == "·" or out.rstrip()[-1:] in ("·", ":")
            v = r.randint(2, 60) if dividendo else r.randint(2 if con_md else 1, 12)
            out += str(v) if ch == "n" else f"({r.choice('+-')}{v})"
        else:
            out += ch
        i += 1
    return out


def receta(id_, nivel, ejemplos, descripcion):
    formas = sorted({forma(FICHA_APROBADA[i]) for i in ejemplos})
    return {"id": id_, "nivel": nivel, "ejemplos": ejemplos, "descripcion": descripcion, "forma": formas,
            "crear": lambda r: rellenar(r, r.choice(formas))}


RECETAS = [
    receta("multiplicar-y-sumar", 1, [1, 2, 5], "Una multiplicación y una suma o resta"),
    receta("dividir-y-sumar", 1, [3, 4, 6], "Una división y una suma o resta"),
    receta("dos-operaciones", 2, [7, 9, 12], "Dos multiplicaciones o divisiones y sumas o restas"),
    receta("cadena-y-suma", 2, [8, 10, 11], "Varias multiplicaciones o divisiones seguidas y sumas o restas"),
    receta("con-parentesis", 3, [13, 14, 15], "Paréntesis con operaciones, después el resto en orden"),
    receta("con-corchetes", 3, [16, 17, 18], "Corchetes con operaciones dentro, de dentro hacia fuera"),
]


def valido(receta, texto, lineas, resultado):
    if resultado == 0 or abs(resultado) > 40:
        return False
    numeros = [int(x) for t, _ in lineas for x in re.findall(r"\d+", t)]
    if max(numeros) > 100 or 0 in numeros:
        return False
    if len(re.findall(r"\b1\b", texto)) > 1:       # nada de muchos unos
        return False
    return "-" in texto
