"""Ejercicios de la ficha ecuaciones-21 · Ecuaciones de primer grado sin paréntesis ni denominadores (1º ESO).

Una ecuación es (izquierda, derecha); cada lado, una tupla de términos:
  ("x", a)  → a·x        ("n", b) → el número b        ("p", k, lado) → k·( lado )
Pasos de la solución:
  (quitar el paréntesis, si hay: no sale en esta ficha, sí en el motor);
  1. transponer: x a la izquierda y números a la derecha: lo que cambia de lado cambia de signo (en rojo);
  2. reducir términos semejantes;
  3. despejar: el número que multiplica a x pasa dividiendo (en azul).
Al final, la comprobación.
"""
from fractions import Fraction as F

from recetas.aritmetica_17 import col, d
from recetas.aritmetica_17 import nota as _nota

MOTOR = None

FICHA = {
    "id": "ecuaciones-21",
    "titulo": "Ecuaciones de primer grado",
    "curso": "1º ESO",
    "bloque": "Ecuaciones y Sistemas",
    "instruccion": "Resuelve",
}

ROJO, AZUL, GRIS = "mpnRed", "mpnBlue", "mpnMuted"


def nota(c, t):
    return _nota(c, t)


def X(a):
    return ("x", a)


def N(b):
    return ("n", b)


def P(k, *terms):
    return ("p", k, tuple(terms))


# ── escribir términos ──
def t_tex(t, primero, color=None):
    """Un término con su signo delante (sin signo + si es el primero)."""
    if t[0] == "p":
        k, dentro = t[1], t[2]
        s = lado_tex(dentro)
        cuerpo = (f"{d(abs(k))}" if abs(k) != 1 else "") + f"({s})"
        neg = k < 0
    else:
        v = t[1]
        neg = v < 0
        if t[0] == "x":
            cuerpo = ("" if abs(v) == 1 else d(abs(v))) + "x"
        else:
            cuerpo = d(abs(v))
    if color:
        if primero:
            return col(color, ("-" if neg else "") + cuerpo)
        return f" \\mathbin{{\\color{{{color}}}{'-' if neg else '+'}}} {col(color, cuerpo)}"
    if primero:
        return ("-" if neg else "") + cuerpo
    return (" - " if neg else " + ") + cuerpo


def lado_tex(lado, colores=None):
    if not lado:
        return "0"
    colores = colores or [None] * len(lado)
    return "".join(t_tex(t, i == 0, c) for i, (t, c) in enumerate(zip(lado, colores)))


def eq_tex(izq, der, ci=None, cd=None):
    return f"{lado_tex(izq, ci)} = {lado_tex(der, cd)}"


# ── calcular ──
def expandir(lado):
    out = []
    for t in lado:
        if t[0] == "p":
            out += [(u[0], t[1] * u[1]) for u in t[2]]
        else:
            out.append(t)
    return out


def valor(lado, x):
    s = F(0)
    for t in lado:
        if t[0] == "x":
            s += t[1] * x
        elif t[0] == "n":
            s += t[1]
        else:
            s += t[1] * valor(t[2], x)
    return s


def resolver(izq, der):
    ei, ed = expandir(izq), expandir(der)
    a = sum(t[1] for t in ei if t[0] == "x") - sum(t[1] for t in ed if t[0] == "x")
    b = sum(t[1] for t in ed if t[0] == "n") - sum(t[1] for t in ei if t[0] == "n")
    if a == 0:
        raise ValueError("sin x")
    return F(b, a), a, b


def sustituye(lado, x):
    """El lado con la x cambiada por su valor, para la comprobación."""
    xs = f"({d(x)})" if x < 0 else d(x)
    partes = []
    for i, t in enumerate(lado):
        if t[0] == "p":
            k = t[1]
            dentro = "".join(_sust_t(u, j == 0, d(x) if (j == 0 and u[1] == 1) else xs) for j, u in enumerate(t[2]))
            c = (d(abs(k)) if abs(k) != 1 else "") + f"({dentro})"
            c = ("-" if k < 0 else "") + c if i == 0 else (" - " if k < 0 else " + ") + c
            partes.append(c)
        else:
            partes.append(_sust_t(t, i == 0, xs))
    return "".join(partes)


def _sust_t(t, primero, xs):
    v = t[1]
    if t[0] == "x":
        cuerpo = xs if abs(v) == 1 else f"{d(abs(v))} \\cdot {xs}"
    else:
        cuerpo = d(abs(v))
    if primero:
        return ("-" if v < 0 else "") + cuerpo
    return (" - " if v < 0 else " + ") + cuerpo


def solucion(izq, der):
    x, a, b = resolver(izq, der)
    filas = []
    tiene_p = any(t[0] == "p" for t in izq + der)
    filas.append((eq_tex(izq, der), ""))
    ei, ed = list(expandir(izq)), list(expandir(der))
    if tiene_p:
        filas.append((eq_tex(ei, ed), nota(GRIS, "quitamos los paréntesis" if sum(t[0] == "p" for t in izq + der) > 1 else "quitamos el paréntesis")))
    # x a la izquierda, números a la derecha
    nuevo_i = [t for t in ei if t[0] == "x"] + [("x", -t[1]) for t in ed if t[0] == "x"]
    ci = [None] * sum(1 for t in ei if t[0] == "x") + [ROJO] * sum(1 for t in ed if t[0] == "x")
    nuevo_d = [t for t in ed if t[0] == "n"] + [("n", -t[1]) for t in ei if t[0] == "n"]
    cd = [None] * sum(1 for t in ed if t[0] == "n") + [ROJO] * sum(1 for t in ei if t[0] == "n")
    movido = any(c == ROJO for c in ci + cd)
    if movido:
        filas.append((eq_tex(nuevo_i, nuevo_d, ci, cd), nota(ROJO, "transponemos: cambia de lado, cambia de signo")))
    if len(nuevo_i) > 1 or len(nuevo_d) > 1 or not nuevo_d:
        filas.append((eq_tex([("x", a)], [("n", b)]), nota(GRIS, "reducimos términos semejantes")))
    if a != 1:
        if a == -1:
            filas.append((f"x = {d(-b)}", nota(AZUL, "despejamos: cambiamos el signo a los dos lados")))
        elif a < 0:
            filas.append((f"x = \\dfrac{{{d(b)}}}{{{col(AZUL, d(a))}}}",
                          nota(AZUL, f"despejamos: el ${d(a)}$ pasa dividiendo, con su signo")))
        else:
            filas.append((f"x = \\dfrac{{{d(b)}}}{{{col(AZUL, d(a))}}}",
                          nota(AZUL, f"despejamos: el {d(a)} pasa dividiendo")))
    if filas[-1][0] == f"x = {d(x)}":
        filas[-1] = (rf"x = \res{{{d(x)}}}", filas[-1][1])   # la x ya está sola: no se repite el último paso
        cuerpo = r" \\ ".join(f"{f} & {n}" for f, n in filas)
    else:
        cuerpo = r" \\ ".join(f"{f} & {n}" for f, n in filas)
        cuerpo += rf" \\[2pt] x = \res{{{d(x)}}} & "
    comp = f"{sustituye(izq, x)} = {d(valor(izq, x))}"
    if any(t[0] != "n" for t in der):
        comp += f"; \\quad {sustituye(der, x)} = {d(valor(der, x))}"
    sol = (r"{\renewcommand{\arraystretch}{1.35}$\begin{array}[t]{@{}l@{\quad}l@{}}" + cuerpo + r"\end{array}$}"
           + r"\par\nobreak{\footnotesize\textit{Comprobación:} $" + comp + r"$}")
    return f"${eq_tex(izq, der)}$", sol, f"$x = \\res{{{d(x)}}}$"


EJERCICIOS = {
    # Nivel 1: muy sencillas
    1: ((X(1), N(7)), (N(15),)),
    2: ((X(1), N(-6)), (N(9),)),
    3: ((X(4),), (N(28),)),
    4: ((X(3), N(5)), (N(20),)),
    5: ((X(2), N(-7)), (N(9),)),
    6: ((X(5), N(4)), (N(29),)),
    # Nivel 2: más términos y más que transponer
    7: ((X(5), N(-4)), (X(3), N(6))),
    8: ((X(3), N(7), X(2)), (N(22),)),
    9: ((X(8), N(-3)), (X(5), N(9))),
    10: ((X(6), N(-3), X(1)), (X(2), N(12))),
    11: ((X(4), N(9), X(-1)), (X(1), N(21))),
    12: ((X(9), N(2), X(-3)), (X(2), N(18))),
    # Nivel 3: negativos (soluciones negativas o despejar un número negativo)
    13: ((X(-2),), (N(4),)),
    14: ((N(7), X(-1)), (N(10),)),
    15: ((X(1), N(9)), (N(4),)),
    16: ((X(2), N(11)), (N(5),)),
    17: ((X(3), N(4)), (X(7), N(-8))),
    18: ((X(5), N(6)), (X(8), N(18))),
}


# ---------------------------------------------------------------------------
# Recetas para el generador de exámenes
# ---------------------------------------------------------------------------
def _ri(r, a, b, sin0=True):
    while True:
        v = r.randint(a, b)
        if not (sin0 and v == 0):
            return v


def nivel1(r):
    """Muy sencillas, con solución positiva: x + b = c, a·x = c, a·x + b = c."""
    x = _ri(r, 1, 12)
    forma = r.choice(["suma", "por", "lineal"])
    if forma == "suma":
        b = _ri(r, -9, 15)
        if x + b <= 0:
            b = abs(b)
        return ((X(1), N(b)), (N(x + b),))
    a = _ri(r, 2, 9)
    if forma == "por":
        return ((X(a),), (N(a * x),))
    b = _ri(r, -9, 15)
    if a * x + b <= 0:
        b = abs(b)
    return ((X(a), N(b)), (N(a * x + b),))


def nivel2(r):
    """Más términos: x en los dos lados y tres términos en un lado; coeficiente final y solución positivos."""
    x = _ri(r, 1, 10)
    a, c, e = _ri(r, 2, 9), _ri(r, -3, 4), _ri(r, 1, 6)
    if a + c - e <= 0:
        return nivel2(r)
    b = _ri(r, -12, 12)
    dd = (a + c - e) * x + b
    if dd == 0 or abs(dd) > 50:
        return nivel2(r)
    if r.random() < 0.5:
        return ((X(a), N(b), X(c)), (X(e), N(dd)))
    return ((X(a + c), N(b)), (X(e), N(dd)))


def nivel3(r):
    """Negativos: -a·x = c, solución negativa, o la x mayor a la derecha (se despeja un número negativo)."""
    forma = r.choice(["menos", "negativa", "derecha"])
    if forma == "menos":
        a, x = _ri(r, 1, 9), _ri(r, -9, 9)
        return ((X(-a),), (N(-a * x),))
    if forma == "negativa":
        x, a = _ri(r, -9, -1), _ri(r, 1, 6)
        b = _ri(r, 1, 15)
        return ((X(a), N(b)), (N(a * x + b),))
    x = _ri(r, -8, 9)
    a = _ri(r, 1, 6)
    c = a + _ri(r, 1, 4)
    b = _ri(r, -12, 12)
    return ((X(a), N(b)), (X(c), N((a - c) * x + b)))


RECETAS = [
    {"id": "ecuaciones-sencillas", "nivel": 1, "ejemplos": [1, 2, 3, 4, 5, 6],
     "descripcion": "Ecuaciones muy sencillas", "crear": nivel1},
    {"id": "ecuaciones-x-dos-lados", "nivel": 2, "ejemplos": [7, 8, 9, 10, 11, 12],
     "descripcion": "Ecuaciones con más términos que transponer", "crear": nivel2},
    {"id": "ecuaciones-con-negativos", "nivel": 3, "ejemplos": [13, 14, 15, 16, 17, 18],
     "descripcion": "Ecuaciones con soluciones negativas o despejando un número negativo", "crear": nivel3},
]


def valido(receta, item, lineas=None, resultado=None):
    try:
        x, a, b = resolver(*item)
    except ValueError:
        return False
    return x.denominator == 1


def ejercicio(receta, item):
    if not valido(receta, item):
        return None
    e, sol, res = solucion(*item)
    return {"enunciado": e, "solucion": sol, "resumen": res}


FICHA_APROBADA = EJERCICIOS
