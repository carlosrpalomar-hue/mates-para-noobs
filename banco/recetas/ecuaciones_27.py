"""Ejercicios de la ficha ecuaciones-27 · Problemas de fracciones del resto (1º ESO).

Adaptación a 1º de la ficha Nº 20 (ecuaciones-07), con el modelo de las Nº 105, 114 y 115:
«Datos» en una tabla con lo que se va y lo que queda en cada paso (la fracción de lo que queda se
multiplica: 1/2 de 2x/3 = x/3), la ecuación de la Nº 113 y la «Respuesta».
Ningún problema repite los datos de la Nº 20. Todas las cantidades de cada paso salen enteras.
"""
import re
from fractions import Fraction as F

from recetas.aritmetica_17 import d
from recetas.ecuaciones_21 import N, X
from recetas.ecuaciones_24 import Q, resolver as resolver_q
from recetas.ecuaciones_24 import solucion as sol_113

MOTOR = None

FICHA = {
    "id": "ecuaciones-27",
    "titulo": "Problemas de fracciones del resto",
    "curso": "1º ESO",
    "bloque": "Ecuaciones y Sistemas",
    "instruccion": "Plantea y resuelve",
}

UNID = {"€": r"\text{ \euro}", "L": r"\text{ L}", "km": r"\text{ km}", "m": r"\text{ m}", "m2": r"\text{ m}^2",
        "páginas": r"\text{ páginas}", "caramelos": r"\text{ caramelos}", "alumnos": r"\text{ alumnos}",
        "trozos": r"\text{ trozos}", "galletas": r"\text{ galletas}", "viajeros": r"\text{ viajeros}",
        "paquetes": r"\text{ paquetes}"}


def fr(a, b):
    return rf"$\frac{{{a}}}{{{b}}}$"


def fx(c):
    """La fracción c de x, en TeX: 2x/3, x/3, x."""
    c = F(c)
    if c == 1:
        return "x"
    return rf"\tfrac{{{'' if c.numerator == 1 else c.numerator}x}}{{{c.denominator}}}"


def qx(c, signo=1):
    """La fracción c de x, para el motor."""
    c = F(c)
    if c.denominator == 1:
        return X(signo * c.numerator)
    return Q(signo, c.denominator, X(c.numerator))


def tabla(pasos):
    """pasos: [(nombre, ("f", a, b) fracción de lo que queda | ("n", m) un número)].
    Devuelve la tabla (TeX) y lo que queda al final (fracción de x, número restado)."""
    filas = [[r"\text{Al principio}", "", "x"]]
    resto, menos = F(1), 0
    for nombre, p in pasos:
        if p[0] == "f":
            a, b = p[1], p[2]
            va = F(a, b) * resto
            if resto == 1:
                se_va = fx(va)
            else:
                se_va = rf"\tfrac{{{a}}}{{{b}}} \cdot {fx(resto)} = {fx(va)}"
            resto -= va
            queda = fx(resto)
        else:
            se_va = str(p[1])
            menos += p[1]
            queda = f"{fx(resto)} - {menos}"
        filas.append([rf"\text{{{nombre}}}", se_va, queda])
    cuerpo = r" \\ ".join(" & ".join(f) for f in filas)
    tex = (r"{\small\renewcommand{\arraystretch}{1.35}$\begin{array}[t]{l|c|c}"
           r" & \text{Se va} & \text{Queda} \\ \hline " + cuerpo + r"\end{array}$}")
    return tex, resto, menos


# Cada función devuelve: texto, pasos, izq, der, respuesta [(texto, valor en función de x)], unidad
# ── Nivel 1: una fracción del total y otra de lo que queda ──
def jarra(a1, b1, a2, b2, q):
    pasos = [("1.º", ("f", a1, b1)), ("2.º", ("f", a2, b2))]
    return (f"De una jarra de limonada se bebe {'la mitad' if (a1, b1) == (1, 2) else fr(a1, b1)} y después {fr(a2, b2)} de lo "
            f"que queda. Si quedan {q} L, ¿cuántos litros tenía la jarra?", pasos, q, [("tenía", lambda x: x)], "L")


def paga(a1, b1, a2, b2, q):
    pasos = [("Cine", ("f", a1, b1)), ("Libro", ("f", a2, b2))]
    return (f"Laura gasta {fr(a1, b1)} de su paga en el cine y {fr(a2, b2)} de lo que le queda en un libro. "
            f"Si le quedan {q} €, ¿cuánto dinero tenía?", pasos, q, [("tenía", lambda x: x)], "€")


def ruta(a1, b1, a2, b2, q):
    pasos = [("Mañana", ("f", a1, b1)), ("Tarde", ("f", a2, b2))]
    return (f"Un excursionista recorre {fr(a1, b1)} de una ruta por la mañana y {'la mitad' if (a2, b2) == (1, 2) else fr(a2, b2)} "
            f"de lo que le falta por la tarde. Si aún le faltan {q} km, ¿cuántos kilómetros tiene la ruta?",
            pasos, q, [("la ruta tiene", lambda x: x)], "km")


def caramelos(a1, b1, a2, b2, q):
    pasos = [("Hugo", ("f", a1, b1)), ("Su hermana", ("f", a2, b2))]
    return (f"De una bolsa de caramelos, Hugo se come {fr(a1, b1)} y su hermana {fr(a2, b2)} de los que quedan. "
            f"Si quedan {q} caramelos, ¿cuántos había en la bolsa?", pasos, q, [("había", lambda x: x)], "caramelos")


def papel(a1, b1, a2, b2, q):
    pasos = [("1.er corte", ("f", a1, b1)), ("2.º corte", ("f", a2, b2))]
    return (f"De un rollo de papel de regalo se corta {fr(a1, b1)} y después {fr(a2, b2)} de lo que queda. "
            f"Si sobran {q} m, ¿cuántos metros tenía el rollo?", pasos, q, [("el rollo tenía", lambda x: x)], "m")


def ahorros(a1, b1, a2, b2, q):
    pasos = [("Juego", ("f", a1, b1)), ("Zapatillas", ("f", a2, b2))]
    return (f"Pablo gasta {fr(a1, b1)} de sus ahorros en un juego y {fr(a2, b2)} de lo que le queda en unas zapatillas. "
            f"Si le quedan {q} €, ¿cuánto tenía ahorrado?", pasos, q, [("tenía", lambda x: x)], "€")


# ── Nivel 2: tres pasos, o preguntan una de las partes ──
def libro(a1, b1, a2, b2, a3, b3, q):
    pasos = [("Lunes", ("f", a1, b1)), ("Martes", ("f", a2, b2)), ("Miércoles", ("f", a3, b3))]
    return (f"Irene lee {fr(a1, b1)} de un libro el lunes, {fr(a2, b2)} de lo que le falta el martes y "
            f"{'la mitad' if (a3, b3) == (1, 2) else fr(a3, b3)} de lo que le falta el miércoles. Si le quedan {q} páginas, "
            f"¿cuántas páginas tiene el libro?", pasos, q, [("el libro tiene", lambda x: x)], "páginas")


def clase(a1, b1, a2, b2, q):
    pasos = [("En autobús", ("f", a1, b1)), ("Andando", ("f", a2, b2))]
    return (f"En una clase, {fr(a1, b1)} de los alumnos va al colegio en autobús y {fr(a2, b2)} de los demás, andando. "
            f"Los {q} restantes van en bici. ¿Cuántos alumnos hay y cuántos van andando?", pasos, q,
            [("hay", lambda x: x), ("van andando", lambda x: F(a2, b2) * (1 - F(a1, b1)) * x)], "alumnos")


def tarta(a1, b1, a2, b2, q):
    pasos = [("Ana", ("f", a1, b1)), ("Luis", ("f", a2, b2))]
    return (f"Una tarta está cortada en trozos iguales. Ana se come {fr(a1, b1)} de los trozos y Luis, {fr(a2, b2)} de "
            f"los que quedan. Si sobran {q} trozos, ¿cuántos trozos tenía la tarta y cuántos se comió Luis?", pasos, q,
            [("tenía", lambda x: x), ("Luis se comió", lambda x: F(a2, b2) * (1 - F(a1, b1)) * x)], "trozos")


def viaje(a1, b1, a2, b2, q):
    pasos = [("Ida", ("f", a1, b1)), ("Vuelta", ("f", a2, b2))]
    return (f"En la ida de un viaje se gasta {'la mitad' if (a1, b1) == (1, 2) else fr(a1, b1)} de la gasolina del depósito, "
            f"que estaba lleno, y en la vuelta, {fr(a2, b2)} de la que queda. Si quedan {q} L, ¿cuántos litros caben?",
            pasos, q, [("caben", lambda x: x)], "L")


def compras(a1, b1, a2, b2, a3, b3, q):
    pasos = [("Ropa", ("f", a1, b1)), ("Comida", ("f", a2, b2)), ("Regalo", ("f", a3, b3))]
    return (f"Marta gasta {fr(a1, b1)} de su dinero en ropa, {fr(a2, b2)} de lo que le queda en comida y "
            f"{'la mitad' if (a3, b3) == (1, 2) else fr(a3, b3)} de lo que le queda después en un regalo. Si vuelve a casa "
            f"con {q} €, ¿cuánto dinero llevaba?", pasos, q, [("llevaba", lambda x: x)], "€")


def huerto(a1, b1, a2, b2, q):
    pasos = [("Tomates", ("f", a1, b1)), ("Lechugas", ("f", a2, b2))]
    return (f"En un huerto se plantan tomates en {fr(a1, b1)} del terreno y lechugas en {fr(a2, b2)} del resto. "
            f"Quedan {q} m² sin plantar. ¿Cuántos m² tiene el huerto y cuántos son de lechugas?", pasos, q,
            [("tiene", lambda x: x), ("de lechugas", lambda x: F(a2, b2) * (1 - F(a1, b1)) * x)], "m2")


# ── Nivel 3: con un número fijo, comparando dos partes o con un dato del medio ──
def bocadillo(a1, b1, a2, b2, m, q):
    pasos = [("Libro", ("f", a1, b1)), ("Camiseta", ("f", a2, b2)), ("Bocadillo", ("n", m))]
    return (f"Nora gasta {fr(a1, b1)} de su dinero en un libro y {'la mitad' if (a2, b2) == (1, 2) else fr(a2, b2)} de lo "
            f"que le queda en una camiseta. Después gasta {m} € en un bocadillo y vuelve con {q} €. "
            f"¿Cuánto dinero tenía?", pasos, q, [("tenía", lambda x: x)], "€")


def galletas(a1, b1, a2, b2, m, q):
    pasos = [("Se comen", ("f", a1, b1)), ("Regalan", ("f", a2, b2)), ("Se comen", ("n", m))]
    return (f"De una caja de galletas nos comemos {fr(a1, b1)} y regalamos {fr(a2, b2)} de las que quedan. "
            f"Luego nos comemos {m} más y quedan {q}. ¿Cuántas galletas había en la caja?", pasos, q,
            [("había", lambda x: x)], "galletas")


def menos_que_antes(a1, b1, a2, b2, m):
    """Lo que queda al final es m menos de lo que gastó la primera vez."""
    pasos = [("1.ª vez", ("f", a1, b1)), ("2.ª vez", ("f", a2, b2))]
    return (f"Lucas gasta {'la mitad' if (a1, b1) == (1, 2) else fr(a1, b1)} de sus ahorros y {fr(a2, b2)} de lo que le "
            f"queda. Al final le quedan {m} € menos de lo que gastó la primera vez. ¿Cuánto tenía ahorrado?",
            pasos, ("primera", F(a1, b1), m), [("tenía", lambda x: x)], "€")


def tren(a1, b1, a2, b2, m, q):
    pasos = [("1.ª parada", ("f", a1, b1)), ("2.ª parada", ("f", a2, b2)), ("3.ª parada", ("n", m))]
    return (f"En la primera parada de un tren se baja {fr(a1, b1)} de los viajeros; en la segunda, {fr(a2, b2)} de los "
            f"que quedan, y en la tercera, {m} viajeros más. Si llegan al final {q} viajeros, ¿cuántos iban al principio?",
            pasos, q, [("iban", lambda x: x)], "viajeros")


def reparto(a1, b1, a2, b2, n):
    """El dato es lo repartido en el 2.º paso."""
    pasos = [("Mañana", ("f", a1, b1)), ("Tarde", ("f", a2, b2))]
    return (f"Una furgoneta reparte {fr(a1, b1)} de sus paquetes por la mañana y {fr(a2, b2)} de los que le quedan por "
            f"la tarde. Si por la tarde reparte {n} paquetes, ¿cuántos paquetes llevaba?",
            pasos, ("segundo", n), [("llevaba", lambda x: x)], "paquetes")


def segunda_mas(a1, b1, a2, b2, m):
    """La 2.ª vez gasta m más que la 1.ª."""
    pasos = [("1.ª vez", ("f", a1, b1)), ("2.ª vez", ("f", a2, b2))]
    return (f"Sara gasta {fr(a1, b1)} de su dinero en el cine y {fr(a2, b2)} de lo que le queda en la cena. "
            f"En la cena gasta {m} € más que en el cine. ¿Cuánto dinero tenía?",
            pasos, ("diferencia", m), [("tenía", lambda x: x)], "€")


PROBLEMAS = {f.__name__: f for f in (jarra, paga, ruta, caramelos, papel, ahorros, libro, clase, tarta, viaje, compras,
                                    huerto, bocadillo, galletas, menos_que_antes, tren, reparto, segunda_mas)}


def plantear(clave, *params):
    """texto, datos (TeX), ecuación (izq, der), respuesta, unidad, y la nota de la ecuación."""
    texto, pasos, dato, resp, u = PROBLEMAS[clave](*params)
    tex, resto, menos = tabla(pasos)
    va = [F(p[1], p[2]) for _, p in pasos if p[0] == "f"]
    primera = va[0]
    segunda = va[1] * (1 - va[0])
    if isinstance(dato, tuple) and dato[0] == "primera":      # queda = primera - m
        izq, der = (qx(resto),), (qx(primera), N(-dato[2]))
        nota = rf"lo que queda $=$ lo de la 1.ª vez $- {dato[2]}$"
    elif isinstance(dato, tuple) and dato[0] == "segundo":    # lo del 2.º paso = n
        izq, der = (qx(segunda),), (N(dato[1]),)
        nota = rf"lo de la tarde $= {dato[1]}$"
    elif isinstance(dato, tuple) and dato[0] == "diferencia":  # 2.ª - 1.ª = m
        izq, der = (qx(segunda), qx(primera, -1)), (N(dato[1]),)
        nota = rf"lo de la 2.ª vez $-$ lo de la 1.ª $= {dato[1]}$"
    else:                                                     # lo que queda = q
        izq, der = ((qx(resto),) + ((N(-menos),) if menos else ())), (N(dato),)
        nota = rf"lo que queda $= {dato}$"
    return texto, tex, izq, der, resp, u, nota


def resolver(izq, der):
    x, *_ = resolver_q(izq, der)
    return x


def respuesta(resp, x, u):
    return ", ".join(f"{t} $\\res{{{d(f(x))}}}{UNID[u]}$" for t, f in resp)


def solucion(clave, *params):
    texto, tex, izq, der, resp, u, nota = plantear(clave, *params)
    texto = re.sub(r"(\d) (L|km|m|€)(?=[\s.,?])", r"\1~\2", texto)
    x = resolver(izq, der)
    _, sol, _ = sol_113(izq, der)
    sol = sol.split(r"\par\nobreak{\footnotesize\textit{Comprobación:}")[0]
    cuerpo = (r"{\footnotesize\textit{Datos:}}\par\nobreak" + tex + r"\par\vspace{2pt}{\footnotesize Ecuación: " + nota
              + r"}\par\nobreak\vspace{1pt}" + sol
              + r"\par\nobreak{\footnotesize\textit{Respuesta:} " + respuesta(resp, x, u) + "}")
    return texto, cuerpo, respuesta(resp, x, u)


EJERCICIOS = {
    # Nivel 1: una fracción del total y otra de lo que queda
    1: ("jarra", 1, 2, 1, 3, 2),
    2: ("paga", 1, 4, 1, 3, 12),
    3: ("ruta", 1, 3, 1, 2, 6),
    4: ("caramelos", 1, 5, 1, 4, 12),
    5: ("papel", 2, 5, 1, 3, 8),
    6: ("ahorros", 1, 6, 2, 5, 30),
    # Nivel 2: tres pasos, o preguntan también una de las partes
    7: ("libro", 1, 4, 1, 3, 1, 2, 15),
    8: ("clase", 1, 3, 3, 4, 4),
    9: ("tarta", 1, 6, 2, 5, 6),
    10: ("viaje", 1, 2, 1, 3, 10),
    11: ("compras", 1, 3, 1, 4, 1, 2, 15),
    12: ("huerto", 1, 4, 2, 3, 50),
    # Nivel 3: un número fijo, comparar dos partes o un dato del medio
    13: ("bocadillo", 1, 3, 1, 2, 4, 6),
    14: ("galletas", 1, 4, 2, 3, 3, 5),
    15: ("menos_que_antes", 1, 2, 1, 3, 20),
    16: ("tren", 1, 5, 1, 4, 10, 50),
    17: ("reparto", 1, 3, 3, 4, 30),
    18: ("segunda_mas", 1, 4, 2, 5, 2),
}


# ---------------------------------------------------------------------------
# Recetas para el generador de exámenes: se eligen las fracciones y x, y se calcula el dato
# ---------------------------------------------------------------------------
FRAC = [(1, 2), (1, 3), (2, 3), (1, 4), (3, 4), (1, 5), (2, 5), (3, 5), (1, 6), (5, 6)]


def _fr(r, n):
    return [r.choice(FRAC) for _ in range(n)]


def _cuentas(fs, x):
    """Lo que se va en cada paso y lo que queda (None si algo no sale entero)."""
    resto, vas = F(x), []
    for a, b in fs:
        va = F(a, b) * resto
        if va.denominator != 1:
            return None
        vas.append(int(va))
        resto -= va
    return vas, int(resto)


def _x(r, fs, hasta=120):
    for _ in range(60):
        x = r.randint(6, hasta)
        c = _cuentas(fs, x)
        if c and c[1] > 0:
            return x, c
    return None, None


def nivel1(r):
    fs = _fr(r, 2)
    x, c = _x(r, fs)
    if not x:
        return nivel1(r)
    forma = r.choice(["jarra", "paga", "ruta", "caramelos", "papel", "ahorros"])
    return (forma, *fs[0], *fs[1], c[1])


def nivel2(r):
    forma = r.choice(["libro", "clase", "tarta", "viaje", "compras", "huerto"])
    fs = _fr(r, 3 if forma in ("libro", "compras") else 2)
    x, c = _x(r, fs, 200 if forma == "huerto" else 120)
    if not x:
        return nivel2(r)
    return (forma, *[v for f in fs for v in f], c[1])


def nivel3(r):
    forma = r.choice(["bocadillo", "galletas", "menos_que_antes", "tren", "reparto", "segunda_mas"])
    fs = _fr(r, 2)
    x, c = _x(r, fs, 150)
    if not x:
        return nivel3(r)
    vas, resto = c
    if forma in ("bocadillo", "galletas", "tren"):
        if resto < 3:
            return nivel3(r)
        m = r.randint(1, resto - 1)
        return (forma, *fs[0], *fs[1], m, resto - m)
    if forma == "menos_que_antes":
        return (forma, *fs[0], *fs[1], vas[0] - resto)
    if forma == "reparto":
        return (forma, *fs[0], *fs[1], vas[1])
    return (forma, *fs[0], *fs[1], vas[1] - vas[0])


RECETAS = [
    {"id": "resto-dos-pasos", "nivel": 1, "ejemplos": [1, 2, 3, 4, 5, 6],
     "descripcion": "Una fracción del total y otra de lo que queda", "crear": nivel1},
    {"id": "resto-tres-pasos-o-partes", "nivel": 2, "ejemplos": [7, 8, 9, 10, 11, 12],
     "descripcion": "Tres fracciones seguidas, o preguntan también una de las partes", "crear": nivel2},
    {"id": "resto-con-numeros", "nivel": 3, "ejemplos": [13, 14, 15, 16, 17, 18],
     "descripcion": "Fracciones del resto con un número fijo, comparando partes o con un dato del medio", "crear": nivel3},
]


def valido(receta, item, lineas=None, resultado=None):
    try:
        texto, tex, izq, der, resp, u, nota = plantear(*item)
        x = resolver(izq, der)
    except (ValueError, KeyError, TypeError, ZeroDivisionError, IndexError):
        return False
    if x.denominator != 1 or not 0 < x <= 240:
        return False
    if any(isinstance(p, int) and p <= 0 for p in item[1:]):
        return False
    texto, pasos, *_ = PROBLEMAS[item[0]](*item[1:])
    c = _cuentas([(p[1], p[2]) for _, p in pasos if p[0] == "f"], int(x))
    if not c or c[1] <= 0 or any(v <= 0 for v in c[0]):
        return False
    return all(F(f(x)).denominator == 1 and f(x) > 0 for _, f in resp)


def ejercicio(receta, item):
    if not valido(receta, item):
        return None
    e, sol, res = solucion(*item)
    return {"enunciado": e, "solucion": sol, "resumen": res}


FICHA_APROBADA = EJERCICIOS
