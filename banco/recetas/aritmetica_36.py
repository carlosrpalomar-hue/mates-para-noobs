"""Ejercicios de la ficha aritmetica-36 · Radicales: operaciones y racionalización (4º ESO). Ficha Nº 144, sin vídeo.

Tercera de las tres fichas de radicales: 187 (3º, operar), 188 (4º, racionalizar) y 144 (4º, repaso mixto).
No repite ejercicios de la 187 ni de la 188.
- N1: extraer factores (también con letras), introducir y simplificar el índice.
- N2: sumas de semejantes, índice común, identidades notables y paréntesis.
- N3: racionalizar y operar a la vez.
Cada solución empieza por el enunciado (en negro); cada paso va en su color con la nota del mismo color.
Al racionalizar, lo que se multiplica va como fracción aparte (petición del usuario en la Nº 188).
Cada línea se compara con SymPy con el valor del enunciado (las filas con valor None son la 1.ª mitad de un paso partido).
"""
from sympy import Symbol, cbrt, expand, radsimp, root, simplify, sqrt

from recetas.proporcionalidad_directa import AMBAR, AZUL, ROJO, VERDE

MOTOR = None

FICHA = {
    "id": "aritmetica-36",
    "titulo": "Radicales: operaciones y racionalización",
    "curso": "4º ESO",
    "bloque": "Aritmética y Números",
    "instruccion": "Opera, racionaliza y simplifica",
}

s, c = sqrt, cbrt
a, b = Symbol("a", positive=True), Symbol("b", positive=True)
EXTRAE, OPERA, IDENT, FIN = AMBAR, AZUL, ROJO, VERDE


def nota(col, t):
    return rf"{{\scriptstyle\color{{{col}}}\text{{{t}}}}}"


def pasos(enunciado, filas):
    out = [enunciado + " & "] + [rf"{{\color{{{col}}}{t}}} & " + (nota(col, nt) if nt else "") for col, t, _, nt in filas]
    txt = out[0]
    for x, y in zip(out, out[1:]):
        txt += (r" \\[7pt] " if ("frac" in x or "frac" in y) else r" \\[3pt] ") + y
    return r"{\renewcommand{\arraystretch}{1.1}$\begin{array}[t]{@{}l@{\enskip}l@{}}" + txt + r"\end{array}$}"


def x_por(f, m):
    return rf"{f} \cdot \dfrac{{{m}}}{{{m}}}"


# i: (texto antes de la expresión, expresión LaTeX, valor SymPy, filas [(color, «= ...», valor o None, nota)], resultado LaTeX)
D = {
    0: ("", r"\sqrt{20} + \dfrac{5}{\sqrt{5}}", s(20) + 5 / s(5), [(FIN, r"= 3\sqrt{5}", 3 * s(5), "")], r"3\sqrt{5}"),
    1: ("", r"\sqrt{98}", s(98),
        [(EXTRAE, r"= \sqrt{7^2 \cdot 2}", s(98), "98 = 49 · 2"),
         (FIN, r"= 7\sqrt{2}", 7 * s(2), "el 7 sale fuera")], r"7\sqrt{2}"),
    2: ("", r"\sqrt[3]{128}", c(128),
        [(EXTRAE, r"= \sqrt[3]{2^7} = \sqrt[3]{2^6 \cdot 2}", c(128), r"$128 = 2^7$: cogemos $2^6$"),
         (FIN, r"= 2^2\sqrt[3]{2} = 4\sqrt[3]{2}", 4 * c(2), r"$2^6$ sale como $2^2$")], r"4\sqrt[3]{2}"),
    3: ("", r"\sqrt{50a^2b}", s(50 * a ** 2 * b),
        [(EXTRAE, r"= \sqrt{5^2 \cdot 2 \cdot a^2 \cdot b}", s(50 * a ** 2 * b), "50 = 25 · 2"),
         (FIN, r"= 5a\sqrt{2b}", 5 * a * s(2 * b), r"salen el 5 y la $a$")], r"5a\sqrt{2b}"),
    4: ("Introduce el factor: ", r"2\sqrt[3]{5}", 2 * c(5),
        [(EXTRAE, r"= \sqrt[3]{2^3 \cdot 5}", c(40), "el 2 entra elevado al índice"),
         (FIN, r"= \sqrt[3]{40}", c(40), "8 · 5 = 40")], r"\sqrt[3]{40}"),
    5: ("Simplifica: ", r"\sqrt[4]{25}", root(25, 4),
        [(EXTRAE, r"= \sqrt[4]{5^2}", s(5), r"$25 = 5^2$"),
         (FIN, r"= \sqrt{5}", s(5), "índice y exponente entre 2")], r"\sqrt{5}"),
    6: ("", r"\sqrt[5]{64}", root(64, 5),
        [(EXTRAE, r"= \sqrt[5]{2^6} = \sqrt[5]{2^5 \cdot 2}", root(64, 5), r"$64 = 2^6$"),
         (FIN, r"= 2\sqrt[5]{2}", 2 * root(2, 5), r"$2^5$ sale como 2")], r"2\sqrt[5]{2}"),
    7: ("", r"2\sqrt{18} - 3\sqrt{8} + \sqrt{32}", 2 * s(18) - 3 * s(8) + s(32),
        [(EXTRAE, r"= 2\sqrt{3^2 \cdot 2} - 3\sqrt{2^2 \cdot 2} + \sqrt{4^2 \cdot 2}", 4 * s(2), "descomponemos"),
         (OPERA, r"= 6\sqrt{2} - 6\sqrt{2} + 4\sqrt{2}", 4 * s(2), "salen y se multiplican"),
         (FIN, r"= 4\sqrt{2}", 4 * s(2), "los dos primeros se anulan")], r"4\sqrt{2}"),
    8: ("", r"\sqrt[3]{250} - 2\sqrt[3]{16} + \sqrt[3]{54}", c(250) - 2 * c(16) + c(54),
        [(EXTRAE, r"= \sqrt[3]{5^3 \cdot 2} - 2\sqrt[3]{2^3 \cdot 2} + \sqrt[3]{3^3 \cdot 2}", 4 * c(2), "cubos: 125, 8 y 27"),
         (OPERA, r"= 5\sqrt[3]{2} - 4\sqrt[3]{2} + 3\sqrt[3]{2}", 4 * c(2), "salen y se multiplican"),
         (FIN, r"= 4\sqrt[3]{2}", 4 * c(2), "operamos los coeficientes")], r"4\sqrt[3]{2}"),
    9: ("", r"\sqrt{2} \cdot \sqrt[3]{2}", s(2) * c(2),
        [(EXTRAE, r"= \sqrt[6]{2^3} \cdot \sqrt[6]{2^2}", root(32, 6), "índice común: m.c.m.(2, 3) = 6"),
         (OPERA, r"= \sqrt[6]{2^5}", root(32, 6), "se suman los exponentes"),
         (FIN, r"= \sqrt[6]{32}", root(32, 6), r"$2^5 = 32$")], r"\sqrt[6]{32}"),
    10: ("", r"(2\sqrt{3} + 1)^2", (2 * s(3) + 1) ** 2,
         [(IDENT, r"= (2\sqrt{3})^2 + 2 \cdot 2\sqrt{3} \cdot 1 + 1^2", 13 + 4 * s(3), "cuadrado de una suma"),
          (OPERA, r"= 12 + 4\sqrt{3} + 1", 13 + 4 * s(3), r"$(2\sqrt{3})^2 = 4 \cdot 3$"),
          (FIN, r"= 13 + 4\sqrt{3}", 13 + 4 * s(3), "sumamos los números")], r"13 + 4\sqrt{3}"),
    11: ("", r"(3\sqrt{2} - 2\sqrt{3})(3\sqrt{2} + 2\sqrt{3})", (3 * s(2) - 2 * s(3)) * (3 * s(2) + 2 * s(3)),
         [(IDENT, r"= (3\sqrt{2})^2 - (2\sqrt{3})^2", 6, "suma por diferencia"),
          (OPERA, r"= 9 \cdot 2 - 4 \cdot 3 = 18 - 12", 6, "cada cuadrado"),
          (FIN, r"= 6", 6, "no quedan raíces")], r"6"),
    12: ("", r"\sqrt{2} \cdot (\sqrt{6} - \sqrt{2}) + 2\sqrt{3}", s(2) * (s(6) - s(2)) + 2 * s(3),
         [(OPERA, r"= \sqrt{12} - \sqrt{4} + 2\sqrt{3}", 4 * s(3) - 2, r"repartimos $\sqrt{2}$"),
          (EXTRAE, r"= 2\sqrt{3} - 2 + 2\sqrt{3}", 4 * s(3) - 2, "extraemos factores"),
          (FIN, r"= 4\sqrt{3} - 2", 4 * s(3) - 2, "sumamos los semejantes")], r"4\sqrt{3} - 2"),
    13: ("", r"\dfrac{12}{\sqrt{6}} - \sqrt{24}", 12 / s(6) - s(24),
         [(EXTRAE, x_por(r"= \dfrac{12}{\sqrt{6}}", r"\sqrt{6}") + r" - \sqrt{2^2 \cdot 6}", 0, "racionalizamos y extraemos"),
          (OPERA, r"= \dfrac{12\sqrt{6}}{6} - 2\sqrt{6} = 2\sqrt{6} - 2\sqrt{6}", 0, r"$\sqrt{6} \cdot \sqrt{6} = 6$"),
          (FIN, r"= 0", 0, "se anulan")], r"0"),
    14: ("", r"\dfrac{6}{\sqrt[3]{4}}", 6 / c(4),
         [(EXTRAE, x_por(r"= \dfrac{6}{\sqrt[3]{2^2}}", r"\sqrt[3]{2}"), 3 * c(2), r"$4 = 2^2$: falta un 2"),
          (OPERA, r"= \dfrac{6\sqrt[3]{2}}{2}", 3 * c(2), r"$\sqrt[3]{2^3} = 2$"),
          (FIN, r"= 3\sqrt[3]{2}", 3 * c(2), "6 entre 2")], r"3\sqrt[3]{2}"),
    15: ("", r"\dfrac{\sqrt{5} - 1}{\sqrt{5} + 1}", (s(5) - 1) / (s(5) + 1),
         [(EXTRAE, x_por(r"= \dfrac{\sqrt{5} - 1}{\sqrt{5} + 1}", r"\sqrt{5} - 1"), (3 - s(5)) / 2, "por el conjugado"),
          (IDENT, r"= \dfrac{(\sqrt{5} - 1)^2}{5 - 1} = \dfrac{6 - 2\sqrt{5}}{4}", (3 - s(5)) / 2, "arriba cuadrado de una diferencia"),
          (FIN, r"= \dfrac{3 - \sqrt{5}}{2}", (3 - s(5)) / 2, "dividimos todo entre 2")], r"\dfrac{3 - \sqrt{5}}{2}"),
    16: ("", r"\dfrac{1}{2 - \sqrt{3}} - \dfrac{1}{2 + \sqrt{3}}", 1 / (2 - s(3)) - 1 / (2 + s(3)),
         [(EXTRAE, x_por(r"= \dfrac{1}{2 - \sqrt{3}}", r"2 + \sqrt{3}"), None, "cada una por su conjugado"),
          (EXTRAE, x_por(r"\phantom{=} - \dfrac{1}{2 + \sqrt{3}}", r"2 - \sqrt{3}"), 2 * s(3), ""),
          (IDENT, r"= \dfrac{2 + \sqrt{3}}{4 - 3} - \dfrac{2 - \sqrt{3}}{4 - 3}", 2 * s(3), "abajo, suma por diferencia"),
          (OPERA, r"= 2 + \sqrt{3} - 2 + \sqrt{3}", 2 * s(3), "el menos cambia los dos signos"),
          (FIN, r"= 2\sqrt{3}", 2 * s(3), "los 2 se anulan")], r"2\sqrt{3}"),
    17: ("", r"\dfrac{\sqrt{3}}{\sqrt{6} - \sqrt{3}}", s(3) / (s(6) - s(3)),
         [(EXTRAE, x_por(r"= \dfrac{\sqrt{3}}{\sqrt{6} - \sqrt{3}}", r"\sqrt{6} + \sqrt{3}"), s(2) + 1, "por el conjugado"),
          (IDENT, r"= \dfrac{\sqrt{18} + 3}{6 - 3}", s(2) + 1, "arriba repartimos; abajo, suma por diferencia"),
          (OPERA, r"= \dfrac{3\sqrt{2} + 3}{3}", s(2) + 1, r"$\sqrt{18} = 3\sqrt{2}$"),
          (FIN, r"= \sqrt{2} + 1", s(2) + 1, "dividimos cada término entre 3")], r"\sqrt{2} + 1"),
    18: ("", r"\dfrac{2}{\sqrt{2}} + \dfrac{3}{\sqrt{2} + 1} - \sqrt{18}", 2 / s(2) + 3 / (s(2) + 1) - s(18),
         [(EXTRAE, x_por(r"= \dfrac{2}{\sqrt{2}}", r"\sqrt{2}"), None, "racionalizamos las dos"),
          (EXTRAE, x_por(r"\phantom{=} + \dfrac{3}{\sqrt{2} + 1}", r"\sqrt{2} - 1") + r" - \sqrt{18}", s(2) - 3, ""),
          (IDENT, r"= \dfrac{2\sqrt{2}}{2} + \dfrac{3(\sqrt{2} - 1)}{2 - 1} - 3\sqrt{2}", s(2) - 3, r"suma por diferencia; $\sqrt{18} = 3\sqrt{2}$"),
          (OPERA, r"= \sqrt{2} + 3\sqrt{2} - 3 - 3\sqrt{2}", s(2) - 3, "quitamos denominadores"),
          (FIN, r"= \sqrt{2} - 3", s(2) - 3, "juntamos los semejantes")], r"\sqrt{2} - 3"),
}


def comprueba(i):
    _, _, v, filas, _ = D[i]
    for _, t, w, _ in filas:
        assert w is None or simplify(radsimp(expand(w - v))) == 0, (i, t)


def solucion(tipo, i):
    comprueba(i)
    pre, e, _, filas, r = D[i]
    res = rf"$\res{{{r}}}$"
    if i == 0:
        return None, None, res
    return f"{pre}${e} =$", pasos(e, filas) + r"\par\nobreak\vspace{2pt}Solución: " + res + ".", res


EJERCICIOS = {i: ("fijo", i) for i in range(1, 19)}
EJEMPLO = ("fijo", 0)

RECETAS = [
    {"id": "extraer-introducir-simplificar", "nivel": 1, "ejemplos": [1, 2, 3, 4, 5, 6],
     "descripcion": "Extraer, introducir factores y simplificar el índice", "crear": lambda r: ("fijo", r.randint(1, 6))},
    {"id": "operar", "nivel": 2, "ejemplos": [7, 8, 9, 10, 11, 12],
     "descripcion": "Semejantes, índice común e identidades", "crear": lambda r: ("fijo", r.randint(7, 12))},
    {"id": "racionalizar-y-operar", "nivel": 3, "ejemplos": [13, 14, 15, 16, 17, 18],
     "descripcion": "Racionalizar y operar a la vez", "crear": lambda r: ("fijo", r.randint(13, 18))},
]


def valido(receta, item, lineas=None, resultado=None):
    return item[0] == "fijo" and 1 <= item[1] <= 18


def ejercicio(receta, item):
    if not valido(receta, item):
        return None
    e, sol, r = solucion(*item)
    return {"enunciado": e, "solucion": sol, "resumen": r}


FICHA_APROBADA = EJERCICIOS
