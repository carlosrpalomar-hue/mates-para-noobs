"""Ejercicios de la ficha estadistica-06 · Probabilidad: problemas de Laplace y árboles (4º ESO). Ficha Nº 150.

Mezcla más difícil de la regla de Laplace y los diagramas de árbol. No repite ejercicios de la Nº 142 (Laplace, 3º)
ni de la Nº 186 (árboles, 3º). Las ramas se escriben como intersecciones, P(A₁ ∩ B₂), como pidió el usuario en la 186.
- N1: Laplace con contrario y unión, extracciones con reemplazamiento y «al menos una» con cuatro monedas.
- N2: porcentajes y tablas de contingencia, máximo de dos dados, tres extracciones sin reemplazamiento, dos cartas y test.
- N3: moneda trucada, pasar una bola de urna, tiros por turnos, test médico, partido al mejor de tres y hallar x.
Cada probabilidad se calcula con Fraction contando todos los casos o sumando todas las ramas.
"""
from itertools import permutations, product

import sympy

from recetas.probabilidad_comun import (CONTRA, DADO, DOS_DADOS, FAV, POS, REGLA, SUMA, F, al_lado, arbol, cierre,
                                         comprueba, con_dibujo, fr, frs, laplace, pasos, rejilla_dados, res)

MOTOR = None

FICHA = {
    "id": "estadistica-06",
    "titulo": "Probabilidad: problemas de Laplace y árboles",
    "curso": "4º ESO",
    "bloque": "Estadística y Probabilidad",
    "instruccion": "Calcula la probabilidad",
}

BARAJA = [(n, p) for n in range(1, 11) for p in "OCEB"]


def sol(i):
    if i == 1:
        v = laplace(lambda u: sum(u) >= 10, DOS_DADOS)
        cuerpo = pasos([(POS, r"36", "casos posibles"),
                        (FAV, r"1 + 2 + 3 = 6", "suma 12, 11 y 10"),
                        (REGLA, rf"P = {frs(6, 36)} = {fr(v)}", "Laplace")]) + cierre(v)
        return ("Lanzamos dos dados. Probabilidad de que la suma sea $10$ o más.",
                al_lado(cuerpo, rejilla_dados(lambda a, b: a + b >= 10)), res(v))
    if i == 2:
        v = laplace(lambda n: str(n) == str(n)[::-1], list(range(10, 100)))
        return ("Se elige al azar un número de dos cifras. Probabilidad de que sea capicúa.",
                pasos([(POS, r"10, 11, \dots, 99 \to 90", "casos posibles"),
                       (FAV, r"11, 22, \dots, 99 \to 9", "capicúas"),
                       (REGLA, rf"P = {frs(9, 90)} = {fr(v)}", "Laplace")]) + cierre(v), res(v))
    if i == 3:
        v = laplace(lambda c: not (c[0] == 1 or c[1] == "C"), BARAJA)
        comprueba(v, 1 - F(4 + 10 - 1, 40))
        return ("De una baraja española se saca una carta. ¿Qué probabilidad hay de que no sea ni un as ni una copa?",
                pasos([(FAV, r"\text{As o copa: } 4 + 10 - 1 = 13", "el as de copas, una vez"),
                       (REGLA, rf"P(\text{{as o copa}}) = {frs(13, 40)}", "Laplace"),
                       (CONTRA, rf"P = 1 - {frs(13, 40)} = {fr(v)}", "suceso contrario")]) + cierre(v), res(v))
    if i == 4:
        v = F(2, 10) ** 2 + F(3, 10) ** 2 + F(5, 10) ** 2
        comprueba(v, laplace(lambda u: u[0] == u[1], list(product("BBNNNRRRRR", repeat=2))))
        return ("Una urna tiene $2$ bolas blancas, $3$ negras y $5$ rojas. Se sacan dos con reemplazamiento. Probabilidad de que sean del mismo color.",
                pasos([(REGLA, rf"P(B_1 \cap B_2) = {frs(2, 10)} \cdot {frs(2, 10)} = {frs(4, 100)}", "dos blancas"),
                       (REGLA, rf"P(N_1 \cap N_2) = {frs(9, 100)},\ P(R_1 \cap R_2) = {frs(25, 100)}", "dos negras, dos rojas"),
                       (SUMA, rf"P = {frs(38, 100)} = {fr(v)}", "sumamos las tres ramas")]) + cierre(v), res(v))
    if i == 5:
        u = F(1, 2) + F(1, 3) - F(1, 6)
        n = 1 - u
        r = rf"{res(u)} y {res(n)}"
        return (r"Sabemos que $P(A) = \frac12$, $P(B) = \frac13$ y $P(A \cap B) = \frac16$. Calcula $P(A \cup B)$ y la probabilidad de que no ocurra ni $A$ ni $B$.",
                pasos([(REGLA, rf"P(A \cup B) = {frs(1, 2)} + {frs(1, 3)} - {frs(1, 6)} = {fr(u)}", "fórmula de la unión"),
                       (CONTRA, rf"P(\overline{{A}} \cap \overline{{B}}) = 1 - {fr(u)} = {fr(n)}", "«ni A ni B» = contrario de la unión")])
                + rf"\par\nobreak\vspace{{2pt}}Solución: {r}.", r)
    if i == 6:
        v = 1 - F(1, 2) ** 4
        comprueba(v, laplace(lambda u: "C" in u, list(product("CX", repeat=4))))
        return ("Lanzamos cuatro monedas. Probabilidad de sacar al menos una cara.",
                pasos([(CONTRA, r"\text{Contrario: ninguna cara (todo cruces)}", "«al menos una»"),
                       (REGLA, rf"P(X_1 \cap X_2 \cap X_3 \cap X_4) = \left({frs(1, 2)}\right)^4 = {frs(1, 16)}", "por la rama"),
                       (CONTRA, rf"P = 1 - {frs(1, 16)} = {fr(v)}", "suceso contrario")]) + cierre(v), res(v))
    if i == 7:
        v = F(100 - (60 + 30 - 10), 100)
        return ("En un instituto, el $60\\%$ de los alumnos estudia inglés, el $30\\%$ francés y el $10\\%$ los dos idiomas. "
                "Elegido un alumno al azar, probabilidad de que no estudie ninguno de los dos.",
                pasos([(REGLA, r"P(I \cup F) = 60\% + 30\% - 10\% = 80\%", "fórmula de la unión"),
                       (CONTRA, rf"P = 100\% - 80\% = 20\% = {frs(20, 100)} = {fr(v)}", "suceso contrario")]) + cierre(v), res(v))
    if i == 8:
        a, s = F(86, 120), F(14, 120)
        tabla = (r"{\small\renewcommand{\arraystretch}{1.15}\begin{tabular}{l|cc}"
                 r" & Aprueban & Suspenden \\ \hline Chicos & 30 & 20 \\ Chicas & 56 & 14 \end{tabular}}")
        tabla_sol = (r"{\footnotesize\renewcommand{\arraystretch}{1.15}\begin{tabular}{l|cc|c}"
                     r" & Aprueban & Suspenden & Total \\ \hline Chicos & 30 & 20 & 50 \\ Chicas & 56 & {\color{mpnGreen}\textbf{14}} & 70 \\ \hline"
                     r" Total & {\color{mpnAmberText}\textbf{86}} & 34 & {\color{mpnBlue}\textbf{120}} \end{tabular}}")
        cuerpo = pasos([(POS, r"50 + 70 = 120", "total de alumnos"),
                        (REGLA, rf"P(\text{{aprobar}}) = {frs(86, 120)} = {fr(a)}", "columna de aprobados"),
                        (FAV, rf"P(\text{{chica}} \cap \text{{suspende}}) = {frs(14, 120)} = {fr(s)}", "una sola casilla")])
        r = rf"{res(a)} y {res(s)}"
        return ("La tabla recoge los resultados de un examen de los $120$ alumnos de 4º. Se elige uno al azar. Halla $P(\\text{aprobar})$ "
                "y la probabilidad de que sea una chica que ha suspendido.\\par\\vspace{3pt}" + tabla,
                cuerpo + r"\par\nobreak\vspace{3pt}" + tabla_sol + rf"\par\nobreak\vspace{{2pt}}Solución: {r}.", r)
    if i == 9:
        v = laplace(lambda u: max(u) == 4, DOS_DADOS)
        cuerpo = pasos([(POS, r"36", "casos posibles"),
                        (FAV, r"4 + 3 = 7", "fila y columna del 4"),
                        (REGLA, rf"P = {fr(v)}", "Laplace")]) + cierre(v)
        return ("Se lanzan dos dados y nos fijamos en el mayor de los dos números. Probabilidad de que el mayor sea $4$.",
                al_lado(cuerpo, rejilla_dados(lambda a, b: max(a, b) == 4)), res(v))
    if i == 10:
        v = F(5, 8) * F(4, 7) * F(3, 6) + F(3, 8) * F(2, 7) * F(1, 6)
        comprueba(v, laplace(lambda u: len(set(u)) == 1, list(permutations("BBBBBNNN", 3))))
        return ("Una urna tiene $5$ bolas blancas y $3$ negras. Se sacan tres sin reemplazamiento. Probabilidad de que las tres sean del mismo color.",
                pasos([(REGLA, rf"P(B_1 \cap B_2 \cap B_3) = {frs(5, 8)} \cdot {frs(4, 7)} \cdot {frs(3, 6)} = {frs(60, 336)}", "tres blancas"),
                       (REGLA, rf"P(N_1 \cap N_2 \cap N_3) = {frs(3, 8)} \cdot {frs(2, 7)} \cdot {frs(1, 6)} = {frs(6, 336)}", "tres negras"),
                       (SUMA, rf"P = {frs(66, 336)} = {fr(v)}", "sumamos las dos ramas")]) + cierre(v), res(v))
    if i == 11:
        v = F(12, 40) * F(11, 39)
        comprueba(v, laplace(lambda u: u[0][0] >= 8 and u[1][0] >= 8, list(permutations(BARAJA, 2))))
        dib = arbol([("Fig", (12, 40), [("Fig", (11, 39), None), ("No", (28, 39), None)]),
                     ("No", (28, 40), [("Fig", (12, 39), None), ("No", (27, 39), None)])], [(0, 0)], REGLA)
        cuerpo = pasos([(POS, r"12 \text{ figuras de } 40", "sota, caballo y rey"),
                        (REGLA, rf"P(F_1 \cap F_2) = {frs(12, 40)} \cdot {frs(11, 39)} = {frs(132, 1560)} = {fr(v)}", "por la rama")]) + cierre(v)
        return ("Se sacan dos cartas de una baraja española sin devolver la primera. Probabilidad de que las dos sean figuras.",
                con_dibujo(cuerpo, dib), res(v))
    if i == 12:
        v = 1 - F(3, 4) ** 3
        comprueba(v, laplace(lambda u: 0 in u, list(product(range(4), repeat=3))))
        return ("Un test tiene $3$ preguntas de $4$ opciones (solo una correcta) y se contesta al azar. Probabilidad de acertar al menos una.",
                pasos([(CONTRA, r"\text{Contrario: fallar las tres}", "«al menos una»"),
                       (REGLA, rf"P(M_1 \cap M_2 \cap M_3) = \left({frs(3, 4)}\right)^3 = {frs(27, 64)}", "fallar: 3 de 4"),
                       (CONTRA, rf"P = 1 - {frs(27, 64)} = {fr(v)}", "suceso contrario")]) + cierre(v), res(v))
    if i == 13:
        p = F(2, 3)
        v = 3 * p * p * (1 - p)
        h = lambda: [("C", (2, 3), None), ("X", (1, 3), None)]
        m = lambda: [("C", (2, 3), h()), ("X", (1, 3), h())]
        dib = arbol([("C", (2, 3), m()), ("X", (1, 3), m())], [(0, 0, 1), (0, 1, 0), (1, 0, 0)], SUMA, dx=1.3, dy=0.66)
        cuerpo = pasos([(REGLA, rf"P(C_1 \cap C_2 \cap X_3) = {frs(2, 3)} \cdot {frs(2, 3)} \cdot {frs(1, 3)} = {frs(4, 27)}", "una rama"),
                        (FAV, r"CCX,\ CXC,\ XCC", "tres ramas iguales"),
                        (SUMA, rf"P = 3 \cdot {frs(4, 27)} = {frs(12, 27)} = {fr(v)}", "sumamos las ramas")]) + cierre(v)
        return ("Una moneda está trucada: sale cara con probabilidad $\\frac23$. Se lanza tres veces. Probabilidad de sacar exactamente dos caras.",
                con_dibujo(cuerpo, dib), res(v))
    if i == 14:
        v = F(3, 5) * F(2, 6) + F(2, 5) * F(1, 6)
        casos = [(x, y) for x in "BBBNN" for y in ({"B": "BBNNNN", "N": "BNNNNN"}[x])]
        comprueba(v, laplace(lambda u: u[1] == "B", casos))
        dib = arbol([("B", (3, 5), [("B", (2, 6), None), ("N", (4, 6), None)]),
                     ("N", (2, 5), [("B", (1, 6), None), ("N", (5, 6), None)])], [(0, 0), (1, 0)], SUMA)
        cuerpo = pasos([(POS, r"\text{Pasa B: en } B \text{ hay } 2B,\,4N;\ \text{pasa N: } 1B,\,5N", "la urna B cambia"),
                        (REGLA, rf"P(B_1 \cap B_2) = {frs(3, 5)} \cdot {frs(2, 6)} = {frs(6, 30)}", "pasa blanca"),
                        (REGLA, rf"P(N_1 \cap B_2) = {frs(2, 5)} \cdot {frs(1, 6)} = {frs(2, 30)}", "pasa negra"),
                        (SUMA, rf"P = {frs(8, 30)} = {fr(v)}", "sumamos las ramas")]) + cierre(v)
        return ("La urna A tiene $3$ bolas blancas y $2$ negras; la urna B, $1$ blanca y $4$ negras. Se pasa una bola al azar de A a B "
                "y después se saca una bola de B. Probabilidad de que sea blanca.", con_dibujo(cuerpo, dib), res(v))
    if i == 15:
        a, l = F(2, 3), F(1, 2)
        v = a + (1 - a) * (1 - l) * a
        dib = arbol([("E", (2, 3), None),
                     ("F", (1, 3), [("E", (1, 2), None),
                                        ("F", (1, 2), [("E", (2, 3), None),
                                                            ("F", (1, 3), None)])])],
                    [(0,), (1, 1, 0)], SUMA, dx=1.4, dy=0.68)
        cuerpo = pasos([(POS, r"\text{Tiros: 1.º y 3.º Ana, 2.º y 4.º Luis}", "E encesta, F falla"),
                        (REGLA, rf"P(E_1) = {frs(2, 3)}", "Ana gana a la primera"),
                        (REGLA, rf"P(F_1 \cap F_2 \cap E_3) = {frs(1, 3)} \cdot {frs(1, 2)} \cdot {frs(2, 3)} = {frs(1, 9)}", "falla, falla Luis, encesta"),
                        (SUMA, rf"P = {frs(2, 3)} + {frs(1, 9)} = {fr(v)}", "sumamos las ramas")]) + cierre(v)
        return ("Ana encesta un tiro con probabilidad $\\frac23$ y Luis con $\\frac12$. Tiran por turnos, empezando por Ana; gana el primero "
                "que enceste y cada uno tiene como mucho dos tiros. Probabilidad de que gane Ana.", con_dibujo(cuerpo, dib), res(v))
    if i == 16:
        v = F(1, 10) * F(9, 10) + F(9, 10) * F(1, 20)
        comprueba(v, F(27, 200))
        dib = arbol([("Enf", (1, 10), [("$+$", (9, 10), None), ("$-$", (1, 10), None)]),
                     ("Sano", (9, 10), [("$+$", (1, 20), None), ("$-$", (19, 20), None)])], [(0, 0), (1, 0)], SUMA)
        cuerpo = pasos([(POS, r"5\% = \tfrac{1}{20}", "falso positivo"),
                        (REGLA, rf"P(E \cap +) = {frs(1, 10)} \cdot {frs(9, 10)} = {frs(9, 100)}", "enfermo y positivo"),
                        (REGLA, rf"P(S \cap +) = {frs(9, 10)} \cdot {frs(1, 20)} = {frs(9, 200)}", "sano y positivo"),
                        (SUMA, rf"P(+) = {frs(18, 200)} + {frs(9, 200)} = {fr(v)}", "sumamos las ramas")]) + cierre(v)
        return ("El $10\\%$ de una población tiene una enfermedad. Una prueba da positivo en el $90\\%$ de los enfermos y, por error, "
                "en el $5\\%$ de los sanos. Probabilidad de que la prueba dé positivo a una persona al azar.", con_dibujo(cuerpo, dib), res(v))
    if i == 17:
        g = F(2, 3)
        v = g * g + 2 * g * g * (1 - g)
        comprueba(v, sum(g ** s.count("G") * (1 - g) ** s.count("P") for s in ("GG", "GPG", "PGG")))
        dib = arbol([("G", (2, 3), [("G", (2, 3), None), ("P", (1, 3), [("G", (2, 3), None), ("P", (1, 3), None)])]),
                     ("P", (1, 3), [("G", (2, 3), [("G", (2, 3), None), ("P", (1, 3), None)]), ("P", (1, 3), None)])],
                    [(0, 0), (0, 1, 0), (1, 0, 0)], SUMA, dx=1.3, dy=0.68)
        cuerpo = pasos([(REGLA, rf"P(G_1 \cap G_2) = {frs(4, 9)}", "gana los dos primeros"),
                        (REGLA, rf"P(G_1 \cap P_2 \cap G_3) = {frs(2, 3)} \cdot {frs(1, 3)} \cdot {frs(2, 3)} = {frs(4, 27)}", "igual que $P_1 \\cap G_2 \\cap G_3$"),
                        (SUMA, rf"P = {frs(12, 27)} + {frs(4, 27)} + {frs(4, 27)} = {fr(v)}", "sumamos las tres ramas")]) + cierre(v)
        return ("Un tenista gana cada set con probabilidad $\\frac23$. El partido es al mejor de tres sets (gana quien llega antes a dos). "
                "Probabilidad de que gane el partido.", con_dibujo(cuerpo, dib), res(v))
    if i == 18:
        x = sympy.symbols("x")
        s = [r for r in sympy.solve(sympy.Rational(3) / (3 + x) * 2 / (2 + x) - sympy.Rational(1, 5), x) if r > 0]
        assert s == [3]
        comprueba(F(3, 6) * F(2, 5), F(1, 5))
        r = r"$\res{x = 3}$"
        return ("Una urna tiene $3$ bolas rojas y $x$ azules. Al sacar dos sin reemplazamiento, la probabilidad de que las dos sean rojas es "
                "$\\frac15$. ¿Cuántas bolas azules hay?",
                pasos([(REGLA, r"\dfrac{3}{3 + x} \cdot \dfrac{2}{2 + x} = \dfrac{1}{5}", "por la rama"),
                       (POS, r"(3 + x)(2 + x) = 30", "multiplicamos en cruz"),
                       (SUMA, r"x^2 + 5x - 24 = 0 \to x = 3 \text{ (o } -8\text{)}", "solo vale la positiva"),
                       (FAV, rf"\text{{Comprobación: }} {frs(3, 6)} \cdot {frs(2, 5)} = {frs(6, 30)} = {frs(1, 5)}", "sustituimos")])
                + rf"\par\nobreak\vspace{{2pt}}Solución: {r}.", r)
    if i == 0:   # ejemplo resuelto: 3 rojas y 1 azul, dos sin reemplazamiento, al menos una azul
        v = 1 - F(3, 4) * F(2, 3)
        comprueba(v, laplace(lambda u: "A" in u, list(permutations("RRRA", 2))))
        return None, None, res(v)
    raise KeyError(i)


def solucion(tipo, i):
    return sol(i)


EJERCICIOS = {i: ("fijo", i) for i in range(1, 19)}
EJEMPLO = ("fijo", 0)

RECETAS = [
    {"id": "laplace-contrario-reemplazamiento", "nivel": 1, "ejemplos": [1, 2, 3, 4, 5, 6],
     "descripcion": "Laplace con contrario y unión, y extracciones con reemplazamiento", "crear": lambda r: ("fijo", r.randint(1, 6))},
    {"id": "tablas-y-tres-extracciones", "nivel": 2, "ejemplos": [7, 8, 9, 10, 11, 12],
     "descripcion": "Porcentajes, tablas de contingencia, sin reemplazamiento y «al menos una»", "crear": lambda r: ("fijo", r.randint(7, 12))},
    {"id": "problemas-de-arbol", "nivel": 3, "ejemplos": [13, 14, 15, 16, 17, 18],
     "descripcion": "Problemas de árbol: moneda trucada, cambio de urna, turnos, test médico, mejor de tres y hallar x",
     "crear": lambda r: ("fijo", r.randint(13, 18))},
]


def valido(receta, item, lineas=None, resultado=None):
    return item[0] == "fijo" and 1 <= item[1] <= 18


def ejercicio(receta, item):
    if not valido(receta, item):
        return None
    e, s, r = solucion(*item)
    return {"enunciado": e, "solucion": s, "resumen": r}


FICHA_APROBADA = EJERCICIOS
