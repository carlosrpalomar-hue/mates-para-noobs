"""Ejercicios de la ficha aritmetica-38 · Racionalizar (4º ESO). Ficha Nº 188, sin vídeo.

Segunda de las tres fichas de radicales: 187 (3º, operar), 188 (4º, racionalizar) y 144 (4º, repaso mixto).
Un nivel por tipo de racionalización:
- N1: una raíz cuadrada en el denominador (se multiplica por esa raíz).
- N2: raíz de otro índice (se completa el exponente hasta el índice).
- N3: binomio con raíces (se multiplica por el conjugado; abajo, suma por diferencia).
Cada solución empieza por el enunciado (en negro); cada paso va en su color con la nota del mismo color.
Cada línea de cada solución se compara con SymPy con el valor del enunciado.
"""
from sympy import cbrt, radsimp, root, simplify, sqrt

from recetas.proporcionalidad_directa import AMBAR, AZUL, ROJO, VERDE

MOTOR = None

FICHA = {
    "id": "aritmetica-38",
    "titulo": "Racionalizar",
    "curso": "4º ESO",
    "bloque": "Aritmética y Números",
    "instruccion": "Racionaliza y simplifica",
}

s, c = sqrt, cbrt
POR, CONJ, OPERA, FIN = AMBAR, ROJO, AZUL, VERDE


def nota(col, t):
    return rf"{{\scriptstyle\color{{{col}}}\text{{{t}}}}}"


def pasos(enunciado, filas):
    out = [enunciado + " & "] + [rf"{{\color{{{col}}}{t}}} & " + nota(col, nt) for col, t, _, nt in filas]
    txt = out[0]
    for a, b in zip(out, out[1:]):
        txt += (r" \\[7pt] " if ("frac" in a or "frac" in b) else r" \\[3pt] ") + b
    return r"{\renewcommand{\arraystretch}{1.1}$\begin{array}[t]{@{}l@{\enskip}l@{}}" + txt + r"\end{array}$}"


# i: (enunciado en LaTeX, valor SymPy, filas [(color, «= ...», valor SymPy, nota)], resultado LaTeX)
D = {
    0: (r"\dfrac{10}{\sqrt{5}}", 10 / s(5), [(FIN, r"= 2\sqrt{5}", 2 * s(5), "")], r"2\sqrt{5}"),
    # ── tipo 1: raíz cuadrada ──
    1: (r"\dfrac{6}{\sqrt{2}}", 6 / s(2),
        [(POR, r"= \dfrac{6}{\sqrt{2}} \cdot \dfrac{\sqrt{2}}{\sqrt{2}}", 3 * s(2), r"por $\sqrt{2}$ arriba y abajo"),
         (OPERA, r"= \dfrac{6\sqrt{2}}{2}", 3 * s(2), r"$\sqrt{2} \cdot \sqrt{2} = 2$"),
         (FIN, r"= 3\sqrt{2}", 3 * s(2), "6 entre 2")], r"3\sqrt{2}"),
    2: (r"\dfrac{15}{\sqrt{5}}", 15 / s(5),
        [(POR, r"= \dfrac{15}{\sqrt{5}} \cdot \dfrac{\sqrt{5}}{\sqrt{5}}", 3 * s(5), r"por $\sqrt{5}$ arriba y abajo"),
         (OPERA, r"= \dfrac{15\sqrt{5}}{5}", 3 * s(5), r"$\sqrt{5} \cdot \sqrt{5} = 5$"),
         (FIN, r"= 3\sqrt{5}", 3 * s(5), "15 entre 5")], r"3\sqrt{5}"),
    3: (r"\dfrac{1}{\sqrt{7}}", 1 / s(7),
        [(POR, r"= \dfrac{1}{\sqrt{7}} \cdot \dfrac{\sqrt{7}}{\sqrt{7}}", s(7) / 7, r"por $\sqrt{7}$ arriba y abajo"),
         (FIN, r"= \dfrac{\sqrt{7}}{7}", s(7) / 7, r"$\sqrt{7} \cdot \sqrt{7} = 7$; no se simplifica")], r"\dfrac{\sqrt{7}}{7}"),
    4: (r"\dfrac{4}{\sqrt{6}}", 4 / s(6),
        [(POR, r"= \dfrac{4}{\sqrt{6}} \cdot \dfrac{\sqrt{6}}{\sqrt{6}}", 2 * s(6) / 3, r"por $\sqrt{6}$ arriba y abajo"),
         (OPERA, r"= \dfrac{4\sqrt{6}}{6}", 2 * s(6) / 3, r"$\sqrt{6} \cdot \sqrt{6} = 6$"),
         (FIN, r"= \dfrac{2\sqrt{6}}{3}", 2 * s(6) / 3, "4 y 6 entre 2")], r"\dfrac{2\sqrt{6}}{3}"),
    5: (r"\dfrac{10}{3\sqrt{5}}", 10 / (3 * s(5)),
        [(POR, r"= \dfrac{10}{3\sqrt{5}} \cdot \dfrac{\sqrt{5}}{\sqrt{5}}", 2 * s(5) / 3, r"solo por $\sqrt{5}$: el 3 no molesta"),
         (OPERA, r"= \dfrac{10\sqrt{5}}{3 \cdot 5} = \dfrac{10\sqrt{5}}{15}", 2 * s(5) / 3, r"$\sqrt{5} \cdot \sqrt{5} = 5$"),
         (FIN, r"= \dfrac{2\sqrt{5}}{3}", 2 * s(5) / 3, "10 y 15 entre 5")], r"\dfrac{2\sqrt{5}}{3}"),
    6: (r"\dfrac{\sqrt{3}}{\sqrt{2}}", s(3) / s(2),
        [(POR, r"= \dfrac{\sqrt{3}}{\sqrt{2}} \cdot \dfrac{\sqrt{2}}{\sqrt{2}}", s(6) / 2, r"por $\sqrt{2}$ arriba y abajo"),
         (FIN, r"= \dfrac{\sqrt{6}}{2}", s(6) / 2, r"arriba $\sqrt{6}$, abajo $\sqrt{2} \cdot \sqrt{2} = 2$")], r"\dfrac{\sqrt{6}}{2}"),
    # ── tipo 2: otro índice ──
    7: (r"\dfrac{2}{\sqrt[3]{2}}", 2 / c(2),
        [(POR, r"= \dfrac{2}{\sqrt[3]{2}} \cdot \dfrac{\sqrt[3]{2^2}}{\sqrt[3]{2^2}}", c(4), r"falta $2^2$ para llegar a $2^3$"),
         (OPERA, r"= \dfrac{2\sqrt[3]{4}}{\sqrt[3]{2^3}} = \dfrac{2\sqrt[3]{4}}{2}", c(4), r"$\sqrt[3]{2^3} = 2$"),
         (FIN, r"= \sqrt[3]{4}", c(4), "2 entre 2")], r"\sqrt[3]{4}"),
    8: (r"\dfrac{6}{\sqrt[3]{3}}", 6 / c(3),
        [(POR, r"= \dfrac{6}{\sqrt[3]{3}} \cdot \dfrac{\sqrt[3]{3^2}}{\sqrt[3]{3^2}}", 2 * c(9), r"falta $3^2$ para llegar a $3^3$"),
         (OPERA, r"= \dfrac{6\sqrt[3]{9}}{3}", 2 * c(9), r"$\sqrt[3]{3^3} = 3$"),
         (FIN, r"= 2\sqrt[3]{9}", 2 * c(9), "6 entre 3")], r"2\sqrt[3]{9}"),
    9: (r"\dfrac{5}{\sqrt[3]{25}}", 5 / c(25),
        [(POR, r"= \dfrac{5}{\sqrt[3]{5^2}} \cdot \dfrac{\sqrt[3]{5}}{\sqrt[3]{5}}", c(5), r"$25 = 5^2$: falta un 5"),
         (OPERA, r"= \dfrac{5\sqrt[3]{5}}{5}", c(5), r"$\sqrt[3]{5^3} = 5$"),
         (FIN, r"= \sqrt[3]{5}", c(5), "5 entre 5")], r"\sqrt[3]{5}"),
    10: (r"\dfrac{4}{\sqrt[4]{2}}", 4 / root(2, 4),
         [(POR, r"= \dfrac{4}{\sqrt[4]{2}} \cdot \dfrac{\sqrt[4]{2^3}}{\sqrt[4]{2^3}}", 2 * root(8, 4), r"falta $2^3$ para llegar a $2^4$"),
          (OPERA, r"= \dfrac{4\sqrt[4]{8}}{2}", 2 * root(8, 4), r"$\sqrt[4]{2^4} = 2$"),
          (FIN, r"= 2\sqrt[4]{8}", 2 * root(8, 4), "4 entre 2")], r"2\sqrt[4]{8}"),
    11: (r"\dfrac{10}{\sqrt[5]{8}}", 10 / root(8, 5),
         [(POR, r"= \dfrac{10}{\sqrt[5]{2^3}} \cdot \dfrac{\sqrt[5]{2^2}}{\sqrt[5]{2^2}}", 5 * root(4, 5), r"$8 = 2^3$: falta $2^2$"),
          (OPERA, r"= \dfrac{10\sqrt[5]{4}}{2}", 5 * root(4, 5), r"$\sqrt[5]{2^5} = 2$"),
          (FIN, r"= 5\sqrt[5]{4}", 5 * root(4, 5), "10 entre 2")], r"5\sqrt[5]{4}"),
    12: (r"\dfrac{3}{\sqrt[5]{9}}", 3 / root(9, 5),
         [(POR, r"= \dfrac{3}{\sqrt[5]{3^2}} \cdot \dfrac{\sqrt[5]{3^3}}{\sqrt[5]{3^3}}", root(27, 5), r"$9 = 3^2$: falta $3^3$"),
          (OPERA, r"= \dfrac{3\sqrt[5]{27}}{3}", root(27, 5), r"$\sqrt[5]{3^5} = 3$"),
          (FIN, r"= \sqrt[5]{27}", root(27, 5), "3 entre 3")], r"\sqrt[5]{27}"),
    # ── tipo 3: conjugado ──
    13: (r"\dfrac{2}{\sqrt{3} + 1}", 2 / (s(3) + 1),
         [(POR, r"= \dfrac{2}{\sqrt{3} + 1} \cdot \dfrac{\sqrt{3} - 1}{\sqrt{3} - 1}", s(3) - 1, r"por el conjugado, $\sqrt{3} - 1$"),
          (CONJ, r"= \dfrac{2(\sqrt{3} - 1)}{3 - 1}", s(3) - 1, r"suma por diferencia: $(\sqrt{3})^2 - 1^2$"),
          (FIN, r"= \sqrt{3} - 1", s(3) - 1, "2 entre 2")], r"\sqrt{3} - 1"),
    14: (r"\dfrac{6}{3 - \sqrt{3}}", 6 / (3 - s(3)),
         [(POR, r"= \dfrac{6}{3 - \sqrt{3}} \cdot \dfrac{3 + \sqrt{3}}{3 + \sqrt{3}}", 3 + s(3), r"por el conjugado, $3 + \sqrt{3}$"),
          (CONJ, r"= \dfrac{6(3 + \sqrt{3})}{9 - 3}", 3 + s(3), r"suma por diferencia: $3^2 - (\sqrt{3})^2$"),
          (FIN, r"= 3 + \sqrt{3}", 3 + s(3), "6 entre 6")], r"3 + \sqrt{3}"),
    15: (r"\dfrac{3}{\sqrt{5} - \sqrt{2}}", 3 / (s(5) - s(2)),
         [(POR, r"= \dfrac{3}{\sqrt{5} - \sqrt{2}} \cdot \dfrac{\sqrt{5} + \sqrt{2}}{\sqrt{5} + \sqrt{2}}", s(5) + s(2), r"por el conjugado, $\sqrt{5} + \sqrt{2}$"),
          (CONJ, r"= \dfrac{3(\sqrt{5} + \sqrt{2})}{5 - 2}", s(5) + s(2), "suma por diferencia"),
          (FIN, r"= \sqrt{5} + \sqrt{2}", s(5) + s(2), "3 entre 3")], r"\sqrt{5} + \sqrt{2}"),
    16: (r"\dfrac{\sqrt{2}}{\sqrt{2} + 1}", s(2) / (s(2) + 1),
         [(POR, r"= \dfrac{\sqrt{2}}{\sqrt{2} + 1} \cdot \dfrac{\sqrt{2} - 1}{\sqrt{2} - 1}", 2 - s(2), r"por el conjugado, $\sqrt{2} - 1$"),
          (CONJ, r"= \dfrac{2 - \sqrt{2}}{2 - 1}", 2 - s(2), "arriba repartimos; abajo, suma por diferencia"),
          (FIN, r"= 2 - \sqrt{2}", 2 - s(2), "el denominador vale 1")], r"2 - \sqrt{2}"),
    17: (r"\dfrac{\sqrt{3} + 1}{\sqrt{3} - 1}", (s(3) + 1) / (s(3) - 1),
         [(POR, r"= \dfrac{\sqrt{3} + 1}{\sqrt{3} - 1} \cdot \dfrac{\sqrt{3} + 1}{\sqrt{3} + 1}", 2 + s(3), r"por el conjugado, $\sqrt{3} + 1$"),
          (CONJ, r"= \dfrac{(\sqrt{3} + 1)^2}{3 - 1}", 2 + s(3), "abajo, suma por diferencia"),
          (OPERA, r"= \dfrac{3 + 2\sqrt{3} + 1}{2} = \dfrac{4 + 2\sqrt{3}}{2}", 2 + s(3), "arriba, cuadrado de una suma"),
          (FIN, r"= 2 + \sqrt{3}", 2 + s(3), "dividimos cada término entre 2")], r"2 + \sqrt{3}"),
    18: (r"\dfrac{1}{\sqrt{3} + \sqrt{2}} + \dfrac{1}{\sqrt{3} - \sqrt{2}}", 1 / (s(3) + s(2)) + 1 / (s(3) - s(2)),
         [(POR, r"= \dfrac{1}{\sqrt{3} + \sqrt{2}} \cdot \dfrac{\sqrt{3} - \sqrt{2}}{\sqrt{3} - \sqrt{2}}", None, "cada una por su conjugado"),
          (POR, r"\phantom{=} + \dfrac{1}{\sqrt{3} - \sqrt{2}} \cdot \dfrac{\sqrt{3} + \sqrt{2}}{\sqrt{3} + \sqrt{2}}", 2 * s(3), ""),
          (CONJ, r"= \dfrac{\sqrt{3} - \sqrt{2}}{3 - 2} + \dfrac{\sqrt{3} + \sqrt{2}}{3 - 2}", 2 * s(3), "abajo, suma por diferencia"),
          (OPERA, r"= \sqrt{3} - \sqrt{2} + \sqrt{3} + \sqrt{2}", 2 * s(3), "los denominadores valen 1"),
          (FIN, r"= 2\sqrt{3}", 2 * s(3), r"los $\sqrt{2}$ se anulan")], r"2\sqrt{3}"),
}


def comprueba(i):
    _, v, filas, _ = D[i]
    for _, t, w, _ in filas:
        assert w is None or simplify(radsimp(w - v)) == 0, (i, t)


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
    {"id": "raiz-cuadrada", "nivel": 1, "ejemplos": [1, 2, 3, 4, 5, 6],
     "descripcion": "Una raíz cuadrada en el denominador", "crear": lambda r: ("fijo", r.randint(1, 6))},
    {"id": "otro-indice", "nivel": 2, "ejemplos": [7, 8, 9, 10, 11, 12],
     "descripcion": "Raíz de otro índice en el denominador", "crear": lambda r: ("fijo", r.randint(7, 12))},
    {"id": "conjugado", "nivel": 3, "ejemplos": [13, 14, 15, 16, 17, 18],
     "descripcion": "Binomio con raíces: multiplicar por el conjugado", "crear": lambda r: ("fijo", r.randint(13, 18))},
]


def valido(receta, item, lineas=None, resultado=None):
    return item[0] == "fijo" and 1 <= item[1] <= 18


def ejercicio(receta, item):
    if not valido(receta, item):
        return None
    e, sol, r = solucion(*item)
    return {"enunciado": e, "solucion": sol, "resumen": r}


FICHA_APROBADA = EJERCICIOS
