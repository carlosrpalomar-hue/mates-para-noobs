"""Ejercicios de la ficha ecuaciones-25 · Problemas de trasvases (tinajas) (1º ESO).

Adaptación a 1º de la ficha Nº 18 (ecuaciones-05), con el modelo de la Nº 105 (edades):
«Datos» en una tabla «Al principio · Después», la ecuación resuelta con los pasos de colores
y la «Respuesta» con lo que tenía cada recipiente al principio (sin comprobación).
Las ecuaciones sin fracciones usan el motor de la 104 (ecuaciones_22); con fracciones, el de la 113 (ecuaciones_24).
"""
import re
from fractions import Fraction as F

from recetas.aritmetica_17 import d
from recetas.ecuaciones_21 import N, P, X
from recetas.ecuaciones_22 import solucion as sol_104
from recetas.ecuaciones_24 import Q, resolver as resolver_q
from recetas.ecuaciones_24 import solucion as sol_113

MOTOR = None

FICHA = {
    "id": "ecuaciones-25",
    "titulo": "Problemas de trasvases (tinajas)",
    "curso": "1º ESO",
    "bloque": "Ecuaciones y Sistemas",
    "instruccion": "Plantea y resuelve",
}

VECES = {2: "el doble", 3: "el triple", 4: "el cuádruple", 5: "el quíntuple"}
UNID = {"L": r"\text{ L}", "€": r"\text{ \euro}", "libros": r"\text{ libros}", "cromos": r"\text{ cromos}", "canicas": r"\text{ canicas}",
        "naranjas": r"\text{ naranjas}", "pegatinas": r"\text{ pegatinas}"}


def tabla(filas, cab=("", "Al principio", "Después")):
    cuerpo = r" \\ ".join(" & ".join([rf"\text{{{f[0]}}}"] + list(f[1:])) for f in filas)
    alin = "l|" + "|".join("c" for _ in cab[1:])
    return (rf"{{\footnotesize\renewcommand{{\arraystretch}}{{1.25}}$\begin{{array}}[t]{{{alin}}}" + " & ".join(rf"\text{{{c}}}" for c in cab)
            + r" \\ \hline " + cuerpo + r"\end{array}$}")


def _min(nombre):
    """En la respuesta, en minúscula salvo los nombres de persona."""
    return nombre if nombre in ("Ana", "Luis", "Carlos", "Marta", "Lucía", "Pablo", "Hugo") else nombre[0].lower() + nombre[1:]


# Cada función recibe los parámetros y devuelve:
#   texto, datos (TeX), izq, der, respuesta [(nombre, valor en función de x)], unidad
# ── Nivel 1 ──
def iguales_veces(n, k, cosa="tinajas"):
    textos = {
        "tinajas": (f"Dos tinajas tienen la misma cantidad de vino. Si pasamos {n} L de la primera a la segunda, "
                    f"la segunda tiene {VECES[k]} que la primera. ¿Cuántos litros tenía cada tinaja?", "1.ª tinaja", "2.ª tinaja", "L"),
        "bidones": (f"Tenemos dos bidones con los mismos litros de aceite. Al echar {n} L del primero en el segundo, "
                    f"el segundo tiene {VECES[k]} que el primero. ¿Cuántos litros había en cada bidón?", "1.er bidón", "2.º bidón", "L"),
        "dinero": (f"Ana y Luis tienen el mismo dinero. Si Ana le da {n} € a Luis, Luis tiene {VECES[k]} que Ana. "
                   f"¿Cuánto dinero tenía cada uno?", "Ana", "Luis", "€"),
    }
    texto, a, b, u = textos[cosa]
    return (texto, tabla([[a, "x", f"x - {n}"], [b, "x", f"x + {n}"]]),
            (X(1), N(n)), (P(k, X(1), N(-n)),), [(_min(a), lambda x: x), (_min(b), lambda x: x)], u)


def veces_iguala(k, n, cosa="depositos"):
    textos = {
        "depositos": (f"El depósito A tiene {VECES[k]} de agua que el depósito B. Si pasamos {n} L de A a B, "
                      f"los dos quedan con la misma cantidad. ¿Cuántos litros tenía cada depósito?", "Depósito A", "Depósito B", "L"),
        "tinajas": (f"Una tinaja grande tiene {VECES[k]} de aceite que una pequeña. Al pasar {n} L de la grande a la pequeña, "
                    f"las dos quedan igual. ¿Cuántos litros tenía cada tinaja?", "Grande", "Pequeña", "L"),
        "libros": (f"En una caja hay {VECES[k]} de libros que en otra. Si pasamos {n} libros de la primera a la segunda, "
                   f"las dos quedan con los mismos. ¿Cuántos libros tenía cada caja?", "1.ª caja", "2.ª caja", "libros"),
    }
    texto, a, b, u = textos[cosa]
    return (texto, tabla([[a, f"{k}x", f"{k}x - {n}"], [b, "x", f"x + {n}"]]),
            (X(k), N(-n)), (X(1), N(n)), [(_min(a), lambda x: k * x), (_min(b), lambda x: x)], u)


# ── Nivel 2 ──
def mas_veces(m, n, k):
    """A tiene m más que B; pasamos n de B a A y A queda con k veces B."""
    return (f"El bidón A tiene {m} L más que el bidón B. Si pasamos {n} L de B a A, el bidón A tiene {VECES[k]} "
            f"que el B. ¿Cuántos litros tenía cada bidón?",
            tabla([["Bidón A", f"x + {m}", f"x + {m} + {n}"], ["Bidón B", "x", f"x - {n}"]]),
            (X(1), N(m), N(n)), (P(k, X(1), N(-n)),), [("bidón A", lambda x: x + m), ("bidón B", lambda x: x)], "L")


def suma_iguala(s, n):
    return (f"Entre dos tinajas hay {s} L de vino. Si pasamos {n} L de la primera a la segunda, las dos quedan igual. "
            f"¿Cuántos litros tenía cada tinaja?",
            tabla([["1.ª tinaja", "x", f"x - {n}"], ["2.ª tinaja", f"{s} - x", f"{s} - x + {n}"]]),
            (X(1), N(-n)), (N(s), X(-1), N(n)), [("1.ª", lambda x: x), ("2.ª", lambda x: s - x)], "L")


def veces_veces(k1, n, k2):
    """A tiene k1 veces B; pasamos n de B a A y A queda con k2 veces B."""
    return (f"La pecera A tiene {VECES[k1]} de agua que la pecera B. Al pasar {n} L de B a A, la pecera A tiene "
            f"{VECES[k2]} que la B. ¿Cuántos litros tenía cada una?",
            tabla([["Pecera A", f"{k1}x", f"{k1}x + {n}"], ["Pecera B", "x", f"x - {n}"]]),
            (X(k1), N(n)), (P(k2, X(1), N(-n)),), [("pecera A", lambda x: k1 * x), ("pecera B", lambda x: x)], "L")


def dinero_mas(m, n, k):
    """Carlos tiene m € más que Marta; Carlos le da n € y queda con k veces lo de Marta."""
    return (f"Carlos tiene {m} € más que Marta. Si Carlos le da {n} € a Marta, Carlos sigue teniendo {VECES[k]} "
            f"que ella. ¿Cuánto dinero tenía cada uno?",
            tabla([["Carlos", f"x + {m}", f"x + {m} - {n}"], ["Marta", "x", f"x + {n}"]]),
            (X(1), N(m), N(-n)), (P(k, X(1), N(n)),), [("Carlos", lambda x: x + m), ("Marta", lambda x: x)], "€")


def suma_veces(s, n, k):
    """Entre dos cajas hay s libros; pasamos n de la 1.ª a la 2.ª y la 2.ª queda con k veces la 1.ª."""
    return (f"Dos estanterías tienen {s} libros en total. Si pasamos {n} libros de la primera a la segunda, la segunda tiene "
            f"{VECES[k]} que la primera. ¿Cuántos libros había en cada estantería?",
            tabla([["1.ª estantería", "x", f"x - {n}"], ["2.ª estantería", f"{s} - x", f"{s} - x + {n}"]]),
            (N(s), X(-1), N(n)), (P(k, X(1), N(-n)),), [("1.ª", lambda x: x), ("2.ª", lambda x: s - x)], "libros")


def veces_baja(k1, n, k2):
    """La grande tiene k1 veces la pequeña; pasamos n de la grande a la pequeña y la grande queda con k2 veces."""
    return (f"Una tinaja grande tiene {VECES[k1]} de aceite que una pequeña. Al pasar {n} L de la grande a la pequeña, "
            f"la grande tiene {VECES[k2]} que la pequeña. ¿Cuántos litros tenía cada tinaja?",
            tabla([["Grande", f"{k1}x", f"{k1}x - {n}"], ["Pequeña", "x", f"x + {n}"]]),
            (X(k1), N(-n)), (P(k2, X(1), N(n)),), [("grande", lambda x: k1 * x), ("pequeña", lambda x: x)], "L")


# ── Nivel 3 ──
def suma_veces_tinajas(s, n, k):
    return (f"Entre Lucía y Pablo tienen {s} canicas. Si Lucía le da {n} canicas a Pablo, Pablo tiene "
            f"{VECES[k]} que Lucía. ¿Cuántas canicas tenía cada uno?",
            tabla([["Lucía", "x", f"x - {n}"], ["Pablo", f"{s} - x", f"{s} - x + {n}"]]),
            (N(s), X(-1), N(n)), (P(k, X(1), N(-n)),), [("Lucía", lambda x: x), ("Pablo", lambda x: s - x)], "canicas")


def fraccion_queda(n, a, b):
    """Iguales; pasamos n y en la primera queda a/b de lo de la segunda."""
    return (f"Dos bidones tienen la misma cantidad de agua. Al pasar {n} L del primero al segundo, en el primero "
            f"quedan los $\\frac{{{a}}}{{{b}}}$ de lo que hay en el segundo. ¿Cuántos litros tenía cada bidón?",
            tabla([["1.er bidón", "x", f"x - {n}"], ["2.º bidón", "x", f"x + {n}"]]),
            (X(1), N(-n)), (Q(a, b, X(1), N(n)),), [("1.º", lambda x: x), ("2.º", lambda x: x)], "L")


def tres_garrafas(n1, n2, k):
    return (f"Tres huchas A, B y C tienen el mismo dinero. Pasamos {n1} € de A a B y después {n2} € de B a C. "
            f"Al final, C tiene {VECES[k]} que A. ¿Cuánto dinero tenía cada hucha?",
            tabla([["A", "x", f"x - {n1}"], ["B", "x", f"x + {n1} - {n2}"], ["C", "x", f"x + {n2}"]]),
            (X(1), N(n2)), (P(k, X(1), N(-n1)),), [("cada hucha", lambda x: x)], "€")


def dos_pasos(k1, n, m, k2):
    """A = k1·B; pasamos n de A a B y luego sacamos m de B; al final A = k2·B."""
    return (f"La caja A tiene {VECES[k1]} de naranjas que la caja B. Pasamos {n} naranjas de A a B y luego nos comemos "
            f"{m} de las de B. Al final, A tiene {VECES[k2]} que B. ¿Cuántas naranjas tenía cada caja?",
            tabla([["Caja A", f"{k1}x", f"{k1}x - {n}"], ["Caja B", "x", f"x + {n} - {m}"]]),
            (X(k1), N(-n)), (P(k2, X(1), N(n), N(-m)),), [("caja A", lambda x: k1 * x), ("caja B", lambda x: x)], "naranjas")


def parte_iguala(s, b):
    """Entre dos cajas hay s cromos; pasamos 1/b de la primera a la segunda y quedan iguales."""
    parte = {2: "la mitad", 3: "la tercera parte", 4: "la cuarta parte", 5: "la quinta parte"}[b]
    return (f"Marta y Hugo tienen {s} pegatinas entre los dos. Si Marta le da {parte} de sus pegatinas a Hugo, "
            f"los dos quedan con las mismas. ¿Cuántas pegatinas tenía cada uno?",
            tabla([["Marta", "x", rf"x - \frac{{x}}{{{b}}}"], ["Hugo", f"{s} - x", rf"{s} - x + \frac{{x}}{{{b}}}"]]),
            (X(1), Q(-1, b, X(1))), (N(s), X(-1), Q(1, b, X(1))), [("Marta", lambda x: x), ("Hugo", lambda x: s - x)], "pegatinas")


def parte_diferencia(b, m):
    """Iguales; pasamos 1/b de la primera a la segunda y la segunda queda con m más."""
    parte = {2: "la mitad", 3: "la tercera parte", 4: "la cuarta parte", 5: "la quinta parte"}[b]
    return (f"Tenemos dos tinajas con la misma cantidad de vino. Pasamos {parte} del vino de la primera a la segunda, "
            f"y ahora la segunda tiene {m} L más que la primera. ¿Cuántos litros tenía cada tinaja?",
            tabla([["1.ª tinaja", "x", rf"x - \frac{{x}}{{{b}}}"], ["2.ª tinaja", "x", rf"x + \frac{{x}}{{{b}}}"]]),
            (X(1), Q(1, b, X(1))), (X(1), Q(-1, b, X(1)), N(m)), [("1.ª", lambda x: x), ("2.ª", lambda x: x)], "L")


PROBLEMAS = {f.__name__: f for f in (iguales_veces, veces_iguala, mas_veces, suma_iguala, veces_veces, dinero_mas,
                                    suma_veces, veces_baja, suma_veces_tinajas, fraccion_queda, tres_garrafas,
                                    dos_pasos, parte_iguala, parte_diferencia)}


def _con_q(izq, der):
    return any(t[0] == "q" for t in izq + der)


def resolver(izq, der):
    """x (con o sin fracciones), comprobada con el motor de la 113."""
    x, *_ = resolver_q(izq, der)
    return x


def respuesta(resp, x, u):
    partes = []
    for nombre, f in resp:
        partes.append(f"{nombre}: $\\res{{{d(f(x))}}}{UNID[u]}$")
    return ", ".join(partes)


def solucion(clave, *params):
    texto, datos, izq, der, resp, u = PROBLEMAS[clave](*params)
    x = resolver(izq, der)
    _, sol, _ = (sol_113 if _con_q(izq, der) else sol_104)(izq, der)
    sol = sol.split(r"\par\nobreak{\footnotesize\textit{Comprobación:}")[0]
    # x = 48/2 y x = 24 en una sola línea: x = 48/2 = 24
    sol = re.sub(r"(x = \\dfrac\{[^&]*?\}) & ([^&]*?) \\\\\[2pt\] x = (\\res\{[^}]*\}) & ", r"\1 = \3 & \2", sol)
    cuerpo = (r"{\footnotesize\textit{Datos:}}\par\nobreak" + datos + r"\par\vspace{3pt}" + sol
              + r"\par\nobreak{\footnotesize\textit{Respuesta:} al principio, " + respuesta(resp, x, u) + "}")
    return texto, cuerpo, respuesta(resp, x, u)


EJERCICIOS = {
    # Nivel 1: el que da pierde y el que recibe gana (empiezan iguales, o uno es el doble o el triple)
    1: ("veces_iguala", 2, 10, "depositos"),
    2: ("veces_iguala", 3, 30, "tinajas"),
    3: ("iguales_veces", 10, 2, "tinajas"),
    4: ("iguales_veces", 6, 3, "dinero"),
    5: ("veces_iguala", 2, 8, "libros"),
    6: ("iguales_veces", 15, 4, "bidones"),
    # Nivel 2: cantidades distintas al principio (más, doble, suma)
    7: ("suma_iguala", 60, 10),
    8: ("mas_veces", 18, 4, 2),
    9: ("veces_veces", 3, 8, 5),
    10: ("dinero_mas", 30, 5, 2),
    11: ("suma_veces", 90, 10, 2),
    12: ("veces_baja", 4, 10, 2),
    # Nivel 3: tres recipientes, dos pasos y fracciones
    13: ("suma_veces_tinajas", 80, 5, 3),
    14: ("tres_garrafas", 9, 3, 2),
    15: ("dos_pasos", 4, 10, 5, 2),
    16: ("fraccion_queda", 4, 2, 3),
    17: ("parte_iguala", 40, 3),
    18: ("parte_diferencia", 3, 40),
}


# ---------------------------------------------------------------------------
# Recetas para el generador de exámenes
# ---------------------------------------------------------------------------
def nivel1(r):
    forma = r.choice(["iguales_veces", "veces_iguala"])
    if forma == "iguales_veces":
        k = r.choice([2, 3, 4])
        n = r.randint(2, 15)
        # x + n = k(x - n) → x = n(k + 1)/(k - 1)
        return ("iguales_veces", n, k, r.choice(["tinajas", "bidones", "dinero"]))
    k = r.choice([2, 3])
    x = r.randint(4, 30)
    # kx - n = x + n → n = (k - 1)x/2
    return ("veces_iguala", k, F((k - 1) * x, 2), r.choice(["depositos", "tinajas", "libros"]))


def nivel2(r):
    forma = r.choice(["suma_iguala", "mas_veces", "veces_veces", "dinero_mas", "suma_veces", "veces_baja"])
    x = r.randint(5, 40)
    if forma == "suma_iguala":
        n = r.randint(2, 20)
        return ("suma_iguala", 2 * x - 2 * n, n)                   # x - n = s - x + n
    if forma == "mas_veces":
        k, n = r.choice([2, 3]), r.randint(2, 10)
        # x + m + n = k(x - n) → m = (k - 1)x - (k + 1)n
        return ("mas_veces", (k - 1) * x - (k + 1) * n, n, k)
    if forma == "veces_veces":
        k1, k2 = r.choice([(2, 3), (2, 4), (3, 4), (2, 5), (3, 5)])
        # k1·x + n = k2(x - n) → n = (k2 - k1)x/(k2 + 1)
        return ("veces_veces", k1, F((k2 - k1) * x, k2 + 1), k2)
    if forma == "dinero_mas":
        k, n = 2, r.randint(2, 10)
        # x + m - n = k(x + n) → m = (k - 1)x + (k + 1)n
        return ("dinero_mas", (k - 1) * x + (k + 1) * n, n, k)
    if forma == "suma_veces":
        k, n = r.choice([2, 3]), r.randint(2, 15)
        # s - x + n = k(x - n) → s = (k + 1)x - (k + 1)n
        return ("suma_veces", (k + 1) * x - (k + 1) * n, n, k)
    k1, k2 = r.choice([(3, 2), (4, 2), (5, 2), (4, 3), (5, 3)])
    # k1·x - n = k2(x + n) → n = (k1 - k2)x/(k2 + 1)
    return ("veces_baja", k1, F((k1 - k2) * x, k2 + 1), k2)


def nivel3(r):
    forma = r.choice(["suma_veces_tinajas", "fraccion_queda", "tres_garrafas", "dos_pasos", "parte_iguala", "parte_diferencia"])
    if forma == "suma_veces_tinajas":
        k, x, n = r.choice([2, 3, 4]), r.randint(20, 60), r.randint(5, 20)
        return ("suma_veces_tinajas", (k + 1) * (x - n), n, k)   # s - x + n = k(x - n)
    if forma == "fraccion_queda":
        a, b = r.choice([(1, 2), (1, 3), (2, 3), (2, 5), (3, 5), (1, 4), (3, 4)])
        n = r.randint(3, 20)
        return ("fraccion_queda", n, a, b)
    if forma == "tres_garrafas":
        k, n1, n2 = r.choice([2, 3]), r.randint(5, 20), r.randint(2, 10)
        return ("tres_garrafas", n1, n2, k)
    if forma == "dos_pasos":
        k1, k2 = r.choice([(3, 2), (4, 2), (4, 3), (5, 2)])
        n, m = r.randint(5, 30), r.randint(2, 15)
        return ("dos_pasos", k1, n, m, k2)
    b = r.choice([2, 3, 4, 5])
    x = b * r.randint(4, 20)
    if forma == "parte_iguala":
        return ("parte_iguala", 2 * x - 2 * (x // b), b)          # x - x/b = s - x + x/b
    return ("parte_diferencia", b, 2 * (x // b))                     # (x + x/b) - (x - x/b) = 2x/b


RECETAS = [
    {"id": "trasvase-sencillo", "nivel": 1, "ejemplos": [1, 2, 3, 4, 5, 6],
     "descripcion": "Trasvases entre dos recipientes que empiezan iguales o uno es el doble o el triple", "crear": nivel1},
    {"id": "trasvase-cantidades-distintas", "nivel": 2, "ejemplos": [7, 8, 9, 10, 11, 12],
     "descripcion": "Trasvases con cantidades distintas al principio (más, doble o suma conocida)", "crear": nivel2},
    {"id": "trasvase-tres-pasos-fracciones", "nivel": 3, "ejemplos": [13, 14, 15, 16, 17, 18],
     "descripcion": "Trasvases con tres recipientes, dos pasos o fracciones", "crear": nivel3},
]


def valido(receta, item, lineas=None, resultado=None):
    if any(isinstance(p, F) and p.denominator != 1 for p in item[1:]):
        return False
    item = (item[0],) + tuple(int(p) if isinstance(p, F) else p for p in item[1:])
    try:
        texto, datos, izq, der, resp, u = PROBLEMAS[item[0]](*item[1:])
        x = resolver(izq, der)
    except (ValueError, KeyError, TypeError, ZeroDivisionError):
        return False
    if x.denominator != 1 or x <= 0 or x > 200:
        return False
    if any(isinstance(p, int) and p <= 0 for p in item[1:]):
        return False
    # Nadie se queda sin nada ni en negativo después del trasvase
    despues = {
        "iguales_veces": lambda p: [x - p[0]], "veces_iguala": lambda p: [p[0] * x - p[1]],
        "mas_veces": lambda p: [x - p[1]], "suma_iguala": lambda p: [x - p[1]],
        "veces_veces": lambda p: [x - p[1]], "dinero_mas": lambda p: [x + p[0] - p[1]],
        "suma_veces": lambda p: [x - p[1], p[0] - x], "veces_baja": lambda p: [p[0] * x - p[1]],
        "suma_veces_tinajas": lambda p: [x - p[1], p[0] - x], "fraccion_queda": lambda p: [x - p[0]],
        "tres_garrafas": lambda p: [x - p[0], x + p[0] - p[1]], "dos_pasos": lambda p: [p[0] * x - p[1], x + p[1] - p[2]],
        "parte_iguala": lambda p: [p[0] - x, F(x, p[1]) - int(F(x, p[1]))], "parte_diferencia": lambda p: [F(x, p[0]) - int(F(x, p[0]))],
    }[item[0]](item[1:])
    if item[0] in ("parte_iguala", "parte_diferencia"):
        if despues[-1] != 0 or (item[0] == "parte_iguala" and despues[0] <= 0):
            return False
    elif any(v <= 0 for v in despues):
        return False
    return all(0 < f(x) <= 300 for _, f in resp)


def ejercicio(receta, item):
    if not valido(receta, item):
        return None
    item = (item[0],) + tuple(int(p) if isinstance(p, F) else p for p in item[1:])
    e, sol, res = solucion(*item)
    return {"enunciado": e, "solucion": sol, "resumen": res}


FICHA_APROBADA = EJERCICIOS
