"""Ejercicios de la ficha aritmetica-37 · Sumas, restas y producto de radicales (3º ESO). Ficha Nº 187, sin vídeo.

Primera de las tres fichas de radicales: 187 (3º, operar), 188 (4º, racionalizar) y 144 (4º, repaso mixto).
- N1: radicales semejantes y producto de raíces sin extraer factores.
- N2: primero se extraen factores (sumas y productos).
- N3: coeficientes grandes, raíces cúbicas, paréntesis, producto de binomios, identidad notable y coeficientes fracción.
Cada solución empieza por el enunciado (en negro); cada paso va en su color con la nota del mismo color.
Cada línea de cada solución se compara con SymPy con el valor del enunciado.
"""
from sympy import Rational, cbrt, expand, simplify, sqrt

from recetas.proporcionalidad_directa import AMBAR, AZUL, ROJO, VERDE

MOTOR = None

FICHA = {
    "id": "aritmetica-37",
    "titulo": "Sumas, restas y producto de radicales",
    "curso": "3º ESO",
    "bloque": "Aritmética y Números",
    "instruccion": "Opera y simplifica",
}

s, c, F = sqrt, cbrt, Rational
EXTRAE, OPERA, FIN = AMBAR, AZUL, VERDE


def nota(col, t):
    return rf"{{\scriptstyle\color{{{col}}}\text{{{t}}}}}"


def pasos(enunciado, filas):
    out = [enunciado + " & "] + [rf"{{\color{{{col}}}{t}}} & " + nota(col, nt) for col, t, _, nt in filas]
    txt = out[0]
    for a, b in zip(out, out[1:]):
        txt += (r" \\[6pt] " if ("frac" in a or "frac" in b) else r" \\[3pt] ") + b
    return r"{\renewcommand{\arraystretch}{1.1}$\begin{array}[t]{@{}l@{\enskip}l@{}}" + txt + r"\end{array}$}"


# i: (enunciado en LaTeX, valor SymPy del enunciado, filas [(color, «= ...», valor SymPy, nota)], resultado LaTeX)
D = {
    0: (r"\sqrt{8} + \sqrt{18}", s(8) + s(18),
        [(EXTRAE, r"= 2\sqrt{2} + 3\sqrt{2}", 2 * s(2) + 3 * s(2), ""), (FIN, r"= 5\sqrt{2}", 5 * s(2), "")], r"5\sqrt{2}"),
    1: (r"3\sqrt{2} + 5\sqrt{2}", 3 * s(2) + 5 * s(2),
        [(OPERA, r"= (3 + 5)\sqrt{2}", 8 * s(2), "los dos son raíz de 2"),
         (FIN, r"= 8\sqrt{2}", 8 * s(2), "sumamos los coeficientes")], r"8\sqrt{2}"),
    2: (r"7\sqrt{5} - 2\sqrt{5} + \sqrt{5}", 7 * s(5) - 2 * s(5) + s(5),
        [(OPERA, r"= (7 - 2 + 1)\sqrt{5}", 6 * s(5), "el último vale 1 vez raíz de 5"),
         (FIN, r"= 6\sqrt{5}", 6 * s(5), "operamos los coeficientes")], r"6\sqrt{5}"),
    3: (r"4\sqrt{3} - 6\sqrt{3} + \sqrt{3}", 4 * s(3) - 6 * s(3) + s(3),
        [(OPERA, r"= (4 - 6 + 1)\sqrt{3}", -s(3), "coeficientes juntos"),
         (FIN, r"= -\sqrt{3}", -s(3), "el 1 de $-1$ no se escribe")], r"-\sqrt{3}"),
    4: (r"\sqrt{2} \cdot \sqrt{8}", s(2) * s(8),
        [(OPERA, r"= \sqrt{2 \cdot 8} = \sqrt{16}", s(16), "mismo índice: se multiplica dentro"),
         (FIN, r"= 4", 4, "la raíz es exacta")], r"4"),
    5: (r"\sqrt{3} \cdot \sqrt{12}", s(3) * s(12),
        [(OPERA, r"= \sqrt{3 \cdot 12} = \sqrt{36}", s(36), "se multiplica dentro"),
         (FIN, r"= 6", 6, "la raíz es exacta")], r"6"),
    6: (r"2\sqrt{5} \cdot 3\sqrt{5}", 2 * s(5) * 3 * s(5),
        [(OPERA, r"= (2 \cdot 3) \cdot (\sqrt{5} \cdot \sqrt{5})", 30, "números con números, raíces con raíces"),
         (EXTRAE, r"= 6 \cdot 5", 30, "raíz de 5 por raíz de 5 = 5"),
         (FIN, r"= 30", 30, "multiplicamos")], r"30"),
    7: (r"\sqrt{12} + \sqrt{27}", s(12) + s(27),
        [(EXTRAE, r"= \sqrt{2^2 \cdot 3} + \sqrt{3^2 \cdot 3}", 5 * s(3), "descomponemos"),
         (OPERA, r"= 2\sqrt{3} + 3\sqrt{3}", 5 * s(3), "los cuadrados salen fuera"),
         (FIN, r"= 5\sqrt{3}", 5 * s(3), "sumamos los semejantes")], r"5\sqrt{3}"),
    8: (r"\sqrt{18} - \sqrt{8}", s(18) - s(8),
        [(EXTRAE, r"= \sqrt{3^2 \cdot 2} - \sqrt{2^2 \cdot 2}", s(2), "descomponemos"),
         (OPERA, r"= 3\sqrt{2} - 2\sqrt{2}", s(2), "los cuadrados salen fuera"),
         (FIN, r"= \sqrt{2}", s(2), "restamos los semejantes")], r"\sqrt{2}"),
    9: (r"2\sqrt{45} - \sqrt{20}", 2 * s(45) - s(20),
        [(EXTRAE, r"= 2\sqrt{3^2 \cdot 5} - \sqrt{2^2 \cdot 5}", 4 * s(5), "descomponemos"),
         (OPERA, r"= 2 \cdot 3\sqrt{5} - 2\sqrt{5} = 6\sqrt{5} - 2\sqrt{5}", 4 * s(5), "el 3 sale y se multiplica por 2"),
         (FIN, r"= 4\sqrt{5}", 4 * s(5), "restamos los semejantes")], r"4\sqrt{5}"),
    10: (r"\sqrt{50} + \sqrt{32} - \sqrt{72}", s(50) + s(32) - s(72),
         [(EXTRAE, r"= \sqrt{5^2 \cdot 2} + \sqrt{4^2 \cdot 2} - \sqrt{6^2 \cdot 2}", 3 * s(2), "buscamos cuadrados: 25, 16 y 36"),
          (OPERA, r"= 5\sqrt{2} + 4\sqrt{2} - 6\sqrt{2}", 3 * s(2), "los cuadrados salen fuera"),
          (FIN, r"= 3\sqrt{2}", 3 * s(2), "operamos los coeficientes")], r"3\sqrt{2}"),
    11: (r"\sqrt{6} \cdot \sqrt{3}", s(6) * s(3),
         [(OPERA, r"= \sqrt{18}", s(18), "se multiplica dentro"),
          (EXTRAE, r"= \sqrt{3^2 \cdot 2}", s(18), "18 = 9 · 2"),
          (FIN, r"= 3\sqrt{2}", 3 * s(2), "el 3 sale fuera")], r"3\sqrt{2}"),
    12: (r"\sqrt{10} \cdot \sqrt{15}", s(10) * s(15),
         [(OPERA, r"= \sqrt{150}", s(150), "se multiplica dentro"),
          (EXTRAE, r"= \sqrt{5^2 \cdot 6}", s(150), "150 = 25 · 6"),
          (FIN, r"= 5\sqrt{6}", 5 * s(6), "el 5 sale fuera")], r"5\sqrt{6}"),
    13: (r"3\sqrt{28} - 2\sqrt{63} + \sqrt{7}", 3 * s(28) - 2 * s(63) + s(7),
         [(EXTRAE, r"= 3\sqrt{2^2 \cdot 7} - 2\sqrt{3^2 \cdot 7} + \sqrt{7}", s(7), "28 = 4 · 7 y 63 = 9 · 7"),
          (OPERA, r"= 6\sqrt{7} - 6\sqrt{7} + \sqrt{7}", s(7), "3 · 2 = 6 y 2 · 3 = 6"),
          (FIN, r"= \sqrt{7}", s(7), "los dos primeros se anulan")], r"\sqrt{7}"),
    14: (r"\sqrt[3]{24} + \sqrt[3]{81}", c(24) + c(81),
         [(EXTRAE, r"= \sqrt[3]{2^3 \cdot 3} + \sqrt[3]{3^3 \cdot 3}", 5 * c(3), "raíz cúbica: buscamos cubos"),
          (OPERA, r"= 2\sqrt[3]{3} + 3\sqrt[3]{3}", 5 * c(3), "los cubos salen fuera"),
          (FIN, r"= 5\sqrt[3]{3}", 5 * c(3), "sumamos los semejantes")], r"5\sqrt[3]{3}"),
    15: (r"\sqrt{2} \cdot (\sqrt{6} + \sqrt{8})", s(2) * (s(6) + s(8)),
         [(OPERA, r"= \sqrt{12} + \sqrt{16}", s(12) + 4, "repartimos la raíz de 2"),
          (EXTRAE, r"= \sqrt{2^2 \cdot 3} + 4", 2 * s(3) + 4, "la raíz de 16 es exacta"),
          (FIN, r"= 2\sqrt{3} + 4", 2 * s(3) + 4, "no son semejantes: se queda así")], r"2\sqrt{3} + 4"),
    16: (r"(\sqrt{3} + 2)(\sqrt{3} - 1)", (s(3) + 2) * (s(3) - 1),
         [(OPERA, r"= \sqrt{3} \cdot \sqrt{3} - \sqrt{3} + 2\sqrt{3} - 2", 1 + s(3), "cada término por cada término"),
          (EXTRAE, r"= 3 - 2 + (-1 + 2)\sqrt{3}", 1 + s(3), "números con números, raíces con raíces"),
          (FIN, r"= 1 + \sqrt{3}", 1 + s(3), "operamos")], r"1 + \sqrt{3}"),
    17: (r"(\sqrt{5} - 1)^2", (s(5) - 1) ** 2,
         [(ROJO, r"= (\sqrt{5})^2 - 2 \cdot \sqrt{5} \cdot 1 + 1^2", 6 - 2 * s(5), "cuadrado de una diferencia"),
          (OPERA, r"= 5 - 2\sqrt{5} + 1", 6 - 2 * s(5), "raíz de 5 al cuadrado = 5"),
          (FIN, r"= 6 - 2\sqrt{5}", 6 - 2 * s(5), "sumamos los números")], r"6 - 2\sqrt{5}"),
    18: (r"\tfrac{1}{2}\sqrt{48} + \tfrac{2}{3}\sqrt{27} - \sqrt{75}", F(1, 2) * s(48) + F(2, 3) * s(27) - s(75),
         [(EXTRAE, r"= \tfrac{1}{2}\sqrt{4^2 \cdot 3} + \tfrac{2}{3}\sqrt{3^2 \cdot 3} - \sqrt{5^2 \cdot 3}", -s(3), "48 = 16 · 3, 27 = 9 · 3, 75 = 25 · 3"),
          (OPERA, r"= 2\sqrt{3} + 2\sqrt{3} - 5\sqrt{3}", -s(3), "1/2 de 4 = 2 y 2/3 de 3 = 2"),
          (FIN, r"= -\sqrt{3}", -s(3), "operamos los coeficientes")], r"-\sqrt{3}"),
}


def comprueba(i):
    _, v, filas, _ = D[i]
    for _, t, w, _ in filas:
        assert simplify(expand(w - v)) == 0, (i, t)


def solucion(tipo, i):
    comprueba(i)
    e, _, filas, r = D[i]
    res = rf"$\res{{{r}}}$"
    if i == 0:
        return None, None, res
    return f"${e} =$", pasos(e, filas) + r"\par\nobreak\vspace{2pt}Solución: " + res + ".", res


EJERCICIOS = {i: ("fijo", i) for i in range(1, 19)}
EJEMPLO = ("fijo", 0)

RECETAS = [
    {"id": "semejantes-y-producto", "nivel": 1, "ejemplos": [1, 2, 3, 4, 5, 6],
     "descripcion": "Radicales semejantes y producto de raíces", "crear": lambda r: ("fijo", r.randint(1, 6))},
    {"id": "extraer-y-operar", "nivel": 2, "ejemplos": [7, 8, 9, 10, 11, 12],
     "descripcion": "Extraer factores y después sumar o multiplicar", "crear": lambda r: ("fijo", r.randint(7, 12))},
    {"id": "parentesis-e-identidades", "nivel": 3, "ejemplos": [13, 14, 15, 16, 17, 18],
     "descripcion": "Coeficientes, raíces cúbicas, paréntesis e identidades", "crear": lambda r: ("fijo", r.randint(13, 18))},
]


def valido(receta, item, lineas=None, resultado=None):
    return item[0] == "fijo" and 1 <= item[1] <= 18


def ejercicio(receta, item):
    if not valido(receta, item):
        return None
    e, sol, r = solucion(*item)
    return {"enunciado": e, "solucion": sol, "resumen": r}


FICHA_APROBADA = EJERCICIOS
