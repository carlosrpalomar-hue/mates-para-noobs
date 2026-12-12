"""Ejercicios de la ficha ecuaciones-24 · Ecuaciones de primer grado con denominadores (1º ESO).

Adaptación a 1º de la ficha Nº 15 (ecuaciones-02), después de la 103 (sin paréntesis) y la 104 (con paréntesis).
Pasos nuevos, antes de los de la 104:
  1. común denominador: el m.c.m. de los denominadores; cada término se escribe sobre el m.c.m.,
     con el número por el que se multiplica en verde (m.c.m. : denominador), sin saltarse este paso;
  2. quitamos los denominadores: queda una ecuación como las de la 104 (con paréntesis si el numerador
     tiene varios términos y un menos delante cambia todos los signos).
Después, el motor de recetas/ecuaciones_21.py: quitar paréntesis, transponer, reducir y despejar.
La comprobación se hace en la ecuación del enunciado, con sus fracciones.
"""
from fractions import Fraction as F
from math import lcm

from recetas.aritmetica_17 import col, d
from recetas.ecuaciones_21 import GRIS, N, P, X, lado_tex, nota, t_tex
from recetas.ecuaciones_21 import solucion as _solucion
from recetas.ecuaciones_21 import valor as _valor

MOTOR = None

FICHA = {
    "id": "ecuaciones-24",
    "titulo": "Ecuaciones de primer grado con denominadores",
    "curso": "1º ESO",
    "bloque": "Ecuaciones y Sistemas",
    "instruccion": "Resuelve",
}

VERDE = "mpnGreen"


def Q(k, den, *terms):
    """Fracción k·(terms)/den; k lleva el signo (−1: un menos delante) y, si no es ±1, multiplica al paréntesis."""
    return ("q", k, tuple(terms), den)


EJERCICIOS = {
    # Nivel 1: una fracción
    1: ((Q(1, 3, X(1)),), (N(4),)),
    2: ((Q(1, 2, X(1)), N(3)), (N(7),)),
    3: ((Q(1, 2, X(1), N(3)),), (N(5),)),
    4: ((Q(1, 3, X(2), N(-1)),), (N(3),)),
    5: ((Q(1, 4, X(1)), N(-1)), (N(2),)),
    6: ((Q(1, 4, X(3), N(2)), N(-1)), (N(4),)),
    # Nivel 2: dos o tres fracciones, x en los dos lados
    7: ((Q(1, 2, X(1)), Q(1, 3, X(1))), (N(5),)),
    8: ((Q(1, 2, X(1)),), (Q(1, 4, X(1)), N(3))),
    9: ((X(1), Q(-1, 3, X(1))), (N(4),)),
    10: ((Q(1, 2, X(1), N(1)), Q(1, 3, X(1), N(-2))), (N(4),)),
    11: ((Q(1, 3, X(1), N(2)),), (Q(1, 2, X(1), N(-1)),)),
    12: ((Q(1, 2, X(1)), Q(1, 3, X(1)), Q(1, 6, X(1))), (N(4),)),
    # Nivel 3: un menos delante de la fracción, paréntesis en el numerador y tres denominadores
    13: ((Q(1, 3, X(2), N(1)), Q(-1, 2, X(1), N(-2))), (N(2),)),
    14: ((Q(1, 4, X(3), N(-1)), N(-1)), (Q(1, 2, X(1), N(2)),)),
    15: ((Q(1, 3, X(1)), Q(-1, 6, X(1), N(4))), (N(1),)),
    16: ((Q(1, 4, X(1), N(-3)), Q(-1, 2, X(1), N(1))), (N(1),)),
    17: ((Q(2, 3, X(1), N(1)), Q(-1, 2, X(1))), (N(1),)),
    18: ((Q(1, 2, X(1), N(1)), Q(-1, 3, X(1), N(-2))), (Q(1, 4, X(1)), N(1))),
}


# ---------------------------------------------------------------------------
# Escribir
# ---------------------------------------------------------------------------
def _num(k, terms):
    """Numerador sin el signo de k: 'x + 3', '2x', '2(x + 1)'."""
    s = lado_tex(terms)
    if abs(k) == 1:
        return s
    return f"{d(abs(k))}({s})"


def _signo(neg, primero, cuerpo):
    if primero:
        return ("-" if neg else "") + cuerpo
    return (" - " if neg else " + ") + cuerpo


def term_tex(t, primero):
    if t[0] == "q":
        k, terms, den = t[1], t[2], t[3]
        return _signo(k < 0, primero, f"\\dfrac{{{_num(k, terms)}}}{{{den}}}")
    return t_tex(t, primero)


def lado2_tex(lado):
    return "".join(term_tex(t, i == 0) for i, t in enumerate(lado)) if lado else "0"


def eq2_tex(izq, der):
    return f"{lado2_tex(izq)} = {lado2_tex(der)}"


def _sobre(t, m, primero):
    """El término escrito sobre el m.c.m., con el número por el que se multiplica en verde."""
    if t[0] == "q":
        k, terms, den = t[1], t[2], t[3]
        f = m // den
        num = _num(k, terms)
        if f != 1:
            if len(terms) == 1 and abs(k) == 1 and terms[0][0] == "x" and abs(terms[0][1]) == 1:
                num = col(VERDE, d(f)) + num                       # 3x: el 3 en verde
            elif len(terms) == 1 or abs(k) != 1:
                num = f"{col(VERDE, d(f))} \\cdot {num}"
            else:
                num = f"{col(VERDE, d(f))}({num})"
        return _signo(k < 0, primero, f"\\dfrac{{{num}}}{{{m}}}")
    v = t[1]
    if t[0] == "x" and abs(v) == 1:
        return _signo(v < 0, primero, f"\\dfrac{{{col(VERDE, d(m))}x}}{{{m}}}")
    cuerpo = ("" if abs(v) == 1 else d(abs(v))) + "x" if t[0] == "x" else d(abs(v))
    return _signo(v < 0, primero, f"\\dfrac{{{col(VERDE, d(m))} \\cdot {cuerpo}}}{{{m}}}")


def _sin_den(t, m):
    """El término multiplicado por el m.c.m. (ya sin denominador), como términos del motor de la 104."""
    if t[0] == "q":
        k, terms, den = t[1], t[2], t[3]
        c = k * (m // den)
        if len(terms) == 1 or c == 1:          # sin paréntesis si no hace falta
            return [(u[0], c * u[1]) for u in terms]
        return [P(c, *terms)]
    if t[0] == "p":                          # un paréntesis sin fracción (lo usan los problemas de la Nº 114)
        return [P(t[1] * m, *t[2])]
    return [(t[0], t[1] * m)]


# ---------------------------------------------------------------------------
# Calcular
# ---------------------------------------------------------------------------
def valor(lado, x):
    s = F(0)
    for t in lado:
        if t[0] == "q":
            s += F(t[1]) * _valor(t[2], x) / t[3]
        else:
            s += _valor((t,), x)
    return s


def resolver(izq, der):
    """x, m.c.m. y la ecuación sin denominadores."""
    dens = [t[3] for t in izq + der if t[0] == "q"]
    m = lcm(*dens)
    izq2 = tuple(u for t in izq for u in _sin_den(t, m))
    der2 = tuple(u for t in der for u in _sin_den(t, m))
    a = (valor(izq, 1) - valor(der, 1)) - (valor(izq, 0) - valor(der, 0))
    if a == 0:
        raise ValueError("sin x")
    x = -(valor(izq, 0) - valor(der, 0)) / a
    for x0 in (0, 1, 7):
        assert valor(izq2, x0) - valor(der2, x0) == m * (valor(izq, x0) - valor(der, x0))
    return x, m, izq2, der2


def _sust(lado, x):
    xs = f"({d(x)})" if x < 0 else d(x)

    def sx(t, primero):
        v = t[1]
        cuerpo = (xs if abs(v) == 1 else f"{d(abs(v))} \\cdot {xs}") if t[0] == "x" else d(abs(v))
        if primero:
            return ("-" if v < 0 else "") + cuerpo
        return (" - " if v < 0 else " + ") + cuerpo

    out = []
    for i, t in enumerate(lado):
        if t[0] == "q":
            k, terms, den = t[1], t[2], t[3]
            dentro = "".join(sx(u, j == 0) for j, u in enumerate(terms))
            if len(terms) == 1 and terms[0][0] == "x" and terms[0][1] == 1:
                dentro = d(x)
            num = dentro if abs(k) == 1 else f"{d(abs(k))}({dentro})"
            out.append(_signo(k < 0, i == 0, f"\\dfrac{{{num}}}{{{den}}}"))
        else:
            out.append(sx(t, i == 0))
    return "".join(out)


def fr(v):
    """Un número como entero o como fracción (nunca decimal)."""
    v = F(v)
    if v.denominator == 1:
        return d(v)
    return ("-" if v < 0 else "") + f"\\dfrac{{{abs(v.numerator)}}}{{{v.denominator}}}"


def solucion(izq, der):
    x, m, izq2, der2 = resolver(izq, der)
    # un número sin fracción cuenta con denominador 1 (como en la Nº 110)
    dens = list(dict.fromkeys(t[3] if t[0] == "q" else 1 for t in izq + der))
    txt_mcm = f"m.c.m.$({', '.join(map(str, dens))}) = {m}$"
    filas = [
        (eq2_tex(izq, der), ""),
        ("".join(_sobre(t, m, i == 0) for i, t in enumerate(izq)) + " = "
         + "".join(_sobre(t, m, i == 0) for i, t in enumerate(der)),
         nota(VERDE, txt_mcm)),
    ]
    _, sol, res = _solucion(izq2, der2)
    sol = (sol.replace("transponemos: cambia de lado, cambia de signo", "transponemos: cambia el signo")
              .replace("reducimos términos semejantes", "reducimos")
              .replace("quitamos los paréntesis", "quitamos paréntesis")
              .replace("quitamos el paréntesis", "quitamos paréntesis")
              .replace(", con su signo", " con su signo")
              .replace("despejamos: el ", "el ")
              .replace("despejamos: cambiamos el signo a los dos lados", "cambiamos los signos"))
    cab = r"{@{}l@{\quad}l@{}}"
    i = sol.index(cab) + len(cab)
    primera = lado_tex(izq2) + " = " + lado_tex(der2) + " & "
    if not sol[i:].startswith(primera):   # sin denominadores ya queda x = …: el motor la puso como resultado
        primera = sol[i:sol.index(" & ", i) + 3]
        assert primera.startswith(r"x = \res{"), primera
    previas = "".join(f"{f} & {n_} \\\\[{e}pt] " for (f, n_), e in zip(filas, (5, 2)))
    sol = sol[:i] + previas + primera + nota(VERDE, "quitamos los denominadores") + sol[i + len(primera):]
    # La comprobación, en la ecuación del enunciado (con sus fracciones)
    j = sol.index(r"\par\nobreak{\footnotesize\textit{Comprobación:}")
    comp = f"{_sust(izq, x)} = {fr(valor(izq, x))}"
    if any(t[0] != "n" for t in der):
        comp += f"$\\par\\hspace*{{4.6em}}${_sust(der, x)} = {fr(valor(der, x))}"
    sol = sol[:j] + r"\par\nobreak{\footnotesize\textit{Comprobación:} $" + comp + r"$}"
    sol = sol.replace(r"\arraystretch}{1.35}", r"\arraystretch}{1.3}")
    return f"${eq2_tex(izq, der)}$", sol, res


# ---------------------------------------------------------------------------
# Recetas para el generador de exámenes
# ---------------------------------------------------------------------------
def _ri(r, a, b, sin0=True):
    while True:
        v = r.randint(a, b)
        if not (sin0 and v == 0):
            return v


def _cierra(izq, der, x):
    """Añade a la derecha el número entero que hace que la solución sea x (si sale entero)."""
    dd = valor(izq, x) - valor(der, x)
    if dd.denominator != 1:
        return None
    if dd == 0:
        return izq, der
    return izq, der + (N(int(dd)),)


def _q(r, dens, signo=1, k=1):
    den = r.choice(dens)
    terms = (X(r.choice([1, 1, 2, 3])),) + ((N(_ri(r, -6, 6)),) if r.random() < 0.7 else ())
    return Q(signo * k, den, *terms)


def _hasta(r, crear):
    while True:
        e = crear()
        if e:
            return e


def nivel1(r):
    def crear():
        x = _ri(r, 1, 12)
        izq = (_q(r, [2, 3, 4, 5]),)
        if r.random() < 0.4:
            izq += (N(_ri(r, -6, 6)),)
        return _cierra(izq, (), x)
    return _hasta(r, crear)


def nivel2(r):
    def crear():
        x = _ri(r, 1, 12)
        forma = r.choice(["dos", "lados", "entero"])
        if forma == "dos":
            izq, der = (_q(r, [2, 3, 4]), _q(r, [2, 3, 6])), ()
        elif forma == "lados":
            izq, der = (_q(r, [2, 3]),), (_q(r, [2, 4, 6]),)
        else:
            izq, der = (X(1), Q(-1, r.choice([2, 3, 4]), X(1))), ()
        return _cierra(izq, der, x)
    return _hasta(r, crear)


def nivel3(r):
    def crear():
        x = _ri(r, -8, 10)
        izq = (_q(r, [2, 3, 4], k=r.choice([1, 1, 2])), _q(r, [2, 3, 6], signo=-1))
        der = (_q(r, [2, 4, 6]),) if r.random() < 0.4 else ()
        return _cierra(izq, der, x)
    return _hasta(r, crear)


RECETAS = [
    {"id": "ecuaciones-una-fraccion", "nivel": 1, "ejemplos": [1, 2, 3, 4, 5, 6],
     "descripcion": "Ecuaciones con una fracción", "crear": nivel1},
    {"id": "ecuaciones-varias-fracciones", "nivel": 2, "ejemplos": [7, 8, 9, 10, 11, 12],
     "descripcion": "Ecuaciones con dos o tres fracciones y la x en los dos lados", "crear": nivel2},
    {"id": "ecuaciones-menos-delante-fraccion", "nivel": 3, "ejemplos": [13, 14, 15, 16, 17, 18],
     "descripcion": "Ecuaciones con un menos delante de la fracción y paréntesis en el numerador", "crear": nivel3},
]


def valido(receta, item, lineas=None, resultado=None):
    try:
        x, m, izq2, der2 = resolver(*item)
    except (ValueError, ZeroDivisionError):
        return False
    if x.denominator != 1 or m > 12:
        return False
    return all(abs(t[1]) <= 60 for lado in (izq2, der2) for t in lado if t[0] == "n")


def ejercicio(receta, item):
    if not valido(receta, item):
        return None
    e, sol, res = solucion(*item)
    return {"enunciado": e, "solucion": sol, "resumen": res}


FICHA_APROBADA = EJERCICIOS
