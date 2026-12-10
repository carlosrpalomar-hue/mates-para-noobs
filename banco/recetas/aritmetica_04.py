"""Recetas de la ficha aritmetica-04 · Multiplicaciones y divisiones de números enteros (1º ESO).

Cada receta es un TIPO de ejercicio de la ficha aprobada: una regla que inventa números nuevos
para el generador de exámenes. El motor (motor_enteros_md.py) los resuelve y comprueba;
si un paso no es exacto o sale algo fuera de 'valido', se descarta y se prueba otro.
'forma': p = número entre paréntesis con signo, n = número sin paréntesis.
"""
import math
import re

MOTOR = "motor_enteros_md"

FICHA = {
    "id": "aritmetica-04",
    "titulo": "Multiplicaciones y divisiones de números enteros",
    "curso": "1º ESO",
    "bloque": "Aritmética y Números",
    "instruccion": "Calcula",
}

# Los 18 ejercicios de la ficha aprobada (10-12-2026)
FICHA_APROBADA = {
    1: "(-3) · (+4)", 2: "(-6) · (-5)", 3: "7 · (-2)",
    4: "(+18) : (-3)", 5: "(-35) : (-7)", 6: "(-24) : 6",
    7: "(-2) · (+3) · (-4)", 8: "(-1) · (-5) · (-2) · 3", 9: "(-4) · (+2) · (-1) · (-2)",
    10: "(-60) : (+5) : (-4)", 11: "(+72) : (-6) : (-3)", 12: "(-90) : (-3) : (+5) : (-2)",
    13: "(-24) : (+6) · (-3)", 14: "(+5) · (-8) : (-4)", 15: "(-48) : (-4) : (+3) · (-5)",
    16: "(-7) · [(+20) : (-5)]", 17: "(+9) · (-4) : [(-12) : (+2)]", 18: "[(-8) · (-3)] : [(+6) : (-2)]",
}


def forma(texto):
    t = re.sub(r"\([+-]\d+\)", "p", texto)
    return re.sub(r"\d+", "n", t)


def p(x):
    """Número con signo a la vista: (+6), (-11)."""
    return f"({'+' if x > 0 else '-'}{abs(x)})"


def s(r, a=1, b=9):
    return r.choice([-1, 1]) * r.randint(a, b)


def factor(r, x):
    """Un factor positivo a veces va sin paréntesis ni signo (7 · (-2)); el resto, entre paréntesis."""
    return str(x) if x > 0 and r.random() < 0.3 else p(x)


def cociente(r, q, d):
    """Escribe una división exacta dividendo : divisor con cociente q."""
    return f"{p(q * d)} : {factor(r, d)}"


def mezcla(r):
    """3 o 4 números con · y : mezclados, en orden; las divisiones salen exactas."""
    k = r.choice([3, 4])
    while True:
        ops = [r.choice("·:") for _ in range(k - 1)]
        if "·" in ops and ":" in ops:
            break
    nums = [(op, s(r, 2, 6)) for op in ops]
    # el primero es múltiplo de todos los divisores: así cada división sale exacta
    primero = s(r, 1, 5)
    for op, d in nums:
        if op == ":":
            primero *= abs(d)
    texto = p(primero)
    for op, d in nums:
        texto += f" {op} {p(d)}"
    return texto


RECETAS = [
    # ── Nivel 1 ──
    {"id": "multiplicar-dos", "nivel": 1, "ejemplos": [1, 2, 3],
     "descripcion": "Multiplicar dos enteros",
     "forma": ["p · p", "n · p", "p · n"],
     "crear": lambda r: f"{factor(r, s(r, 2, 9))} · {p(s(r, 2, 9))}"},
    {"id": "dividir-dos", "nivel": 1, "ejemplos": [4, 5, 6],
     "descripcion": "Dividir dos enteros (división exacta)",
     "forma": ["p : p", "p : n"],
     "crear": lambda r: cociente(r, s(r, 2, 9), s(r, 2, 9))},
    # ── Nivel 2 ──
    {"id": "multiplicar-varios", "nivel": 2, "ejemplos": [7, 8, 9],
     "descripcion": "Multiplicar 3 o 4 enteros seguidos, de izquierda a derecha",
     "forma": ["p · p · p", "p · p · p · n", "p · p · p · p"],
     "crear": lambda r: " · ".join(p(s(r, 1, 6)) for _ in range(r.choice([3, 4])))},
    {"id": "dividir-varios", "nivel": 2, "ejemplos": [10, 11, 12],
     "descripcion": "Dividir 3 o 4 enteros seguidos, de izquierda a derecha",
     "forma": ["p : p : p", "p : p : p : p"],
     "crear": lambda r: (lambda ds, q: " : ".join([p(q * math.prod(ds))] + [p(d) for d in ds]))(
         [s(r, 2, 6) for _ in range(r.choice([2, 3]))], s(r, 1, 9))},
    # ── Nivel 3 ──
    {"id": "mezcla-en-orden", "nivel": 3, "ejemplos": [13, 14, 15],
     "descripcion": "Multiplicaciones y divisiones mezcladas, en orden de izquierda a derecha",
     "forma": ["p : p · p", "p · p : p", "p : p : p · p", "p · p : p : p", "p : p · p · p", "p · p · p : p",
               "p : p · p : p", "p · p : p · p"],
     "crear": lambda r: mezcla(r)},
    {"id": "con-corchetes", "nivel": 3, "ejemplos": [16, 17, 18],
     "descripcion": "Multiplicaciones y divisiones con corchetes: primero lo de dentro",
     "forma": ["p · [p : p]", "p : [p · p]", "p · p : [p : p]", "[p · p] : [p : p]", "[p · p] : [p · p]"],
     "crear": lambda r: r.choice([
         lambda: f"{p(s(r, 2, 9))} · [{cociente(r, s(r, 2, 6), s(r, 2, 6))}]",
         lambda: f"{p(s(r, 2, 9))} · {p(s(r, 2, 9))} : [{cociente(r, s(r, 2, 6), s(r, 2, 6))}]",
         lambda: f"[{p(s(r, 2, 9))} · {p(s(r, 2, 9))}] : [{cociente(r, s(r, 2, 6), s(r, 2, 6))}]",
         lambda: f"{p(s(r, 2, 30) * 6)} : [{p(s(r, 2, 3))} · {p(s(r, 2, 3))}]",
     ])()},
]


def valido(receta, texto, lineas, resultado):
    """Resultado limpio y pasos sin números enormes; siempre algún número negativo."""
    if resultado == 0 or abs(resultado) > 60:
        return False
    numeros = [int(x) for t, _ in lineas for x in re.findall(r"\d+", t)] + [abs(resultado)]
    if max(numeros) > 100 or 0 in numeros:
        return False
    if "-" not in texto:
        return False
    # que no todo sea ±1: el 1 como mucho una vez
    if len(re.findall(r"\([+-]1\)", texto)) > 1:
        return False
    return True
