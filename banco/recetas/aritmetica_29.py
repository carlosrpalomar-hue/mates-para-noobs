"""Ejercicios de la ficha aritmetica-29 · Regla de tres compuesta (2º ESO). Ficha Nº 118.

Cada problema tiene tres o cuatro magnitudes; una es la x. El esquema va en columnas, con la fila de la x ARRIBA
(lo que se pregunta) y la de los datos abajo, y cada magnitud se compara SOLO con la de la x: directa o inversa.
Método del usuario (13-12-2026): x/dato = producto de las otras fracciones leídas de arriba a abajo; a las inversas
se les da la vuelta. Después se despeja la x.
- Nivel 1: las dos directas.
- Nivel 2: una directa y una inversa.
- Nivel 3: las dos inversas, cuatro magnitudes, la x en otra columna y un paso antes o después.
"""
from fractions import Fraction as F
from math import prod

from recetas.proporcionalidad_directa import AMBAR, AZUL, GRIS, VERDE, arr, col, d, nota

MOTOR = None

FICHA = {
    "id": "aritmetica-29",
    "titulo": "Regla de tres compuesta",
    "curso": "2º ESO",
    "bloque": "Aritmética y Números",
    "instruccion": "Resuelve",
}

COLOR = {"D": VERDE, "I": AZUL}
NOMBRE = {"D": "directa", "I": "inversa"}


def M(cab, palabra, tipo, rango=None):
    """Una magnitud: cabecera del esquema, palabra para la nota («más obreros…»), D / I / x y valores para el banco."""
    return {"cab": cab, "pal": palabra, "tipo": tipo, "rango": rango}


def P(texto, mags, unidad, euros=False, pre=None, post=None):
    """texto con {a[i]} (antes), {n[i]} (ahora) y {e} (dato extra). pre = índice de la magnitud que «suma» e.
    post = palabra para la diferencia (antes − x)."""
    return {"texto": texto, "mags": mags, "u": unidad, "eur": euros, "pre": pre, "post": post}


PLANTILLAS = {
    # Nivel 1: directa y directa
    "grifos-litros": P("Tres grifos iguales abiertos durante {a[1]} horas echan {a[2]} litros. ¿Cuántos litros echan {n[0]} grifos en {n[1]} horas?",
                       [M("grifos", "grifos", "D", range(2, 9)), M("horas", "horas", "D", range(2, 9)), M("litros", "litros", "x", range(300, 1300, 60))], "L"),
    "zanja": P("Cuatro obreros hacen {a[2]}~m de zanja en {a[1]} días. ¿Cuántos metros harán {n[0]} obreros en {n[1]} días?",
               [M("obreros", "obreros", "D", range(2, 11)), M("días", "días", "D", range(2, 11)), M("metros", "metros", "x", range(40, 241, 20))], "m"),
    "pienso": P("Para alimentar a {a[0]} vacas durante {a[1]} días se necesitan {a[2]}~kg de pienso. ¿Cuántos kilos hacen falta para {n[0]} vacas durante {n[1]} días?",
                [M("vacas", "vacas", "D", range(5, 31, 5)), M("días", "días", "D", range(2, 13)), M("kg", "kilos", "x", range(120, 721, 60))], "kg"),
    "carteles": P("Dos máquinas iguales imprimen {a[2]} carteles en {a[1]} horas. ¿Cuántos carteles imprimirán {n[0]} máquinas en {n[1]} horas?",
                  [M("máquinas", "máquinas", "D", range(2, 9)), M("horas", "horas", "D", range(2, 9)), M("carteles", "carteles", "x", range(300, 2401, 300))], "carteles"),
    "hotel": P("Un grupo de {a[0]} personas paga {a[2]}~€ por {a[1]} noches de hotel. ¿Cuánto pagarán {n[0]} personas por {n[1]} noches al mismo precio?",
               [M("personas", "personas", "D", range(2, 13)), M("noches", "noches", "D", range(2, 8)), M("€", "euros", "x", range(400, 2001, 100))], "€", euros=True),
    "ciclista-km": P("Un ciclista que pedalea {a[1]} horas al día recorre {a[2]}~km en {a[0]} días. A ese ritmo, ¿cuántos kilómetros recorrerá en {n[0]} días pedaleando {n[1]} horas al día?",
                     [M("días", "días", "D", range(2, 8)), M("h/día", "horas al día", "D", range(2, 7)), M("km", "kilómetros", "x", range(60, 361, 30))], "km"),
    # Nivel 2: una directa y una inversa
    "muro": P("Seis obreros construyen {a[1]}~m de muro en {a[2]} días. ¿Cuántos días tardarán {n[0]} obreros en construir {n[1]}~m?",
              [M("obreros", "obreros", "I", range(2, 13)), M("metros", "metros", "D", range(60, 301, 30)), M("días", "días", "x", range(4, 21))], "días"),
    "depositos": P("Cinco grifos iguales llenan {a[1]} depósitos en {a[2]} horas. ¿Cuánto tardarán {n[0]} grifos en llenar {n[1]} depósitos iguales?",
                   [M("grifos", "grifos", "I", range(2, 9)), M("depósitos", "depósitos", "D", range(1, 7)), M("horas", "horas", "x", range(2, 13))], "h"),
    "pienso-dias": P("Con {a[1]} vacas, {a[0]}~kg de pienso duran {a[2]} días. ¿Cuántos días durarán {n[0]}~kg de pienso con {n[1]} vacas?",
                     [M("kg", "kilos", "D", range(300, 1201, 100)), M("vacas", "vacas", "I", range(5, 31)), M("días", "días", "x", range(4, 21))], "días"),
    "casa": P("Ocho amigos alquilan una casa {a[1]} noches y pagan {a[2]}~€ cada uno. ¿Cuánto pagaría cada uno si fueran {n[0]} amigos durante {n[1]} noches?",
              [M("amigos", "amigos", "I", range(2, 13)), M("noches", "noches", "D", range(2, 8)), M("€ cada uno", "euros cada uno", "x", range(20, 81, 5))], "€", euros=True),
    "piezas": P("Tres máquinas iguales fabrican {a[0]} piezas en {a[1]} horas. ¿Cuántas máquinas harán falta para fabricar {n[0]} piezas en {n[1]} horas?",
                [M("piezas", "piezas", "D", range(300, 1501, 100)), M("horas", "horas", "I", range(2, 11)), M("máquinas", "máquinas", "x", range(2, 9))], "máquinas"),
    "hojas": P("Cuatro impresoras iguales imprimen {a[1]} hojas en {a[2]} horas. ¿Cuántas horas tardarán {n[0]} impresoras en imprimir {n[1]} hojas?",
               [M("impresoras", "impresoras", "I", range(2, 9)), M("hojas", "hojas", "D", range(1000, 4001, 500)), M("horas", "horas", "x", range(2, 11))], "h"),
    # Nivel 3: dos inversas, cuatro magnitudes, la x en medio, un paso más
    "ciclista-dias": P("Pedaleando {a[1]} horas al día a {a[0]}~km/h, un ciclista tarda {a[2]} días en hacer una ruta. ¿Cuántos días tardará a {n[0]}~km/h pedaleando {n[1]} horas al día?",
                       [M("km/h", "velocidad", "I", range(12, 31, 2)), M("h/día", "horas al día", "I", range(2, 8)), M("días", "días", "x", range(3, 16))], "días"),
    "obra": P("Seis obreros que trabajan {a[1]} horas al día tardan {a[2]} días en hacer una obra. ¿Cuántos días tardarán {n[0]} obreros trabajando {n[1]} horas al día?",
              [M("obreros", "obreros", "I", range(2, 13)), M("h/día", "horas al día", "I", range(4, 11)), M("días", "días", "x", range(4, 31))], "días"),
    "zanja4": P("Cinco obreros que trabajan {a[1]} horas al día hacen {a[2]}~m de zanja en {a[3]} días. ¿Cuántos días tardarán {n[0]} obreros trabajando {n[1]} horas al día en hacer {n[2]}~m?",
                [M("obreros", "obreros", "I", range(2, 11)), M("h/día", "horas al día", "I", range(4, 11)), M("metros", "metros", "D", range(100, 501, 50)),
                 M("días", "días", "x", range(3, 16))], "días"),
    "horas-dia": P("Ocho obreros que trabajan {a[1]} horas al día tardan {a[2]} días en acabar una obra. Si se quiere acabar en {n[2]} días con {n[0]} obreros, ¿cuántas horas al día tendrán que trabajar?",
                   [M("obreros", "obreros", "I", range(2, 13)), M("h/día", "horas al día", "x", range(4, 11)), M("días", "días", "I", range(4, 21))], "h al día"),
    "campamento": P("En un campamento, {a[0]} niños gastan {a[2]} litros de agua en {a[1]} días. Llegan {e} niños más. ¿Cuántos litros gastarán entre todos en {n[1]} días?",
                    [M("niños", "niños", "D", range(10, 61, 10)), M("días", "días", "D", range(2, 8)), M("litros", "litros", "x", range(600, 2401, 100))], "L", pre=0),
    "gallinas": P("Un granjero tiene pienso para {a[0]} gallinas durante {a[2]} días, dando {a[1]}~g al día a cada una. Compra {e} gallinas más y les da {n[1]}~g al día. ¿Cuántos días menos le dura el pienso?",
                  [M("gallinas", "gallinas", "I", range(10, 61, 10)), M("g al día", "gramos al día", "I", range(100, 201, 25)), M("días", "días", "x", range(10, 41))], "días menos",
                  pre=0, post="días menos"),
}


def calcula(clave, antes, ahora):
    t = PLANTILLAS[clave]
    ix = next(i for i, m in enumerate(t["mags"]) if m["tipo"] == "x")
    x = F(antes[ix])
    for i, m in enumerate(t["mags"]):
        if m["tipo"] == "D":
            x *= F(ahora[i], antes[i])
        elif m["tipo"] == "I":
            x *= F(antes[i], ahora[i])
    return ix, x


def enunciado(clave, antes, ahora, extra=None):
    t = PLANTILLAS[clave]
    fa = [d(v, t["eur"] and m["tipo"] == "x") for v, m in zip(antes, t["mags"])]
    fn = ["" if v is None else d(v) for v in ahora]
    return t["texto"].format(a=fa, n=fn, e=d(extra) if extra is not None else "")


def esquema(t, antes, ahora):
    mags = t["mags"]
    c = lambda m, s: s if m["tipo"] == "x" else col(COLOR[m["tipo"]], s)
    cab = " & ".join(f"\\text{{\\small {m['cab']}}}" for m in mags)
    fa = " & ".join(c(m, d(v, t["eur"] and m["tipo"] == "x")) for v, m in zip(antes, mags))
    fn = " & ".join("x" if m["tipo"] == "x" else c(m, d(v)) for v, m in zip(ahora, mags))
    tipos = " & ".join("" if m["tipo"] == "x" else col(COLOR[m["tipo"]], f"\\textbf{{\\scriptsize {NOMBRE[m['tipo']]}}}") for m in mags)
    return (r"{\renewcommand{\arraystretch}{1.15}\begin{array}[t]{" + "c" * len(mags) + "}" + cab + r" \\ \hline " + fn + r" \\ " + fa
            + r" \\ " + tipos + r"\end{array}}")


def filas_x(filas):
    """Líneas de la x, con más aire entre ellas porque llevan fracciones."""
    return r"{\renewcommand{\arraystretch}{1.3}$\begin{array}[t]{@{}l@{\quad}l@{}}" + r" \\[7pt] ".join(filas) + r"\end{array}$}"


def solucion(clave, antes, ahora, extra=None):
    t = PLANTILLAS[clave]
    mags, eur = t["mags"], t["eur"]
    ahora = list(ahora)
    partes = []
    if t["pre"] is not None:
        i = t["pre"]
        partes.append(arr([f"{d(antes[i])} + {d(extra)} = {d(ahora[i])}\\,\\text{{{mags[i]['pal']}}} & {nota(AMBAR, 'primero, cuántos hay ahora')}"]))
    ix, x = calcula(clave, antes, ahora)
    partes.append(f"${esquema(t, antes, ahora)}$")
    xp = mags[ix]["pal"]
    motivos = [col(COLOR[m["tipo"]], f"más {m['pal']}, {'más' if m['tipo'] == 'D' else 'menos'} {xp}")
               for m in mags if m["tipo"] != "x"]
    partes.append(r"{\scriptsize " + r"\ \ ·\ \ ".join(motivos) + "}")
    factores, nums, dens = [], [], []
    for i, m in enumerate(mags):
        if m["tipo"] == "x":
            continue
        n_, d_ = (ahora[i], antes[i]) if m["tipo"] == "D" else (antes[i], ahora[i])   # de arriba a abajo; la inversa, al revés
        fr = F(n_, d_)
        factores.append(col(COLOR[m["tipo"]], f"\\dfrac{{{d(n_)}}}{{{d(d_)}}}"))
        nums.append(fr.numerator)
        dens.append(fr.denominator)
    base = d(antes[ix], eur)
    hay_inv = any(m["tipo"] == "I" for m in mags)
    filas = [f"\\dfrac{{x}}{{{base}}} = " + " \\cdot ".join(factores) + " & "
             + nota(AZUL if hay_inv else GRIS, "la inversa, al revés" if hay_inv else "de arriba a abajo"),
             f"x = {base} \\cdot " + " \\cdot ".join(factores) + f" & {nota(GRIS, 'despejamos la x')}"]
    den = prod(dens)
    paso = f"x = \\dfrac{{{base} \\cdot " + " \\cdot ".join(d(n) for n in nums) + f"}}{{{' \\cdot '.join(d(dd) for dd in dens)}}}" \
        if den != 1 else f"x = {base} \\cdot " + " \\cdot ".join(d(n) for n in nums)
    u = t["u"]
    if t["post"]:
        filas.append(f"{paso} = {d(x)}\\,\\text{{días}} & {nota(GRIS, 'simplificamos')}")
        dif = F(antes[ix]) - x
        filas.append(f"{d(antes[ix])} - {d(x)} = \\res{{{d(dif)}}}\\,\\text{{{u}}} & {nota(AMBAR, 'antes menos ahora')}")
        res = f"$\\res{{{d(dif)}}}\\,\\text{{{u}}}$"
    else:
        filas.append(f"{paso} = \\res{{{d(x, eur)}}}\\,\\text{{{u}}} & {nota(GRIS, 'simplificamos')}")
        res = f"$\\res{{{d(x, eur)}}}\\,\\text{{{u}}}$"
    partes.append(filas_x(filas))
    cuerpo = r"\par\nobreak\vspace{2pt}".join(partes)
    return enunciado(clave, antes, ahora if t["pre"] is None else [None if i == t["pre"] else v for i, v in enumerate(ahora)], extra), cuerpo, res


EJERCICIOS = {
    # Nivel 1: las dos directas
    1: ("grifos-litros", (3, 4, 600), (5, 6, None)),
    2: ("zanja", (4, 5, 100), (6, 8, None)),
    3: ("pienso", (10, 6, 360), (15, 8, None)),
    4: ("carteles", (2, 3, 1200), (5, 4, None)),
    5: ("hotel", (8, 5, 1600), (12, 3, None)),
    6: ("ciclista-km", (3, 4, 180), (5, 6, None)),
    # Nivel 2: una directa y una inversa
    7: ("muro", (6, 120, 10), (8, 240, None)),
    8: ("depositos", (5, 2, 6), (3, 4, None)),
    9: ("pienso-dias", (600, 12, 10), (900, 15, None)),
    10: ("casa", (8, 5, 40), (10, 6, None)),
    11: ("piezas", (900, 5, 3), (1200, 4, None)),
    12: ("hojas", (4, 2000, 5), (5, 3000, None)),
    # Nivel 3: dos inversas, cuatro magnitudes, la x en medio y un paso más
    13: ("ciclista-dias", (20, 4, 9), (24, 5, None)),
    14: ("obra", (6, 8, 10), (5, 6, None)),
    15: ("zanja4", (5, 8, 200, 6), (4, 10, 300, None)),
    16: ("horas-dia", (8, 6, 15), (9, None, 10)),
    17: ("campamento", (40, 3, 1200), (60, 5, None), 20),
    18: ("gallinas", (30, 150, 20), (40, 125, None), 10),
}
# Los textos con un número fijo («Tres grifos», «Cuatro obreros»…): (índice, valor) para el banco.
FIJOS = {"grifos-litros": (0, 3), "zanja": (0, 4), "carteles": (0, 2), "muro": (0, 6), "depositos": (0, 5), "casa": (0, 8),
         "piezas": (2, 3), "hojas": (0, 4), "obra": (0, 6), "zanja4": (0, 5), "horas-dia": (0, 8)}


# ---------------------------------------------------------------------------
# Recetas para el generador de exámenes
# ---------------------------------------------------------------------------
NIVEL = {1: ["grifos-litros", "zanja", "pienso", "carteles", "hotel", "ciclista-km"],
         2: ["muro", "depositos", "pienso-dias", "casa", "piezas", "hojas"],
         3: ["ciclista-dias", "obra", "zanja4", "horas-dia", "campamento", "gallinas"]}


def crea(r, nivel):
    clave = r.choice(NIVEL[nivel])
    t = PLANTILLAS[clave]
    antes = [r.choice(list(m["rango"])) for m in t["mags"]]
    ahora = [None if m["tipo"] == "x" else r.choice(list(m["rango"])) for m in t["mags"]]
    if clave in FIJOS:
        i, v = FIJOS[clave]
        antes[i] = v
    extra = None
    if t["pre"] is not None:
        extra = r.randrange(5, 31, 5)
        ahora[t["pre"]] = antes[t["pre"]] + extra
    return (clave, tuple(antes), tuple(ahora)) + ((extra,) if extra is not None else ())


RECETAS = [
    {"id": "compuesta-directas", "nivel": 1, "ejemplos": [1, 2, 3, 4, 5, 6],
     "descripcion": "Regla de tres compuesta con las dos magnitudes directas", "crear": lambda r: crea(r, 1)},
    {"id": "compuesta-directa-inversa", "nivel": 2, "ejemplos": [7, 8, 9, 10, 11, 12],
     "descripcion": "Regla de tres compuesta con una directa y una inversa", "crear": lambda r: crea(r, 2)},
    {"id": "compuesta-avanzada", "nivel": 3, "ejemplos": [13, 14, 15, 16, 17, 18],
     "descripcion": "Regla de tres compuesta: dos inversas, cuatro magnitudes, la x en medio o un paso más", "crear": lambda r: crea(r, 3)},
]


def valido(receta, item, lineas=None, resultado=None):
    clave, antes, ahora = item[:3]
    t = PLANTILLAS[clave]
    try:
        ix, x = calcula(clave, antes, ahora)
        if any(a == n for a, n, m in zip(antes, ahora, t["mags"]) if m["tipo"] != "x"):
            return False
        if t["eur"]:
            d(x, True)
            return x > 0 and (x * 100).denominator == 1
        if t["post"]:
            return x.denominator == 1 and 0 < x < antes[ix]
        return x.denominator == 1 and x > 1 and x != antes[ix]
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
