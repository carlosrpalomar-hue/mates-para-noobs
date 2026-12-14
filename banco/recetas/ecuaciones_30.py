"""Ejercicios de la ficha ecuaciones-30 · Repaso de sistemas lineales y no lineales (4º ESO). Ficha Nº 182.

Mezcla sistemas lineales algo más difíciles que los de la Nº 32 (ecuaciones-19: paréntesis, fracciones y decimales)
con sistemas no lineales como los de la Nº 33 (ecuaciones-20), sin repetir sus ejercicios.
- Lineales: cada ecuación se prepara hasta ax + by = c (· m.c.m. o · 10, paréntesis, ordenamos) y se resuelve
  por el método más cómodo con `resolver` de ecuaciones_28.
- No lineales: una plantilla por tipo (parábola y recta, suma y producto, exponenciales, circunferencia y recta,
  factor común, dos bases, logaritmos, circunferencia y parábola, raíces, logaritmo y exponencial, 1/x y 1/y).
  Cada plantilla se construye al revés: se elige la solución y salen los números del enunciado.
Cada solución empieza con el sistema del enunciado; cada paso lleva su nota en color y la comprobación al final.
`comprueba` sustituye cada solución en las ecuaciones originales (con Fraction) antes de dar el ejercicio por bueno.
"""
import math
import re
from fractions import Fraction as F

from recetas.ecuaciones_28 import AMBAR, AZUL, GRIS, ROJO, VERDE, col, ec, lineal, mon, nota, resolver
from recetas.proporcionalidad_directa import d as _d

MOTOR = None

FICHA = {
    "id": "ecuaciones-30",
    "titulo": "Repaso de sistemas lineales y no lineales",
    "curso": "4º ESO",
    "bloque": "Ecuaciones y Sistemas",
    "instruccion": "Resuelve",
}


def n(v):
    """Número: entero, decimal corto o fracción."""
    v = F(v)
    try:
        return _d(v)
    except ValueError:
        s = "-" if v < 0 else ""
        return rf"{s}\tfrac{{{abs(v.numerator)}}}{{{v.denominator}}}"


def nf(v):
    """Como n, pero con fracción en vez de decimal."""
    v = F(v)
    if v.denominator == 1:
        return str(v.numerator)
    s = "-" if v < 0 else ""
    return rf"{s}\tfrac{{{abs(v.numerator)}}}{{{v.denominator}}}"


def pv(v):
    return n(v) if v >= 0 else f"({n(v)})"


def cases(*eqs):
    return r"\begin{cases} " + r" \\[3pt] ".join(eqs) + r" \end{cases}"


def cases_f(*eqs):
    """Llave con fracciones: más aire entre líneas."""
    return r"\begin{cases} " + r" \\[7pt] ".join(eqs) + r" \end{cases}"


# Un color por paso: la línea y su nota van del mismo color (como en la Nº 134); nada en gris.
COLOR_PASO = [(("deshacemos", "exponentes", "definición"), VERDE),
              (("m.c.m", "· 10", "· 2", "· 4", "· 5", "· 12"), VERDE),
              (("ordenamos", "transponemos", "todo a un lado"), ROJO),
              (("paréntesis", "identidad", "fórmula", "despej", "suma por diferencia"), AZUL),
              (("sustitu", "igualamos", "sumamos", "menos", "reducción", "cambio", "dominio", "neq"), AMBAR),
              (("reducimos", "factor común", "definición", "exponentes", "producto de potencias"), VERDE),
              (("calculamos", "en la", "cada", "x + y =", "u^2"), AZUL)]


def color_de(texto):
    for claves, c in COLOR_PASO:
        if any(k in texto for k in claves):
            return c
    return AZUL


def colorea(filas):
    """La 1.ª fila (el enunciado) va en negro; cada paso, en el color de su nota; las filas sin nota siguen el color
    del paso anterior."""
    out, c = [], None
    for i, f in enumerate(filas):
        f = f.rstrip()
        if f.endswith("&"):
            tex, nt = f[:-1].rstrip(), ""
        else:
            tex, _, nt = f.partition(" & ")
        m = re.search(r"\\text\{(.*)\}\}$", nt.strip())
        if m:
            nt = nota(color_de(m.group(1)), m.group(1))
            if i > 0:
                c = color_de(m.group(1))
        if i > 0 and c and "cases" not in tex:
            tex = f"{{\\color{{{c}}}{tex}}}"
        out.append(f"{tex} & {nt}" if nt.strip() else f"{tex} &")
    return out


def arr(filas):
    filas = colorea(filas)
    out = filas[0]
    for a, b in zip(filas, filas[1:]):
        out += (r" \\[3pt] " if "cases" in a or "dfrac" in a else r" \\[1pt] ") + b
    return r"{\renewcommand{\arraystretch}{1.04}$\begin{array}[t]{@{}l@{\enskip}l@{}}" + out + r"\end{array}$}"


def par(sol):
    return f"({n(sol[0])},\\, {n(sol[1])})"


def res_sols(sols):
    if len(sols) == 1:
        x, y = sols[0]
        return rf"$\res{{x = {n(x)},\; y = {n(y)}}}$"
    return ", ".join(f"$\\res{{{par(s)}}}$" for s in sols[:-1]) + f" y $\\res{{{par(sols[-1])}}}$"


# ---------------------------------------------------------------------------
# Ecuaciones de 2.º grado
# ---------------------------------------------------------------------------
def raiz(q):
    q = F(q)
    if q < 0:
        return None
    a, b = math.isqrt(q.numerator), math.isqrt(q.denominator)
    return F(a, b) if a * a == q.numerator and b * b == q.denominator else None


def poli(A, B, C, v):
    return lineal([(A, f"{v}^2"), (B, v), (C, "")]) + " = 0"


def segundo(A, B, C, v):
    """Filas para resolver Av² + Bv + C = 0 y sus raíces (de mayor a menor). ValueError si no son racionales."""
    A, B, C = F(A), F(B), F(C)
    filas = []
    if C == 0:
        filas.append(f"{v}\\,({lineal([(A, v), (B, '')])}) = 0 & {nota(VERDE, 'factor común')}")
        rs = sorted({F(0), -B / A}, reverse=True)
    elif B == 0:
        q = -C / A
        r = raiz(q)
        if r is None:
            raise ValueError("raíz no exacta")
        filas.append(f"{v}^2 = {n(q)} & {nota(AZUL, 'despejamos')}")
        rs = [r, -r] if r else [F(0)]
        filas.append(f"{v} = \\pm {col(AZUL, n(r))} &")
        return filas, rs
    else:
        D = B * B - 4 * A * C
        s = raiz(D)
        if s is None:
            raise ValueError("discriminante no cuadrado")
        rs = sorted({(-B + s) / (2 * A), (-B - s) / (2 * A)}, reverse=True)
        filas.append(f"{v} = \\dfrac{{{n(-B)} \\pm \\sqrt{{{n(D)}}}}}{{{n(2 * A)}}} = \\dfrac{{{n(-B)} \\pm {n(s)}}}{{{n(2 * A)}}} & {nota(AZUL, 'fórmula')}")
    filas.append(f"{v} = " + " \\ \\text{ o } \\ ".join(col(AZUL, n(r)) for r in rs) + " &")
    return filas, rs


# ---------------------------------------------------------------------------
# Lineales: términos k · (interior) / den
# ---------------------------------------------------------------------------
def I(txt):
    """«x - 2y + 3» → [(1, 'x'), (-2, 'y'), (3, '')]."""
    out = []
    for s, c, v in re.findall(r"([+-]?)\s*(\d*(?:\.\d+)?)\s*([xy]?)", txt.replace(" ", "")):
        if not c and not v:
            continue
        k = F(c) if c else F(1)
        out.append((-k if s == "-" else k, v))
    return out


def T(k, txt, den=1):
    return (F(k), I(txt), den)


def t_tex(t, primero):
    k, ins, den = t
    if den == 1:
        if len(ins) == 1:
            c, v = ins[0]
            return mon(k * c, v, primero)
        if k == 1 and primero:
            return lineal(ins)
        s = "-" if k < 0 else ("" if primero else "+")
        cuerpo = ("" if abs(k) == 1 else n(abs(k))) + f"({lineal(ins)})"
        return f"{s} {cuerpo}".strip() if s else cuerpo
    s = "-" if k < 0 else ("" if primero else "+")
    if len(ins) == 1:
        c, v = ins[0]
        num = mon(abs(k) * c, v, True)
    else:
        num = ("" if abs(k) == 1 else n(abs(k))) + (f"({lineal(ins)})" if abs(k) != 1 else lineal(ins))
    cuerpo = f"\\dfrac{{{num}}}{{{den}}}"
    return f"{s} {cuerpo}".strip() if s else cuerpo


def lado_tex(ts):
    return " ".join(t_tex(t, i == 0) for i, t in enumerate(ts)) if ts else "0"


def e_tex(e):
    return f"{lado_tex(e[0])} = {lado_tex(e[1])}"


def t_coef(t):
    """Coeficientes (cx, cy, c0) del término."""
    k, ins, den = t
    out = {"x": F(0), "y": F(0), "": F(0)}
    for c, v in ins:
        out[v] += k * c / den
    return out["x"], out["y"], out[""]


def estandar(e):
    a = b = c = F(0)
    for s, lado in ((1, e[0]), (-1, e[1])):
        for t in lado:
            cx, cy, c0 = t_coef(t)
            a, b, c = a + s * cx, b + s * cy, c - s * c0
    return a, b, c


def preparar(e, cual):
    """Filas que llevan la ecuación e a ax + by = c, y (a, b, c) enteros."""
    filas = []
    M = 1
    for t in e[0] + e[1]:
        M = math.lcm(M, (t[0] / t[2]).denominator)
    hay_den = any(t[2] > 1 for t in e[0] + e[1])
    if M > 1:
        e = tuple([(t[0] * M / t[2], t[1], 1) for t in lado] for lado in e)
        filas.append(f"{e_tex(e)} & {nota(VERDE, f'{cual} · {M}' + (' (m.c.m.)' if hay_den else ''))}")
    if any(len(t[1]) > 1 and t[0] != 1 for t in e[0] + e[1]) or any(len(t[1]) > 1 and t[0] == 1 and i > 0
                                                                   for lado in e for i, t in enumerate(lado)):
        mon_ = [[(t[0] * c, v) for t in lado for c, v in t[1]] for lado in e]
        filas.append(f"{lineal(mon_[0])} = {lineal(mon_[1])} & {nota(AZUL, f'{cual}: paréntesis')}")
    a, b, c = estandar(e)
    if a < 0 and b <= 0:
        a, b, c = -a, -b, -c
    assert all(F(v).denominator == 1 for v in (a, b, c))
    g = math.gcd(math.gcd(int(a), int(b)), int(c))
    if g > 1:
        a, b, c = a / g, b / g, c / g
    fin = ec(a, b, c)
    prev = filas[-1].split(" & ")[0] if filas else e_tex(e)
    if prev != fin:
        filas.append(f"{fin} & {nota(ROJO, f'{cual}: ordenamos' + (f' y : {g}' if g > 1 else ''))}")
    return filas, (int(a), int(b), int(c))


def val_lado(lado, x, y):
    tot = F(0)
    for t in lado:
        cx, cy, c0 = t_coef(t)
        tot += cx * x + cy * y + c0
    return tot


def sol_lineal(e1, e2):
    hay_f = any(t[2] > 1 for e in (e1, e2) for lado in e for t in lado)
    enun = (cases_f if hay_f else cases)(e_tex(e1), e_tex(e2))
    filas = [enun + " &"]
    std = []
    for e, cual in ((e1, "1.ª"), (e2, "2.ª")):
        f, s = preparar(e, cual)
        filas += f
        std.append(s)
    filas.append(cases(ec(*std[0]), ec(*std[1])) + " &")
    sol, x, y = resolver(std)
    filas += sol
    return enun, filas, [(x, y)], [(e1, e2)]


# ---------------------------------------------------------------------------
# No lineales: plantillas (cada una devuelve enunciado, filas, soluciones y las ecuaciones para comprobar)
# ---------------------------------------------------------------------------
def nl_parab_recta(b, c, m, k):
    """y = x² + bx + c ; y = mx + k."""
    e1 = "y = " + lineal([(1, "x^2"), (b, "x"), (c, "")])
    e2 = "y = " + lineal([(m, "x"), (k, "")])
    filas = [cases(e1, e2) + " &",
             f"{lineal([(1, 'x^2'), (b, 'x'), (c, '')])} = {lineal([(m, 'x'), (k, '')])} & {nota(AMBAR, 'igualamos')}",
             f"{poli(1, b - m, c - k, 'x')} & {nota(ROJO, 'todo a un lado')}"]
    f, rs = segundo(1, b - m, c - k, "x")
    filas += f
    sols = [(r, m * r + k) for r in rs]
    for r, yv in sols:
        filas.append(f"x = {n(r)} \\Rightarrow y = {sust_lin(m, k, r)} = {col(VERDE, n(yv))} & {nota(GRIS, 'en la 2.ª')}")
    return cases(e1, e2), filas, sols, lambda x, y: (y == x * x + b * x + c, y == m * x + k)


def sust_lin(m, k, r):
    """m·r + k escrito con el número."""
    t = ("" if m == 1 else ("-" if m == -1 else n(m) + " \\cdot ")) + pv(r)
    return t + (f" {'+' if k > 0 else '-'} {n(abs(k))}" if k else "")


def nl_suma_producto(s, p):
    e1, e2 = f"x + y = {n(s)}", f"xy = {n(p)}"
    filas = [cases(e1, e2) + " &",
             f"y = {lineal([(s, ''), (-1, 'x')])} & {nota(AMBAR, 'despejamos y en la 1.ª')}",
             f"x\\,({lineal([(s, ''), (-1, 'x')])}) = {n(p)} & {nota(GRIS, 'sustituimos en la 2.ª')}",
             f"{poli(1, -s, p, 'x')} & {nota(ROJO, 'paréntesis y todo a un lado')}"]
    f, rs = segundo(1, -s, p, "x")
    filas += f
    sols = [(r, s - r) for r in rs]
    for r, yv in sols:
        filas.append(f"x = {n(r)} \\Rightarrow y = {n(s)} - {pv(r)} = {col(VERDE, n(yv))} & {nota(GRIS, 'cada x con su y')}")
    return cases(e1, e2), filas, sols, lambda x, y: (x + y == s, x * y == p)


def nl_exp_producto(a, x0, y0):
    """a^x · a^y = a^(x0+y0) ; x − y = x0 − y0."""
    k, dd = x0 + y0, x0 - y0
    e1, e2 = f"{a}^x \\cdot {a}^y = {a ** k}", f"x - y = {n(dd)}"
    filas = [cases(e1, e2) + " &",
             f"{a}^{{x + y}} = {a}^{{{k}}} & {nota(AMBAR, f'${a ** k} = {a}^{{{k}}}$: se suman exponentes')}",
             f"x + y = {k} & {nota(VERDE, 'igualamos exponentes')}",
             cases(f"x + y = {k}", e2) + " &"]
    sol, x, y = resolver([(1, 1, k), (1, -1, dd)])
    filas += sol
    return cases(e1, e2), filas, [(x, y)], lambda x, y: (a ** (x + y) == a ** k, x - y == dd)


def nl_circ_recta(r2, dd, orden=1):
    """x² + y² = r2 ; x − y = dd (despejamos x = y + dd)."""
    e1, e2 = f"x^2 + y^2 = {r2}", f"x - y = {n(dd)}"
    A, B, C = 2, 2 * dd, dd * dd - r2
    filas = [cases(e1, e2) + " &",
             f"x = {lineal([(1, 'y'), (dd, '')])} & {nota(AMBAR, 'despejamos x en la 2.ª')}",
             f"({lineal([(1, 'y'), (dd, '')])})^2 + y^2 = {r2} & {nota(GRIS, 'sustituimos en la 1.ª')}",
             f"{lineal([(1, 'y^2'), (2 * dd, 'y'), (dd * dd, ''), (1, 'y^2')])} = {r2} & {nota(AZUL, 'identidad notable')}"]
    g = 2 if all(F(v / 2).denominator == 1 for v in (A, B, C)) else 1
    filas.append(f"{poli(A // g, F(B, g), F(C, g), 'y')} & {nota(ROJO, 'todo a un lado' + (' y : 2' if g == 2 else ''))}")
    f, rs = segundo(F(A, g), F(B, g), F(C, g), "y")
    filas += f
    sols = [(r + dd, r) for r in rs]
    for xv, r in sols:
        filas.append(f"y = {n(r)} \\Rightarrow x = {pv(r)} {'+' if dd > 0 else '-'} {n(abs(dd))} = {col(VERDE, n(xv))} & {nota(GRIS, 'cada y con su x')}")
    sols.sort(reverse=True)
    return cases(e1, e2), filas, sols, lambda x, y: (x * x + y * y == r2, x - y == dd)


def nl_factor_comun(x0, y0):
    """x² + xy = x0·(x0 + y0) ; x + y = x0 + y0."""
    s, p = x0 + y0, x0 * (x0 + y0)
    e1, e2 = f"x^2 + xy = {n(p)}", f"x + y = {n(s)}"
    filas = [cases(e1, e2) + " &",
             f"x\\,(x + y) = {n(p)} & {nota(VERDE, 'factor común x')}",
             f"x \\cdot {n(s)} = {n(p)} & {nota(GRIS, f'$x + y = {n(s)}$')}",
             f"x = \\dfrac{{{n(p)}}}{{{n(s)}}} = {col(AZUL, n(F(p, s)))} & {nota(AZUL, 'despejamos')}",
             f"y = {n(s)} - {pv(x0)} = {col(VERDE, n(y0))} & {nota(GRIS, 'en la 2.ª')}"]
    return cases(e1, e2), filas, [(x0, y0)], lambda x, y: (x * x + x * y == p, x + y == s)


def nl_dos_bases(x0, y0):
    """2^x + 3^y = A ; 2^(x+1) − 3^y = B."""
    u, v = 2 ** x0, 3 ** y0
    A, B = u + v, 2 * u - v
    e1, e2 = f"2^x + 3^y = {A}", f"2^{{x + 1}} - 3^y = {n(B)}"
    filas = [cases(e1, e2) + " &",
             f"u = 2^x,\\ \\ v = 3^y & {nota(AMBAR, 'cambio de variable')}",
             f"2^{{x + 1}} = 2 \\cdot 2^x = 2u & {nota(GRIS, 'producto de potencias')}",
             cases(f"u + v = {A}", f"2u - v = {n(B)}") + " &",
             f"3u = {A + B} \\Rightarrow u = {col(AZUL, u)} & {nota(AMBAR, 'sumamos')}",
             f"v = {A} - {u} = {col(AZUL, v)} & {nota(GRIS, 'en la 1.ª')}",
             f"2^x = {u} = 2^{{{x0}}} \\Rightarrow x = {col(VERDE, x0)} & {nota(VERDE, 'deshacemos el cambio')}",
             f"3^y = {v} = 3^{{{y0}}} \\Rightarrow y = {col(VERDE, y0)} &"]
    return cases(e1, e2), filas, [(x0, y0)], lambda x, y: (2 ** x + 3 ** y == A, 2 ** (x + 1) - 3 ** y == B)


def nl_log_suma_dif(px, py):
    """log x + log y = px + py ; log x − log y = px − py (x = 10^px, y = 10^py)."""
    A, B = px + py, px - py
    e1, e2 = f"\\log x + \\log y = {A}", f"\\log x - \\log y = {n(B)}"
    filas = [cases(e1, e2) + f" & {nota(GRIS, 'dominio: x > 0, y > 0')}",
             f"2 \\log x = {A + B} \\Rightarrow \\log x = {px} & {nota(AMBAR, 'sumamos')}",
             f"x = 10^{{{px}}} = {col(VERDE, 10 ** px)} & {nota(VERDE, 'definición de logaritmo')}",
             f"2 \\log y = {A - B} \\Rightarrow \\log y = {py} & {nota(AMBAR, '1.ª menos 2.ª')}",
             f"y = 10^{{{py}}} = {col(VERDE, 10 ** py)} & {nota(VERDE, 'definición de logaritmo')}"]
    x0, y0 = 10 ** px, 10 ** py
    return cases(e1, e2), filas, [(x0, y0)], lambda x, y: (x == 10 ** px and y == 10 ** py, True)


def nl_circ_parab(r2, c):
    """x² + y² = r2 ; y = x² − c (x² = y + c)."""
    e1, e2 = f"x^2 + y^2 = {r2}", "y = " + lineal([(1, "x^2"), (-c, "")])
    filas = [cases(e1, e2) + " &",
             f"x^2 = {lineal([(1, 'y'), (c, '')])} & {nota(AMBAR, 'despejamos x^2 en la 2.ª')}".replace("x^2 en", "$x^2$ en"),
             f"{lineal([(1, 'y'), (c, '')])} + y^2 = {r2} & {nota(GRIS, 'sustituimos en la 1.ª')}",
             f"{poli(1, 1, c - r2, 'y')} & {nota(ROJO, 'todo a un lado')}"]
    f, rs = segundo(1, 1, c - r2, "y")
    filas += f
    sols = []
    for r in rs:
        q = r + c
        s = raiz(q)
        if q < 0:
            filas.append(f"y = {n(r)} \\Rightarrow x^2 = {n(q)} & {nota(ROJO, 'no hay x')}")
        elif q == 0:
            filas.append(f"y = {n(r)} \\Rightarrow x^2 = 0 \\Rightarrow x = {col(VERDE, 0)} & {nota(GRIS, 'cada y con su x')}")
            sols.append((F(0), r))
        else:
            if s is None:
                raise ValueError("x no exacta")
            filas.append(f"y = {n(r)} \\Rightarrow x^2 = {n(q)} \\Rightarrow x = \\pm {col(VERDE, n(s))} & {nota(GRIS, 'cada y con su x')}")
            sols += [(s, r), (-s, r)]
    sols.sort(key=lambda t: (-t[1], -t[0]))
    return cases(e1, e2), filas, sols, lambda x, y: (x * x + y * y == r2, y == x * x - c)


def nl_raices(a, b):
    """√x + √y = a + b ; x − y = a² − b² (u = √x, v = √y)."""
    s, dd = a + b, a * a - b * b
    e1, e2 = f"\\sqrt{{x}} + \\sqrt{{y}} = {s}", f"x - y = {dd}"
    filas = [cases(e1, e2) + " &",
             f"u = \\sqrt{{x}},\\ \\ v = \\sqrt{{y}} & {nota(AMBAR, 'cambio de variable')}",
             cases(f"u + v = {s}", f"u^2 - v^2 = {dd}") + f" & {nota(GRIS, 'x = u^2,\\ y = v^2')}".replace("x = u^2,\\ y = v^2", "$x = u^2$, $y = v^2$"),
             f"(u + v)(u - v) = {dd} \\Rightarrow {s}\\,(u - v) = {dd} & {nota(AZUL, 'suma por diferencia')}",
             f"u - v = {n(F(dd, s))} & {nota(AZUL, 'despejamos')}",
             f"2u = {s + F(dd, s)} \\Rightarrow u = {col(AZUL, a)},\\ \\ v = {s} - {a} = {col(AZUL, b)} & {nota(AMBAR, f'sumamos con $u + v = {s}$')}",
             f"x = {a}^2 = {col(VERDE, a * a)},\\ \\ y = {b}^2 = {col(VERDE, b * b)} & {nota(VERDE, 'deshacemos el cambio')}"]
    return cases(e1, e2), filas, [(a * a, b * b)], lambda x, y: (raiz(x) is not None and raiz(y) is not None and raiz(x) + raiz(y) == s, x - y == dd)


def nl_log_exp(x0, y0):
    """log₂(x + y) = a ; 2^(x−y) = 2^(x0−y0)."""
    a, dd = int(math.log2(x0 + y0)), x0 - y0
    e1, e2 = f"\\log_2 (x + y) = {a}", f"2^{{x - y}} = {n(F(2) ** dd)}"
    filas = [cases(e1, e2) + f" & {nota(GRIS, 'dominio: x + y > 0')}",
             f"x + y = 2^{a} = {2 ** a} & {nota(VERDE, 'definición de logaritmo')}",
             f"x - y = {dd} & {nota(VERDE, f'{n(F(2) ** dd)} = 2^{{{dd}}}: igualamos exponentes')}".replace(f"2^{{{dd}}}", f"$2^{{{dd}}}$"),
             cases(f"x + y = {2 ** a}", f"x - y = {dd}") + " &"]
    sol, x, y = resolver([(1, 1, 2 ** a), (1, -1, dd)])
    filas += sol
    return cases(e1, e2), filas, [(x, y)], lambda x, y: (x + y == 2 ** a, x - y == dd)


def nl_inversas(x0, y0, a, b, c):
    """a/x + b/y = A ; c/x − b/y = B (u = 1/x, v = 1/y; se suman)."""
    u, v = F(1, x0), F(1, y0)
    A, B = a * u + b * v, c * u - b * v
    e1, e2 = f"\\dfrac{{{a}}}{{x}} + \\dfrac{{{b}}}{{y}} = {n(A)}", f"\\dfrac{{{c}}}{{x}} - \\dfrac{{{b}}}{{y}} = {n(B)}"
    filas = [cases_f(e1, e2) + f" & {nota(GRIS, 'x \\neq 0,\\ y \\neq 0')}".replace("x \\neq 0,\\ y \\neq 0", "$x \\neq 0$, $y \\neq 0$"),
             f"u = \\tfrac{{1}}{{x}},\\ \\ v = \\tfrac{{1}}{{y}} & {nota(AMBAR, 'cambio de variable')}",
             cases(f"{lineal([(a, 'u'), (b, 'v')])} = {n(A)}", f"{lineal([(c, 'u'), (-b, 'v')])} = {n(B)}") + " &",
             f"{lineal([(a + c, 'u')])} = {n(A + B)} \\Rightarrow u = {col(AZUL, nf(u))} & {nota(AMBAR, 'sumamos')}",
             f"{lineal([(b, 'v')])} = {nf(A)} - {nf(a * u)} \\Rightarrow v = {col(AZUL, nf(v))} & {nota(GRIS, 'en la 1.ª')}",
             f"x = \\tfrac{{1}}{{u}} = {col(VERDE, x0)},\\ \\ y = \\tfrac{{1}}{{v}} = {col(VERDE, y0)} & {nota(VERDE, 'deshacemos el cambio')}"]
    return cases_f(e1, e2), filas, [(F(x0), F(y0))], lambda x, y: (F(a) / x + F(b) / y == A, F(c) / x - F(b) / y == B)


NL = {"parab_recta": nl_parab_recta, "suma_producto": nl_suma_producto, "exp_producto": nl_exp_producto,
      "circ_recta": nl_circ_recta, "factor_comun": nl_factor_comun, "dos_bases": nl_dos_bases,
      "log_suma_dif": nl_log_suma_dif, "circ_parab": nl_circ_parab, "raices": nl_raices, "log_exp": nl_log_exp,
      "inversas": nl_inversas}


def comprobacion_lineal(e, x, y):
    return f"{n(val_lado(e[0], x, y))} = {n(val_lado(e[1], x, y))}"


def solucion(item):
    tipo = item[0]
    if tipo == "lineal":
        enun, filas, sols, (eqs,) = sol_lineal(*item[1:])
        x, y = sols[0]
        for e in eqs:
            assert val_lado(e[0], x, y) == val_lado(e[1], x, y), item
        comp = "Comprobación en el enunciado: " + r",\ ".join(f"${comprobacion_lineal(e, x, y)}$" for e in eqs) + r"\ \checkmark"
    else:
        enun, filas, sols, chk = NL[tipo](*item[1:])
        assert sols
        for x, y in sols:
            assert all(chk(x, y)), (item, x, y)
        comp = "Comprobación: " + chk_tex(tipo, item, sols[0])
    cuerpo = arr(filas) + r"\par\nobreak\vspace{2pt}" + "Solución: " + res_sols(sols) + r".\par\nobreak " + r"{\footnotesize " + comp + "}"
    return f"${enun}$", cuerpo, res_sols(sols)


def chk_tex(tipo, item, s):
    """Comprobación de la primera solución en el enunciado."""
    x, y = s
    a = item[1:]
    if tipo == "parab_recta":
        b, c, m, k = a
        return f"${n(x * x + b * x + c)} = {n(m * x + k)}$" + r"\ \checkmark"
    if tipo == "suma_producto":
        return f"${pv(x)} + {pv(y)} = {n(x + y)}$, ${pv(x)} \\cdot {pv(y)} = {n(x * y)}$" + r"\ \checkmark"
    if tipo == "exp_producto":
        b = a[0]
        return f"${b}^{{{n(x)}}} \\cdot {b}^{{{n(y)}}} = {b ** int(x + y)}$" + r"\ \checkmark"
    if tipo in ("circ_recta", "circ_parab"):
        return f"${pv(x)}^2 + {pv(y)}^2 = {n(x * x + y * y)}$" + r"\ \checkmark"
    if tipo == "factor_comun":
        return f"${pv(x)}^2 + {pv(x)} \\cdot {pv(y)} = {n(x * x + x * y)}$" + r"\ \checkmark"
    if tipo == "dos_bases":
        return f"$2^{{{x}}} + 3^{{{y}}} = {2 ** int(x) + 3 ** int(y)}$, $2^{{{int(x) + 1}}} - 3^{{{y}}} = {2 ** (int(x) + 1) - 3 ** int(y)}$" + r"\ \checkmark"
    if tipo == "log_suma_dif":
        return f"$\\log {x} + \\log {y} = \\log {x * y} = {int(round(math.log10(x * y)))}$" + r"\ \checkmark"
    if tipo == "raices":
        return f"$\\sqrt{{{x}}} + \\sqrt{{{y}}} = {raiz(x)} + {raiz(y)} = {raiz(x) + raiz(y)}$" + r"\ \checkmark"
    if tipo == "log_exp":
        return f"$\\log_2 {x + y} = {int(math.log2(x + y))}$, $2^{{{x - y}}} = {n(F(2) ** int(x - y))}$" + r"\ \checkmark"
    if tipo == "inversas":
        aa, b, c = a[2], a[3], a[4]
        return f"$\\tfrac{{{aa}}}{{{x}}} + \\tfrac{{{b}}}{{{y}}} = {n(F(aa) / x + F(b) / y)}$" + r"\ \checkmark"
    raise KeyError(tipo)


# ---------------------------------------------------------------------------
# Los 18 de la ficha
# ---------------------------------------------------------------------------
def _tup(e):
    """Ecuación con tuplas (para que el banco pueda comparar ejercicios)."""
    return tuple(tuple((F(k), tuple(ins), den) for k, ins, den in lado) for lado in e)


LIN = lambda e1, e2: ("lineal", _tup(e1), _tup(e2))
EJERCICIOS = {
    # Nivel 1: lineales con paréntesis, fracciones y decimales; no lineales sencillos
    1: LIN(([T(2, "x+3"), T(-3, "y")], [T(5, "1")]), ([T(3, "x"), T(-1, "y-4")], [T(13, "1")])),
    2: LIN(([T(1, "x", 3), T(1, "y", 2)], [T(4, "1")]), ([T(1, "x-y")], [T(2, "1")])),
    3: LIN(([T(F(1, 5), "x"), T(F(1, 2), "y")], [T(F(21, 10), "1")]), ([T(1, "x-2y")], [T(-3, "1")])),
    4: ("parab_recta", 0, -3, 2, 0),
    5: ("suma_producto", 7, 12),
    6: ("exp_producto", 2, 3, 2),
    # Nivel 2
    7: LIN(([T(1, "x+1", 2), T(1, "y-1", 3)], [T(3, "1")]), ([T(1, "2x-y", 2)], [T(1, "1")])),
    8: LIN(([T(3, "x-2y"), T(-2, "x-5")], [T(4, "1")]), ([T(1, "x", 2), T(-1, "y+1", 3)], [T(2, "1")])),
    9: ("circ_recta", 34, 2),
    10: ("factor_comun", 3, 2),
    11: ("dos_bases", 2, 2),
    12: ("log_suma_dif", 2, 1),
    # Nivel 3
    13: LIN(([T(F(3, 10), "x+y")], [T(F(1, 10), "x"), T(F(4, 5), "1")]),
            ([T(1, "2x-y", 3), T(-1, "x+1", 2)], [T(-1, "1")])),
    14: ("circ_parab", 25, 5),
    15: LIN(([T(1, "2x+1", 3), T(-1, "y+2", 4)], [T(1, "x", 2)]), ([T(2, "x-y"), T(1, "y-4", 2)], [T(3, "1")])),
    16: ("raices", 3, 2),
    17: ("log_exp", 5, 3),
    18: ("inversas", 2, 3, 2, 3, 4),
}

EJEMPLO = ("circ_recta", 25, -1)


# ---------------------------------------------------------------------------
# Recetas para el generador de exámenes
# ---------------------------------------------------------------------------
def _xy(r, lo=-5, hi=8):
    return r.randint(lo, hi), r.randint(lo, hi)


def _cierra(lhs, x, y, rhs_extra=()):
    """Ecuación lhs = (constante que la cumple) + rhs_extra."""
    falta = val_lado(lhs, x, y) - val_lado(list(rhs_extra), x, y)
    return (lhs, list(rhs_extra) + [T(falta, "1")]) if rhs_extra else (lhs, [T(falta, "1")])


def _lin_form(r, x, y, forma):
    c = lambda: r.choice([1, 2, 3, 4, 5])
    v = r.choice(["x", "y"])
    o = "y" if v == "x" else "x"
    if forma == "paren":
        return _cierra([T(c(), f"{v}{r.choice('+-')}{c()}"), T(r.choice([-1, 1]) * c(), o)], x, y)
    if forma == "menos":
        return _cierra([T(c(), v), T(-1, f"{o}{r.choice('+-')}{c()}")], x, y)
    if forma == "frac":
        return _cierra([T(1, "x", r.choice([2, 3, 4])), T(r.choice([-1, 1]), "y", r.choice([2, 3, 5]))], x, y)
    if forma == "frac_bin":
        return _cierra([T(1, f"x{r.choice('+-')}{c()}", r.choice([2, 3])), T(r.choice([-1, 1]), f"y{r.choice('+-')}{c()}", r.choice([3, 4, 5]))], x, y)
    if forma == "dec":
        return _cierra([T(F(c(), 10), "x"), T(F(r.choice([1, 2, 3, 5]), 10), "y")], x, y)
    if forma == "simple":
        return _cierra([T(1, f"x{r.choice('+-')}{c()}y")], x, y)
    if forma == "dos_paren":
        return _cierra([T(c(), f"x{r.choice('+-')}{c()}y"), T(-c(), f"{v}{r.choice('+-')}{c()}")], x, y)
    if forma == "dec_paren":
        return _cierra([T(F(c(), 10), "x"), T(-F(r.choice([1, 5]), 10), f"y{r.choice('+-')}{c()}")], x, y,
                       [T(F(r.choice([1, 2]), 10), "x+y")])
    if forma == "frac_dos":
        return _cierra([T(1, f"{c()}x{r.choice('+-')}y", 3), T(-1, f"x{r.choice('+-')}{c()}", 2)], x, y)
    raise KeyError(forma)


LIN_N = {1: [("paren", "menos"), ("frac", "simple"), ("dec", "simple")],
         2: [("frac_bin", "frac_bin"), ("dos_paren", "frac"), ("frac_bin", "paren")],
         3: [("dec_paren", "frac_dos"), ("frac_bin", "dos_paren"), ("frac_dos", "frac_bin")]}

NL_N = {1: ["parab_recta", "suma_producto", "exp_producto"],
        2: ["circ_recta", "factor_comun", "dos_bases", "log_suma_dif"],
        3: ["circ_parab", "raices", "log_exp", "inversas"]}


def _nl(r, tipo):
    if tipo == "parab_recta":
        x1, x2 = r.sample(range(-4, 5), 2)
        m, k = r.randint(-3, 3), r.randint(-4, 4)
        # x² + bx + c − (mx + k) = (x − x1)(x − x2)
        return ("parab_recta", m - (x1 + x2), k + x1 * x2, m, k)
    if tipo == "suma_producto":
        a, b = r.sample(range(1, 10), 2)
        return ("suma_producto", a + b, a * b)
    if tipo == "exp_producto":
        return ("exp_producto", r.choice([2, 3]), r.randint(1, 4), r.randint(0, 3))
    if tipo == "circ_recta":
        x0, y0 = _xy(r, -6, 7)
        return ("circ_recta", x0 * x0 + y0 * y0, x0 - y0)
    if tipo == "factor_comun":
        return ("factor_comun", r.randint(1, 6), r.randint(1, 6))
    if tipo == "dos_bases":
        return ("dos_bases", r.randint(0, 4), r.randint(0, 3))
    if tipo == "log_suma_dif":
        a, b = r.sample(range(0, 4), 2)
        return ("log_suma_dif", max(a, b), min(a, b))
    if tipo == "circ_parab":
        c = r.randint(1, 9)
        x0 = r.randint(0, 4)
        y0 = x0 * x0 - c
        return ("circ_parab", x0 * x0 + y0 * y0, c)
    if tipo == "raices":
        a, b = r.sample(range(1, 7), 2)
        return ("raices", max(a, b), min(a, b))
    if tipo == "log_exp":
        s = 2 ** r.randint(2, 4)
        x0 = r.randint(s // 2 + 1, s)
        return ("log_exp", x0, s - x0)
    if tipo == "inversas":
        return ("inversas", r.randint(1, 5), r.randint(1, 5), r.randint(1, 4), r.randint(1, 4), r.randint(1, 4))
    raise KeyError(tipo)


def _crear(nivel):
    def crear(r):
        if r.random() < 0.4:
            x, y = _xy(r)
            f1, f2 = r.choice(LIN_N[nivel])
            return LIN(_lin_form(r, x, y, f1), _lin_form(r, x, y, f2))
        return _nl(r, r.choice(NL_N[nivel]))
    return crear


RECETAS = [
    {"id": "sistemas-lineales-no-lineales-1", "nivel": 1, "ejemplos": [1, 2, 3, 4, 5, 6],
     "descripcion": "Sistemas lineales con paréntesis, fracciones o decimales; parábola y recta, suma y producto, exponenciales",
     "crear": _crear(1)},
    {"id": "sistemas-lineales-no-lineales-2", "nivel": 2, "ejemplos": [7, 8, 9, 10, 11, 12],
     "descripcion": "Sistemas lineales con fracciones y paréntesis; circunferencia y recta, factor común, dos bases y logaritmos",
     "crear": _crear(2)},
    {"id": "sistemas-lineales-no-lineales-3", "nivel": 3, "ejemplos": [13, 14, 15, 16, 17, 18],
     "descripcion": "Sistemas lineales con todo junto; circunferencia y parábola, raíces, logaritmo y exponencial, 1/x y 1/y",
     "crear": _crear(3)},
]


def valido(receta, item, lineas=None, resultado=None):
    try:
        e, sol, res = solucion(item)
    except (AssertionError, ValueError, ZeroDivisionError, KeyError, OverflowError):
        return False
    tipo = item[0]
    if tipo == "lineal":
        enun, filas, sols, _ = sol_lineal(*item[1:])
        x, y = sols[0]
        if x.denominator != 1 or y.denominator != 1 or abs(x) > 12 or abs(y) > 12:
            return False
        for eq in item[1:]:
            for t in eq[1]:
                if F(t[0]).denominator not in (1, 2, 5, 10) or abs(t[0]) > 60:
                    return False
        return len(filas) <= 18
    sols = NL[tipo](*item[1:])[2]
    if tipo == "parab_recta":
        return len(sols) == 2 and item[1:] != (0, 0, 0, 0)
    if tipo in ("suma_producto", "circ_recta"):
        return len(sols) == 2 and all(v != 0 for s in sols for v in s)
    if tipo == "circ_parab":
        return len(sols) >= 2
    if tipo == "inversas":
        a, b, c = item[3:]
        x0, y0 = item[1:3]
        A, B = F(a, x0) + F(b, y0), F(c, x0) - F(b, y0)
        return x0 != y0 and A.denominator <= 6 and B.denominator <= 6 and B != 0 and F(b, y0).denominator <= 6
    return True


def ejercicio(receta, item):
    if not valido(receta, item):
        return None
    e, sol, res = solucion(item)
    return {"enunciado": e, "solucion": sol, "resumen": res}


FICHA_APROBADA = EJERCICIOS
