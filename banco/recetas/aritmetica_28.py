"""Ejercicios de la ficha aritmetica-28 · Potencias y raíces: propiedades (2º ESO).

Tema nuevo sin vídeo. Lo nuevo respecto a las fichas de 1º (Nº 93-96): las fracciones.
- Nivel 1 «calcula»: potencias de fracciones (con su signo) y raíces cuadradas de fracciones.
- Nivel 2 «una»: propiedades con fracciones, con el motor de la Nº 94 generalizado a bases fraccionarias.
- Nivel 3 «misma-base»: primero se escriben las bases como potencias del mismo número (4 = 2², 4/9 = (2/3)²)
  y después se aplican las propiedades.
"""
from dataclasses import dataclass
from fractions import Fraction as F

from recetas.aritmetica_08 import num

MOTOR = None

FICHA = {
    "id": "aritmetica-28",
    "titulo": "Potencias y raíces: propiedades",
    "curso": "2º ESO",
    "bloque": "Aritmética y Números",
    "instruccion": "Calcula y expresa como una sola potencia",
}

PASO = ["mpnBlue", "mpnGreen", "mpnAmberText", "mpnRed"]


@dataclass(frozen=True)
class P:
    b: F
    e: int
    c: str = ""


@dataclass(frozen=True)
class S:
    items: tuple


@dataclass(frozen=True)
class G:
    x: object
    e: int = 1
    k: str = "("


def M(*partes):
    items, op = [], None
    for p in partes:
        if isinstance(p, str):
            op = p
        else:
            items.append((op, p))
    return S(tuple(items))


def Pf(a, b=1, e=1):
    """Potencia de base a/b."""
    return P(F(a, b), e)


# ── Texto LaTeX ──
def val(x, d=r"\dfrac"):
    """Un número (entero o fracción) con su signo."""
    x = F(x)
    s = "-" if x < 0 else ""
    x = abs(x)
    return s + (num(x.numerator) if x.denominator == 1 else f"{d}{{{num(x.numerator)}}}{{{num(x.denominator)}}}")


def base(b):
    b = F(b)
    if b.denominator == 1 and b > 0:
        return str(b.numerator)
    return rf"\left({val(b)}\right)"


def tex(n):
    if isinstance(n, P):
        s = base(n.b) + (f"^{{{n.e}}}" if n.e != 1 else "")
        return f"{{\\color{{{n.c}}}{s}}}" if n.c else s
    if isinstance(n, S):
        return "".join(("" if op is None else (r" \cdot " if op == "·" else " : ")) + tex(x) for op, x in n.items)
    if isinstance(n, G):
        a, b = (r"\left(", r"\right)") if n.k == "(" else (r"\left[", r"\right]")
        return a + tex(n.x) + b + (f"^{{{n.e}}}" if n.e != 1 else "")
    raise TypeError(n)


def limpia(n, color=False):
    if isinstance(n, P):
        return P(n.b, n.e, n.c if color else "")
    if isinstance(n, S):
        items = [(op, limpia(x, color)) for op, x in n.items]
        return items[0][1] if len(items) == 1 else S(tuple(items))
    if isinstance(n, G):
        x = limpia(n.x, color)
        if isinstance(x, P) and n.e == 1:
            return x
        return G(x, n.e, n.k)


def paso(n, c):
    """Un paso: (nodo nuevo, nota) o None si ya es una sola potencia."""
    if isinstance(n, P):
        return None
    if isinstance(n, G):
        if isinstance(n.x, P):
            return P(n.x.b, n.x.e * n.e, c), "se multiplican los exponentes"
        r = paso(n.x, c)
        return G(r[0], n.e, n.k), r[1]
    if isinstance(n, S):
        for i, (op, x) in enumerate(n.items):
            if not isinstance(x, P):
                r = paso(x, c)
                items = list(n.items)
                items[i] = (op, r[0])
                return S(tuple(items)), r[1]
        (_, a), (op, b) = n.items[0], n.items[1]
        if a.b == b.b:
            if op == "·":
                nuevo, nota = P(a.b, a.e + b.e, c), "se suman los exponentes"
            else:
                assert a.e > b.e
                nuevo, nota = P(a.b, a.e - b.e, c), "se restan los exponentes"
        elif a.e == b.e:
            if op == "·":
                nuevo, nota = P(a.b * b.b, a.e, c), "mismo exponente: se multiplican las bases"
            else:
                nuevo, nota = P(a.b / b.b, a.e, c), "mismo exponente: se dividen las bases"
            assert nuevo.b not in (0, 1, -1)
        else:
            raise AssertionError("no se puede juntar en una potencia")
        return S(((None, nuevo),) + n.items[2:]), nota
    raise TypeError(n)


def resolver(n):
    lineas, k = [], 0
    while True:
        r = paso(n, PASO[k % 4])
        if r is None:
            return lineas, n
        nuevo, nota = r
        lineas.append((tex(limpia(nuevo, True)), nota, PASO[k % 4]))
        n = limpia(nuevo)
        k += 1


# ── Nivel 3: escribir las bases como potencias del mismo número ──
def exponente_de(b, base_comun):
    """k tal que base_comun^k = b (k ≥ 1), o None."""
    for k in range(1, 8):
        if F(base_comun) ** k == F(b):
            return k
    return None


def reescribe(n, bc, c):
    """Cambia cada potencia cuya base es bc^k (k > 1) por (bc^k)^e."""
    if isinstance(n, P):
        k = exponente_de(n.b, bc)
        assert k, f"{n.b} no es potencia de {bc}"
        if k == 1:
            return n, []
        return G(P(F(bc), k, c), n.e), [n.b]
    if isinstance(n, S):
        out, cambios = [], []
        for op, x in n.items:
            y, ch = reescribe(x, bc, c)
            out.append((op, y))
            cambios += ch
        return S(tuple(out)), cambios
    if isinstance(n, G):
        y, ch = reescribe(n.x, bc, c)
        return G(y, n.e, n.k), ch


def nota(c, t):
    return f"{{\\scriptstyle\\color{{{c}}}\\text{{{t}}}}}"


def arr(filas):
    return r"{\renewcommand{\arraystretch}{1.45}$\begin{array}[t]{@{}l@{\quad}l@{}}" + r" \\ ".join(filas) + r"\end{array}$}"


def cadena(enun, primeras, lineas, final):
    """Enunciado arriba y cada paso debajo empezando por «=»; el último, destacado."""
    filas = [enun + " &"] + primeras
    for k, (t, nt, c) in enumerate(lineas):
        if k == len(lineas) - 1:
            t = f"\\res{{{tex(P(final.b, final.e))}}}"
        filas.append(f"= {t} & {nota(c, nt)}")
    return arr(filas)


# ── Soluciones ──
def sol_potencia(b, e):
    b = F(b)
    enun = tex(P(b, e))
    v = b ** e
    signo = "" if b > 0 else ("exponente par: positivo" if e % 2 == 0 else "exponente impar: negativo")
    if e == 0:
        return enun, arr([f"{enun} = \\res{{1}} & {nota('mpnMuted', 'todo número elevado a 0 es 1')}"]), "$\\res{1}$"
    s = "-" if v < 0 else ""
    a, d = abs(b.numerator), b.denominator
    filas = [f"{enun} = {s}\\dfrac{{{a}^{{{e}}}}}{{{d}^{{{e}}}}} & {nota('mpnBlue', 'se elevan el numerador y el denominador')}",
             f"= \\res{{{val(v)}}} & {nota('mpnGreen', signo) if signo else ''}"]
    return enun, arr(filas), f"$\\res{{{val(v)}}}$"


def sol_raiz(x):
    x = F(x)
    r = F(int(round(x.numerator ** 0.5)), int(round(x.denominator ** 0.5)))
    assert r * r == x
    enun = rf"\sqrt{{{val(x)}}}"
    filas = [rf"{enun} = \dfrac{{\sqrt{{{x.numerator}}}}}{{\sqrt{{{x.denominator}}}}} & {nota('mpnBlue', 'raíz del numerador y del denominador')}",
             rf"= \res{{{val(r)}}} & {nota('mpnGreen', f'porque $({val(r, chr(92) + "tfrac")})^2 = {val(x, chr(92) + "tfrac")}$')}"]
    return enun, arr(filas), f"$\\res{{{val(r)}}}$"


def sol_una(n):
    lineas, final = resolver(n)
    enun = tex(n)
    if len(lineas) == 1:
        t, nt, c = lineas[0]
        sol = arr([f"{enun} = \\res{{{tex(P(final.b, final.e))}}} & {nota(c, nt)}"])
    else:
        sol = cadena(enun, [], lineas, final)
    return enun, sol, f"$\\res{{{tex(P(final.b, final.e))}}}$"


def sol_misma_base(n, bc):
    bc = F(bc)
    nuevo, cambios = reescribe(n, bc, "mpnMuted")
    enun = tex(n)
    vistos = []
    for x in cambios:
        if x not in vistos:
            vistos.append(x)
    escr = ", ".join(f"${val(x, chr(92) + 'tfrac')} = {tex(P(bc, exponente_de(x, bc)))}$" for x in vistos)
    primeras = [f"= {tex(nuevo)} & {nota('mpnMuted', 'escribimos ' + escr)}"]
    lineas, final = resolver(limpia(nuevo))
    return enun, cadena(enun, primeras, lineas, final), f"$\\res{{{tex(P(final.b, final.e))}}}$"


def solucion(tipo, *datos):
    return {"potencia": sol_potencia, "raiz": sol_raiz, "una": sol_una, "misma-base": sol_misma_base}[tipo](*datos)


# ── Los 18 ejercicios ──
EJERCICIOS = {
    # Nivel 1: potencias y raíces de fracciones
    1: ("potencia", F(2, 3), 3),
    2: ("potencia", F(3, 2), 4),
    3: ("potencia", F(-1, 2), 4),
    4: ("potencia", F(-2, 5), 3),
    5: ("raiz", F(9, 25)),
    6: ("raiz", F(49, 100)),
    # Nivel 2: propiedades con fracciones
    7: ("una", M(Pf(2, 3, 4), "·", Pf(2, 3, 3))),
    8: ("una", M(Pf(5, 4, 7), ":", Pf(5, 4, 5))),
    9: ("una", G(Pf(3, 2, 2), 3)),
    10: ("una", M(Pf(2, 5, 3), "·", Pf(5, 3, 3))),
    11: ("una", M(Pf(-3, 4, 5), ":", Pf(-3, 4, 2))),
    12: ("una", M(G(Pf(4, 5, 3), 2), "·", Pf(4, 5, 4), ":", Pf(4, 5, 7))),
    # Nivel 3: bases como potencias del mismo número
    13: ("misma-base", M(Pf(4, 1, 3), "·", Pf(2, 1, 5)), 2),
    14: ("misma-base", M(Pf(9, 1, 4), ":", Pf(27, 1, 2)), 3),
    15: ("misma-base", M(Pf(8, 1, 2), "·", Pf(4, 1, 3), ":", Pf(2, 1, 7)), 2),
    16: ("misma-base", M(Pf(-8, 1, 2), "·", Pf(-2, 1, 3)), -2),
    17: ("misma-base", M(Pf(4, 9, 3), "·", Pf(2, 3, 2)), F(2, 3)),
    18: ("misma-base", G(M(Pf(25, 4, 2), ":", Pf(5, 2, 3)), 2, "["), F(5, 2)),
}


# ---------------------------------------------------------------------------
# Recetas para el generador de exámenes
# ---------------------------------------------------------------------------
def _fr(r, maxi=5, signo=True):
    while True:
        a, b = r.randint(1, maxi), r.randint(2, maxi)
        x = F(a, b)
        if x.denominator != 1 and x.numerator != 1 or (x.numerator == 1 and x.denominator > 1):
            return -x if signo and r.random() < 0.4 else x


def nivel1(r):
    if r.random() < 0.3:
        return ("raiz", F(r.randint(1, 10), r.randint(2, 10)) ** 2)
    return ("potencia", _fr(r, 7), r.randint(2, 4))


def nivel2(r):
    b = _fr(r, 5)
    e = [r.randint(2, 6) for _ in range(3)]
    c = _fr(r, 6, signo=False)
    return ("una", r.choice([
        M(P(b, e[0]), "·", P(b, e[1])),
        M(P(b, e[0] + e[1]), ":", P(b, e[1])),
        G(P(b, e[0]), e[1]),
        M(P(b, e[0]), "·", P(c, e[0])),
        M(P(b, e[0]), ":", P(c, e[0])),
        M(G(P(b, e[0]), 2), "·", P(b, e[1]), ":", P(b, e[2])),
    ]))


BASES3 = [F(2), F(3), F(5), F(-2), F(-3), F(2, 3), F(3, 2), F(1, 2), F(2, 5), F(3, 4), F(-1, 2)]


def nivel3(r):
    bc = r.choice(BASES3)
    k1, k2 = r.randint(2, 3), r.randint(1, 2)
    e1, e2, e3 = r.randint(2, 4), r.randint(2, 6), r.randint(1, 5)
    x, y = P(bc ** k1, e1), P(bc ** k2, e2)
    return ("misma-base", r.choice([
        M(x, "·", y),
        M(x, ":", y),
        M(x, "·", y, ":", P(bc, e3)),
        G(M(x, ":", P(bc, e3)), 2, "["),
    ]), bc)


RECETAS = [
    {"id": "potencias-y-raices-de-fracciones", "nivel": 1, "ejemplos": [1, 2, 3, 4, 5, 6],
     "descripcion": "Potencias y raíces cuadradas de fracciones", "crear": nivel1},
    {"id": "propiedades-con-fracciones", "nivel": 2, "ejemplos": [7, 8, 9, 10, 11, 12],
     "descripcion": "Propiedades de las potencias con fracciones", "crear": nivel2},
    {"id": "bases-como-potencias", "nivel": 3, "ejemplos": [13, 14, 15, 16, 17, 18],
     "descripcion": "Escribir las bases como potencias del mismo número y aplicar las propiedades", "crear": nivel3},
]


def valido(receta, item, lineas=None, resultado=None):
    tipo = item[0]
    try:
        if tipo == "potencia":
            b, e = item[1], item[2]
            v = F(b) ** e
            return b not in (0, 1, -1) and 1 <= e <= 4 and v.denominator <= 625 and abs(v.numerator) <= 625
        if tipo == "raiz":
            sol_raiz(item[1])
            return F(item[1]).denominator != 1 and item[1] != 1
        if tipo == "una":
            lineas, final = resolver(item[1])
        else:
            nuevo, cambios = reescribe(item[1], F(item[2]), "")
            if not cambios:
                return False
            lineas, final = resolver(limpia(nuevo))
        return 1 < final.e <= 20 and len(lineas) >= 1 and abs(final.b.numerator) < 30 and final.b.denominator < 30
    except (AssertionError, ZeroDivisionError, ValueError, TypeError):
        return False


def ejercicio(receta, item):
    if not valido(receta, item):
        return None
    enunciado, sol, resumen = solucion(*item)
    return {"enunciado": f"${enunciado}$", "solucion": sol, "resumen": resumen}


FICHA_APROBADA = EJERCICIOS
