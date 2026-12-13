"""Ejercicios de la ficha aritmetica-30 · Repartos proporcionales (2º ESO). Ficha Nº 119.

- Nivel 1 · dir: repartos directamente proporcionales. Se suman las partes, k = total : suma y cada uno = parte · k.
- Nivel 2 · inv: repartos inversamente proporcionales. Se pasa a directo: inversamente a 2, 3 y 6 es directamente
  a m.c.m. : cada uno (3, 2 y 1); después, como en el nivel 1.
- Nivel 3 · mezclados: hay que decidir si es directo o inverso; también se conoce lo que le toca a uno (parte) o
  la diferencia entre dos (dif) y se busca el resto.
Si las partes tienen un divisor común se simplifican antes (3.000 y 5.000 → 3 y 5).
"""
from fractions import Fraction as F
from functools import reduce
from math import gcd

from recetas.proporcionalidad_directa import AMBAR, AZUL, GRIS, VERDE, col, d, nota

MOTOR = None

FICHA = {
    "id": "aritmetica-30",
    "titulo": "Repartos proporcionales",
    "curso": "2º ESO",
    "bloque": "Aritmética y Números",
    "instruccion": "Resuelve",
}


def arr(filas):
    """Como el de proporcionalidad_directa, con más aire alrededor de las filas con fracciones."""
    out = filas[0]
    for a, b in zip(filas, filas[1:]):
        out += (r" \\[7pt] " if "dfrac" in a + b else r" \\ ") + b
    return r"{\renewcommand{\arraystretch}{1.3}$\begin{array}[t]{@{}l@{\quad}l@{}}" + out + r"\end{array}$}"


def formula_k(arriba, abajo, num, den_expr, den, k, eur=False):
    """Dos filas: la fórmula de k en palabras y después con los números."""
    return [f"k = \\dfrac{{\\text{{{arriba}}}}}{{\\text{{{abajo}}}}} & {nota(VERDE, 'lo que vale cada parte')}",
            f"k = \\dfrac{{{num}}}{{{den_expr}}} = \\dfrac{{{num}}}{{{col(AZUL, d(den))}}} = {col(VERDE, d(k, eur))} &"]


def mcm(ns):
    return reduce(lambda a, b: a * b // gcd(a, b), ns)


def lista(vs, eur=False):
    vs = [d(v, eur) for v in vs]
    return ", ".join(vs[:-1]) + " y " + vs[-1]


def lista_m(vs, eur=False):
    vs = [d(v, eur) for v in vs]
    return ",\\ ".join(vs[:-1]) + "\\ \\text{y}\\ " + vs[-1]


# texto con {T} (total) y {p} (las partes: «2, 3 y 4»); unidad del resultado; True si es inverso
PLANTILLAS = {
    "numero": ("Reparte {T} en partes directamente proporcionales a {p}.", "", False),
    "nietos": ("Una abuela reparte {T}~€ entre sus tres nietos, de forma directamente proporcional a sus edades: {p} años. ¿Cuánto le toca a cada uno?", "€", False),
    "socios": ("Dos socios pusieron {p}~€ para abrir una tienda. Este año ganan {T}~€ y se los reparten de forma proporcional a lo que puso cada uno. ¿Cuánto le toca a cada uno?", "€", False),
    "socios3": ("Tres socios pusieron {p}~€ en un negocio y ganan {T}~€. ¿Cuánto le corresponde a cada uno?", "€", False),
    "loteria": ("Tres amigos juegan a la lotería: ponen {p}~€. Les toca un premio de {T}~€, que se reparten según lo que puso cada uno. ¿Cuánto se lleva cada uno?", "€", False),
    "horas": ("Por un trabajo se pagan {T}~€, que se reparten tres trabajadores según las horas que hizo cada uno: {p} horas. ¿Cuánto cobra cada uno?", "€", False),
    "numero2": ("Divide {T} en partes directamente proporcionales a {p}.", "", False),
    "numero-inv": ("Reparte {T} en partes inversamente proporcionales a {p}.", "", True),
    "numero-inv2": ("Divide {T} en partes inversamente proporcionales a {p}.", "", True),
    "numero-inv3": ("Halla tres números inversamente proporcionales a {p} que sumen {T}.", "", True),
    "faltas": ("Un profesor reparte un premio de {T}~€ entre tres alumnos de forma inversamente proporcional a sus faltas de asistencia: {p} faltas. ¿Cuánto le toca a cada uno?", "€", True),
    "faltas-sin": ("Se reparten {T}~€ entre tres alumnos según sus faltas de asistencia, {p}: quien menos falta, más recibe. ¿Cuánto recibe cada uno?", "€", True),
    "distancia": ("Tres pueblos están a {p}~km de un hospital y pagan entre todos {T}~€ por una ambulancia, de forma inversamente proporcional a su distancia. ¿Cuánto paga cada pueblo?", "€", True),
    "pozo": ("Los pueblos A, B y C están a {p}~km de un pozo. Pagan entre todos una obra de {T}~€, pero paga más el que está más cerca. ¿Cuánto paga cada uno?", "€", True),
    "carrera": ("En una carrera, tres corredores tardan {p} minutos. Se reparten {T}~€ de forma inversamente proporcional a su tiempo. ¿Cuánto gana cada uno?", "€", True),
}


# por qué es directo o inverso (los repartos con contexto empiezan decidiéndolo)
RAZON = {"nietos": "más años, más dinero", "socios": "más puesto, más gana", "socios3": "más puesto, más gana",
         "loteria": "más puesto, más premio", "horas": "más horas, más cobra", "faltas": "más faltas, menos premio",
         "faltas-sin": "más faltas, menos dinero", "distancia": "más lejos, menos paga", "pozo": "más lejos, menos paga",
         "carrera": "más tarda, menos gana"}


def simplifica(partes):
    g = reduce(gcd, partes)
    return [p // g for p in partes], g


def pasos_directo(total, partes, u, eur, extra=None):
    """Filas del reparto directo (partes ya enteras). Devuelve filas y lo que toca a cada uno."""
    filas = []
    s = sum(partes)
    k = F(total) / s
    filas += formula_k("total", "suma de partes", d(total, eur), " + ".join(d(p) for p in partes), s, k, eur)
    xs = [p * k for p in partes]
    uu = f"\\,\\text{{{u}}}" if u else ""
    prods = [f"{d(p)} \\cdot {col(VERDE, d(k, eur))} = \\res{{{d(x, eur)}}}{uu}" for p, x in zip(partes, xs)]
    if len(prods) == 2:
        filas.append(r",\ \ ".join(prods) + f" & {nota(GRIS, 'sus partes por k')}")
    else:   # uno por línea: tres seguidos no caben en media página
        filas += [pr + (f" & {nota(GRIS, 'sus partes por k')}" if j == 0 else " &") for j, pr in enumerate(prods)]
    filas.append(f"{' + '.join(d(x, eur) for x in xs)} = {d(total, eur)}{uu}\\ \\checkmark & {nota(GRIS, 'comprobación')}")
    return filas, xs


def inv_tex(p, grande=False):
    """La inversa de p: 1/p (o 1 si p = 1). grande: \\dfrac, para que no quede diminuta dentro de otra fracción."""
    return "1" if p == 1 else f"\\{'d' if grande else 't'}frac{{1}}{{{d(p)}}}"


def suma_inversas(partes):
    """Filas de la k del reparto inverso: k = total / (1/a + 1/b + ...). Devuelve filas y la fracción de la suma."""
    m = mcm(partes)
    nums = [m // p for p in partes]
    s = sum(nums)
    fila = (" + ".join(inv_tex(p, True) for p in partes) + f" = \\dfrac{{{' + '.join(d(n) for n in nums)}}}{{{col(AMBAR, d(m))}}}"
            + (f" = \\dfrac{{{d(s)}}}{{{col(AMBAR, d(m))}}}" if len(nums) > 1 else "") + (" = 1" if s == m else ""))
    return fila, s, m


def pasos_inverso(total, partes, u, eur):
    """Reparto inverso: se suman las inversas en el denominador; a cada uno, k por su inversa."""
    fila_suma, s, m = suma_inversas(partes)
    k = F(total * m, s)
    filas = [f"k = \\dfrac{{\\text{{total}}}}{{\\text{{suma de las inversas}}}} & {nota(AMBAR, 'inverso: se suman las inversas')}",
             fila_suma + f" & {nota(AMBAR, 'con el m.c.m.')}"]
    if s == m:
        filas.append(f"k = {d(total, eur)} : 1 = {col(VERDE, d(k, eur))} &")
    else:
        filas.append(f"k = {d(total, eur)} : \\dfrac{{{d(s)}}}{{{d(m)}}} = \\dfrac{{{d(total, eur)} \\cdot {d(m)}}}{{{d(s)}}} = {col(VERDE, d(k, eur))} &")
    xs = [k / p for p in partes]
    uu = f"\\,\\text{{{u}}}" if u else ""
    prods = [f"{col(VERDE, d(k, eur))} \\cdot {inv_tex(p)} = \\res{{{d(x, eur)}}}{uu}" for p, x in zip(partes, xs)]
    if len(prods) == 2:
        filas.append(r",\ \ ".join(prods) + f" & {nota(GRIS, 'k por su inversa')}")
    else:
        filas += [pr + (f" & {nota(GRIS, 'k por su inversa')}" if j == 0 else " &") for j, pr in enumerate(prods)]
    filas.append(f"{' + '.join(d(x, eur) for x in xs)} = {d(total, eur)}{uu}\\ \\checkmark & {nota(GRIS, 'comprobación')}")
    return filas, xs


def resumen(xs, u, eur):
    uu = f"\\,\\text{{{u}}}" if u else ""
    return ", ".join(f"$\\res{{{d(x, eur)}}}{uu}$" for x in xs)


def sol_reparto(clave, total, partes):
    texto, u, inv = PLANTILLAS[clave]
    eur = False
    enun = texto.format(T=d(total, eur), p=lista(partes))
    filas = []
    if inv:
        f1, xs = pasos_inverso(total, list(partes), u, eur)
    else:
        p3, g = simplifica(list(partes))
        if g > 1:
            filas.append(f"{lista_m(partes)} \\to {lista_m(p3)} & {nota(GRIS, f'entre {d(g)}')}")
        f1, xs = pasos_directo(total, p3, u, eur)
    filas += f1
    if clave in RAZON:   # con contexto: se decide si es directo o inverso (en la nota de la fila del m.c.m. o de la suma)
        j = 0 if inv else next(n for n, f in enumerate(filas) if "suma de partes" in f) + 1
        filas[j] = filas[j].rsplit("&", 1)[0].rstrip() + " & " + nota(AMBAR if inv else AZUL, f"{RAZON[clave]}: {'inverso' if inv else 'directo'}")
    return enun, arr(filas), resumen(xs, u, eur)


def sol_parte(inv, partes, idx, valor, quien):
    """Se sabe lo que le toca a uno (quien: «al segundo», «al que más le toca»…). Se busca el resto y el total."""
    pal = "inversamente" if inv else "directamente"
    cosa, la_cosa = ("un premio", "el premio") if inv else ("una herencia", "la herencia")
    enun = (f"Se reparte {cosa} en partes {pal} proporcionales a {lista(partes)}. {quien[0].upper() + quien[1:]} le tocan "
            f"{d(valor)}~€. ¿Cuánto les toca a los demás? ¿De cuánto era {la_cosa}?")
    filas = []
    if inv:   # k es el producto que se mantiene: lo que le toca por su número
        k = F(valor) * partes[idx]
        filas += [f"k = \\text{{lo que le toca}} \\cdot \\text{{su número}} & {nota(AMBAR, 'inverso: el producto se mantiene')}",
                  f"k = {d(valor)} \\cdot {col(AZUL, d(partes[idx]))} = {col(VERDE, d(k))} & {nota(AZUL, f'el que sabemos: {d(partes[idx])}')}"]
        xs = [k / p for p in partes]
        otros = [(inv_tex(p), x) for i, (p, x) in enumerate(zip(partes, xs)) if i != idx]
        nota_otros = "k por su inversa"
    else:
        k = F(valor) / partes[idx]
        filas += [f"k = \\dfrac{{\\text{{lo que le toca}}}}{{\\text{{sus partes}}}} & {nota(VERDE, 'lo que vale cada parte')}",
                  f"k = \\dfrac{{{d(valor)}}}{{{col(AZUL, d(partes[idx]))}}} = {col(VERDE, d(k))} & {nota(AZUL, f'el que sabemos: {d(partes[idx])} partes')}"]
        xs = [p * k for p in partes]
        otros = [(d(p), x) for i, (p, x) in enumerate(zip(partes, xs)) if i != idx]
        nota_otros = "los demás"
    filas.append(r",\ \ ".join((f"{col(VERDE, d(k))} \\cdot {p}" if inv else f"{p} \\cdot {col(VERDE, d(k))}") + f" = \\res{{{d(x)}}}\\,\\text{{€}}" for p, x in otros)
                 + f" & {nota(GRIS, nota_otros)}")
    tot = sum(xs)
    filas.append(f"\\text{{total:}}\\ {' + '.join(d(x) for x in xs)} = \\res{{{d(tot)}}}\\,\\text{{€}} & {nota(GRIS, 'se suma todo')}")
    res = ", ".join(f"$\\res{{{d(x)}}}\\,\\text{{€}}$" for _, x in otros) + f"; total $\\res{{{d(tot)}}}\\,\\text{{€}}$"
    return enun, arr(filas), res


def sol_dif(edades, dif):
    a, b = edades
    enun = (f"Dos hermanos de {d(a)} y {d(b)} años se reparten un dinero de forma directamente proporcional a sus edades. "
            f"El mayor recibe {d(dif)}~€ más que el pequeño. ¿Cuánto recibe cada uno?")
    k = F(dif, b - a)
    filas = [f"k = \\dfrac{{\\text{{diferencia}}}}{{\\text{{partes de diferencia}}}} & {nota(VERDE, 'lo que vale cada parte')}",
             f"k = \\dfrac{{{d(dif)}}}{{{d(b)} - {d(a)}}} = \\dfrac{{{d(dif)}}}{{{col(AZUL, d(b - a))}}} = {col(VERDE, d(k))} &",
             f"{d(a)} \\cdot {col(VERDE, d(k))} = \\res{{{d(a * k)}}}\\,\\text{{€}},\\ \\ {d(b)} \\cdot {col(VERDE, d(k))} = \\res{{{d(b * k)}}}\\,\\text{{€}} & {nota(GRIS, 'cada uno')}",
             f"{d(b * k)} - {d(a * k)} = {d(dif)}\\ \\checkmark & {nota(GRIS, 'comprobación')}"]
    return enun, arr(filas), f"$\\res{{{d(a * k)}}}\\,\\text{{€}}$, $\\res{{{d(b * k)}}}\\,\\text{{€}}$"


def solucion(tipo, *dato):
    if tipo == "reparto":
        return sol_reparto(*dato)
    if tipo == "parte":
        return sol_parte(*dato)
    if tipo == "dif":
        return sol_dif(*dato)
    raise ValueError(tipo)


EJERCICIOS = {
    # Nivel 1: directos
    1: ("reparto", "numero", 60, (2, 3)),
    2: ("reparto", "numero2", 90, (1, 2, 3)),
    3: ("reparto", "nietos", 150, (4, 5, 6)),
    4: ("reparto", "socios", 2400, (3000, 5000)),
    5: ("reparto", "loteria", 1000, (10, 15, 25)),
    6: ("reparto", "horas", 720, (6, 8, 10)),
    # Nivel 2: inversos
    7: ("reparto", "numero-inv", 50, (2, 3)),
    8: ("reparto", "numero-inv2", 140, (1, 2, 4)),
    9: ("reparto", "numero-inv3", 260, (2, 3, 4)),
    10: ("reparto", "faltas", 120, (2, 3, 6)),
    11: ("reparto", "distancia", 450, (3, 4, 6)),
    12: ("reparto", "carrera", 960, (12, 15, 20)),
    # Nivel 3: mezclados (hay que decidir), una parte conocida, la diferencia
    13: ("reparto", "socios3", 1500, (2000, 3000, 5000)),
    14: ("reparto", "faltas-sin", 900, (1, 3, 6)),
    15: ("parte", False, (2, 3, 4), 1, 600, "al segundo"),
    16: ("parte", True, (3, 4, 6), 0, 240, "al que más"),
    17: ("dif", (8, 12), 20),
    18: ("reparto", "pozo", 3800, (2, 4, 5)),
}


# ---------------------------------------------------------------------------
# Recetas para el generador de exámenes
# ---------------------------------------------------------------------------
DIRECTOS = ["numero", "numero2", "nietos", "socios", "socios3", "loteria", "horas"]
INVERSOS = ["numero-inv", "numero-inv2", "numero-inv3", "faltas", "faltas-sin", "distancia", "pozo", "carrera"]
N_PARTES = {"socios": 2}
ESCALA = {"socios": 1000, "socios3": 1000, "loteria": 5}


def crea_reparto(r, clave):
    inv = PLANTILLAS[clave][2]
    n = N_PARTES.get(clave, 3 if not clave.startswith("numero") or clave == "numero-inv3" else r.choice([2, 3]))
    if inv:
        partes = sorted(r.sample([1, 2, 3, 4, 5, 6, 8, 10, 12, 15, 20], n))
        nuevas = [mcm(partes) // p for p in partes]
        base = sum(simplifica(nuevas)[0])
    else:
        partes = sorted(r.sample(range(1, 13), n))
        partes = [p * ESCALA.get(clave, 1) for p in partes]
        base = sum(simplifica(partes)[0])
    k = r.choice([2, 3, 4, 5, 6, 8, 10, 12, 15, 20, 25, 30, 40, 50, 60, 80, 100])
    return ("reparto", clave, base * k, tuple(partes))


def nivel1(r):
    return crea_reparto(r, r.choice(DIRECTOS))


def nivel2(r):
    return crea_reparto(r, r.choice(INVERSOS))


def nivel3(r):
    forma = r.choice(["dir", "inv", "parte", "parte", "dif"])
    if forma == "dir":
        return crea_reparto(r, r.choice(["socios3", "loteria", "horas"]))
    if forma == "inv":
        return crea_reparto(r, r.choice(["faltas-sin", "pozo"]))
    if forma == "parte":
        inv = r.random() < 0.5
        partes = tuple(sorted(r.sample([2, 3, 4, 5, 6] if inv else range(1, 10), 3)))
        p2 = [mcm(partes) // p for p in partes] if inv else list(partes)
        idx = r.randrange(3)
        valor = p2[idx] * r.choice([10, 20, 25, 30, 40, 50, 60, 100])
        quien = {0: "al que más" if inv else "al primero", 1: "al segundo", 2: "al que menos" if inv else "al tercero"}[idx]
        return ("parte", inv, partes, idx, valor, quien)
    a = r.randrange(4, 15)
    b = a + r.randrange(2, 7)
    return ("dif", (a, b), (b - a) * r.choice([2, 3, 4, 5, 6, 10]))


RECETAS = [
    {"id": "reparto-directo", "nivel": 1, "ejemplos": [1, 2, 3, 4, 5, 6],
     "descripcion": "Repartos directamente proporcionales", "crear": nivel1},
    {"id": "reparto-inverso", "nivel": 2, "ejemplos": [7, 8, 9, 10, 11, 12],
     "descripcion": "Repartos inversamente proporcionales", "crear": nivel2},
    {"id": "repartos-mezclados", "nivel": 3, "ejemplos": [13, 14, 15, 16, 17, 18],
     "descripcion": "Repartos mezclados: decidir directo o inverso, una parte conocida o la diferencia", "crear": nivel3},
]


def valido(receta, item, lineas=None, resultado=None):
    try:
        if item[0] == "reparto":
            _, clave, total, partes = item
            inv = PLANTILLAS[clave][2]
            p2 = [mcm(partes) // p for p in partes] if inv else list(partes)
            p3 = simplifica(p2)[0]
            k = F(total, sum(p3))
            return len(set(partes)) == len(partes) and all((p * k).denominator == 1 for p in p3) and (not inv or 1 not in partes or len(partes) > 2)
        if item[0] == "parte":
            _, inv, partes, idx, valor, quien = item
            return len(set(partes)) == 3
        _, (a, b), dif = item
        return b > a and F(dif, b - a).denominator == 1
    except (ValueError, ZeroDivisionError):
        return False


def ejercicio(receta, item):
    if not valido(receta, item):
        return None
    try:
        e, sol, res = solucion(*item)
    except ValueError:
        return None
    return {"enunciado": e, "solucion": sol, "resumen": res}


FICHA_APROBADA = EJERCICIOS
