"""Ejercicios de la ficha aritmetica-16 · Potencias de base negativa y propiedades (1º ESO).

- calcula: (−2)⁴ multiplicando paso a paso con la regla de los signos; exponente par → positivo, impar → negativo.
- opuesto: −2⁴ es −(2·2·2·2): el signo no está elevado.
- prop: cadenas de propiedades con base negativa (motor de aritmetica_14) y al final el valor con su signo.
"""
from recetas.aritmetica_08 import num
from recetas.aritmetica_14 import G, M, P, resolver, tex

MOTOR = None

FICHA = {
    "id": "aritmetica-16",
    "titulo": "Potencias de base negativa y propiedades",
    "curso": "1º ESO",
    "bloque": "Aritmética y Números",
    "instruccion": "Calcula",
}

PASO = ["mpnBlue", "mpnGreen", "mpnAmberText", "mpnRed"]


def n_(x):
    """Número con signo; los negativos entre paréntesis cuando van en medio de una multiplicación."""
    return f"\\left({num(x) if x >= 0 else '-' + num(-x)}\\right)" if x < 0 else num(x)


def v(x):
    return num(x) if x >= 0 else "-" + num(-x)


def nota(c, t):
    return f"{{\\scriptstyle\\color{{{c}}}\\text{{{t}}}}}"


def signo(b, e):
    if b > 0:
        return ""
    return "exponente par: positivo" if e % 2 == 0 else "exponente impar: negativo"


def arr(filas):
    return r"{\renewcommand{\arraystretch}{1.3}$\begin{array}[t]{@{}l@{\quad}l@{}}" + r" \\ ".join(filas) + r"\end{array}$}"


def sol_calcula(b, e):
    enun = tex(P(b, e))
    val = b ** e
    if abs(b) in (1, 10):   # sin multiplicar: el signo y, para el 10, un 1 con sus ceros
        extra = "" if abs(b) == 1 else f", un 1 y {e} ceros"
        return enun, arr([f"{enun} = \\res{{{v(val)}}} & {nota('mpnMuted', signo(b, e) + extra)}"]), val
    filas = [f"{enun} = " + r" \cdot ".join([n_(b)] * e) + " &"]
    acc = b
    for k in range(1, e):
        acc *= b
        resto = e - k - 1
        c = PASO[(k - 1) % 4]
        cuerpo = (f"\\res{{{v(acc)}}}" if not resto else f"{{\\color{{{c}}}{n_(acc)}}}" + r" \cdot " + r" \cdot ".join([n_(b)] * resto))
        filas.append(f"= {cuerpo} & " + (nota(c, "menos por menos, más" if acc > 0 else "más por menos, menos") if resto
                                          else nota("mpnMuted", signo(b, e))))
    return enun, arr(filas), val


def sol_opuesto(b, e):
    enun = f"-{b}^{{{e}}}"
    val = -(b ** e)
    filas = [f"{enun} = -\\left(" + r" \cdot ".join([str(b)] * e) + r"\right) & " + nota("mpnBlue", "solo se eleva el " + str(b)),
             f"= \\res{{{v(val)}}} &"]
    return enun, arr(filas), val


def sol_prop(n):
    lineas, final = resolver(n)
    enun = tex(n)
    filas = [enun + " &"]
    for t, nt, c in lineas:   # notas cortas: las propiedades ya se vieron en la ficha 94
        corta = nt.replace("potencia de potencia: ", "").replace("misma base: ", "").replace("mismo exponente: ", "")
        filas.append(f"= {t} & {nota(c, corta)}")
    val = final.b ** final.e
    filas.append(f"= \\res{{{v(val)}}} & {nota('mpnMuted', signo(final.b, final.e))}")
    return enun, arr(filas), val, final


def solucion(tipo, dato):
    if tipo == "calcula":
        enun, sol, val = sol_calcula(*dato)
    elif tipo == "opuesto":
        enun, sol, val = sol_opuesto(*dato)
    elif tipo == "prop":
        enun, sol, val, final = sol_prop(dato)
    else:
        raise ValueError(tipo)
    return f"${enun}$", sol, f"$\\res{{{v(val)}}}$"


EJERCICIOS = {
    # Nivel 1: el signo de las potencias de base negativa
    1: ("calcula", (-2, 4)),
    2: ("calcula", (-3, 3)),
    3: ("calcula", (-5, 2)),
    4: ("calcula", (-2, 5)),
    5: ("calcula", (-1, 7)),
    6: ("calcula", (-10, 4)),
    # Nivel 2: signo fuera del paréntesis y una propiedad con base negativa
    7: ("opuesto", (2, 4)),
    8: ("opuesto", (3, 3)),
    9: ("prop", M(P(-3, 5), ":", P(-3, 2))),
    10: ("prop", M(P(-2, 3), "·", P(-2, 4))),
    11: ("prop", M(P(-5, 2), "·", P(-5, 1))),
    12: ("prop", G(P(-2, 2), 3, "[")),
    # Nivel 3: paréntesis y corchetes con base negativa
    13: ("prop", M(G(P(-2, 3), 2, "["), "·", P(-2, 4), ":", P(-2, 7))),
    14: ("prop", G(M(P(-3, 6), ":", P(-3, 4)), 3, "[")),
    15: ("prop", M(G(M(P(-2, 5), "·", P(-5, 5)), 1, "["), ":", P(10, 3))),
    16: ("prop", M(G(P(-4, 3), 2, "["), ":", P(-4, 5))),
    17: ("prop", G(M(P(-1, 5), "·", P(-1, 8)), 3, "[")),
    18: ("prop", M(G(M(P(-2, 4), "·", P(-2, 2)), 2, "["), ":", P(-2, 9))),
}


# ---------------------------------------------------------------------------
# Recetas para el generador de exámenes
# ---------------------------------------------------------------------------
def nivel2(r):
    b = -r.randrange(2, 7)
    e = [r.randrange(1, 5) for _ in range(2)]
    return r.choice([
        ("opuesto", (-b, r.randrange(2, 5))),
        ("prop", M(P(b, e[0] + e[1]), ":", P(b, e[1]))),
        ("prop", M(P(b, e[0]), "·", P(b, e[1]))),
        ("prop", G(P(b, e[0]), e[1] + 1, "[")),
    ])


def nivel3(r):
    b = -r.choice([2, 3])
    a, c, d = r.randrange(2, 4), r.randrange(2, 4), r.randrange(1, 4)
    return ("prop", r.choice([
        M(G(P(b, a), c, "["), "·", P(b, d), ":", P(b, r.randrange(a * c + d - 4, a * c + d))),
        G(M(P(b, a + d), ":", P(b, d)), c, "["),
        M(G(M(P(-2, a), "·", P(-5, a)), 1, "["), ":", P(10, r.randrange(1, a))),
        M(G(M(P(b, a), "·", P(b, d)), 2, "["), ":", G(P(b, a), 2, "[")),
    ]))


RECETAS = [
    {"id": "signo-base-negativa", "nivel": 1, "ejemplos": [1, 2, 3, 4, 5, 6], "descripcion": "Potencias de base negativa",
     "crear": lambda r: ("calcula", (-r.randrange(1, 11), r.randrange(2, 7)))},
    {"id": "signo-fuera-y-una-propiedad", "nivel": 2, "ejemplos": [7, 8, 9, 10, 11, 12],
     "descripcion": "Signo fuera del paréntesis y una propiedad con base negativa", "crear": nivel2},
    {"id": "corchetes-base-negativa", "nivel": 3, "ejemplos": [13, 14, 15, 16, 17, 18],
     "descripcion": "Paréntesis y corchetes con base negativa", "crear": nivel3},
]


def valido(receta, item, lineas=None, resultado=None):
    tipo, dato = item
    try:
        if tipo == "calcula":
            b, e = dato
            return abs(b) in (1, 10) or abs(b ** e) <= 5000
        if tipo == "opuesto":
            return dato[0] ** dato[1] <= 5000
        _, final = resolver(dato)
        return 1 <= final.e and abs(final.b ** final.e) <= 100000
    except AssertionError:
        return False


def ejercicio(receta, item):
    if not valido(receta, item):
        return None
    enunciado, sol, resumen = solucion(*item)
    return {"enunciado": enunciado, "solucion": sol, "resumen": resumen}


FICHA_APROBADA = EJERCICIOS
