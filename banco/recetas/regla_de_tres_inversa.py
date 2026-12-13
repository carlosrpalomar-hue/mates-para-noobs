"""Regla de tres inversa: el motor de la primera versión de la ficha Nº 99 (aritmetica-19, aprobada el 10-12-2026).

El 13-12-2026 la Nº 99 pasó a ser «Proporcionalidad inversa» (tablas, reducción a la unidad y regla de tres) y
usa estas plantillas para su nivel 3.

Solo proporcionalidad inversa (la mezcla con la directa irá en una ficha aparte).
- tabla: ¿son inversamente proporcionales? El producto de cada pareja sale siempre igual.
- problema: regla de tres inversa con el esquema de dos filas: se multiplican los dos números de la misma fila
  (azul) y se divide entre el otro (verde). La x puede ir a la derecha o a la izquierda (buscar="arriba").
  Algunos llevan un paso antes o después.
"""
from fractions import Fraction as F

from recetas.aritmetica_17 import arr, col, d, nota

MOTOR = None

FICHA = {
    "id": "regla-de-tres-inversa-base",
    "titulo": "Regla de tres inversa",
    "curso": "1º/2º ESO",
    "bloque": "Aritmética y Números",
    "instruccion": "Resuelve",
}

AZUL, VERDE, ROJO, GRIS, AMBAR = "mpnBlue", "mpnGreen", "mpnRed", "mpnMuted", "mpnAmberText"
EUROS = {"€"}

# ── Nivel 1: tablas ──
def tabla(nombres, xs, ys):
    fila = lambda nombre, vs: f"\\text{{{nombre}}} & " + " & ".join(d(v) for v in vs)
    return (r"{\renewcommand{\arraystretch}{1.25}$\begin{array}{|l|" + "c|" * len(xs) + r"}\hline "
            + fila(nombres[0], xs) + r" \\ \hline " + fila(nombres[1], ys) + r" \\ \hline\end{array}$}")


def sol_tabla(nombres, xs, ys):
    prods = [F(x) * y for x, y in zip(xs, ys)]
    k = prods[0]
    partes = [f"{d(x)} \\cdot {d(y)} = " + col(VERDE if p == k else ROJO, d(p)) for x, y, p in zip(xs, ys, prods)]
    filas = [r",\ \ ".join(partes) + " &"]
    if all(p == k for p in prods):
        filas.append(f"\\textbf{{Sí}},\\ k = \\res{{{d(k)}}} & {nota(VERDE, 'producto siempre igual')}")
        return arr(filas), f"\\textbf{{Sí}},\\ k = \\res{{{d(k)}}}"
    filas.append(f"\\textbf{{No}} & {nota(ROJO, 'producto distinto')}")
    return arr(filas), r"\textbf{No}"


# ── Niveles 2 y 3: problemas ──
def T(texto, ua, ub, nota_, tipo="inversa", buscar="abajo", extra=None):
    return {"texto": texto, "ua": ua, "ub": ub, "nota": nota_, "tipo": tipo, "buscar": buscar, "extra": extra}


def extra_se_van(a, b, c, x):
    """c obreros se van: antes se calculan los que quedan; después, cuántos días más."""
    quedan = a - c
    return ([f"{a} - {c} = {quedan}\\,\\text{{obreros}} & {nota(AMBAR, 'primero, los que quedan')}"], quedan,
            [f"{d(x)} - {d(b)} = \\res{{{d(x - b)}}}\\,\\text{{días más}} & {nota(AMBAR, 'lo que tardan de más')}"], d(x - b), "días más")


def extra_se_unen(a, b, c, x):
    total = a + c
    return ([f"{a} + {c} = {total}\\,\\text{{personas}} & {nota(AMBAR, 'primero, cuántos son')}"], total, [], None, None)


def extra_minutos(a, b, c, x):
    return ([], c, [f"{d(x)}\\,\\text{{h}} = {d(x)} \\cdot 60 = \\res{{{d(x * 60)}}}\\,\\text{{min}} & {nota(AMBAR, '1 h son 60 min')}"],
            d(x * 60), "min")


PLANTILLAS = {
    # Nivel 2: inversa
    "obreros": T("Cuatro obreros construyen un muro en {b} días. ¿Cuántos días tardarían {c} obreros?", "obreros", "días",
                 "más obreros, menos días"),
    "grifos": T("Con {a} grifos, un depósito se llena en {b} horas. ¿Cuánto tarda en llenarse con {c} grifos?", "grifos", "h",
                "más grifos, menos horas"),
    "viaje": T("A {a}~km/h, un viaje dura {b} horas. ¿Cuánto dura el mismo viaje a {c}~km/h?", "km/h", "h",
               "más velocidad, menos horas"),
    "vacas": T("El pienso de una granja alcanza para {a} vacas durante {b} días. ¿Para cuántos días alcanza si hay {c} vacas?",
               "vacas", "días", "más vacas, menos días"),
    "regalo": T("Seis amigos pagan {b}~€ cada uno por un regalo. Si fueran {c} amigos, ¿cuánto pagaría cada uno?", "amigos", "€",
                "más amigos, menos euros cada uno"),
    "pintores": T("Tres pintores tardan {b} días en pintar un colegio. ¿Cuánto tardarían {c} pintores?", "pintores", "días",
                  "más pintores, menos días"),
    # Nivel 3: inversa con la x a la izquierda o con un paso más
    "caudal": T("Echando {a} litros por minuto, un grifo llena un depósito en {b} minutos. ¿Cuánto tardaría echando {c} litros por minuto?",
                "L/min", "min", "más L/min, menos minutos"),
    "cajas": T("Para guardar unos libros, si se ponen {a} libros por caja hacen falta {b} cajas. ¿Cuántas cajas hacen falta con {c} libros por caja?",
               "libros/caja", "cajas", "más por caja, menos cajas"),
    "se-van": T("Cinco obreros tardan {b} días en arreglar una calle. Si se van {c} obreros, ¿cuántos días más que antes tardan?",
                "obreros", "días", "menos obreros, más días", extra=extra_se_van),
    "excursion": T("Ocho excursionistas tienen comida para {b} días. Si se unen {c} más, ¿para cuántos días tienen comida?",
                   "personas", "días", "más personas, menos días", extra=extra_se_unen),
    "ciclista": T("A {a}~km/h, un ciclista tarda {b} horas en hacer una ruta. ¿A qué velocidad tiene que ir para tardarla en {c} horas?",
                  "km/h", "h", "menos horas, más velocidad", buscar="arriba"),
    "tren": T("Un tren a {a}~km/h tarda {b} horas en un recorrido. ¿Cuántos minutos tarda a {c}~km/h?", "km/h", "h",
              "más velocidad, menos horas", extra=extra_minutos),
}
FIJO_A = {"obreros": 4, "regalo": 6, "pintores": 3, "se-van": 5, "excursion": 8}


def c_real(p, a, c):
    t = PLANTILLAS[p]
    return t["extra"](a, 0, c, F(0))[1] if t["extra"] in (extra_se_van, extra_se_unen) else c


def calcula(p, a, b, c):
    t = PLANTILLAS[p]
    c2 = c_real(p, a, c)
    if t["tipo"] == "inversa":
        return F(a) * b / c2
    return F(c2) * b / a


def lab(v, u):
    return f"{d(v, u in EUROS)}\\,\\text{{{u}}}"


def pinta(v, u, c):
    s = d(v, u in EUROS)
    return f"{col(c, s)}\\,\\text{{{u}}}"


def esquema(t, a, b, c2):
    ua, ub = t["ua"], t["ub"]
    if t["tipo"] == "inversa" and t["buscar"] == "arriba":
        filas = [(pinta(a, ua, AZUL), pinta(b, ub, AZUL)), ("x", pinta(c2, ub, VERDE))]
    elif t["tipo"] == "inversa":
        filas = [(pinta(a, ua, AZUL), pinta(b, ub, AZUL)), (pinta(c2, ua, VERDE), "x")]
    else:
        filas = [(pinta(a, ua, VERDE), pinta(b, ub, AZUL)), (pinta(c2, ua, AZUL), "x")]
    return r"\begin{array}[t]{@{}r@{\ \ \longrightarrow\ \ }l@{}}" + r" \\ ".join(f"{i} & {j}" for i, j in filas) + r"\end{array}"


def solucion_p(p, a, b, c):
    t = PLANTILLAS[p]
    eur = t["ub"] in EUROS
    x = calcula(p, a, b, c)
    ux = t["ua"] if t["buscar"] == "arriba" else t["ub"]   # unidad de la x
    pre, c2, post, final, uf = [], c, [], None, ux
    if t["extra"]:
        pre, c2, post, final, uf = t["extra"](a, b, c, x)
    filas = list(pre)
    filas.append(esquema(t, a, b, c2) + f" & {nota(AZUL if t['tipo'] == 'inversa' else VERDE, t['nota'] + ': ' + t['tipo'])}")
    if t["tipo"] == "inversa":
        arriba, abajo, n_ = (a, b), c2, "misma fila y se divide"
    else:
        arriba, abajo, n_ = (c2, b), a, "en cruz y se divide"
    frac = f"\\dfrac{{{col(AZUL, d(arriba[0]))} \\cdot {col(AZUL, d(arriba[1], eur))}}}{{{col(VERDE, d(abajo))}}}"
    medio = f" = \\dfrac{{{d(F(arriba[0]) * arriba[1], eur)}}}{{{d(abajo)}}}"
    xs = d(x, eur)
    if post:
        filas.append(f"x = {frac}{medio} = {xs}\\,\\text{{{ux}}} & {nota(GRIS, n_)}")
        filas += post
    else:
        filas.append(f"x = {frac}{medio} = \\res{{{xs}}}\\,\\text{{{ux}}} & {nota(GRIS, n_)}")
        final, uf = xs, ux
    return arr(filas), f"$\\res{{{final}}}\\,\\text{{{uf}}}$"


def enunciado_p(p, a, b, c):
    t = PLANTILLAS[p]
    return t["texto"].format(a=d(a), b=d(b, t["ub"] in EUROS), c=d(c))


def solucion(tipo, *dato):
    if tipo == "tabla":
        sol, res = sol_tabla(*dato)
        return tabla(*dato), sol, f"${res}$"
    sol, res = solucion_p(*dato)
    return enunciado_p(*dato), sol, res


EJERCICIOS = {
    # Nivel 1: ¿son inversamente proporcionales? Si lo son, la constante
    1: ("tabla", ("Obreros", "Días"), (2, 4, 8), (12, 6, 3)),
    2: ("tabla", ("Grifos", "Horas"), (1, 2, 3), (12, 6, 4)),
    3: ("tabla", ("Personas", "Días"), (2, 4, 5), (10, 5, 3)),
    4: ("tabla", ("Velocidad (km/h)", "Tiempo (h)"), (30, 60, 90), (6, 3, 2)),
    5: ("tabla", ("Amigos", "Euros cada uno"), (2, 3, 6), (30, 20, 10)),
    6: ("tabla", ("Libros por caja", "Cajas"), (5, 10, 20), (8, 4, 3)),
    # Nivel 2: regla de tres inversa
    7: ("problema", "obreros", 4, 6, 8),
    8: ("problema", "grifos", 3, 8, 4),
    9: ("problema", "viaje", 60, 4, 80),
    10: ("problema", "vacas", 20, 15, 30),
    11: ("problema", "regalo", 6, 15, 9),
    12: ("problema", "pintores", 3, 10, 4),
    # Nivel 3: la x a la izquierda o un paso más
    13: ("problema", "caudal", 12, 25, 20),
    14: ("problema", "cajas", 12, 15, 20),
    15: ("problema", "se-van", 5, 12, 2),
    16: ("problema", "excursion", 8, 9, 4),
    17: ("problema", "ciclista", 15, 4, 3),
    18: ("problema", "tren", 90, 2, 120),
}


# ---------------------------------------------------------------------------
# Recetas para el generador de exámenes
# ---------------------------------------------------------------------------
TABLAS = [("Obreros", "Días"), ("Grifos", "Horas"), ("Personas", "Días"), ("Velocidad (km/h)", "Tiempo (h)"), ("Amigos", "Euros cada uno")]


def nivel1(r):
    k = r.choice([12, 18, 24, 30, 36, 48, 60, 72])
    divs = [n for n in range(1, k + 1) if k % n == 0 and n <= 12]
    xs = tuple(sorted(r.sample(divs, 3)))
    ys = [k // x for x in xs]
    if r.random() < 0.35:
        ys[2] += r.choice([-1, 1])
    return ("tabla", r.choice(TABLAS), xs, tuple(ys))


NIVEL = {2: ["obreros", "grifos", "viaje", "vacas", "regalo", "pintores"],
         3: ["caudal", "cajas", "se-van", "excursion", "ciclista", "tren"]}


def problema(r, nivel):
    p = r.choice(NIVEL[nivel])
    a = FIJO_A.get(p) or {"viaje": r.randrange(40, 130, 10), "tren": r.randrange(60, 160, 10)}.get(p, r.randrange(2, 31))
    b = r.randrange(2, 31)
    if p in ("viaje", "tren"):
        c = r.randrange(40, 160, 10)
        b = r.randrange(1, 7)
    elif p == "caudal":
        a, b, c = r.randrange(5, 31), r.randrange(5, 61), r.randrange(5, 31)
    elif p == "ciclista":
        a, b, c = r.randrange(10, 31), r.randrange(2, 7), r.randrange(2, 7)
    elif p == "se-van":
        c = r.randrange(2, a - 1)   # al menos 2: «se van 2 obreros»
    elif p == "excursion":
        c = r.randrange(2, 13)
    elif p == "vacas":
        a, c = r.randrange(10, 65, 5), r.randrange(10, 65, 5)
    elif p == "grifos":
        a, c = r.randrange(2, 7), r.randrange(2, 9)
    elif p == "cajas":
        a, c = r.randrange(5, 31), r.randrange(5, 31)
    else:   # obreros, pintores, amigos: grupos pequeños
        c = r.randrange(2, 13)
    return ("problema", p, a, b, c)


RECETAS = [
    {"id": "son-inversamente-proporcionales", "nivel": 1, "ejemplos": [1, 2, 3, 4, 5, 6],
     "descripcion": "¿Son inversamente proporcionales? Constante de proporcionalidad inversa", "crear": nivel1},
    {"id": "regla-de-tres-inversa", "nivel": 2, "ejemplos": [7, 8, 9, 10, 11, 12],
     "descripcion": "Problemas de regla de tres inversa", "crear": lambda r: problema(r, 2)},
    {"id": "inversa-x-izquierda-o-un-paso-mas", "nivel": 3, "ejemplos": [13, 14, 15, 16, 17, 18],
     "descripcion": "Regla de tres inversa con la x a la izquierda o con un paso más", "crear": lambda r: problema(r, 3)},
]


def valido(receta, item, lineas=None, resultado=None):
    if item[0] != "problema":
        return True
    _, p, a, b, c = item
    if c == a and p not in ("se-van", "excursion"):
        return False
    try:
        x = calcula(p, a, b, c)
        solucion(*item)
    except (ValueError, ZeroDivisionError):
        return False
    if b < 2 or x <= 1:   # nada de «1 horas» ni «1 días»
        return False
    if PLANTILLAS[p]["ub"] == "cajas":
        return x.denominator == 1
    if p == "ciclista":
        return x.denominator == 1 and x <= 40
    if PLANTILLAS[p]["ub"] in ("h", "días", "min"):
        return (2 * x).denominator == 1 and (p != "se-van" or x > b)   # enteros o y media
    return x > 0


def ejercicio(receta, item):
    if not valido(receta, item):
        return None
    try:
        e, sol, res = solucion(*item)
    except ValueError:
        return None
    return {"enunciado": e, "solucion": sol, "resumen": res}


FICHA_APROBADA = EJERCICIOS
