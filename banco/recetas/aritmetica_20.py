"""Ejercicios de la ficha aritmetica-20 · Problemas de proporcionalidad, directa e inversa mezcladas (1º y 2º ESO).

- clasifica: ¿directa, inversa o ninguna? (situaciones escritas, con la razón).
- tabla: ¿directa, inversa o ninguna? Primero el cociente (abajo : arriba); si no sale igual, el producto.
- problema: regla de tres directa o inversa. Lo primero es decidir cuál es (nota verde: directa; azul: inversa).
  Directa: se multiplica en cruz. Inversa: se multiplica la misma fila. Los dos que se multiplican, en azul; el que
  divide, en verde. La x puede ir a la derecha (buscar="abajo") o a la izquierda ("arriba"). Algunos llevan un
  paso antes (pasar unidades, los que quedan) o después (lo que sobra, horas y minutos).
"""
from fractions import Fraction as F

from recetas.aritmetica_17 import arr, col, d, nota

MOTOR = None

FICHA = {
    "id": "aritmetica-20",
    "titulo": "Problemas de proporcionalidad",
    "curso": "1º/2º ESO",
    "bloque": "Aritmética y Números",
    "instruccion": "Resuelve",
}

AZUL, VERDE, ROJO, GRIS, AMBAR = "mpnBlue", "mpnGreen", "mpnRed", "mpnMuted", "mpnAmberText"
EUROS = {"€"}
COLOR_TIPO = {"Directa": VERDE, "Inversa": AZUL, "Ninguna": ROJO}

# ── Nivel 1: situaciones ──
SITUACIONES = {
    "velocidad": ("La velocidad de un coche y el tiempo que tarda en hacer el mismo viaje.", "más velocidad, menos tiempo", "Inversa"),
    "kilos": ("Los kilos de fruta que compras y lo que pagas.", "más kilos, más euros", "Directa"),
    "edad": ("Tu edad y tu altura.", "creces, pero no en la misma proporción", "Ninguna"),
    "grifos": ("Los grifos abiertos y el tiempo que tarda en llenarse una piscina.", "más grifos, menos tiempo", "Inversa"),
    "entradas": ("Las entradas de cine que compras y lo que pagas.", "más entradas, más euros", "Directa"),
    "amigos": ("Los amigos que pagan un regalo y lo que paga cada uno.", "más amigos, menos paga cada uno", "Inversa"),
    "zapatos": ("Tu número de zapato y tu nota de matemáticas.", "una no depende de la otra", "Ninguna"),
    "gasolina": ("Los litros de gasolina y los kilómetros que recorre un coche.", "más litros, más kilómetros", "Directa"),
}


def tipo_tex(tipo):
    return col(COLOR_TIPO[tipo], f"\\textbf{{{tipo}}}")


def sol_clasifica(s):
    _, razon, tipo = SITUACIONES[s]
    return arr([f"\\text{{{razon}}} \\ \\longrightarrow\\ {tipo_tex(tipo)} &"]), f"\\textbf{{{tipo}}}"


# ── Nivel 1: tablas ──
def tabla(nombres, xs, ys):
    fila = lambda nombre, vs: f"\\text{{{nombre}}} & " + " & ".join(d(v) for v in vs)
    return (r"{\renewcommand{\arraystretch}{1.25}$\begin{array}{|l|" + "c|" * len(xs) + r"}\hline "
            + fila(nombres[0], xs) + r" \\ \hline " + fila(nombres[1], ys) + r" \\ \hline\end{array}$}")


def clase_tabla(xs, ys):
    coc = [F(y, x) for x, y in zip(xs, ys)]
    pro = [F(x) * y for x, y in zip(xs, ys)]
    if len(set(coc)) == 1:
        return "Directa", coc[0]
    if len(set(pro)) == 1:
        return "Inversa", pro[0]
    return "Ninguna", None


def q_tex(q):
    """Cociente con coma; si no acaba, dos decimales y puntos suspensivos (3,33...)."""
    try:
        return d(q)
    except ValueError:
        return d(F(int(q * 100), 100)) + r"\ldots"


def sol_tabla(nombres, xs, ys):
    tipo, k = clase_tabla(xs, ys)
    coc = [F(y, x) for x, y in zip(xs, ys)]
    filas = [r",\ ".join(f"{d(y)} : {d(x)} = " + col(VERDE if tipo == "Directa" else ROJO, q_tex(q)) for x, y, q in zip(xs, ys, coc))
             + f" & {nota(VERDE if tipo == 'Directa' else ROJO, 'cociente igual' if tipo == 'Directa' else 'cociente distinto')}"]
    if tipo != "Directa":
        pro = [F(x) * y for x, y in zip(xs, ys)]
        filas.append(r",\ ".join(f"{d(x)} \\cdot {d(y)} = " + col(AZUL if tipo == "Inversa" else ROJO, d(p)) for x, y, p in zip(xs, ys, pro))
                     + f" & {nota(AZUL if tipo == 'Inversa' else ROJO, 'producto igual' if tipo == 'Inversa' else 'producto distinto')}")
    if k is None:
        filas.append(f"{tipo_tex(tipo)} &")
        return arr(filas), f"\\textbf{{{tipo}}}"
    filas.append(f"{tipo_tex(tipo)},\\ k = \\res{{{d(k)}}} &")
    return arr(filas), f"\\textbf{{{tipo}}},\\ k = \\res{{{d(k)}}}"


# ── Niveles 2 y 3: problemas ──
def T(texto, ua, ub, nota_, tipo, gen, buscar="abajo", pre=None, post=None, entero=False):
    return {"texto": texto, "ua": ua, "ub": ub, "nota": nota_, "tipo": tipo, "gen": gen, "buscar": buscar,
            "pre": pre, "post": post, "entero": entero}


def pre_horas(a, b, c):
    return [f"{d(c)}\\,\\text{{h}} = {d(c)} \\cdot 60 = {d(c * 60)}\\,\\text{{min}} & {nota(AMBAR, 'primero, todo en minutos')}"], c * 60


def pre_quitan(a, b, c):
    return [f"{a} - {c} = {a - c}\\,\\text{{pintores}} & {nota(AMBAR, 'primero, los que quedan')}"], a - c


def post_sobra(x, tiene=20):
    return ([f"\\text{{le sobra:}}\\ {tiene} - {d(x, True)} = \\res{{{d(tiene - x, True)}}}\\,\\text{{€}} & {nota(AMBAR, 'lo que tiene menos lo que gasta')}"],
            f"\\res{{{d(tiene - x, True)}}}\\,\\text{{€}}")


def post_hmin(x):
    h, resto = divmod(x, 1)
    m = resto * 60
    assert m.denominator == 1
    return ([f"{d(resto)}\\,\\text{{h}} = {d(resto)} \\cdot 60 = {d(m)}\\,\\text{{min}} & {nota(AMBAR, 'los decimales de hora, a minutos')}",
             f"\\res{{{int(h)}}}\\,\\text{{h}}\\ \\res{{{int(m)}}}\\,\\text{{min}} &"],
            f"\\res{{{int(h)}}}\\,\\text{{h}}\\ \\res{{{int(m)}}}\\,\\text{{min}}")


ri = lambda r, a, b, s=1: r.randrange(a, b, s)
PLANTILLAS = {
    # Nivel 2: mezcladas sencillas
    "naranjas": T("Por {a}~kg de naranjas se pagan {b}~€. ¿Cuánto se paga por {c}~kg?", "kg", "€", "más kilos, más euros", "directa",
                  lambda r: (ri(r, 2, 7), ri(r, 2, 7) * F(r.choice([1, 2, 3, 6, 8]), 5) * 5, ri(r, 2, 11))),
    "obreros": T("Seis obreros tardan {b} días en hacer una obra. ¿Cuánto tardarían {c} obreros?", "obreros", "días",
                 "más obreros, menos días", "inversa", lambda r: (6, ri(r, 2, 21), ri(r, 2, 13))),
    "grifos": T("Con {a} grifos, una piscina se llena en {b} horas. ¿Cuánto tarda en llenarse con {c} grifos?", "grifos", "h",
                "más grifos, menos horas", "inversa", lambda r: (ri(r, 2, 7), ri(r, 2, 13), ri(r, 2, 9))),
    "coche": T("Un coche recorre {b}~km con {a} litros de gasolina. ¿Cuántos kilómetros recorre con {c} litros?", "L", "km",
               "más litros, más kilómetros", "directa", lambda r: (ri(r, 5, 31), F(ri(r, 12, 21)) * 0 + 0, ri(r, 5, 41))),
    "azucar": T("La receta de un bizcocho para {a} personas lleva {b}~g de azúcar. ¿Cuánto azúcar hace falta para {c} personas?",
                "personas", "g", "más personas, más azúcar", "directa", lambda r: (ri(r, 2, 9), ri(r, 100, 401, 50), ri(r, 2, 13))),
    "autobus": T("A {a}~km/h, un autobús tarda {b} horas en llegar a la playa. ¿Cuánto tardaría a {c}~km/h?", "km/h", "h",
                 "menos velocidad, más horas", "inversa", lambda r: (ri(r, 50, 121, 10), ri(r, 2, 7), ri(r, 50, 121, 10))),
    # Nivel 3: mezcladas con un paso más
    "mapa": T("En un mapa, {a}~cm son {b}~km. Dos ciudades están a {c}~cm en el mapa. ¿A qué distancia real están?", "cm", "km",
              "más cm, más km", "directa", lambda r: (ri(r, 1, 5), 0, ri(r, 2, 13))),
    "pintores": T("Ocho pintores tardan {b} días en pintar un hotel. Si se ponen malos {c} pintores, ¿cuántos días tardan los demás?",
                  "pintores", "días", "menos pintores, más días", "inversa", lambda r: (8, ri(r, 3, 16), ri(r, 1, 5)), pre=pre_quitan, entero=True),
    "cuadernos": T("Luis tiene 20~€. Si {a} cuadernos cuestan {b}~€, ¿cuánto le sobra después de comprar {c} cuadernos?", "cuadernos", "€",
                   "más cuadernos, más euros", "directa", lambda r: (ri(r, 2, 6), 0, ri(r, 2, 13)), post=post_sobra),
    "grifos-x": T("Tres grifos llenan un depósito en {b} horas. ¿Cuántos grifos hacen falta para llenarlo en {c} horas?", "grifos", "h",
                  "menos horas, más grifos", "inversa", lambda r: (3, ri(r, 4, 13), ri(r, 2, 12)), buscar="arriba", entero=True),
    "botellas": T("Una máquina llena {b} botellas en {a} minutos. ¿Cuántas botellas llena en {c} horas?", "min", "botellas",
                  "más min, más botellas", "directa", lambda r: (ri(r, 2, 11), 0, ri(r, 1, 4)), pre=pre_horas, entero=True),
    "camion": T("Un camión a {a}~km/h tarda {b} horas en un viaje. ¿Cuánto tarda a {c}~km/h? Da el resultado en horas y minutos.",
                "km/h", "h", "más velocidad, menos horas", "inversa", lambda r: (ri(r, 50, 101, 10), ri(r, 2, 7), ri(r, 60, 121, 10)), post=post_hmin),
}


def nuevo(r, p):
    """Datos nuevos para la plantilla p (los que van a 0 se calculan con un valor unitario redondo)."""
    a, b, c = PLANTILLAS[p]["gen"](r)
    if p == "coche":
        b = a * r.randrange(12, 21)
    elif p == "mapa":
        b = a * r.choice([5, 10, 15, 20, 25])
    elif p == "cuadernos":
        b = a * r.choice([F(1), F(3, 2), F(6, 5), F(5, 4), F(2)])
    elif p == "botellas":
        b = a * r.choice([10, 15, 20, 25, 30])
    elif p == "naranjas":
        b = a * r.choice([F(6, 5), F(8, 5), F(3, 2), F(2), F(9, 5)])
    return (p, a, b, c)


def calcula(p, a, b, c):
    t = PLANTILLAS[p]
    c2 = t["pre"](a, b, c)[1] if t["pre"] else c
    if t["tipo"] == "inversa":
        return F(a) * b / c2
    return F(c2) * b / a if t["buscar"] == "abajo" else F(c2) * a / b


def pinta(v, u, color):
    return f"{col(color, d(v, u in EUROS))}\\,\\text{{{u}}}"


def solucion_p(p, a, b, c):
    t = PLANTILLAS[p]
    ua, ub, tipo = t["ua"], t["ub"], t["tipo"]
    pre, c2 = t["pre"](a, b, c) if t["pre"] else ([], c)
    x = calcula(p, a, b, c)
    if tipo == "inversa":
        ca, cb, cc, mult, div, n_ = AZUL, AZUL, VERDE, (a, b), c2, "misma fila y se divide"
    elif t["buscar"] == "abajo":
        ca, cb, cc, mult, div, n_ = VERDE, AZUL, AZUL, (c2, b), a, "en cruz y se divide"
    else:
        ca, cb, cc, mult, div, n_ = AZUL, VERDE, AZUL, (c2, a), b, "en cruz y se divide"
    if t["buscar"] == "abajo":
        filas_e = [(pinta(a, ua, ca), pinta(b, ub, cb)), (pinta(c2, ua, cc), "x")]
        ux = ub
    else:
        filas_e = [(pinta(a, ua, ca), pinta(b, ub, cb)), ("x", pinta(c2, ub, cc))]
        ux = ua
    esquema = r"\begin{array}[t]{@{}r@{\ \ \longrightarrow\ \ }l@{}}" + r" \\ ".join(f"{i} & {j}" for i, j in filas_e) + r"\end{array}"
    filas = list(pre)
    filas.append(f"{esquema} & {nota(VERDE if tipo == 'directa' else AZUL, t['nota'] + ': ' + tipo)}")
    eur = lambda v, u: d(v, u in EUROS)
    um = (ua, ub) if tipo == "inversa" else ((ua if t["buscar"] == "abajo" else ub), (ub if t["buscar"] == "abajo" else ua))
    frac = (f"\\dfrac{{{col(AZUL, eur(mult[0], um[0]))} \\cdot {col(AZUL, eur(mult[1], um[1]))}}}"
            f"{{{col(VERDE, d(div))}}} = \\dfrac{{{d(F(mult[0]) * mult[1], ux in EUROS)}}}{{{d(div)}}}")
    xs = d(x, ux in EUROS)
    if t["post"]:
        filas.append(f"x = {frac} = {xs}\\,\\text{{{ux}}} & {nota(GRIS, n_)}")
        mas, final = t["post"](x)
        filas += mas
    else:
        filas.append(f"x = {frac} = \\res{{{xs}}}\\,\\text{{{ux}}} & {nota(GRIS, n_)}")
        final = f"\\res{{{xs}}}\\,\\text{{{ux}}}"
    return arr(filas), f"${final}$"


def enunciado_p(p, a, b, c):
    t = PLANTILLAS[p]
    return t["texto"].format(a=d(a), b=d(b, t["ub"] in EUROS), c=d(c))


def solucion(tipo, *dato):
    if tipo == "clasifica":
        sol, res = sol_clasifica(dato[0])
        return SITUACIONES[dato[0]][0], sol, f"${res}$"
    if tipo == "tabla":
        sol, res = sol_tabla(*dato)
        return tabla(*dato), sol, f"${res}$"
    sol, res = solucion_p(*dato)
    return enunciado_p(*dato), sol, res


EJERCICIOS = {
    # Nivel 1: ¿directa, inversa o ninguna?
    1: ("clasifica", "velocidad"),
    2: ("clasifica", "kilos"),
    3: ("clasifica", "edad"),
    4: ("tabla", ("Cajas", "Botellas"), (2, 3, 5), (12, 18, 30)),
    5: ("tabla", ("Obreros", "Días"), (2, 3, 6), (15, 10, 5)),
    6: ("tabla", ("Horas", "Kilómetros"), (1, 2, 4), (50, 90, 160)),
    # Nivel 2: mezcladas sencillas
    7: ("problema", "naranjas", 5, 8, 3),
    8: ("problema", "obreros", 6, 10, 4),
    9: ("problema", "grifos", 4, 9, 6),
    10: ("problema", "coche", 12, 180, 20),
    11: ("problema", "azucar", 4, 300, 6),
    12: ("problema", "autobus", 80, 3, 60),
    # Nivel 3: mezcladas con un paso más
    13: ("problema", "mapa", 3, 45, 8),
    14: ("problema", "pintores", 8, 9, 2),
    15: ("problema", "cuadernos", 4, 6, 10),
    16: ("problema", "grifos-x", 3, 8, 6),
    17: ("problema", "botellas", 4, 30, 2),
    18: ("problema", "camion", 60, 5, 80),
}


# ---------------------------------------------------------------------------
# Recetas para el generador de exámenes
# ---------------------------------------------------------------------------
TABLAS = [("Cajas", "Botellas"), ("Horas", "Kilómetros"), ("Kilos", "Precio (€)"), ("Entradas", "Precio (€)")]


def nivel1(r):
    if r.random() < 0.4:
        return ("clasifica", r.choice(list(SITUACIONES)))
    clase = r.choice(["Directa", "Inversa", "Ninguna"])
    if clase == "Inversa":
        k = r.choice([12, 24, 30, 36, 60])
        xs = tuple(sorted(r.sample([n for n in range(1, 13) if k % n == 0], 3)))
        ys = tuple(k // x for x in xs)
    else:
        k = r.randrange(2, 13)
        xs = tuple(sorted(r.sample(range(1, 11), 3)))
        ys = [x * k for x in xs]
        if clase == "Ninguna":
            ys[2] += r.choice([-2, -1, 1, 2]) * xs[2] // max(1, xs[2] // 2) or 1
        ys = tuple(ys)
    nombres = [("Obreros", "Días"), ("Grifos", "Horas"), ("Amigos", "Euros cada uno")] if clase == "Inversa" else TABLAS
    return ("tabla", r.choice(nombres), xs, ys)


NIVEL = {2: ["naranjas", "obreros", "grifos", "coche", "azucar", "autobus"],
         3: ["mapa", "pintores", "cuadernos", "grifos-x", "botellas", "camion"]}
RECETAS = [
    {"id": "directa-inversa-o-ninguna", "nivel": 1, "ejemplos": [1, 2, 3, 4, 5, 6],
     "descripcion": "¿Directa, inversa o ninguna? Situaciones y tablas", "crear": nivel1},
    {"id": "problemas-mezclados", "nivel": 2, "ejemplos": [7, 8, 9, 10, 11, 12],
     "descripcion": "Problemas de regla de tres directa o inversa", "crear": lambda r: ("problema",) + nuevo(r, r.choice(NIVEL[2]))},
    {"id": "problemas-mezclados-un-paso-mas", "nivel": 3, "ejemplos": [13, 14, 15, 16, 17, 18],
     "descripcion": "Problemas de directa o inversa con un paso más", "crear": lambda r: ("problema",) + nuevo(r, r.choice(NIVEL[3]))},
]


def valido(receta, item, lineas=None, resultado=None):
    if item[0] == "clasifica":
        return True
    if item[0] == "tabla":
        _, _, xs, ys = item
        return len(set(xs)) == 3 and all(y > 0 for y in ys)
    _, p, a, b, c = item
    t = PLANTILLAS[p]
    try:
        if t["pre"] is pre_quitan and c >= a - 1:
            return False
        x = calcula(p, a, b, c)
        solucion(*item)
    except (ValueError, AssertionError, ZeroDivisionError):
        return False
    if c == a or x <= 1:
        return False
    if t["entero"]:
        return x.denominator == 1
    if t["post"] is post_sobra:
        return x < 20
    if t["post"] is post_hmin:   # se pasa a horas y minutos: basta con que los minutos salgan enteros
        return x.denominator != 1
    if t["ub"] in ("h", "días"):
        return (2 * x).denominator == 1
    return True


def ejercicio(receta, item):
    if not valido(receta, item):
        return None
    e, sol, res = solucion(*item)
    return {"enunciado": e, "solucion": sol, "resumen": res}


FICHA_APROBADA = EJERCICIOS
