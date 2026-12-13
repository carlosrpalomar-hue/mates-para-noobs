"""Proporcionalidad directa: tablas, constante y reducción a la unidad.

Era la primera versión de la ficha Nº 97 (aritmetica-17, aprobada el 10-12-2026). El 13-12-2026 la Nº 97 pasó a ser
la introducción (razón, proporción y tipos de magnitudes) y estas recetas quedan para la nueva ficha de
proporcionalidad directa (Nº 98). También guarda las funciones comunes (d, col, nota, hueco, arr) que usan otras recetas.

- prop: tabla de 3 parejas; ¿son directamente proporcionales? Se divide cada valor de abajo entre el de arriba.
- completa: tabla con una pareja entera y tres huecos; k = abajo : arriba, arriba · k, abajo : k.
- unidad: problema de reducción a la unidad (cuánto vale 1 y luego multiplicar o dividir).
Los números van como Fraction para no perder decimales; se escriben con coma, como en España.
"""
from fractions import Fraction as F

from recetas.aritmetica_08 import num

MOTOR = None

FICHA = {
    "id": "proporcionalidad-directa-base",
    "titulo": "Magnitudes directamente proporcionales",
    "curso": "1º ESO",
    "bloque": "Aritmética y Números",
    "instruccion": "Resuelve",
}

AZUL, VERDE, ROJO, AMBAR, GRIS = "mpnBlue", "mpnGreen", "mpnRed", "mpnAmberText", "mpnMuted"


def d(x, euros=False):
    """Número con coma decimal y punto de millar: 2,5 · 17,50 (con euros, siempre 2 decimales si no es entero)."""
    x = F(x)
    if x.denominator == 1:
        return num(int(x))
    ent, resto = divmod(x, 1)
    for k in (1, 2):
        if (resto * 10 ** k).denominator == 1:
            cif = int(resto * 10 ** k)
            dec = f"{cif:0{k}d}"
            if euros and k == 1:
                dec += "0"
            return num(int(ent)) + "{,}" + dec
    raise ValueError(f"demasiados decimales: {x}")


def col(c, s):
    return f"{{\\color{{{c}}}{s}}}"


def nota(c, t):
    return f"{{\\scriptstyle\\color{{{c}}}\\text{{{t}}}}}"


def hueco(cm):
    return f"\\makebox[{cm}cm]{{\\dotfill}}"


def arr(filas):
    return r"{\renewcommand{\arraystretch}{1.3}$\begin{array}[t]{@{}l@{\quad}l@{}}" + r" \\ ".join(filas) + r"\end{array}$}"


def tabla(nombres, xs, ys):
    """Tabla de dos filas; None en una casilla = hueco para rellenar."""
    cel = lambda v: hueco(0.7) if v is None else d(v)
    fila = lambda nombre, vs: f"\\text{{{nombre}}} & " + " & ".join(cel(v) for v in vs)
    return (r"{\renewcommand{\arraystretch}{1.25}$\begin{array}{|l|" + "c|" * len(xs) + r"}\hline "
            + fila(nombres[0], xs) + r" \\ \hline " + fila(nombres[1], ys) + r" \\ \hline\end{array}$}")


# ── Nivel 1: ¿son directamente proporcionales? ──
def sol_prop(nombres, xs, ys):
    cocientes = [F(y, x) for x, y in zip(xs, ys)]
    k = cocientes[0]
    partes = [f"{d(y)} : {d(x)} = " + col(VERDE if q == k else ROJO, d(q)) for x, y, q in zip(xs, ys, cocientes)]
    filas = [r",\ \ ".join(partes) + " &"]
    if all(q == k for q in cocientes):
        filas.append(f"\\textbf{{Sí}},\\ k = \\res{{{d(k)}}} & {nota(VERDE, 'sale siempre lo mismo')}")
        return arr(filas), f"\\textbf{{Sí}},\\ k = \\res{{{d(k)}}}"
    filas.append(f"\\textbf{{No}} & {nota(ROJO, 'no sale siempre lo mismo')}")
    return arr(filas), r"\textbf{No}"


# ── Nivel 2: completa la tabla ──
def completa(nombres, xs, ys):
    """xs, ys con None en los huecos; la primera pareja está entera. Devuelve los valores que faltan, en orden."""
    k = F(ys[0], xs[0])
    faltan = []
    for x, y in zip(xs, ys):
        if x is None:
            faltan.append(("x", F(y) / k, y))
        elif y is None:
            faltan.append(("y", F(x) * k, x))
    return k, faltan


def sol_completa(nombres, xs, ys):
    k, faltan = completa(nombres, xs, ys)
    filas = [f"k = {d(ys[0])} : {d(xs[0])} = {col(AZUL, d(k))} & {nota(AZUL, 'la constante: abajo entre arriba')}"]
    for lado, v, dato in faltan:
        if lado == "y":
            filas.append(f"{d(dato)} \\cdot {col(AZUL, d(k))} = \\res{{{d(v)}}} & {nota(GRIS, 'de arriba a abajo: por k')}")
        else:
            filas.append(f"{d(dato)} : {col(AZUL, d(k))} = \\res{{{d(v)}}} & {nota(GRIS, 'de abajo a arriba: entre k')}")
    resumen = ",\\ ".join(f"\\res{{{d(v)}}}" for _, v, _ in faltan)
    return arr(filas), resumen


# ── Nivel 3: reducción a la unidad ──
# (enunciado con {a} {b} {c}, unidad de 1, unidad del resultado, si el resultado se obtiene dividiendo, euros en 1, euros en el resultado)
PLANTILLAS = {
    "cuadernos": ("Si {a} cuadernos cuestan {b}~€, ¿cuánto cuestan {c} cuadernos?", "1 cuaderno", "{c} cuadernos", "€", False, True, True),
    "coche": ("En {a} horas, un coche recorre {b}~km a velocidad constante. ¿Cuántos kilómetros recorre en {c} horas?",
              "1 hora", "{c} horas", "km", False, False, False),
    "harina": ("Para {a} bizcochos se necesitan {b}~g de harina. ¿Cuánta harina hace falta para {c} bizcochos?",
               "1 bizcocho", "{c} bizcochos", "g", False, False, False),
    "naranjas": ("Cinco kilos de naranjas cuestan {b}~€. ¿Cuánto cuestan {c}~kg?", "1 kg", "{c} kg", "€", False, True, True),
    "grifo": ("Un grifo echa {b} litros en {a} minutos. ¿Cuántos minutos tarda en echar {c} litros?",
              "1 minuto", "{c} litros", "minutos", True, False, False),
    "entradas": ("Por {a} entradas de cine se pagan {b}~€. ¿Cuántas entradas se compran con {c}~€?",
                 "1 entrada", "{c} €", "entradas", True, True, False),
}
UNIDAD_1 = {"cuadernos": "€", "coche": "km", "harina": "g", "naranjas": "€", "grifo": "L", "entradas": "€"}


def enunciado_unidad(p, a, b, c):
    t = PLANTILLAS[p][0]
    if p == "naranjas":
        assert a == 5
    return t.format(a=a, b=d(b, PLANTILLAS[p][5]), c=d(c, PLANTILLAS[p][5] and PLANTILLAS[p][4]))


def calc_unidad(p, a, b, c):
    uno = F(b) / a
    res = F(c) / uno if PLANTILLAS[p][4] else uno * c
    return uno, res


def sol_unidad(p, a, b, c):
    _, de1, dec, ures, divide, eur1, eurres = PLANTILLAS[p]
    uno, res = calc_unidad(p, a, b, c)
    u1 = UNIDAD_1[p]
    cc = d(c, eur1 and divide)
    filas = [f"\\text{{{de1}:}}\\ {d(b, eur1)} : {a} = {col(AZUL, d(uno, eur1))}\\,\\text{{{u1}}} & {nota(AZUL, 'primero, lo que vale 1')}"]
    op = f"{cc} : {col(AZUL, d(uno, eur1))}" if divide else f"{c} \\cdot {col(AZUL, d(uno, eur1))}"
    filas.append(f"\\text{{{dec.format(c=cc if divide else c)}:}}\\ {op} = \\res{{{d(res, eurres)}}}\\,\\text{{{ures}}} & "
                 + nota(GRIS, "después, se divide" if divide else "después, se multiplica"))
    return arr(filas), f"\\res{{{d(res, eurres)}}}\\,\\text{{{ures}}}"


def solucion(tipo, *dato):
    if tipo == "prop":
        nombres, xs, ys = dato
        sol, res = sol_prop(nombres, xs, ys)
        return tabla(nombres, xs, ys), sol, f"${res}$"
    if tipo == "completa":
        nombres, xs, ys = dato
        sol, res = sol_completa(nombres, xs, ys)
        return tabla(nombres, xs, ys), sol, f"${res}$"
    if tipo == "unidad":
        sol, res = sol_unidad(*dato)
        return enunciado_unidad(*dato), sol, f"${res}$"
    raise ValueError(tipo)


CUA, KIL, EDA, HOR, ENT, BOL = (("Cuadernos", "Precio (€)"), ("Kilos", "Precio (€)"), ("Edad (años)", "Peso (kg)"),
                                ("Horas", "Kilómetros"), ("Entradas", "Precio (€)"), ("Bolsas", "Caramelos"))
EJERCICIOS = {
    # Nivel 1: ¿son directamente proporcionales? Si lo son, la constante
    1: ("prop", CUA, (1, 2, 5), (3, 6, 15)),
    2: ("prop", KIL, (2, 3, 4), (8, 12, 16)),
    3: ("prop", EDA, (1, 2, 4), (10, 12, 16)),
    4: ("prop", HOR, (2, 3, 5), (120, 180, 300)),
    5: ("prop", ENT, (3, 4, 6), (15, 20, 24)),
    6: ("prop", BOL, (3, 5, 8), (36, 60, 96)),
    # Nivel 2: completa la tabla
    7: ("completa", ("Kilos", "Precio (€)"), (1, 3, None, 8), (2, None, 10, None)),
    8: ("completa", ("Horas", "Kilómetros"), (2, 5, None, 10), (160, None, 560, None)),
    9: ("completa", ("Personas", "Bocadillos"), (4, 6, None, 12), (12, None, 27, None)),
    10: ("completa", ("Metros de tela", "Precio (€)"), (5, 8, None, 20), (35, None, 84, None)),
    11: ("completa", ("Kilos", "Precio (€)"), (2, 5, None, 9), (5, None, 15, None)),
    12: ("completa", ("Litros", "Kilómetros"), (4, 10, None, 25), (60, None, 210, None)),
    # Nivel 3: reducción a la unidad
    13: ("unidad", "cuadernos", 4, 10, 7),
    14: ("unidad", "coche", 3, 270, 5),
    15: ("unidad", "harina", 3, 450, 5),
    16: ("unidad", "naranjas", 5, 6, 8),
    17: ("unidad", "grifo", 4, 36, 63),
    18: ("unidad", "entradas", 3, F(45, 2), 60),
}


# ---------------------------------------------------------------------------
# Recetas para el generador de exámenes
# ---------------------------------------------------------------------------
PARES = [CUA, KIL, HOR, ENT, BOL, ("Personas", "Bocadillos"), ("Metros de tela", "Precio (€)"), ("Litros", "Kilómetros")]


def nivel1(r):
    nombres = r.choice(PARES)
    k = r.randrange(2, 13)
    xs = tuple(sorted(r.sample(range(1, 11), 3)))
    ys = [x * k for x in xs]
    if r.random() < 0.35:   # no proporcional: se toca un valor
        i = r.randrange(1, 3)
        ys[i] += r.choice([-1, 1]) * xs[i]
        if r.random() < 0.5:
            ys[i] += r.choice([-1, 1])
    return ("prop", nombres, xs, tuple(ys))


def nivel2(r):
    nombres = r.choice(PARES)
    k = r.choice([F(n) for n in range(2, 13)] + [F(5, 2), F(3, 2), F(15, 2)])
    xs = sorted(r.sample(range(1, 26), 4))
    ys = [x * k for x in xs]
    return ("completa", nombres, (xs[0], xs[1], None, xs[3]), (ys[0], None, ys[2], None))


def nivel3(r):
    p = r.choice(list(PLANTILLAS))
    a = 5 if p == "naranjas" else r.randrange(2, 7)
    uno = r.choice([F(n) for n in range(2, 13)] + [F(5, 2), F(3, 2), F(6, 5), F(15, 2)])
    if p == "coche":   # velocidades de coche razonables
        uno = F(r.choice(range(40, 130, 10)))
    elif p == "harina":
        uno = F(r.choice(range(100, 400, 25)))
    c = r.randrange(2, 13)
    if PLANTILLAS[p][4]:   # se divide: c es la cantidad total
        c = uno * c
    return ("unidad", p, a, uno * a, c)


RECETAS = [
    {"id": "son-proporcionales", "nivel": 1, "ejemplos": [1, 2, 3, 4, 5, 6],
     "descripcion": "¿Son directamente proporcionales? Constante de proporcionalidad", "crear": nivel1},
    {"id": "completa-la-tabla", "nivel": 2, "ejemplos": [7, 8, 9, 10, 11, 12],
     "descripcion": "Completa la tabla de proporcionalidad directa", "crear": nivel2},
    {"id": "reduccion-a-la-unidad", "nivel": 3, "ejemplos": [13, 14, 15, 16, 17, 18],
     "descripcion": "Problemas de reducción a la unidad", "crear": nivel3},
]


def valido(receta, item, lineas=None, resultado=None):
    tipo = item[0]
    try:
        if tipo == "prop":
            _, _, xs, ys = item
            return len(set(xs)) == 3 and all(y > 0 for y in ys)
        if tipo == "completa":
            _, nombres, xs, ys = item
            k, faltan = completa(nombres, xs, ys)
            return all(d(v) and v > 0 for _, v, _ in faltan) and all(d(y) for y in ys if y is not None)
        _, p, a, b, c = item
        uno, res = calc_unidad(p, a, b, c)
        d(uno, True), d(res, True), d(b, True), d(c, True)
        return res > 0 and (not PLANTILLAS[p][4] or res.denominator == 1) and res != a
    except ValueError:
        return False


def ejercicio(receta, item):
    if not valido(receta, item):
        return None
    try:
        enunciado, sol, resumen = solucion(*item)
    except ValueError:   # algún cociente con demasiados decimales
        return None
    return {"enunciado": enunciado, "solucion": sol, "resumen": resumen}


FICHA_APROBADA = EJERCICIOS
