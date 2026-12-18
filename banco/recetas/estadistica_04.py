"""Ejercicios de la ficha estadistica-04 · Probabilidad: regla de Laplace (3º ESO). Ficha Nº 142.

Tema nuevo (sin ficha antigua ni vídeo). Solo regla de Laplace: contar casos favorables y posibles, sin árboles
(los árboles van en estadistica-05 y la mezcla más difícil en estadistica-06, 4º ESO).
- N1: un experimento sencillo (dado, bolsa, baraja, números, letras, ruleta).
- N2: suceso contrario, unión con la fórmula, «ninguno de los dos» y tabla de contingencia.
- N3: experimentos dobles contados en la tabla 6 × 6 de dos dados (o la lista de moneda y dado).
Cada probabilidad se cuenta con Fraction sobre todos los casos y se compara con la escrita.
"""
from itertools import product

from recetas.probabilidad_comun import (CONTRA, DADO, DOS_DADOS, FAV, POS, REGLA, F, al_lado, cierre, comprueba, fr,
                                         frs, laplace, pasos, rejilla_dados, res)

MOTOR = None

FICHA = {
    "id": "estadistica-04",
    "titulo": "Probabilidad: regla de Laplace",
    "curso": "3º ESO",
    "bloque": "Estadística y Probabilidad",
    "instruccion": "Calcula la probabilidad",
}

BARAJA = [(n, p) for n in range(1, 11) for p in "OCEB"]          # 8, 9, 10 = sota, caballo, rey


def sol(i):
    if i == 1:
        v = laplace(lambda x: x % 3 == 0, list(DADO))
        return ("Al lanzar un dado, probabilidad de sacar un múltiplo de $3$.",
                pasos([(POS, r"\text{Posibles: } \{1, 2, 3, 4, 5, 6\} \to 6", "casos posibles"),
                       (FAV, r"\text{Favorables: } \{3, 6\} \to 2", "casos favorables"),
                       (REGLA, rf"P = {frs(2, 6)} = {fr(v)}", "regla de Laplace")]) + cierre(v), res(v))
    if i == 2:
        v = laplace(lambda c: c == "V", list("RRRRRAAAVV"))
        return ("Una bolsa tiene $5$ bolas rojas, $3$ azules y $2$ verdes. Sacamos una: probabilidad de que sea verde.",
                pasos([(POS, r"5 + 3 + 2 = 10", "casos posibles"),
                       (FAV, r"2 \text{ verdes}", "casos favorables"),
                       (REGLA, rf"P = {frs(2, 10)} = {fr(v)}", "Laplace y simplificamos")]) + cierre(v), res(v))
    if i == 3:
        v = laplace(lambda c: c[0] >= 8, BARAJA)
        return ("De una baraja española de $40$ cartas se saca una. ¿Qué probabilidad hay de que sea una figura (sota, caballo o rey)?",
                pasos([(POS, r"40 \text{ cartas}", "casos posibles"),
                       (FAV, r"3 \text{ figuras} \cdot 4 \text{ palos} = 12", "casos favorables"),
                       (REGLA, rf"P = {frs(12, 40)} = {fr(v)}", "Laplace y simplificamos")]) + cierre(v), res(v))
    if i == 4:
        v = laplace(lambda n: n in (2, 3, 5, 7, 11, 13, 17, 19), list(range(1, 21)))
        return ("Elegimos al azar un número del $1$ al $20$. Probabilidad de que sea primo.",
                pasos([(POS, r"20", "casos posibles"),
                       (FAV, r"2, 3, 5, 7, 11, 13, 17, 19 \to 8", "primos"),
                       (REGLA, rf"P = {frs(8, 20)} = {fr(v)}", "Laplace")]) + cierre(v), res(v))
    if i == 5:
        v = laplace(lambda c: c in "AEIOU", list("PROBABILIDAD"))
        comprueba(v, F(5, 12))
        return ("Tomamos al azar una letra de la palabra PROBABILIDAD. Probabilidad de que sea una vocal.",
                pasos([(POS, r"\text{PROBABILIDAD} \to 12 \text{ letras}", "casos posibles"),
                       (FAV, r"O, A, I, I, A \to 5", "vocales (cuentan las repetidas)"),
                       (REGLA, rf"P = {fr(v)}", "Laplace")]) + cierre(v), res(v))
    if i == 6:
        v = laplace(lambda n: n % 4 == 0, list(range(1, 13)))
        return ("Una ruleta tiene $12$ casillas iguales, numeradas del $1$ al $12$. Probabilidad de que salga un múltiplo de $4$.",
                pasos([(POS, r"12", "casos posibles"),
                       (FAV, r"4, 8, 12 \to 3", "múltiplos de 4"),
                       (REGLA, rf"P = {frs(3, 12)} = {fr(v)}", "Laplace")]) + cierre(v), res(v))
    if i == 7:
        v = 1 - F(3, 10)
        comprueba(v, laplace(lambda c: c != "A", list("RRRRRAAAVV")))
        return ("Con la bolsa del ejercicio 2 ($5$ rojas, $3$ azules y $2$ verdes), probabilidad de que la bola \\textbf{no} sea azul.",
                pasos([(REGLA, rf"P(\text{{azul}}) = {frs(3, 10)}", "Laplace"),
                       (CONTRA, rf"P(\text{{no azul}}) = 1 - {frs(3, 10)} = {fr(v)}", "suceso contrario")]) + cierre(v), res(v))
    if i == 8:
        v = F(1, 2) + F(1, 2) - F(2, 6)
        comprueba(v, laplace(lambda x: x % 2 == 0 or x >= 4, list(DADO)))
        return (r"En un dado, $A =$ «par» y $B =$ «mayor o igual que $4$». Calcula $P(A \cup B)$ con la fórmula de la unión.",
                pasos([(POS, rf"A = \{{2, 4, 6\}},\; B = \{{4, 5, 6\}}", "escribimos los sucesos"),
                       (FAV, rf"A \cap B = \{{4, 6\}} \to P = {frs(2, 6)}", "lo que tienen en común"),
                       (REGLA, rf"P(A \cup B) = {frs(1, 2)} + {frs(1, 2)} - {frs(1, 3)} = {fr(v)}", "fórmula de la unión")])
                + cierre(v), res(v))
    if i == 9:
        v = laplace(lambda c: c[1] == "O" or c[0] >= 8, BARAJA)
        comprueba(v, F(10, 40) + F(12, 40) - F(3, 40))
        return ("Sacamos una carta de la baraja española. Probabilidad de que sea de oros o una figura.",
                pasos([(POS, rf"P(\text{{oros}}) = {frs(10, 40)},\; P(\text{{figura}}) = {frs(12, 40)}", "cada suceso"),
                       (FAV, rf"\text{{figuras de oros: }} 3 \to {frs(3, 40)}", "lo común"),
                       (REGLA, rf"P = {frs(10, 40)} + {frs(12, 40)} - {frs(3, 40)} = {fr(v)}", "fórmula de la unión")])
                + cierre(v), res(v))
    if i == 10:
        v = laplace(lambda n: n % 3 == 0 or n % 5 == 0, list(range(1, 31)))
        return ("Se elige un número del $1$ al $30$. Probabilidad de que sea múltiplo de $3$ o de $5$.",
                pasos([(POS, r"\text{Múltiplos de 3: } 10;\ \text{de 5: } 6", "cada suceso"),
                       (FAV, r"\text{De los dos (15 y 30): } 2", "no contar dos veces"),
                       (REGLA, rf"P = {frs(10 + 6 - 2, 30)} = {fr(v)}", "Laplace")]) + cierre(v), res(v))
    if i == 11:
        v = F(30 - (18 + 12 - 5), 30)
        alumnos = ["F"] * 13 + ["B"] * 7 + ["FB"] * 5 + ["-"] * 5
        comprueba(v, laplace(lambda a: a == "-", alumnos))
        return ("En una clase de $30$ alumnos, $18$ juegan al fútbol, $12$ al baloncesto y $5$ a los dos. "
                "Elegido uno al azar, ¿qué probabilidad hay de que no juegue a ninguno de los dos?",
                pasos([(FAV, r"18 + 12 - 5 = 25", "juegan a alguno"),
                       (CONTRA, r"30 - 25 = 5", "no juegan a ninguno"),
                       (REGLA, rf"P = {frs(5, 30)} = {fr(v)}", "Laplace")]) + cierre(v), res(v))
    if i == 12:
        g, sc = F(4 + 5, 30), F(11, 30)
        tabla = (r"{\small\renewcommand{\arraystretch}{1.15}\begin{tabular}{l|cc}"
                 r" & Gafas & Sin gafas \\ \hline Chicos & 4 & 10 \\ Chicas & 5 & 11 \end{tabular}}")
        tabla_sol = (r"{\footnotesize\renewcommand{\arraystretch}{1.15}\begin{tabular}{l|cc|c}"
                     r" & Gafas & Sin & Total \\ \hline Chicos & 4 & 10 & 14 \\ Chicas & 5 & {\color{mpnGreen}\textbf{11}} & 16 \\ \hline"
                     r" Total & {\color{mpnAmberText}\textbf{9}} & 21 & {\color{mpnBlue}\textbf{30}} \end{tabular}}")
        cuerpo = pasos([(POS, r"4 + 10 + 5 + 11 = 30", "total de alumnos"),
                        (REGLA, rf"P(\text{{gafas}}) = {frs(9, 30)} = {fr(g)}", "columna de gafas"),
                        (FAV, rf"P(\text{{chica sin gafas}}) = {fr(sc)}", "una sola casilla")])
        r = rf"{res(g)} y {res(sc)}"
        return ("La tabla muestra los alumnos de una clase. Se elige uno al azar. Halla $P(\\text{gafas})$ y $P(\\text{chica sin gafas})$."
                r"\par\vspace{3pt}" + tabla,
                cuerpo + r"\par\nobreak\vspace{3pt}" + tabla_sol + rf"\par\nobreak\vspace{{2pt}}Solución: {r}.", r)
    if i == 13:
        v = laplace(lambda u: sum(u) == 7, DOS_DADOS)
        cuerpo = pasos([(POS, r"6 \cdot 6 = 36", "casos posibles"),
                        (FAV, r"(1,6), (2,5), \dots, (6,1) \to 6", "en verde"),
                        (REGLA, rf"P = {frs(6, 36)} = {fr(v)}", "Laplace")]) + cierre(v)
        return ("Lanzamos dos dados. Probabilidad de que la suma sea $7$.",
                al_lado(cuerpo, rejilla_dados(lambda a, b: a + b == 7)), res(v))
    if i == 14:
        v = laplace(lambda u: 6 in u, DOS_DADOS)
        cuerpo = pasos([(POS, r"36", "casos posibles"),
                        (FAV, r"6 + 6 - 1 = 11", "fila y columna"),
                        (REGLA, rf"P = {fr(v)}", "Laplace")]) + cierre(v)
        return ("Con dos dados, probabilidad de sacar al menos un $6$.",
                al_lado(cuerpo, rejilla_dados(lambda a, b: a == 6 or b == 6)), res(v))
    if i == 15:
        v = laplace(lambda u: u[0] == "C" and u[1] % 2 == 0, list(product("CX", DADO)))
        return ("Moneda y dado a la vez: probabilidad de sacar cara y número par.",
                pasos([(POS, r"2 \cdot 6 = 12", "C1, ..., C6, X1, ..., X6"),
                       (FAV, r"C2,\ C4,\ C6 \to 3", "casos favorables"),
                       (REGLA, rf"P = {frs(3, 12)} = {fr(v)}", "Laplace")]) + cierre(v), res(v))
    if i == 16:
        v = laplace(lambda u: u[0] * u[1] % 2 == 0, DOS_DADOS)
        cuerpo = pasos([(CONTRA, r"3 \cdot 3 = 9", "impar por impar (blancas)"),
                        (FAV, r"36 - 9 = 27", "producto par"),
                        (REGLA, rf"P = {frs(27, 36)} = {fr(v)}", "Laplace")]) + cierre(v)
        return ("Se lanzan dos dados y se multiplican los resultados. Probabilidad de que el producto sea par.",
                al_lado(cuerpo, rejilla_dados(lambda a, b: a * b % 2 == 0)), res(v))
    if i == 17:
        v = laplace(lambda u: u[1] > u[0], DOS_DADOS)
        cuerpo = pasos([(POS, r"36", "casos posibles"),
                        (FAV, r"5 + 4 + 3 + 2 + 1 = 15", "sobre la diagonal"),
                        (REGLA, rf"P = {frs(15, 36)} = {fr(v)}", "Laplace")]) + cierre(v)
        return ("Si lanzamos un dado dos veces, probabilidad de que el segundo número sea mayor que el primero.",
                al_lado(cuerpo, rejilla_dados(lambda a, b: b > a)), res(v))
    if i == 18:
        v = laplace(lambda u: abs(u[0] - u[1]) == 2, DOS_DADOS)
        cuerpo = pasos([(POS, r"36", "casos posibles"),
                        (FAV, r"4 + 4 = 8", "dos diagonales"),
                        (REGLA, rf"P = {frs(8, 36)} = {fr(v)}", "Laplace")]) + cierre(v)
        return ("Tiramos dos dados. ¿Qué probabilidad hay de que se diferencien exactamente en $2$ (por ejemplo, $5$ y $3$)?",
                al_lado(cuerpo, rejilla_dados(lambda a, b: abs(a - b) == 2)), res(v))
    if i == 0:   # ejemplo resuelto: dos monedas, al menos una cara
        return None, None, res(laplace(lambda u: "C" in u, list(product("CX", repeat=2))))
    raise KeyError(i)


def solucion(tipo, i):
    return sol(i)


EJERCICIOS = {i: ("fijo", i) for i in range(1, 19)}
EJEMPLO = ("fijo", 0)

RECETAS = [
    {"id": "laplace-un-experimento", "nivel": 1, "ejemplos": [1, 2, 3, 4, 5, 6],
     "descripcion": "Regla de Laplace en un experimento sencillo", "crear": lambda r: ("fijo", r.randint(1, 6))},
    {"id": "contrario-union-tablas", "nivel": 2, "ejemplos": [7, 8, 9, 10, 11, 12],
     "descripcion": "Suceso contrario, unión y tabla de contingencia", "crear": lambda r: ("fijo", r.randint(7, 12))},
    {"id": "tabla-dos-dados", "nivel": 3, "ejemplos": [13, 14, 15, 16, 17, 18],
     "descripcion": "Experimentos dobles contados en la tabla de dos dados", "crear": lambda r: ("fijo", r.randint(13, 18))},
]


def valido(receta, item, lineas=None, resultado=None):
    return item[0] == "fijo" and 1 <= item[1] <= 18


def ejercicio(receta, item):
    if not valido(receta, item):
        return None
    e, s, r = solucion(*item)
    return {"enunciado": e, "solucion": s, "resumen": r}


FICHA_APROBADA = EJERCICIOS
