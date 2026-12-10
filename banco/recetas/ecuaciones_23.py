"""Ejercicios de la ficha ecuaciones-23 · Problemas de edades (1º ESO).

Cada problema es (clave, parámetros...). PROBLEMAS[clave] da el enunciado, qué es la x, la ecuación
(en términos del motor de ecuaciones_21: X, N, P) y la respuesta con la edad de cada persona.
La ecuación se resuelve con el motor (notas cortas de ecuaciones_22), sin la comprobación:
al final se responde a todo lo que pregunta el enunciado.
"""
import re
from fractions import Fraction as F

from recetas.aritmetica_17 import d
from recetas.ecuaciones_21 import N, P, X, resolver
from recetas.ecuaciones_22 import solucion as resolver_tex

MOTOR = None

FICHA = {
    "id": "ecuaciones-23",
    "titulo": "Problemas de edades",
    "curso": "1º ESO",
    "bloque": "Ecuaciones y Sistemas",
    "instruccion": "Plantea y resuelve",
}

VECES = {2: "el doble", 3: "el triple", 4: "el cuádruple", 5: "el quíntuple"}
VECES_N = {2: "dos", 3: "tres", 4: "cuatro", 5: "cinco", 6: "seis"}


def tabla(filas, cab):
    """Tabla hace · hoy · dentro de, para el nivel 3."""
    cuerpo = r" \\ ".join(" & ".join([rf"\text{{{f[0]}}}"] + f[1:]) for f in filas)
    return (r"{\footnotesize$\begin{array}[t]{l|c|c}" + " & ".join(rf"\text{{{c}}}" for c in cab) + r" \\ \hline "
            + cuerpo + r"\end{array}$}")


# Cada función recibe los parámetros y devuelve:
#   texto, datos (TeX), izq, der, respuesta [(nombre, valor en función de x)]
def veces_suma(a, b, k, s):
    return (f"{a} tiene {VECES[k]} de edad que su hermano {b}. Entre los dos suman {s} años. ¿Qué edad tiene cada uno?",
            f"{b} $= x$, \\ {a} $= {k}x$",
            (X(1), X(k)), (N(s),), [(b, lambda x: x), (a, lambda x: k * x)])


def mas_suma(a, b, m, s):
    return (f"{a} tiene {m} años más que su prima {b}, y la suma de sus edades es {s} años. ¿Cuántos años tiene cada una?",
            f"{b} $= x$, \\ {a} $= x + {m}$",
            (X(1), X(1), N(m)), (N(s),), [(b, lambda x: x), (a, lambda x: x + m)])


def veces_dif(k, dif):
    return (f"La edad de un padre es {VECES_N[k]} veces la de su hijo, y el padre le saca {dif} años. ¿Qué edad tiene cada uno?",
            f"Hijo $= x$, \\ padre $= {k}x$",
            (X(k), X(-1)), (N(dif),), [("hijo", lambda x: x), ("padre", lambda x: k * x)])


def menos_suma(a, b, m, s):
    return (f"{a} tiene {m} años menos que yo, y entre los dos sumamos {s} años. ¿Cuántos años tenemos?",
            f"{a} $= x$, \\ yo $= x + {m}$",
            (X(1), X(1), N(m)), (N(s),), [(a, lambda x: x), ("yo", lambda x: x + m)])


def veces_mas_suma(k, m, s):
    return (f"Mi madre tiene {VECES[k]} de mi edad más {m} años. Entre las dos sumamos {s} años. ¿Qué edad tiene cada una?",
            f"Yo $= x$, \\ mi madre $= {k}x + {m}$",
            (X(1), X(k), N(m)), (N(s),), [("yo", lambda x: x), ("mi madre", lambda x: k * x + m)])


def tres_hermanos(m, k, s):
    return (f"Entre tres hermanos suman {s} años. El mediano tiene {m} años más que el pequeño, y el mayor tiene "
            f"{VECES[k]} que el pequeño. ¿Qué edad tiene cada uno?",
            f"Pequeño $= x$, \\ mediano $= x + {m}$, \\ mayor $= {k}x$",
            (X(1), X(1), N(m), X(k)), (N(s),),
            [("pequeño", lambda x: x), ("mediano", lambda x: x + m), ("mayor", lambda x: k * x)])


def tres_amigas(a, b, c, k, m, s):
    return (f"{b} tiene {VECES[k]} de años que {a}, y {c} tiene {m} años más que {b}. Las tres suman {s} años. "
            f"¿Qué edad tiene cada una?",
            f"{a} $= x$, \\ {b} $= {k}x$, \\ {c} $= {k}x + {m}$",
            (X(1), X(k), X(k), N(m)), (N(s),),
            [(a, lambda x: x), (b, lambda x: k * x), (c, lambda x: k * x + m)])


def futuro_suma(a, b, m, n, s):
    return (f"{a} tiene {m} años más que {b}. Dentro de {n} años, la suma de sus edades será {s}. ¿Qué edad tienen hoy?",
            f"Hoy: {b} $= x$, \\ {a} $= x + {m}$. Dentro de {n}: $x + {n}$ y $x + {m + n}$",
            (X(1), N(n), X(1), N(m + n)), (N(s),), [(b, lambda x: x), (a, lambda x: x + m)])


def pasado_suma(k, n, s):
    return (f"Un abuelo tiene {VECES_N[k]} veces la edad de su nieta. Hace {n} años, entre los dos sumaban {s} años. "
            f"¿Qué edad tienen hoy?",
            f"Hoy: nieta $= x$, \\ abuelo $= {k}x$. Hace {n}: $x - {n}$ y ${k}x - {n}$",
            (X(1), N(-n), X(k), N(-n)), (N(s),), [("nieta", lambda x: x), ("abuelo", lambda x: k * x)])


def dentro_veces(madre, hija, k):
    return (f"Una madre tiene {madre} años y su hija {hija}. ¿Dentro de cuántos años la edad de la madre será {VECES[k]} "
            f"que la de su hija?",
            tabla([["Madre", str(madre), f"{madre} + x"], ["Hija", str(hija), f"{hija} + x"]], ["", "Hoy", "Dentro de $x$"]),
            (N(madre), X(1)), (P(k, N(hija), X(1)),), [("dentro de", lambda x: x)])


def hace_veces(padre, hijo, k):
    return (f"Un padre tiene {padre} años y su hijo {hijo}. ¿Hace cuántos años la edad del padre era {VECES[k]} que la del hijo?",
            tabla([["Padre", str(padre), f"{padre} - x"], ["Hijo", str(hijo), f"{hijo} - x"]], ["", "Hoy", "Hace $x$"]),
            (N(padre), X(-1)), (P(k, N(hijo), X(-1)),), [("hace", lambda x: x)])


def hace_conocido(a, b, hoy_a, n, k):
    return (f"Hace {n} años, la edad de {a} era {VECES[k]} que la de su sobrino {b}. Si hoy {a} tiene {hoy_a} años, "
            f"¿cuántos años tiene {b} hoy?",
            tabla([[a, str(hoy_a - n), str(hoy_a)], [b, f"x - {n}", "x"]], ["", f"Hace {n}", "Hoy"]),
            (N(hoy_a - n),), (P(k, X(1), N(-n)),), [(b, lambda x: x)])


def hoy_y_futuro(k1, n, k2):
    return (f"La edad de Carmen es {VECES[k1]} que la de su hija Lucía, y dentro de {n} años será {VECES[k2]}. "
            f"¿Cuántos años tiene cada una?",
            tabla([["Lucía", "x", f"x + {n}"], ["Carmen", f"{k1}x", f"{k1}x + {n}"]], ["", "Hoy", f"Dentro de {n}"]),
            (X(k1), N(n)), (P(k2, X(1), N(n)),), [("Lucía", lambda x: x), ("Carmen", lambda x: k1 * x)])


def suma_hace(s, n, k):
    return (f"Entre un abuelo y su nieto suman {s} años. Hace {n} años, la edad del abuelo era {VECES_N[k]} "
            f"veces la del nieto. ¿Qué edad tiene cada uno hoy?",
            tabla([["Nieto", "x", f"x - {n}"], ["Abuelo", f"{s} - x", f"{s} - x - {n}"]], ["", "Hoy", f"Hace {n}"]),
            (N(s), X(-1), N(-n)), (P(k, X(1), N(-n)),), [("nieto", lambda x: x), ("abuelo", lambda x: s - x)])


def igual_suma(padre, h1, h2):
    return (f"Javier tiene {padre} años y sus hijos, {h1} y {h2}. ¿Dentro de cuántos años la edad de Javier será igual "
            f"a la suma de las edades de sus hijos?",
            tabla([["Javier", str(padre), f"{padre} + x"], ["Hijo 1", str(h1), f"{h1} + x"], ["Hijo 2", str(h2), f"{h2} + x"]],
                  ["", "Hoy", "Dentro de $x$"]),
            (N(padre), X(1)), (N(h1), X(1), N(h2), X(1)), [("dentro de", lambda x: x)])


PROBLEMAS = {f.__name__: f for f in (veces_suma, mas_suma, veces_dif, menos_suma, veces_mas_suma, tres_hermanos,
                                    tres_amigas, futuro_suma, pasado_suma, dentro_veces, hace_veces, hace_conocido,
                                    hoy_y_futuro, suma_hace, igual_suma)}


def respuesta(resp, x):
    partes = []
    for nombre, f in resp:
        v = f(x)
        if nombre in ("dentro de", "hace"):
            partes.append(f"{nombre.capitalize()} $\\res{{{d(v)}}}$ años")
        else:
            partes.append(f"{nombre[0].upper() + nombre[1:]}: $\\res{{{d(v)}}}$ años")
    return ", ".join(partes)


def solucion(clave, *params):
    texto, datos, izq, der, resp = PROBLEMAS[clave](*params)
    x, _, _ = resolver(izq, der)
    _, sol, _ = resolver_tex(izq, der)
    sol = sol.split(r"\par\nobreak{\footnotesize\textit{Comprobación:}")[0]
    # x = 24/4 y x = 6 en una sola línea: x = 24/4 = 6
    sol = re.sub(r"(x = \\dfrac\{[^&]*?\}) & ([^&]*?) \\\\\[2pt\] x = (\\res\{[^}]*\}) & ", r"\1 = \3 & \2", sol)
    cuerpo = (r"{\footnotesize\textit{Datos:}} " + datos + r"\par\vspace{2pt}" + sol
              + r"\par\nobreak{\footnotesize\textit{Respuesta:} " + respuesta(resp, x) + "}")
    return texto, cuerpo, respuesta(resp, x)


EJERCICIOS = {
    # Nivel 1: edades de hoy, dos personas
    1: ("veces_suma", "Ana", "Luis", 3, 24),
    2: ("mas_suma", "Marta", "Clara", 5, 31),
    3: ("veces_dif", 4, 27),
    4: ("menos_suma", "Pablo", "", 4, 30),
    5: ("veces_mas_suma", 3, 4, 44),
    6: ("veces_suma", "Irene", "Hugo", 2, 39),
    # Nivel 2: tres personas o un salto en el tiempo
    7: ("tres_hermanos", 3, 2, 43),
    8: ("tres_amigas", "Sofía", "Elena", "Sara", 2, 4, 49),
    9: ("futuro_suma", "Paula", "Hugo", 8, 5, 46),
    10: ("pasado_suma", 5, 4, 64),
    11: ("tres_amigas", "Lucía", "Nora", "Sara", 3, 2, 44),
    12: ("futuro_suma", "Rocío", "Iker", 6, 3, 30),
    # Nivel 3: pasado y futuro, con paréntesis
    13: ("dentro_veces", 36, 10, 3),
    14: ("hace_veces", 42, 16, 3),
    15: ("hace_conocido", "Alberto", "Marcos", 30, 6, 4),
    16: ("hoy_y_futuro", 3, 12, 2),
    17: ("suma_hace", 78, 4, 6),
    18: ("igual_suma", 40, 10, 6),
}


# ---------------------------------------------------------------------------
# Recetas para el generador de exámenes
# ---------------------------------------------------------------------------
CHICAS = ["Ana", "Marta", "Clara", "Irene", "Lucía", "Sara", "Rocío", "Nora", "Elena", "Paula"]
CHICOS = ["Luis", "Hugo", "Pablo", "Iker", "Leo", "Mario", "Diego", "Álex", "Marcos", "Javier"]
NOMBRES = CHICAS + CHICOS


def _dos(r, b_de=NOMBRES):
    """Dos nombres distintos; el segundo, de la lista b_de (p. ej. «su hermano» → chico)."""
    b = r.choice(b_de)
    return r.choice([n for n in NOMBRES if n != b]), b

# Diferencia mínima de edad (hoy) entre el mayor y el menor, para que sea creíble:
# padres e hijos, al menos 20 años; abuelos y nietos, al menos 40.
BRECHA = {
    "veces_dif": lambda p, x: (p[1], 20),
    "veces_mas_suma": lambda p, x: ((p[0] - 1) * x + p[1], 20),
    "pasado_suma": lambda p, x: ((p[0] - 1) * x, 40),
    "dentro_veces": lambda p, x: (p[0] - p[1], 20),
    "hace_veces": lambda p, x: (p[0] - p[1], 20),
    "hoy_y_futuro": lambda p, x: ((p[0] - 1) * x, 20),
    "suma_hace": lambda p, x: (p[0] - 2 * x, 40),
    "igual_suma": lambda p, x: (p[0] - max(p[1], p[2]), 20),
}


def nivel1(r):
    x = r.randint(4, 16)
    forma = r.choice(["veces_suma", "mas_suma", "veces_dif", "veces_mas_suma"])
    if forma == "veces_suma":
        k = r.choice([2, 3, 4])
        return ("veces_suma", *_dos(r, CHICOS), k, x + k * x)
    if forma == "mas_suma":
        m = r.randint(2, 9)
        return ("mas_suma", *r.sample(CHICAS, 2), m, 2 * x + m)
    if forma == "veces_dif":
        k = r.choice([3, 4, 5])
        x = r.randint(7, 14)
        return ("veces_dif", k, (k - 1) * x)
    k, m = 3, r.randint(1, 9)
    x = r.randint(8, 14)
    return ("veces_mas_suma", k, m, x + k * x + m)


def nivel2(r):
    x = r.randint(4, 14)
    forma = r.choice(["tres_hermanos", "tres_amigas", "futuro_suma", "pasado_suma"])
    if forma == "tres_hermanos":
        m, k = r.randint(1, 5), r.choice([2, 3])
        return ("tres_hermanos", m, k, x + x + m + k * x)
    if forma == "tres_amigas":
        a, b, c = r.sample(CHICAS, 3)
        k, m = r.choice([2, 3]), r.randint(1, 6)
        return ("tres_amigas", a, b, c, k, m, x + 2 * k * x + m)
    if forma == "futuro_suma":
        m, n = r.randint(2, 9), r.randint(2, 8)
        return ("futuro_suma", *_dos(r), m, n, 2 * x + m + 2 * n)
    k, x = r.choice([5, 6, 7]), r.randint(8, 14)
    n = r.randint(2, 6)
    return ("pasado_suma", k, n, x - n + k * x - n)


def nivel3(r):
    forma = r.choice(["dentro_veces", "hace_veces", "hace_conocido", "hoy_y_futuro", "suma_hace", "igual_suma"])
    if forma == "dentro_veces":
        k, x, hija = r.choice([2, 3]), r.randint(1, 10), r.randint(3, 12)
        return ("dentro_veces", k * (hija + x) - x, hija, k)
    if forma == "hace_veces":
        k, x, hijo = r.choice([2, 3, 4]), r.randint(1, 8), r.randint(10, 18)
        if hijo - x < 1:
            return nivel3(r)
        return ("hace_veces", k * (hijo - x) + x, hijo, k)
    if forma == "hace_conocido":
        a, b = _dos(r, CHICOS)
        k, n, x = r.choice([2, 3, 4]), r.randint(2, 8), r.randint(10, 18)
        return ("hace_conocido", a, b, k * (x - n) + n, n, k)
    if forma == "hoy_y_futuro":
        k1, k2 = r.choice([(3, 2), (4, 3), (4, 2), (5, 3)])
        x = r.randint(4, 15)
        n_ = F(k1 * x - k2 * x, k2 - 1)
        if n_.denominator != 1 or n_ <= 0 or k1 * x > 50:
            return nivel3(r)
        return ("hoy_y_futuro", k1, int(n_), k2)
    if forma == "suma_hace":
        k, n, x = r.choice([4, 5, 6]), r.randint(2, 6), r.randint(9, 16)
        return ("suma_hace", x + k * (x - n) + n, n, k)
    h1, h2, x = r.randint(3, 12), r.randint(3, 12), r.randint(5, 25)
    return ("igual_suma", h1 + h2 + x, h1, h2)


RECETAS = [
    {"id": "edades-hoy", "nivel": 1, "ejemplos": [1, 2, 3, 4, 5, 6],
     "descripcion": "Problemas de edades de hoy entre dos personas", "crear": nivel1},
    {"id": "edades-tres-o-tiempo", "nivel": 2, "ejemplos": [7, 8, 9, 10, 11, 12],
     "descripcion": "Problemas de edades con tres personas o un salto en el tiempo", "crear": nivel2},
    {"id": "edades-pasado-futuro", "nivel": 3, "ejemplos": [13, 14, 15, 16, 17, 18],
     "descripcion": "Problemas de edades con pasado y futuro (ecuaciones con paréntesis)", "crear": nivel3},
]


def valido(receta, item, lineas=None, resultado=None):
    try:
        texto, datos, izq, der, resp = PROBLEMAS[item[0]](*item[1:])
        x, _, _ = resolver(izq, der)
    except (ValueError, KeyError, TypeError):
        return False
    if x.denominator != 1 or x <= 0:
        return False
    edades = [f(x) for _, f in resp]
    if item[0] in BRECHA:
        hueco, minimo = BRECHA[item[0]](item[1:], x)
        if hueco < minimo:
            return False
    return all(0 < e < 100 for e in edades)


def ejercicio(receta, item):
    if not valido(receta, item):
        return None
    e, sol, res = solucion(*item)
    return {"enunciado": e, "solucion": sol, "resumen": res}


FICHA_APROBADA = EJERCICIOS
