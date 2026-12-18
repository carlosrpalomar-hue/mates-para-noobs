"""Ejercicios de la ficha estadistica-05 · Probabilidad: diagramas de árbol (3º ESO). Ficha Nº 186.

Parte de la división de la probabilidad en tres fichas (Nº 142 Laplace, esta de árboles y Nº 150 mezcla de 4º).
Todos los ejercicios se resuelven con un árbol dibujado (TikZ, debajo de los pasos, con las ramas buenas en color).
- N1: una sola rama (se multiplica a lo largo de ella), con reemplazamiento o sucesos independientes.
- N2: varias ramas que se suman y extracciones sin reemplazamiento.
- N3: tres etapas, «al menos uno» por el contrario y dos caminos (se elige primero la urna).
Cada probabilidad se calcula multiplicando por las ramas y se comprueba contando todos los casos (o sumando todas
las ramas) con Fraction.
"""
from itertools import permutations, product

from recetas.probabilidad_comun import (CONTRA, DADO, DOS_DADOS, FAV, POS, REGLA, SUMA, F, arbol, cierre, comprueba,
                                         con_dibujo, fr, frs, laplace, pasos, res)

MOTOR = None

FICHA = {
    "id": "estadistica-05",
    "titulo": "Probabilidad: diagramas de árbol",
    "curso": "3º ESO",
    "bloque": "Estadística y Probabilidad",
    "instruccion": "Calcula la probabilidad con un diagrama de árbol",
}

BARAJA = [(n, p) for n in range(1, 11) for p in "OCEB"]


def dos(a, pa, b, pb, hijos=None):
    """Dos ramas a/b con probabilidades pa/pb; hijos = función que da las ramas siguientes (o None)."""
    return [(a, pa, hijos() if hijos else None), (b, pb, hijos() if hijos else None)]


def urna_sin(x, nx, y, ny):
    """Dos extracciones sin reemplazamiento de una urna con nx bolas x y ny bolas y."""
    n = nx + ny
    return [(x, (nx, n), [(x, (nx - 1, n - 1), None), (y, (ny, n - 1), None)]),
            (y, (ny, n), [(x, (nx, n - 1), None), (y, (ny - 1, n - 1), None)])]


def sol(i):
    if i == 1:
        v = F(1, 2) * F(1, 2)
        comprueba(v, laplace(lambda u: u == ("C", "C"), list(product("CX", repeat=2))))
        dib = arbol(dos("C", (1, 2), "X", (1, 2), lambda: dos("C", (1, 2), "X", (1, 2))), [(0, 0)], REGLA)
        cuerpo = pasos([(REGLA, rf"P(C_1 \cap C_2) = {frs(1, 2)} \cdot {frs(1, 2)} = {fr(v)}", "intersección: por la rama")]) + cierre(v)
        return ("Lanzamos dos monedas. Probabilidad de sacar dos caras.", con_dibujo(cuerpo, dib), res(v))
    if i == 2:
        v = 3 * F(1, 2) ** 3
        comprueba(v, laplace(lambda u: u.count("C") == 2, list(product("CX", repeat=3))))
        h = lambda: dos("C", None, "X", None)
        m = lambda: dos("C", None, "X", None, h)
        dib = arbol(dos("C", None, "X", None, m), [(0, 0, 1), (0, 1, 0), (1, 0, 0)], SUMA, dx=1.25, dy=0.5)
        cuerpo = pasos([(REGLA, rf"P(C_1 \cap C_2 \cap X_3) = {frs(1, 2)} \cdot {frs(1, 2)} \cdot {frs(1, 2)} = {frs(1, 8)}", "y así cada rama"),
                        (FAV, r"CCX,\ CXC,\ XCC \to 3 \text{ ramas}", "ramas en verde, iguales"),
                        (SUMA, rf"P = 3 \cdot {frs(1, 8)} = {fr(v)}", "sumamos las ramas")]) + cierre(v)
        return ("Se lanzan tres monedas. ¿Qué probabilidad hay de sacar exactamente dos caras?", con_dibujo(cuerpo, dib), res(v))
    if i == 3:
        v = F(3, 5) * F(3, 5)
        comprueba(v, laplace(lambda u: u == ("R", "R"), list(product("RRRAA", repeat=2))))
        dib = arbol(dos("R", (3, 5), "A", (2, 5), lambda: dos("R", (3, 5), "A", (2, 5))), [(0, 0)], REGLA)
        cuerpo = pasos([(POS, r"P(R) = \tfrac35 \text{ las dos veces}", "se devuelve la bola"),
                        (REGLA, rf"P(R_1 \cap R_2) = {frs(3, 5)} \cdot {frs(3, 5)} = {fr(v)}", "intersección: por la rama")]) + cierre(v)
        return ("Una urna tiene $3$ bolas rojas y $2$ azules. Se sacan dos \\textbf{con} reemplazamiento. Probabilidad de que las dos sean rojas.",
                con_dibujo(cuerpo, dib), res(v))
    if i == 4:
        v = F(1, 4) * F(1, 4)
        comprueba(v, laplace(lambda u: u == (0, 0), list(product(range(4), repeat=2))))
        dib = arbol(dos("Bien", (1, 4), "Mal", (3, 4), lambda: dos("Bien", (1, 4), "Mal", (3, 4))), [(0, 0)], REGLA)
        cuerpo = pasos([(POS, r"B = \text{bien};\ P(B) = \tfrac14", "1 opción buena de 4"),
                        (REGLA, rf"P(B_1 \cap B_2) = {frs(1, 4)} \cdot {frs(1, 4)} = {fr(v)}", "intersección: por la rama")]) + cierre(v)
        return ("Un test tiene $2$ preguntas con $4$ opciones cada una y solo una es correcta. Si contestas al azar, probabilidad de acertar las dos.",
                con_dibujo(cuerpo, dib), res(v))
    if i == 5:
        v = F(3, 4) * F(3, 4)
        dib = arbol(dos("E", (3, 4), "F", (1, 4), lambda: dos("E", (3, 4), "F", (1, 4))), [(0, 0)], REGLA)
        cuerpo = pasos([(POS, r"P(E) = \tfrac34,\ P(F) = \tfrac14", "encesta o falla"),
                        (REGLA, rf"P(E_1 \cap E_2) = {frs(3, 4)} \cdot {frs(3, 4)} = {fr(v)}", "intersección: por la rama")]) + cierre(v)
        return ("Un jugador encesta $3$ de cada $4$ tiros libres. Lanza dos. Probabilidad de que enceste los dos.",
                con_dibujo(cuerpo, dib), res(v))
    if i == 6:
        v = F(3, 5) * F(2, 5)
        comprueba(v, laplace(lambda u: u == ("R", "A"), list(product("RRRAA", repeat=2))))
        dib = arbol(dos("R", (3, 5), "A", (2, 5), lambda: dos("R", (3, 5), "A", (2, 5))), [(0, 1)], REGLA)
        cuerpo = pasos([(REGLA, rf"P(R_1 \cap A_2) = {frs(3, 5)} \cdot {frs(2, 5)} = {fr(v)}", "rama roja y luego azul")]) + cierre(v)
        return ("Con la urna del ejercicio 3 (dos bolas con reemplazamiento), probabilidad de que la primera sea roja y la segunda azul.",
                con_dibujo(cuerpo, dib), res(v))

    bolas = list(permutations("BBBBNNNNNN", 2))
    if i == 7:
        v = F(4, 10) * F(3, 9)
        comprueba(v, laplace(lambda u: u == ("B", "B"), bolas))
        cuerpo = pasos([(POS, r"\text{2.ª: quedan 3 blancas de 9}", "no se devuelve"),
                        (REGLA, rf"P(B_1 \cap B_2) = {frs(4, 10)} \cdot {frs(3, 9)} = {fr(v)}", "intersección: por la rama")]) + cierre(v)
        return ("Una urna tiene $4$ bolas blancas y $6$ negras. Se sacan dos \\textbf{sin} reemplazamiento. Probabilidad de que las dos sean blancas.",
                con_dibujo(cuerpo, arbol(urna_sin("B", 4, "N", 6), [(0, 0)], REGLA)), res(v))
    if i == 8:
        v = F(4, 10) * F(6, 9) + F(6, 10) * F(4, 9)
        comprueba(v, laplace(lambda u: u[0] != u[1], bolas))
        cuerpo = pasos([(REGLA, rf"P(B_1 \cap N_2) = {frs(4, 10)} \cdot {frs(6, 9)} = {frs(24, 90)}", "rama B y luego N"),
                        (REGLA, rf"P(N_1 \cap B_2) = {frs(6, 10)} \cdot {frs(4, 9)} = {frs(24, 90)}", "rama N y luego B"),
                        (SUMA, rf"P = {frs(48, 90)} = {fr(v)}", "sumamos las ramas")]) + cierre(v)
        return ("Con la urna del ejercicio anterior (dos bolas sin reemplazamiento), probabilidad de sacar una bola de cada color.",
                con_dibujo(cuerpo, arbol(urna_sin("B", 4, "N", 6), [(0, 1), (1, 0)], SUMA)), res(v))
    if i == 9:
        v = F(3, 4) * F(1, 4) + F(1, 4) * F(3, 4)
        dib = arbol(dos("E", (3, 4), "F", (1, 4), lambda: dos("E", (3, 4), "F", (1, 4))), [(0, 1), (1, 0)], SUMA)
        cuerpo = pasos([(REGLA, rf"P(E_1 \cap F_2) = {frs(3, 4)} \cdot {frs(1, 4)} = {frs(3, 16)}", "encesta y falla"),
                        (REGLA, rf"P(F_1 \cap E_2) = {frs(1, 4)} \cdot {frs(3, 4)} = {frs(3, 16)}", "falla y encesta"),
                        (SUMA, rf"P = {frs(6, 16)} = {fr(v)}", "sumamos las ramas")]) + cierre(v)
        return ("El jugador del ejercicio 5 (encesta $3$ de cada $4$) lanza dos tiros. Probabilidad de que enceste exactamente uno.",
                con_dibujo(cuerpo, dib), res(v))
    if i == 10:
        v = F(5, 8) * F(4, 7) + F(3, 8) * F(2, 7)
        comprueba(v, laplace(lambda u: u[0] == u[1], list(permutations("FFFFFLLL", 2))))
        cuerpo = pasos([(REGLA, rf"P(F_1 \cap F_2) = {frs(5, 8)} \cdot {frs(4, 7)} = {frs(20, 56)}", "dos de fresa"),
                        (REGLA, rf"P(L_1 \cap L_2) = {frs(3, 8)} \cdot {frs(2, 7)} = {frs(6, 56)}", "dos de limón"),
                        (SUMA, rf"P = {frs(26, 56)} = {fr(v)}", "sumamos las ramas")]) + cierre(v)
        return ("En una bolsa hay $5$ caramelos de fresa y $3$ de limón. Coges dos sin mirar (y sin devolver el primero). "
                "Probabilidad de que sean del mismo sabor.",
                con_dibujo(cuerpo, arbol(urna_sin("F", 5, "L", 3), [(0, 0), (1, 1)], SUMA)), res(v))
    if i == 11:
        v = F(1, 6) * F(5, 6) + F(5, 6) * F(1, 6)
        comprueba(v, laplace(lambda u: (u[0] == 6) != (u[1] == 6), DOS_DADOS))
        dib = arbol(dos("6", (1, 6), "no 6", (5, 6), lambda: dos("6", (1, 6), "no 6", (5, 6))), [(0, 1), (1, 0)], SUMA)
        cuerpo = pasos([(POS, r"S = \text{«sale 6»},\ \overline{S} = \text{«no sale 6»}", "solo importa el 6"),
                        (REGLA, rf"P(S_1 \cap \overline{{S}}_2) = {frs(1, 6)} \cdot {frs(5, 6)} = {frs(5, 36)}", "igual que $\\overline{S}_1 \\cap S_2$"),
                        (SUMA, rf"P = {frs(5, 36)} + {frs(5, 36)} = {fr(v)}", "sumamos las ramas")]) + cierre(v)
        return ("Se lanza un dado dos veces. Probabilidad de sacar exactamente un $6$.", con_dibujo(cuerpo, dib), res(v))
    if i == 12:
        v = F(4, 10) * F(3, 9) + F(6, 10) * F(4, 9)
        comprueba(v, laplace(lambda u: u[1] == "B", bolas))
        cuerpo = pasos([(REGLA, rf"P(B_1 \cap B_2) = {frs(4, 10)} \cdot {frs(3, 9)} = {frs(12, 90)}", "la 1.ª también blanca"),
                        (REGLA, rf"P(N_1 \cap B_2) = {frs(6, 10)} \cdot {frs(4, 9)} = {frs(24, 90)}", "la 1.ª negra"),
                        (SUMA, rf"P = {frs(36, 90)} = {fr(v)}", "sumamos las ramas")]) + cierre(v)
        return ("Vuelve a la urna de $4$ blancas y $6$ negras (dos bolas sin reemplazamiento). ¿Qué probabilidad hay de que la segunda bola sea blanca?",
                con_dibujo(cuerpo, arbol(urna_sin("B", 4, "N", 6), [(0, 0), (1, 0)], SUMA)), res(v))
    if i == 13:
        v = 1 - F(1, 2) ** 3
        comprueba(v, laplace(lambda u: "M" in u, list(product("HM", repeat=3))))
        h = lambda: dos("H", (1, 2), "M", (1, 2))
        m = lambda: dos("H", (1, 2), "M", (1, 2), h)
        dib = arbol(dos("H", (1, 2), "M", (1, 2), m), [(0, 0, 0)], CONTRA, dx=1.3, dy=0.66)
        cuerpo = pasos([(CONTRA, r"\text{Contrario: ninguna chica (tres chicos)}", "«al menos una»: el contrario"),
                        (REGLA, rf"P(H_1 \cap H_2 \cap H_3) = {frs(1, 2)} \cdot {frs(1, 2)} \cdot {frs(1, 2)} = {frs(1, 8)}", "rama en rojo"),
                        (CONTRA, rf"P = 1 - {frs(1, 8)} = {fr(v)}", "suceso contrario")]) + cierre(v)
        return ("Una familia tiene $3$ hijos. Suponiendo que chico (H) y chica (M) son igual de probables, probabilidad de que haya al menos una chica.",
                con_dibujo(cuerpo, dib), res(v))
    if i == 14:
        v = 1 - F(1, 4) ** 2
        comprueba(v, F(3, 4) ** 2 + 2 * F(3, 4) * F(1, 4))
        dib = arbol(dos("E", (3, 4), "F", (1, 4), lambda: dos("E", (3, 4), "F", (1, 4))), [(1, 1)], CONTRA)
        cuerpo = pasos([(CONTRA, r"\text{Contrario: fallar los dos}", "«al menos uno»"),
                        (REGLA, rf"P(F_1 \cap F_2) = {frs(1, 4)} \cdot {frs(1, 4)} = {frs(1, 16)}", "rama en rojo"),
                        (CONTRA, rf"P = 1 - {frs(1, 16)} = {fr(v)}", "suceso contrario")]) + cierre(v)
        return ("El mismo jugador (encesta $3$ de cada $4$) lanza dos tiros. Probabilidad de que enceste al menos uno.",
                con_dibujo(cuerpo, dib), res(v))
    if i == 15:
        v = F(1, 2) * F(2, 5) + F(1, 2) * F(4, 5)
        dib = arbol([("A", (1, 2), [("R", (2, 5), None), ("Az", (3, 5), None)]),
                     ("B", (1, 2), [("R", (4, 5), None), ("Az", (1, 5), None)])], [(0, 0), (1, 0)], SUMA)
        cuerpo = pasos([(REGLA, rf"P(A \cap R) = {frs(1, 2)} \cdot {frs(2, 5)} = {frs(1, 5)}", "por la bolsa A"),
                        (REGLA, rf"P(B \cap R) = {frs(1, 2)} \cdot {frs(4, 5)} = {frs(2, 5)}", "por la bolsa B"),
                        (SUMA, rf"P(R) = {frs(1, 5)} + {frs(2, 5)} = {fr(v)}", "sumamos las ramas")]) + cierre(v)
        return ("La bolsa A tiene $2$ bolas rojas y $3$ azules; la B, $4$ rojas y $1$ azul. Se lanza una moneda: si sale cara se saca "
                "de A y si sale cruz, de B. Probabilidad de sacar una bola roja.", con_dibujo(cuerpo, dib), res(v))
    if i == 16:
        v = F(3, 5) * F(2, 4) * F(1, 3)
        comprueba(v, laplace(lambda u: u == ("R", "R", "R"), list(permutations("RRRAA", 3))))
        dib = arbol([("R", (3, 5), [("R", (2, 4), [("R", (1, 3), None), ("A", (2, 3), None)]),
                                    ("A", (2, 4), [("R", (2, 3), None), ("A", (1, 3), None)])]),
                     ("A", (2, 5), [("R", (3, 4), [("R", (2, 3), None), ("A", (1, 3), None)]),
                                    ("A", (1, 4), [("R", (1, 1), None)])])], [(0, 0, 0)], REGLA, dx=1.3, dy=0.66)
        cuerpo = pasos([(POS, r"\text{Bolas: } 5 \to 4 \to 3", "cada vez una menos"),
                        (REGLA, rf"P(R_1 \cap R_2 \cap R_3) = {frs(3, 5)} \cdot {frs(2, 4)} \cdot {frs(1, 3)} = {fr(v)}", "por la rama")]) + cierre(v)
        return ("De una urna con $3$ bolas rojas y $2$ azules se sacan tres, una tras otra y sin devolverlas. Probabilidad de que las tres sean rojas.",
                con_dibujo(cuerpo, dib), res(v))
    if i == 17:
        v = 1 - F(30, 40) * F(29, 39)
        comprueba(v, laplace(lambda u: u[0][1] == "O" or u[1][1] == "O", list(permutations(BARAJA, 2))))
        dib = arbol([("Oro", (10, 40), [("Oro", (9, 39), None), ("No", (30, 39), None)]),
                     ("No", (30, 40), [("Oro", (10, 39), None), ("No", (29, 39), None)])], [(1, 1)], CONTRA)
        cuerpo = pasos([(CONTRA, r"O = \text{oros};\ \text{contrario: ningún oro}", "«al menos uno»"),
                        (REGLA, rf"P(\overline{{O}}_1 \cap \overline{{O}}_2) = {frs(30, 40)} \cdot {frs(29, 39)} = {frs(29, 52)}", "rama en rojo"),
                        (CONTRA, rf"P = 1 - {frs(29, 52)} = {fr(v)}", "suceso contrario")]) + cierre(v)
        return ("Sacamos dos cartas de una baraja española de $40$, sin devolver la primera. Probabilidad de que al menos una sea de oros.",
                con_dibujo(cuerpo, dib), res(v))
    if i == 18:
        v = F(1, 3) * F(1, 4) + F(2, 3) * F(3, 4)
        comprueba(F(2, 6), laplace(lambda x: x <= 2, list(DADO)))
        dib = arbol([("A", (1, 3), [("R", (1, 4), None), ("Az", (3, 4), None)]),
                     ("B", (2, 3), [("R", (3, 4), None), ("Az", (1, 4), None)])], [(0, 0), (1, 0)], SUMA)
        cuerpo = pasos([(POS, rf"P(1 \text{{ o }} 2) = {frs(2, 6)} = {frs(1, 3)}", "probabilidad de ir a la urna A"),
                        (REGLA, rf"P(A \cap R) = {frs(1, 3)} \cdot {frs(1, 4)} = {frs(1, 12)}", "por la urna A"),
                        (REGLA, rf"P(B \cap R) = {frs(2, 3)} \cdot {frs(3, 4)} = {frs(6, 12)}", "por la urna B"),
                        (SUMA, rf"P(R) = {frs(1, 12)} + {frs(6, 12)} = {fr(v)}", "sumamos las ramas")]) + cierre(v)
        return ("La urna A tiene $1$ bola roja y $3$ azules; la B, $3$ rojas y $1$ azul. Se lanza un dado: con $1$ o $2$ se saca de A; "
                "si no, de B. Probabilidad de sacar una bola roja.", con_dibujo(cuerpo, dib), res(v))
    if i == 0:   # ejemplo resuelto: urna 2 rojas y 1 azul, dos sin reemplazamiento, una de cada color
        v = F(2, 3) * F(1, 2) + F(1, 3) * F(2, 2)
        comprueba(v, laplace(lambda u: u[0] != u[1], list(permutations("RRA", 2))))
        return None, None, res(v)
    raise KeyError(i)


def solucion(tipo, i):
    return sol(i)


EJERCICIOS = {i: ("fijo", i) for i in range(1, 19)}
EJEMPLO = ("fijo", 0)

RECETAS = [
    {"id": "arbol-una-rama", "nivel": 1, "ejemplos": [1, 2, 3, 4, 5, 6],
     "descripcion": "Árbol: multiplicar a lo largo de una rama", "crear": lambda r: ("fijo", r.randint(1, 6))},
    {"id": "arbol-varias-ramas", "nivel": 2, "ejemplos": [7, 8, 9, 10, 11, 12],
     "descripcion": "Árbol: sumar ramas y extracciones sin reemplazamiento", "crear": lambda r: ("fijo", r.randint(7, 12))},
    {"id": "arbol-tres-etapas", "nivel": 3, "ejemplos": [13, 14, 15, 16, 17, 18],
     "descripcion": "Árbol: tres etapas, «al menos uno» y dos caminos", "crear": lambda r: ("fijo", r.randint(13, 18))},
]


def valido(receta, item, lineas=None, resultado=None):
    return item[0] == "fijo" and 1 <= item[1] <= 18


def ejercicio(receta, item):
    if not valido(receta, item):
        return None
    e, s, r = solucion(*item)
    return {"enunciado": e, "solucion": s, "resumen": r}


FICHA_APROBADA = EJERCICIOS
