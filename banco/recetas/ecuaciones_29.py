"""Ejercicios de la ficha ecuaciones-29 · Problemas de sistemas de ecuaciones (3º ESO). Ficha Nº 133.

Continúa la Nº 121 de 2º (ecuaciones-28) con su mismo modelo y su mismo motor de resolución
(Datos → sistema con llave → se ordena → método más cómodo → comprobación → Respuesta), sin repetir sus problemas.
Lo nuevo de 3º: ecuaciones con decimales, porcentajes y fracciones que hay que ordenar antes de resolver.
- Nivel 1: ángulos, hotel, triángulo isósceles, árboles, cajas, mesas.
- Nivel 2: tarifa con cuota fija, huerto, rebajas, ahorros con intereses, alumnos que suben y bajan, división con resto.
- Nivel 3: aprobados (fracciones), una fracción, cifras invertidas, disolución, barca en un río, compra al revés.
"""
import re
from fractions import Fraction as F

from recetas.ecuaciones_28 import (AMBAR, GRIS, ORD, col, d, ec, lineal, nota, paren_val, resolver,
                                   respuesta_tex)

MOTOR = None

FICHA = {
    "id": "ecuaciones-29",
    "titulo": "Problemas de sistemas de ecuaciones",
    "curso": "3º ESO",
    "bloque": "Ecuaciones y Sistemas",
    "instruccion": "Plantea y resuelve",
}


def T(texto, dx, dy, plant, std, resp, desp=None, orden=(), despues=None, comp=None):
    """orden: [(i, nota, [líneas intermedias…])]: cómo se pasa la ecuación i planteada a su forma ordenada."""
    return dict(texto=texto, dx=dx, dy=dy, plant=plant, std=std, resp=resp, desp=desp, orden=orden,
                despues=despues, comp=comp)


def cases(e1, e2):
    sep = r" \\[10pt] " if r"\dfrac" in e1 + e2 else r" \\ "
    return r"\begin{cases} " + e1 + sep + e2 + r" \end{cases}"


def arr(filas):
    """Como en la de 2º, con más aire alrededor de las fracciones grandes."""
    out = filas[0]
    for a, b in zip(filas, filas[1:]):
        out += (r" \\[10pt] " if "cases" in a else r" \\[8pt] " if r"\dfrac" in a + b else r" \\[2pt] ") + b
    return r"{\renewcommand{\arraystretch}{1.25}$\begin{array}[t]{@{}l@{\enskip}l@{}}" + out + r"\end{array}$}"


def dec(x):
    return d(F(x))


def sustituye(pl, x, y):
    """La ecuación planteada con los valores: también detrás de un \\tfrac{}{} o de un decimal."""
    val = {"x": paren_val(x), "y": paren_val(y)}
    pl = re.sub(r"([\d}])([xy])\b", lambda m: m.group(1) + r" \cdot " + val[m.group(2)], pl)
    return re.sub(r"\b([xy])\b", lambda m: val[m.group(1)], pl)


# ── Nivel 1 ─────────────────────────────────────────────────────────────────
def t_angulos(x, y):
    k, s = 2, x - 2 * y
    return T(f"Dos ángulos son suplementarios (suman $180^\\circ$) y el mayor mide ${d(s)}^\\circ$ más que el doble del menor. ¿Cuánto mide cada uno?",
             "ángulo mayor (en grados)", "ángulo menor (en grados)", [ec(1, 1, 180), f"x = {k}y + {d(s)}"], [(1, 1, 180), (1, -k, s)],
             ("el mayor mide ", f"$\\res{{{x}^\\circ}}$", " y el menor, ", f"$\\res{{{y}^\\circ}}$"), desp=(1, "x"))


def t_hotel(x, y):
    return T(f"Un hotel tiene {d(x + y)} habitaciones, dobles e individuales, y en total {d(2 * x + y)} camas. ¿Cuántas habitaciones hay de cada tipo?",
             "habitaciones dobles", "habitaciones individuales", [ec(1, 1, x + y), ec(2, 1, 2 * x + y)], [(1, 1, x + y), (2, 1, 2 * x + y)],
             ("", x, " dobles y ", y, " individuales"))


def t_isosceles(x, y):
    return T(f"Un triángulo isósceles tiene {d(2 * x + y)}~cm de perímetro y cada uno de los lados iguales mide {d(x - y)}~cm más que el lado desigual. ¿Cuánto mide cada lado?",
             "lado igual (cm)", "lado desigual (cm)", [ec(2, 1, 2 * x + y), f"x = y + {d(x - y)}"], [(2, 1, 2 * x + y), (1, -1, x - y)],
             ("los lados iguales miden ", x, " cm y el desigual, ", y, " cm"), desp=(1, "x"))


def t_arboles(x, y):
    s = x - 2 * y
    return T(f"En una finca hay {d(x + y)} árboles, naranjos y limoneros. Hay {d(s)} naranjos más que el doble de limoneros. ¿Cuántos hay de cada clase?",
             "naranjos", "limoneros", [ec(1, 1, x + y), f"x = 2y + {d(s)}"], [(1, 1, x + y), (1, -2, s)],
             ("", x, " naranjos y ", y, " limoneros"), desp=(1, "x"))


def t_cajas(x, y):
    return T(f"Una caja grande y dos pequeñas pesan {d(x + 2 * y)}~kg; dos grandes y una pequeña, {d(2 * x + y)}~kg. ¿Cuánto pesa cada caja?",
             "kg de la caja grande", "kg de la caja pequeña", [ec(1, 2, x + 2 * y), ec(2, 1, 2 * x + y)], [(1, 2, x + 2 * y), (2, 1, 2 * x + y)],
             ("la grande pesa ", x, " kg y la pequeña, ", y, " kg"))


def t_mesas(x, y, a=4, b=6):
    return T(f"Un restaurante tiene {d(x + y)} mesas, unas de {a} sillas y otras de {b}, con {d(a * x + b * y)} sillas en total. ¿Cuántas mesas hay de cada tipo?",
             f"mesas de {a}", f"mesas de {b}", [ec(1, 1, x + y), ec(a, b, a * x + b * y)], [(1, 1, x + y), (a, b, a * x + b * y)],
             ("", x, f" mesas de {a} y ", y, f" de {b}"))


# ── Nivel 2 ─────────────────────────────────────────────────────────────────
def t_tarifa(x, y, g1=5, g2=8):
    x, y = F(x), F(y)
    return T(f"Una compañía de móvil cobra una cuota fija al mes más un precio por cada GB. Un mes en que gasté {g1}~GB pagué {dec(x + g1 * y)}~€, y otro de {g2}~GB, {dec(x + g2 * y)}~€. ¿Cuánto es la cuota y cuánto cuesta cada GB?",
             "cuota fija (€)", "€ por GB", [ec(1, g1, x + g1 * y), ec(1, g2, x + g2 * y)], [(1, g1, x + g1 * y), (1, g2, x + g2 * y)],
             ("cuota ", x, " € y ", y, " € por GB"))


def t_huerto(x, y):
    return T(f"Un huerto rectangular tiene {d(2 * x + 2 * y)}~m de perímetro. Si el ancho fuera el doble, el perímetro sería {d(2 * x + 4 * y)}~m. ¿Cuánto miden el largo y el ancho?",
             "largo (m)", "ancho (m)", [ec(2, 2, 2 * x + 2 * y), r"2x + 2 \cdot 2y = " + d(2 * x + 4 * y)], [(2, 2, 2 * x + 2 * y), (2, 4, 2 * x + 4 * y)],
             ("el largo mide ", x, " m y el ancho, ", y, " m"), orden=[(1, "ordenamos la 2.ª", [])])


def t_rebajas(x, y, p=20, q=10):
    a, b = F(100 - p, 100), F(100 - q, 100)
    tot = a * x + b * y
    return T(f"Un pantalón y una camisa costaban {d(x + y)}~€ entre los dos. En las rebajas el pantalón baja un {p}\\,\\% y la camisa un {q}\\,\\%, y ahora se pagan {dec(tot)}~€. ¿Cuánto costaba cada prenda?",
             "precio del pantalón (€)", "precio de la camisa (€)", [ec(1, 1, x + y), f"{dec(a)}x + {dec(b)}y = {dec(tot)}"], [(1, 1, x + y), (a, b, tot)],
             ("el pantalón costaba ", x, " € y la camisa, ", y, " €"))


def t_ahorro(x, y, p=3, q=5):
    a, b = F(p, 100), F(q, 100)
    g = a * x + b * y
    return T(f"Sara reparte {d(x + y)}~€ en dos cuentas: una da un {p}\\,\\% de interés al año y la otra un {q}\\,\\%. En un año gana {dec(g)}~€ de intereses. ¿Cuánto puso en cada cuenta?",
             f"€ al {p} \\%", f"€ al {q} \\%", [ec(1, 1, x + y), f"{dec(a)}x + {dec(b)}y = {dec(g)}"], [(1, 1, x + y), (a, b, g)],
             ("", x, f" € al {p}\\,\\% y ", y, f" € al {q}\\,\\%"))


def t_alumnos(x, y, p=10, q=5):
    a, b = F(100 + p, 100), F(100 - q, 100)
    tot = a * x + b * y
    return T(f"El año pasado un club tenía {d(x + y)} socios entre chicos y chicas. Este año los chicos han subido un {p}\\,\\% y las chicas han bajado un {q}\\,\\%, y hay {dec(tot)} socios. ¿Cuántos chicos y chicas había el año pasado?",
             "chicos el año pasado", "chicas el año pasado", [ec(1, 1, x + y), f"{dec(a)}x + {dec(b)}y = {dec(tot)}"], [(1, 1, x + y), (a, b, tot)],
             ("", x, " chicos y ", y, " chicas"))


def t_division(x, y):
    q, r = divmod(x, y)
    return T(f"Dos números suman {d(x + y)}. Al dividir el mayor entre el menor, el cociente es {q} y el resto {r}. ¿Qué números son?",
             "el mayor", "el menor", [ec(1, 1, x + y), f"x = {q}y + {r}"], [(1, 1, x + y), (1, -q, r)],
             ("los números son ", x, " y ", y), desp=(1, "x"))


# ── Nivel 3 ─────────────────────────────────────────────────────────────────
def t_aprobados(x, y, p=(2, 3), q=(3, 4)):
    fa, fb = F(*p), F(*q)
    ap = fa * x + fb * y
    m = fa.denominator * fb.denominator // __import__("math").gcd(fa.denominator, fb.denominator)
    return T(f"En una clase de {d(x + y)} alumnos han aprobado los $\\tfrac{{{p[0]}}}{{{p[1]}}}$ de los chicos y los $\\tfrac{{{q[0]}}}{{{q[1]}}}$ de las chicas, {d(ap)} en total. ¿Cuántos chicos y chicas hay en la clase?",
             "chicos", "chicas", [ec(1, 1, x + y), f"\\tfrac{{{p[0]}}}{{{p[1]}}}x + \\tfrac{{{q[0]}}}{{{q[1]}}}y = {d(ap)}"],
             [(1, 1, x + y), (fa * m, fb * m, ap * m)], ("", x, " chicos y ", y, " chicas"),
             orden=[(1, f"la 2.ª por {m}", [])])


def t_fraccion(x, y, a=(1, 1, 2), b=(3, 1, 3)):
    """(x + a0)/y = a1/a2 ; x/(y + b0) = b1/b2."""
    a0, a1, a2 = a
    b0, b1, b2 = b
    p1 = rf"\dfrac{{x + {a0}}}{{y}} = \dfrac{{{a1}}}{{{a2}}}"
    p2 = rf"\dfrac{{x}}{{y + {b0}}} = \dfrac{{{b1}}}{{{b2}}}"
    std = [(a2, -a1, -a2 * a0), (b2, -b1, b1 * b0)]
    return T(f"Si al numerador de una fracción le sumamos {a0}, la fracción vale $\\tfrac{{{a1}}}{{{a2}}}$; si al denominador le sumamos {b0}, vale $\\tfrac{{{b1}}}{{{b2}}}$. ¿Cuál es la fracción?",
             "numerador", "denominador", [p1, p2], std,
             ("la fracción es ", f"$\\res{{\\tfrac{{{x}}}{{{y}}}}}$"),
             orden=[(0, "en cruz", [rf"{a2}(x + {a0}) = {a1 if a1 != 1 else ''}y"]),
                    (1, "en cruz", [rf"{b2}x = {b1 if b1 != 1 else ''}(y + {b0})" if b1 != 1 else rf"{b2}x = y + {b0}"])])


def t_cifras(x, y):
    """x = decenas, y = unidades; al invertir, el número aumenta k."""
    k = 9 * (y - x)
    return T(f"Las dos cifras de un número suman {x + y}. Si se invierte el orden de las cifras, el número aumenta en {k}. ¿Qué número es?",
             "cifra de las decenas", "cifra de las unidades", [ec(1, 1, x + y), f"10y + x = 10x + y + {k}"], [(1, 1, x + y), (-1, 1, y - x)],
             ("el número es ", 10 * x + y),
             orden=[(1, "ordenamos la 2.ª", [f"-9x + 9y = {k}", ]), (1, "entre 9", [])],
             despues=(f"10 \\cdot {x} + {y} = {10 * x + y}", "decenas y unidades"))


def t_disolucion(x, y, p=20, q=50, r=30):
    a, b, m = F(p, 100), F(q, 100), F(r, 100)
    tot = x + y
    return T(f"Se mezcla alcohol al {p}\\,\\% con alcohol al {q}\\,\\% para tener {tot} litros al {r}\\,\\%. ¿Cuántos litros de cada uno hay que mezclar?",
             f"litros al {p} \\%", f"litros al {q} \\%", [ec(1, 1, tot), f"{dec(a)}x + {dec(b)}y = {dec(m)} \\cdot {tot}"],
             [(1, 1, tot), (a, b, m * tot)], ("", x, f" L al {p}\\,\\% y ", y, f" L al {q}\\,\\%"),
             orden=[(1, "operamos la 2.ª", [])])


def t_barca(x, y, t1=3, t2=5):
    dist = t1 * (x + y)
    return T(f"Una barca recorre {dist}~km río abajo en {t1} horas y vuelve río arriba en {t2} horas. ¿Cuál es la velocidad de la barca y la de la corriente? \\textit{{(Río abajo se suman, río arriba se restan.)}}",
             "velocidad de la barca (km/h)", "velocidad de la corriente (km/h)", [f"{t1}(x + y) = {dist}", f"{t2}(x - y) = {dist}"],
             [(1, 1, x + y), (1, -1, x - y)], ("la barca va a ", x, " km/h y la corriente, a ", y, " km/h"),
             orden=[(0, f"la 1.ª entre {t1}", []), (1, f"la 2.ª entre {t2}", [])])


def t_compra(x, y, a=5, b=3, k=10):
    x, y = F(x), F(y)
    c1, c2 = a * x + b * y, b * x + a * y
    dif = c1 - c2
    return T(f"Hugo compra {a} lápices y {b} gomas por {dec(c1)}~€. Si hubiera comprado {b} lápices y {a} gomas, habría pagado {dec(dif)}~€ menos. ¿Cuánto cuesta cada cosa? ¿Cuánto cuestan {k} lápices y {k} gomas?",
             "precio del lápiz (€)", "precio de la goma (€)", [ec(a, b, c1), f"{b}x + {a}y = {dec(c1)} - {dec(dif)}"], [(a, b, c1), (b, a, c2)],
             ("lápiz ", x, " €, goma ", y, f" €; {k} de cada, ", k * (x + y), " €"),
             orden=[(1, "ordenamos la 2.ª", [])],
             despues=(f"{k} \\cdot {dec(x)} + {k} \\cdot {dec(y)} = {dec(k * (x + y))}\\,\\text{{€}}", "lo que se pregunta"))


PLANT = {"angulos": t_angulos, "hotel": t_hotel, "isosceles": t_isosceles, "arboles": t_arboles, "cajas": t_cajas,
         "mesas": t_mesas, "tarifa": t_tarifa, "huerto": t_huerto, "rebajas": t_rebajas, "ahorro": t_ahorro,
         "alumnos": t_alumnos, "division": t_division, "aprobados": t_aprobados, "fraccion": t_fraccion,
         "cifras": t_cifras, "disolucion": t_disolucion, "barca": t_barca, "compra": t_compra}


def solucion(clave, x, y, *args):
    p = PLANT[clave](x, y, *args)
    x, y = F(x), F(y)
    datos = f"Datos: $x$ = {p['dx']}, $y$ = {p['dy']}.\\par\\nobreak\\vspace{{2pt}}"
    filas = [cases(*p["plant"]) + f" & {nota(GRIS, 'el sistema')}"]
    std = p["std"]
    ultimo = {i: k for k, (i, _, _) in enumerate(p["orden"])}
    for k, (i, txt, lineas) in enumerate(p["orden"]):
        for l in lineas:
            filas.append(f"{l} & {nota(GRIS, txt)}")
        if ultimo[i] == k:
            filas.append(f"{ec(*std[i])} & {nota(GRIS, 'ordenamos' if lineas else txt)}")
    if len(ultimo) == 2:          # las dos ecuaciones han cambiado: el sistema ordenado
        filas.append(f"{cases(ec(*std[0]), ec(*std[1]))} & {nota(GRIS, 'el sistema ordenado')}")
    dada = p["plant"][p["desp"][0]].split("=", 1)[1].strip() if p["desp"] else None
    sol, vx, vy = resolver(std, p["desp"], dada)
    assert (vx, vy) == (x, y), (clave, vx, vy, x, y)
    filas += sol
    if p["despues"]:
        filas.append(f"{p['despues'][0]} & {nota(AMBAR, p['despues'][1])}")
    comps = [sustituye(pl, x, y) for pl in p["plant"]]
    if sum(len(c) for c in comps) > 44 or any("dfrac" in c for c in comps):
        filas += [f"{comps[0]}\\ \\checkmark & {nota(GRIS, 'comprobación')}", f"{comps[1]}\\ \\checkmark &"]
    else:
        filas.append(f"{comps[0]},\\ \\ {comps[1]}\\ \\checkmark & {nota(GRIS, 'comprobación')}")
    sol_tex = datos + arr(filas) + r"\par\nobreak\vspace{2pt}" + "Respuesta: " + respuesta_tex(p["resp"]) + "."
    return p["texto"], sol_tex, respuesta_tex(p["resp"])


EJERCICIOS = {
    # Nivel 1
    1: ("angulos", 130, 50),
    2: ("hotel", 28, 12),
    3: ("isosceles", 13, 8),
    4: ("arboles", 44, 16),
    5: ("cajas", 9, 5),
    6: ("mesas", 12, 8),
    # Nivel 2
    7: ("tarifa", F("10.5"), F("1.5")),
    8: ("huerto", 16, 7),
    9: ("rebajas", 50, 30),
    10: ("ahorro", 400, 500),
    11: ("alumnos", 340, 260),
    12: ("division", 38, 12),
    # Nivel 3
    13: ("aprobados", 18, 12),
    14: ("fraccion", 5, 12),
    15: ("cifras", 3, 6),
    16: ("disolucion", 20, 10),
    17: ("barca", 16, 4),
    18: ("compra", F("0.6"), F("0.4")),
}


# ---------------------------------------------------------------------------
# Recetas para el generador de exámenes
# ---------------------------------------------------------------------------
def nuevo(r, clave):
    if clave == "angulos":
        s = r.randrange(6, 60, 3); y = (180 - s) // 3; return (clave, 180 - y, y)
    if clave == "hotel":
        return (clave, r.randrange(10, 60), r.randrange(5, 40))
    if clave == "isosceles":
        y = r.randrange(4, 20); return (clave, y + r.randrange(1, 10), y)
    if clave == "arboles":
        y = r.randrange(5, 40); return (clave, 2 * y + r.randrange(2, 20), y)
    if clave == "cajas":
        return (clave, r.randrange(3, 20), r.randrange(1, 12))
    if clave == "mesas":
        a, b = r.choice([(4, 6), (2, 4), (4, 8), (6, 8)])
        return (clave, r.randrange(3, 25), r.randrange(3, 25), a, b)
    if clave == "tarifa":
        return (clave, F(r.randrange(10, 40), 2), F(r.randrange(1, 8), 2), r.randrange(2, 6), r.randrange(7, 12))
    if clave == "huerto":
        y = r.randrange(3, 20); return (clave, y + r.randrange(1, 20), y)
    if clave == "rebajas":
        p, q = r.choice([(20, 10), (30, 10), (25, 15), (20, 30), (10, 20)])
        return (clave, r.randrange(20, 100, 5), r.randrange(10, 60, 5), p, q)
    if clave == "ahorro":
        p, q = r.choice([(2, 5), (3, 5), (2, 4), (3, 6), (4, 5)])
        return (clave, r.randrange(100, 900, 50), r.randrange(100, 900, 50), p, q)
    if clave == "alumnos":
        p, q = r.choice([(10, 5), (20, 10), (5, 10), (10, 20)])
        return (clave, r.randrange(100, 500, 20), r.randrange(100, 500, 20), p, q)
    if clave == "division":
        y = r.randrange(5, 20); q = r.randrange(2, 6); rr = r.randrange(1, y); return (clave, q * y + rr, y)
    if clave == "aprobados":
        p, q = r.choice([((2, 3), (3, 4)), ((1, 2), (2, 3)), ((3, 4), (4, 5)), ((3, 5), (1, 2))])
        return (clave, p[1] * r.randrange(2, 8), q[1] * r.randrange(2, 8), p, q)
    if clave == "fraccion":
        x, y = r.randrange(1, 10), r.randrange(2, 20)
        a0 = r.randrange(1, 5); fa = F(x + a0, y); b0 = r.randrange(1, 6); fb = F(x, y + b0)
        return (clave, x, y, (a0, fa.numerator, fa.denominator), (b0, fb.numerator, fb.denominator))
    if clave == "cifras":
        x = r.randrange(1, 8); return (clave, x, r.randrange(x + 1, 10))
    if clave == "disolucion":
        p, q = r.choice([(20, 50), (10, 40), (30, 60), (20, 60)])
        x, y = r.randrange(5, 40, 5), r.randrange(5, 40, 5)
        m = F(p * x + q * y, x + y)
        return (clave, x, y, p, q, m)
    if clave == "barca":
        y = r.randrange(1, 6); x = y + r.randrange(3, 20); t1 = r.randrange(1, 5); return (clave, x, y, t1, F(t1 * (x + y), x - y))
    if clave == "compra":
        a, b = r.choice([(5, 3), (4, 2), (6, 4), (3, 1)])
        return (clave, F(r.randrange(2, 15), 10), F(r.randrange(1, 10), 10), a, b, r.choice([5, 10, 20]))
    raise ValueError(clave)


NIVEL = {1: ["angulos", "hotel", "isosceles", "arboles", "cajas", "mesas"],
         2: ["tarifa", "huerto", "rebajas", "ahorro", "alumnos", "division"],
         3: ["aprobados", "fraccion", "cifras", "disolucion", "barca", "compra"]}

RECETAS = [
    {"id": "sistemas-plantear-3eso", "nivel": 1, "ejemplos": [1, 2, 3, 4, 5, 6],
     "descripcion": "Problemas de sistemas: ángulos, hotel, triángulos, árboles, cajas y mesas", "crear": lambda r: nuevo(r, r.choice(NIVEL[1]))},
    {"id": "sistemas-decimales-porcentajes", "nivel": 2, "ejemplos": [7, 8, 9, 10, 11, 12],
     "descripcion": "Problemas de sistemas con decimales y porcentajes: tarifas, rebajas, intereses y división con resto", "crear": lambda r: nuevo(r, r.choice(NIVEL[2]))},
    {"id": "sistemas-ordenar-antes", "nivel": 3, "ejemplos": [13, 14, 15, 16, 17, 18],
     "descripcion": "Problemas de sistemas que hay que ordenar: fracciones, cifras, mezclas y velocidades", "crear": lambda r: nuevo(r, r.choice(NIVEL[3]))},
]


def valido(receta, item, lineas=None, resultado=None):
    clave, x, y = item[0], F(item[1]), F(item[2])
    args = item[3:]
    if x <= 0 or y <= 0 or x == y:
        return False
    if any(isinstance(a, F) and a.denominator != 1 for a in args):
        return False
    if clave == "angulos" and x + y != 180:
        return False
    if clave in ("isosceles",) and 2 * y >= 2 * x + y:
        return False
    if clave == "fraccion" and (x >= y or (args and (args[0][1] == args[0][2] or args[1][1] == args[1][2]))):
        return False
    if clave == "aprobados" and args:
        (p, q) = args
        if F(*p) == F(*q):
            return False
    try:
        e, s, res = solucion(*item)
        if len(s) > 4000:
            return False
    except (AssertionError, ValueError, ZeroDivisionError, TypeError, KeyError, IndexError):
        return False
    return True


def ejercicio(receta, item):
    if not valido(receta, item):
        return None
    e, sol, res = solucion(*item)
    return {"enunciado": e, "solucion": sol, "resumen": res}


FICHA_APROBADA = EJERCICIOS
