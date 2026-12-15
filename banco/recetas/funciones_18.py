"""Ejercicios de la ficha funciones-18 · Repaso de límites, asíntotas y continuidad (2º Bachillerato). Ficha Nº 184.

Repaso pedido a partir de la ficha del tema 4 del usuario (sin copiar sus ejercicios ni repetir los de las
funciones-06 a 09):
- N1: indeterminaciones 0/0 (factorizar, conjugado), ∞/∞ (grados) e ∞ − ∞ (conjugado).
- N2: límites con potencias, parámetro p para que el límite sea finito y asíntotas (con gráfica).
- N3: continuidad: clasificar discontinuidades y hallar parámetros.
Cada tipo es una función con parámetros; el resultado se comprueba con SymPy (assert) y cada paso va en el color
de su nota (nunca en gris).
"""
import math
from fractions import Fraction as F

import sympy as sp

from recetas.proporcionalidad_directa import AMBAR, AZUL, ROJO, VERDE

MOTOR = None
X = sp.Symbol("x")

FICHA = {
    "id": "funciones-18",
    "titulo": "Repaso de límites, asíntotas y continuidad",
    "curso": "2º Bachillerato",
    "bloque": "Funciones y Límites",
    "instruccion": "Calcula",
}

# color de cada tipo de paso (la nota y su línea van del mismo color)
SUST, FACT, SIMP, CONJ, GRADO = AMBAR, VERDE, AZUL, ROJO, AZUL


# ── números y expresiones ──
def n(v):
    """Número en LaTeX: entero o fracción."""
    v = F(v)
    if v.denominator == 1:
        return str(v.numerator)
    s = "-" if v < 0 else ""
    return rf"{s}\frac{{{abs(v.numerator)}}}{{{v.denominator}}}"


def tx(e):
    """Expresión de SymPy en LaTeX, en orden de grados decreciente."""
    e = sp.expand(e)
    if e.is_polynomial(X):
        p = sp.Poly(e, X)
        out = ""
        for (k,), c in sorted(p.terms(), reverse=True):
            c = int(c)
            sg = "-" if c < 0 else "+"
            a = abs(c)
            mono = ("" if a == 1 and k else str(a)) + ("" if k == 0 else ("x" if k == 1 else f"x^{{{k}}}"))
            out += (("-" if c < 0 else "") + mono) if not out else f" {sg} {mono}"
        return out or "0"
    return sp.latex(e)


def lin(a):
    """El factor (x − a) escrito bien: x − 3, x + 2, x."""
    a = F(a)
    return "x" if a == 0 else (f"x - {n(a)}" if a > 0 else f"x + {n(-a)}")


def L(a):
    a = {"oo": r"+\infty", "-oo": r"-\infty", "pm": r"\pm\infty"}.get(a, a)
    return rf"\lim\limits_{{x \to {a}}}"


def nota(c, t):
    return rf"{{\scriptstyle\color{{{c}}}\text{{{t}}}}}"


def pasos(inicio, *filas):
    """Primera fila en negro; cada paso (color, tex, nota) en su color, con la nota del mismo color."""
    out = [inicio + " &"]
    for c, t, nt in filas:
        out.append(rf"{{\color{{{c}}}{t}}} & " + (nota(c, nt) if nt else ""))
    s = out[0]
    for a, b in zip(out, out[1:]):
        s += (r" \\[5pt] " if ("frac" in a or "lim" in a or "frac" in b) else r" \\[2pt] ") + b
    return r"{\renewcommand{\arraystretch}{1.1}$\begin{array}[t]{@{}l@{\enskip}l@{}}" + s + r"\end{array}$}"


def texto(c, t):
    return rf"\par\nobreak\vspace{{2pt}}{{\color{{{c}}}{t}}}"


def comprueba(expr, punto, valor):
    lim = sp.limit(expr, X, punto)
    assert sp.simplify(lim - valor) == 0, (expr, punto, lim, valor)


# ── gráficas (TikZ), como en funciones-06/09 ──
def grafica(tramos, xr, yr, av=(), rectas=(), huecos=(), llenos=(), w=3.4, h=2.5):
    """tramos: (f, x0, x1); rectas: (m, n) asíntotas horizontales u oblicuas; huecos/llenos: (x, y)."""
    (x0, x1), (y0, y1) = xr, yr
    sx, sy = w / (x1 - x0), h / (y1 - y0)
    P = lambda x, y: f"({(x - x0) * sx:.3f},{(y - y0) * sy:.3f})"
    t = [r"\begin{tikzpicture}[baseline={([yshift=-1.6ex]current bounding box.north)}]",
         rf"\draw[mpnMuted!22, very thin, xstep={sx:.4f}, ystep={sy:.4f}] (0,0) grid ({w:.3f},{h:.3f});",
         rf"\draw[->, mpnMuted, thin] {P(x0, 0)} -- ({w + 0.15:.3f},{-y0 * sy:.3f}) node[right, inner sep=1pt] {{\tiny $x$}};",
         rf"\draw[->, mpnMuted, thin] {P(0, y0)} -- ({-x0 * sx:.3f},{h + 0.15:.3f}) node[above, inner sep=1pt] {{\tiny $y$}};"]
    for a in av:
        t.append(rf"\draw[mpnRed!60, dashed, thin] {P(a, y0)} -- {P(a, y1)};")
    for m, b in rectas:
        t.append(rf"\draw[mpnRed!60, dashed, thin] {P(x0, m * x0 + b)} -- {P(x1, m * x1 + b)};")
    t.append(r"\begin{scope}")
    t.append(rf"\clip (0,0) rectangle ({w:.3f},{h:.3f});")
    for f, a, b in tramos:
        pts, N = [], 160
        for i in range(N + 1):
            x = a + (b - a) * i / N
            try:
                y = f(x)
            except (ZeroDivisionError, ValueError):
                continue
            if abs(y) < 1e3:
                pts.append(P(x, max(min(y, y1 + 3), y0 - 3)))
        t.append(r"\draw[mpnBlue, thick] " + " -- ".join(pts) + ";")
    t.append(r"\end{scope}")
    for x, y in llenos:
        t.append(rf"\fill[mpnBlue] {P(x, y)} circle (1.6pt);")
    for x, y in huecos:
        t.append(rf"\filldraw[fill=white, draw=mpnRed, thick] {P(x, y)} circle (1.6pt);")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


EPS = 1e-3


# ── Nivel 1 ──
def sol_factor(a, N, D, nota_fact="factorizamos"):
    """lím x→a de (x − a)N / ((x − a)D), con 0/0."""
    num, den = sp.expand((X - a) * N), sp.expand((X - a) * D)
    val = F(str(N.subs(X, a))) / F(str(D.subs(X, a)))
    comprueba(num / den, a, sp.Rational(val.numerator, val.denominator))
    enun = rf"$\displaystyle{L(n(a))}\frac{{{tx(num)}}}{{{tx(den)}}}$"
    fN = f"({tx(N)})" if len(sp.Poly(N, X).terms()) > 1 else tx(N)
    fD = f"({tx(D)})" if len(sp.Poly(D, X).terms()) > 1 else tx(D)
    cuerpo = pasos(rf"{L(n(a))}\dfrac{{{tx(num)}}}{{{tx(den)}}}",
                   (SUST, r"= \dfrac{0}{0}", "sustituimos: indeterminación"),
                   (FACT, rf"= {L(n(a))}\dfrac{{({lin(a)}){fN}}}{{({lin(a)}){fD}}}", nota_fact),
                   (SIMP, rf"= {L(n(a))}\dfrac{{{tx(N)}}}{{{tx(D)}}}", rf"simplificamos $({lin(a)})$"),
                   (SUST, rf"= {n(val)}", f"sustituimos $x = {n(a)}$"))
    res = rf"$\res{{{n(val)}}}$"
    return enun, cuerpo + rf"\par\nobreak\vspace{{2pt}}Solución: {res}.", res


def sol_conj0(c, r, a):
    """lím x→a de (√(x + c) − r)/(x − a), con a + c = r²."""
    assert a + c == r * r
    expr = (sp.sqrt(X + c) - r) / (X - a)
    val = F(1, 2 * r)
    comprueba(expr, a, sp.Rational(1, 2 * r))
    rad = rf"\sqrt{{{lin(-c)}}}"
    enun = rf"$\displaystyle{L(n(a))}\frac{{{rad} - {r}}}{{{lin(a)}}}$"
    cuerpo = pasos(rf"{L(n(a))}\dfrac{{{rad} - {r}}}{{{lin(a)}}}",
                   (SUST, r"= \dfrac{0}{0}", "sustituimos: indeterminación"),
                   (CONJ, rf"= {L(n(a))}\dfrac{{{lin(-c)} - {r * r}}}{{({lin(a)})({rad} + {r})}}", "por el conjugado"),
                   (SIMP, rf"= {L(n(a))}\dfrac{{1}}{{{rad} + {r}}}", rf"simplificamos $({lin(a)})$"),
                   (SUST, rf"= \dfrac{{1}}{{{r} + {r}}} = {n(val)}", f"sustituimos $x = {n(a)}$"))
    res = rf"$\res{{{n(val)}}}$"
    return enun, cuerpo + rf"\par\nobreak\vspace{{2pt}}Solución: {res}.", res


def sol_grado(num, den):
    """lím x→+∞ de un cociente de polinomios del mismo grado."""
    pn, pd = sp.Poly(num, X), sp.Poly(den, X)
    assert pn.degree() == pd.degree()
    g = pn.degree()
    val = F(int(pn.LC()), int(pd.LC()))
    comprueba(num / den, sp.oo, sp.Rational(val.numerator, val.denominator))
    xg = "x" if g == 1 else f"x^{{{g}}}"
    enun = rf"$\displaystyle{L('oo')}\frac{{{tx(num)}}}{{{tx(den)}}}$"
    cuerpo = pasos(rf"{L('oo')}\dfrac{{{tx(num)}}}{{{tx(den)}}}",
                   (SUST, r"= \dfrac{\infty}{\infty}", "indeterminación"),
                   (GRADO, rf"= {L('oo')}\dfrac{{{int(pn.LC())}{xg}}}{{{int(pd.LC())}{xg}}}", "términos de mayor grado"),
                   (SIMP, rf"= {n(val)}", "mismo grado: cociente de coeficientes"))
    res = rf"$\res{{{n(val)}}}$"
    return enun, cuerpo + rf"\par\nobreak\vspace{{2pt}}Solución: {res}.", res


def sol_grado_raiz(A, B, C, D):
    """lím x→+∞ de √(Ax² + Bx)/(Cx + D), con √A entero."""
    r = math.isqrt(A)
    assert r * r == A
    val = F(r, C)
    comprueba(sp.sqrt(A * X**2 + B * X) / (C * X + D), sp.oo, sp.Rational(r, C))
    rad, den = rf"\sqrt{{{tx(A * X**2 + B * X)}}}", tx(C * X + D)
    enun = rf"$\displaystyle{L('oo')}\frac{{{rad}}}{{{den}}}$"
    cuerpo = pasos(rf"{L('oo')}\dfrac{{{rad}}}{{{den}}}",
                   (SUST, r"= \dfrac{\infty}{\infty}", "indeterminación"),
                   (GRADO, rf"= {L('oo')}\dfrac{{\sqrt{{{A}x^2}}}}{{{'' if C == 1 else C}x}} = {L('oo')}\dfrac{{{r}x}}{{{'' if C == 1 else C}x}}",
                    "mayor grado"),
                   (SIMP, rf"= {n(val)}", "grado 1 arriba y abajo"))
    res = rf"$\res{{{n(val)}}}$"
    return enun, cuerpo + rf"\par\nobreak\vspace{{2pt}}Solución: {res}.", res


def sol_conjinf(b):
    """lím x→+∞ de (√(x² + bx) − x) = b/2."""
    val = F(b, 2)
    comprueba(sp.sqrt(X**2 + b * X) - X, sp.oo, sp.Rational(b, 2))
    rad = rf"\sqrt{{{tx(X**2 + b * X)}}}"
    enun = rf"$\displaystyle{L('oo')}\left({rad} - x\right)$"
    cuerpo = pasos(rf"{L('oo')}\left({rad} - x\right)",
                   (SUST, r"= \infty - \infty", "indeterminación"),
                   (CONJ, rf"= {L('oo')}\dfrac{{{tx(X**2 + b * X)} - x^2}}{{{rad} + x}}", "por el conjugado"),
                   (SIMP, rf"= {L('oo')}\dfrac{{{b}x}}{{{rad} + x}}", "restamos"),
                   (GRADO, rf"= {L('oo')}\dfrac{{{b}x}}{{x + x}} = {n(val)}", "mayor grado"))
    res = rf"$\res{{{n(val)}}}$"
    return enun, cuerpo + rf"\par\nobreak\vspace{{2pt}}Solución: {res}.", res


# ── Nivel 2 ──
def sol_potexp(base, m):
    """lím x→+∞ de base^(m x/(x + 1)) = base^m."""
    val = base**m
    comprueba(base ** (m * X / (X + 1)), sp.oo, val)
    enun = rf"$\displaystyle{L('oo')}{base}^{{\frac{{{m}x}}{{x + 1}}}}$"
    cuerpo = pasos(rf"{L('oo')}{base}^{{\frac{{{m}x}}{{x + 1}}}}",
                   (GRADO, rf"{L('oo')}\dfrac{{{m}x}}{{x + 1}} = {m}", "primero, el exponente"),
                   (SUST, rf"= {base}^{{{m}}} = {val}", "la potencia es continua"))
    res = rf"$\res{{{val}}}$"
    return enun, cuerpo + rf"\par\nobreak\vspace{{2pt}}Solución: {res}.", res


def sol_expcoc(b, k):
    """lím x→+∞ de (b^(x + k) − 1)/b^x = b^k."""
    val = b**k
    comprueba((b ** (X + k) - 1) / b**X, sp.oo, val)
    enun = rf"$\displaystyle{L('oo')}\frac{{{b}^{{x + {k}}} - 1}}{{{b}^x}}$"
    cuerpo = pasos(rf"{L('oo')}\dfrac{{{b}^{{x + {k}}} - 1}}{{{b}^x}}",
                   (SUST, r"= \dfrac{\infty}{\infty}", "indeterminación"),
                   (FACT, rf"= {L('oo')}\left(\dfrac{{{b}^{{x + {k}}}}}{{{b}^x}} - \dfrac{{1}}{{{b}^x}}\right)", "separamos"),
                   (SIMP, rf"= {L('oo')}\left({b}^{{{k}}} - \dfrac{{1}}{{{b}^x}}\right)", "restamos exponentes"),
                   (GRADO, rf"= {val} - 0 = {val}", r"$1/{b}^x \to 0$".replace("{b}", str(b))))
    res = rf"$\res{{{val}}}$"
    return enun, cuerpo + rf"\par\nobreak\vspace{{2pt}}Solución: {res}.", res


def sol_param_p(a, q):
    """lím x→a de (x² + px + q)/(x − a) finito: el numerador se anula en a."""
    p = F(-(a * a + q), a)
    assert p.denominator == 1
    p = int(p)
    otra = F(q, a)                      # el numerador es (x − a)(x − otra)
    val = a - otra
    expr = (X**2 + p * X + q) / (X - a)
    comprueba(expr, a, sp.Rational(val.numerator, val.denominator))
    enun = (rf"Averigua $p$ para que $\displaystyle{L(n(a))}\frac{{x^2 + px {'+' if q > 0 else '-'} {abs(q)}}}{{{lin(a)}}}$ "
            r"sea finito y calcúlalo.")
    cuerpo = pasos(rf"{L(n(a))}\dfrac{{x^2 + px {'+' if q > 0 else '-'} {abs(q)}}}{{{lin(a)}}}",
                   (SUST, rf"{a * a} + {'' if a == 1 else a}p {'+' if q > 0 else '-'} {abs(q)} = 0 \;\Rightarrow\; p = {p}",
                    "el numerador tiene que anularse"),
                   (FACT, rf"{L(n(a))}\dfrac{{({lin(otra)})({lin(a)})}}{{{lin(a)}}}", "factorizamos"),
                   (SIMP, rf"= {L(n(a))}\,({lin(otra)}) = {n(val)}", "simplificamos y sustituimos"))
    res = rf"$\res{{p = {p}}}$, límite $\res{{{n(val)}}}$"
    graf = grafica([(lambda x: x - float(otra), -5, 5)], (-5, 4), (-2, 8),
                   huecos=[(a, float(val))])
    return enun, (cuerpo + rf"\par\nobreak\vspace{{2pt}}Solución: {res}. La gráfica es la recta $y = {lin(otra)}$ "
                  rf"con un agujero en $({n(a)},\, {n(val)})$."), res, graf


def sol_asint_h(A, B, a):
    """f(x) = (Ax + B)/(x − a): AV, AH y posición."""
    r = A * a + B                         # f − A = r/(x − a)
    assert r != 0
    f = (A * X + B) / (X - a)
    comprueba(f, sp.oo, A)
    num = tx(A * X + B)
    lado = "encima" if r > 0 else "debajo"
    otro = "debajo" if r > 0 else "encima"
    enun = rf"Halla las asíntotas de $f(x) = \dfrac{{{num}}}{{{lin(a)}}}$ y la posición de la curva."
    cuerpo = pasos(rf"f(x) = \dfrac{{{num}}}{{{lin(a)}}}",
                   (SUST, rf"{lin(a)} = 0 \;\Rightarrow\; x = {a}", f"numerador $= {r} \\neq 0$"),
                   (CONJ, rf"{L(f'{a}^-')} f(x) = {'-' if r > 0 else '+'}\infty,\; {L(f'{a}^+')} f(x) = {'+' if r > 0 else '-'}\infty",
                    f"AV $x = {a}$"),
                   (GRADO, rf"{L('pm')}\dfrac{{{num}}}{{{lin(a)}}} = {A}", f"AH $y = {A}$"),
                   (FACT, rf"f(x) - {A} = \dfrac{{{r}}}{{{lin(a)}}}", "posición"))
    cuerpo += texto(FACT, rf"Si $x \to +\infty$, la curva va por {lado} de $y = {A}$; si $x \to -\infty$, por {otro}.")
    res = rf"AV $\res{{x = {a}}}$, AH $\res{{y = {A}}}$"
    fl = lambda x: (A * x + B) / (x - a)
    graf = grafica([(fl, a - 6, a - EPS), (fl, a + EPS, a + 6)], (a - 6, a + 6), (A - 6, A + 6), av=[a], rectas=[(0, A)])
    return enun, cuerpo + rf"\par\nobreak\vspace{{2pt}}Solución: {res}.", res, graf


def sol_asint_ob(c, a):
    """f(x) = (x² + c)/(x − a): AV y asíntota oblicua y = x + a."""
    resto = a * a + c                     # x² + c = (x − a)(x + a) + resto
    assert resto != 0
    f = (X**2 + c) / (X - a)
    comprueba(f - (X + a), sp.oo, 0)
    num = tx(X**2 + c)
    enun = rf"Estudia las asíntotas de $f(x) = \dfrac{{{num}}}{{{lin(a)}}}$."
    cuerpo = pasos(rf"f(x) = \dfrac{{{num}}}{{{lin(a)}}}",
                   (SUST, rf"x = {a}:\; \dfrac{{{resto}}}{{0}} \to \pm\infty", f"AV $x = {a}$"),
                   (GRADO, rf"{L('pm')} f(x) = \pm\infty", "no hay AH"),
                   (FACT, rf"f(x) = {lin(-a)} + \dfrac{{{resto}}}{{{lin(a)}}}", "dividimos"),
                   (SIMP, rf"\dfrac{{{resto}}}{{{lin(a)}}} \to 0", f"AO $y = {lin(-a)}$"))
    cuerpo += texto(SIMP, rf"Si $x \to +\infty$, la curva va por {'encima' if resto > 0 else 'debajo'} de la oblicua; "
                          rf"si $x \to -\infty$, por {'debajo' if resto > 0 else 'encima'}.")
    res = rf"AV $\res{{x = {a}}}$, AO $\res{{y = {lin(-a)}}}$"
    fl = lambda x: (x * x + c) / (x - a)
    graf = grafica([(fl, a - 7, a - EPS), (fl, a + EPS, a + 7)], (a - 7, a + 7), (-6, 9), av=[a], rectas=[(1, a)])
    return enun, cuerpo + rf"\par\nobreak\vspace{{2pt}}Solución: {res}.", res, graf


def sol_agujero(h, m, a):
    """f(x) = (x − h)(x − m)/((x − h)(x − a)): AV en a, agujero en h, AH y = 1."""
    num, den = sp.expand((X - h) * (X - m)), sp.expand((X - h) * (X - a))
    f = num / den
    vh = F(h - m, h - a)
    comprueba(f, h, sp.Rational(vh.numerator, vh.denominator))
    comprueba(f, sp.oo, 1)
    enun = rf"¿Qué asíntotas tiene $f(x) = \dfrac{{{tx(num)}}}{{{tx(den)}}}$? Ojo con $x = {h}$."
    cuerpo = pasos(rf"f(x) = \dfrac{{{tx(num)}}}{{{tx(den)}}}",
                   (FACT, rf"= \dfrac{{({lin(h)})({lin(m)})}}{{({lin(h)})({lin(a)})}} = \dfrac{{{lin(m)}}}{{{lin(a)}}}", "factorizamos"),
                   (SUST, rf"{L(n(h))} f(x) = {n(vh)}", f"$x = {h}$: agujero, no AV"),
                   (CONJ, rf"{L(n(a))} f(x) = \dfrac{{{a - m}}}{{0}} \to \pm\infty", f"AV $x = {a}$"),
                   (GRADO, rf"{L('pm')} f(x) = 1", "AH $y = 1$"))
    res = rf"AV $\res{{x = {a}}}$, AH $\res{{y = 1}}$"
    fl = lambda x: (x - m) / (x - a)
    graf = grafica([(fl, a - 6, a - EPS), (fl, a + EPS, a + 6)], (a - 6, a + 6), (-5, 6), av=[a], rectas=[(0, 1)],
                   huecos=[(h, float(vh))])
    return enun, cuerpo + rf"\par\nobreak\vspace{{2pt}}Solución: {res}.", res, graf


# ── Nivel 3 ──
def sol_clasifica(m):
    """f(x) = (x² + mx)/(x³ − m²x) = 1/(x − m): evitables en 0 y −m, salto infinito en m."""
    num, den = X**2 + m * X, X**3 - m * m * X
    f = num / den
    v0, vm = F(-1, m), F(-1, 2 * m)
    comprueba(f, 0, sp.Rational(-1, m))
    comprueba(f, -m, sp.Rational(-1, 2 * m))
    enun = rf"Clasifica las discontinuidades de $f(x) = \dfrac{{{tx(num)}}}{{{tx(den)}}}$."
    cuerpo = pasos(rf"f(x) = \dfrac{{{tx(num)}}}{{{tx(den)}}}",
                   (FACT, rf"= \dfrac{{x({lin(-m)})}}{{x({lin(m)})({lin(-m)})}} = \dfrac{{1}}{{{lin(m)}}}", f"no existe en $0,\\ \\pm {m}$"),
                   (SUST, rf"{L('0')} f(x) = {n(v0)},\quad {L(str(-m))} f(x) = {n(vm)}", "límite finito: evitables"),
                   (CONJ, rf"{L(str(m))} f(x) = \dfrac{{1}}{{0}} \to \pm\infty", "salto infinito (AV)"))
    res = rf"evitables $\res{{x = 0}}$, $\res{{x = {-m}}}$; salto infinito $\res{{x = {m}}}$"
    fl = lambda x: 1 / (x - m)
    graf = grafica([(fl, -5, m - EPS), (fl, m + EPS, 5)], (-5, 5), (-3, 3), av=[m],
                   huecos=[(0, float(v0)), (-m, float(vm))])
    return enun, cuerpo + rf"\par\nobreak\vspace{{2pt}}Solución: {res}.", res, graf


def sol_trozos():
    """eˣ (x < 0), x + 1 (0 ≤ x ≤ 2), 4 − ln(x − 1) (x > 2): continua en 0, salto finito en 2."""
    comprueba(sp.exp(X), 0, 1)
    comprueba(4 - sp.log(X - 1), 2, 4)
    enun = (r"Estudia la continuidad de $f(x) = \begin{cases} e^x & \text{si } x < 0 \\ x + 1 & \text{si } 0 \le x \le 2 \\"
            r" 4 - \ln(x - 1) & \text{si } x > 2 \end{cases}$")
    cuerpo = pasos(r"\text{Cada trozo es continuo en su intervalo}",
                   (SUST, rf"{L('0^-')} e^x = 1,\; {L('0^+')} (x + 1) = 1 = f(0)", "continua en $x = 0$"),
                   (CONJ, rf"{L('2^-')} (x + 1) = 3,\; {L('2^+')} (4 - \ln(x - 1)) = 4", "laterales distintos"))
    cuerpo += texto(CONJ, r"En $x = 2$ hay un salto finito de $1$ unidad ($\ln(x - 1)$ existe para $x > 2$).")
    res = r"continua en $\res{\mathbb{R} - \{2\}}$; salto finito en $x = 2$"
    graf = grafica([(math.exp, -4, 0), (lambda x: x + 1, 0, 2), (lambda x: 4 - math.log(x - 1), 2 + EPS, 6)],
                   (-4, 6), (-1, 6), llenos=[(2, 3)], huecos=[(2, 4)])
    return enun, cuerpo + rf"\par\nobreak\vspace{{2pt}}Solución: {res}.", res, graf


def sol_k_evitable(a, c):
    """(x² + kx + c)/(x² − a²): k para que la discontinuidad en x = a sea evitable."""
    k = F(-(a * a + c), a)
    assert k.denominator == 1
    k = int(k)
    otra = F(c, a)
    val = F(a - otra, 2 * a)
    f = (X**2 + k * X + c) / (X**2 - a * a)
    comprueba(f, a, sp.Rational(val.numerator, val.denominator))
    en_menos = a * a - k * a + c
    assert en_menos != 0
    sc = f"+ {c}" if c > 0 else f"- {-c}"
    enun = (rf"Determina $k$ para que la discontinuidad de $f(x) = \dfrac{{x^2 + kx {sc}}}{{x^2 - {a * a}}}$ en $x = {a}$ "
            r"sea evitable.")
    cuerpo = pasos(rf"f(x) = \dfrac{{x^2 + kx {sc}}}{{x^2 - {a * a}}}",
                   (SUST, rf"{a * a} + {'' if a == 1 else a}k {sc} = 0 \;\Rightarrow\; k = {k}", f"el numerador se anula en ${a}$"),
                   (FACT, rf"\dfrac{{({lin(otra)})({lin(a)})}}{{({lin(a)})({lin(-a)})}} = \dfrac{{{lin(otra)}}}{{{lin(-a)}}}", "factorizamos"),
                   (SIMP, rf"{L(str(a))} f(x) = {n(val)}", "límite finito: evitable"))
    cuerpo += texto(CONJ, rf"En $x = {-a}$ el numerador vale ${en_menos}$: salto infinito.")
    res = rf"$\res{{k = {k}}}$"
    return enun, cuerpo + rf"\par\nobreak\vspace{{2pt}}Solución: {res}.", res


def sol_ab_intervalo():
    """x² + ax (−1 ≤ x < 2), b + √(x − 2) (2 ≤ x ≤ 11): continua y f(−1) = f(11)."""
    a, b = sp.symbols("a b")
    s = sp.solve([4 + 2 * a - b, (1 - a) - (b + 3)], [a, b])
    assert s == {a: -2, b: 0}
    enun = (r"Halla $a$ y $b$ si $f(x) = \begin{cases} x^2 + ax & \text{si } -1 \le x < 2 \\ b + \sqrt{x - 2} & \text{si } 2 \le x \le 11"
            r" \end{cases}$ es continua y $f(-1) = f(11)$.")
    cuerpo = pasos(r"\text{Continua en } x = 2 \text{ y } f(-1) = f(11)",
                   (SUST, r"4 + 2a = b + 0", "laterales en $x = 2$"),
                   (FACT, r"1 - a = b + 3", "$f(-1) = f(11)$"),
                   (SIMP, r"1 - a = 4 + 2a + 3 \;\Rightarrow\; a = -2,\; b = 0", "sustituimos $b$"))
    cuerpo += texto(SIMP, r"Comprobación: $f(-1) = 1 + 2 = 3$ y $f(11) = 0 + 3 = 3$.")
    res = r"$\res{a = -2}$, $\res{b = 0}$"
    return enun, cuerpo + rf"\par\nobreak\vspace{{2pt}}Solución: {res}.", res


def sol_p_asintota(r, s):
    """(x² − p²)/((x − r)(x − s)): una sola AV si el numerador anula uno de los dos factores."""
    den = sp.expand((X - r) * (X - s))
    for raiz, queda in ((r, s), (s, r)):
        p = sp.Symbol("p")
        f = (X**2 - raiz**2) / den
        assert sp.limit(f, X, raiz).is_finite and not sp.limit(f, X, queda).is_finite
    enun = rf"¿Para qué valores de $p$ tiene $f(x) = \dfrac{{x^2 - p^2}}{{{tx(den)}}}$ una sola asíntota vertical?"
    cuerpo = pasos(rf"{tx(den)} = ({lin(r)})({lin(s)})",
                   (FACT, rf"p^2 = {r * r} \;\Rightarrow\; p = \pm {abs(r)}", f"anula también $x = {r}$"),
                   (SIMP, rf"f(x) = \dfrac{{{lin(-r)}}}{{{lin(s)}}}", f"evitable en ${r}$; AV $x = {s}$"),
                   (CONJ, rf"p^2 = {s * s} \;\Rightarrow\; p = \pm {abs(s)}", f"anula también $x = {s}$"),
                   (SUST, rf"f(x) = \dfrac{{{lin(-s)}}}{{{lin(r)}}}", f"evitable en ${s}$; AV $x = {r}$"))
    res = rf"$\res{{p = \pm {abs(r)}}}$ o $\res{{p = \pm {abs(s)}}}$"
    return enun, cuerpo + rf"\par\nobreak\vspace{{2pt}}Solución: {res}.", res


def sol_ab_continua(h, v):
    """(x² + ax + b)/(x − h) si x ≠ h, v si x = h: continua."""
    a = v - 2 * h
    b = -h * h - a * h
    f = (X**2 + a * X + b) / (X - h)
    comprueba(f, h, v)
    enun = (rf"Calcula $a$ y $b$ para que $f(x) = \begin{{cases}} \dfrac{{x^2 + ax + b}}{{{lin(h)}}} & \text{{si }} x \neq {h} \\"
            rf" {v} & \text{{si }} x = {h} \end{{cases}}$ sea continua.")
    cuerpo = pasos(rf"{L(str(h))}\dfrac{{x^2 + ax + b}}{{{lin(h)}}} = {v}",
                   (SUST, rf"{h * h} {'+' if h > 0 else '-'} {'' if abs(h) == 1 else abs(h)}a + b = 0", "el numerador se anula en $x = %d$" % h),
                   (FACT, rf"x^2 + ax + b = ({lin(h)})(x {'+' if h > 0 else '-'} {abs(h)} + a)", "factorizamos"),
                   (SIMP, rf"{2 * h} + a = {v} \;\Rightarrow\; a = {a},\; b = {b}", "límite $= f(%d)$" % h))
    res = rf"$\res{{a = {a}}}$, $\res{{b = {b}}}$"
    return enun, cuerpo + rf"\par\nobreak\vspace{{2pt}}Solución: {res}.", res


SOLVERS = {"factor": sol_factor, "conj0": sol_conj0, "grado": sol_grado, "grado_raiz": sol_grado_raiz,
           "conjinf": sol_conjinf, "potexp": sol_potexp, "expcoc": sol_expcoc, "param_p": sol_param_p,
           "asint_h": sol_asint_h, "asint_ob": sol_asint_ob, "agujero": sol_agujero, "clasifica": sol_clasifica,
           "trozos": sol_trozos, "k_evitable": sol_k_evitable, "ab_intervalo": sol_ab_intervalo,
           "p_asintota": sol_p_asintota, "ab_continua": sol_ab_continua}


def solucion(tipo, *dato):
    if tipo == "factor":
        a, N, D = dato
        return sol_factor(a, sp.sympify(N), sp.sympify(D))
    if tipo == "grado":
        return sol_grado(sp.sympify(dato[0]), sp.sympify(dato[1]))
    return SOLVERS[tipo](*dato)


EJERCICIOS = {
    1: ("factor", 3, "x + 2", "x + 3"),
    2: ("factor", -1, "x**2 - x + 1", "x + 2"),
    3: ("conj0", 3, 2, 1),
    4: ("grado", "4*x**3 - x", "2*x**3 + 5*x**2"),
    5: ("grado_raiz", 9, 1, 1, 3),
    6: ("conjinf", -8),
    7: ("potexp", 2, 3),
    8: ("expcoc", 3, 2),
    9: ("param_p", 1, -3),
    10: ("asint_h", 3, -1, 2),
    11: ("asint_ob", 1, 1),
    12: ("agujero", 2, -2, -1),
    13: ("clasifica", 2),
    14: ("trozos",),
    15: ("k_evitable", 3, 6),
    16: ("ab_intervalo",),
    17: ("p_asintota", 2, -1),
    18: ("ab_continua", 1, 5),
}
EJEMPLO = ("factor", 2, "x - 1", "x + 2")


# ---------------------------------------------------------------------------
# Recetas para el generador de exámenes
# ---------------------------------------------------------------------------
def _n1(r):
    t = r.choice(["factor", "conj0", "grado", "conjinf"])
    if t == "factor":
        a = r.choice([-3, -2, -1, 1, 2, 3, 4])
        s, u = r.sample([v for v in range(-5, 6) if v != a], 2)
        return ("factor", a, f"x - ({s})", f"x - ({u})")
    if t == "conj0":
        rr = r.choice([2, 3])
        a = r.choice([1, 2, 3, 5])
        return ("conj0", rr * rr - a, rr, a) if rr * rr - a > 0 else ("conj0", 3, 2, 1)
    if t == "grado":
        A, B = r.choice([(2, 1), (6, 3), (4, 2), (3, 6), (5, 10), (8, 4)])
        return ("grado", f"{A}*x**2 - {r.randint(1, 7)}*x", f"{B}*x**2 + {r.randint(1, 7)}")
    return ("conjinf", r.choice([-10, -6, -4, 2, 4, 6, 10]))


def _n2(r):
    t = r.choice(["potexp", "expcoc", "param_p", "asint_h", "asint_ob", "agujero"])
    if t == "potexp":
        return ("potexp", r.choice([2, 3]), r.choice([2, 3]))
    if t == "expcoc":
        return ("expcoc", r.choice([2, 3]), r.choice([1, 2, 3]))
    if t == "param_p":
        a = r.choice([1, 2, 3])
        q = r.choice([v for v in range(-12, 13) if v and v % a == 0 and v != -a * a])
        return ("param_p", a, q)
    if t == "asint_h":
        return ("asint_h", r.choice([1, 2, 3]), r.choice([-3, -1, 1, 4]), r.choice([-2, 1, 3]))
    if t == "asint_ob":
        return ("asint_ob", r.choice([1, 3, -4]), r.choice([1, 2, -1]))
    return ("agujero", r.choice([1, 2, 3]), r.choice([-2, 0, 4]), r.choice([-1, -3]))


def _n3(r):
    t = r.choice(["clasifica", "k_evitable", "p_asintota", "ab_continua"])
    if t == "clasifica":
        return ("clasifica", r.choice([1, 2, 3]))
    if t == "k_evitable":
        a = r.choice([1, 2, 3])
        return ("k_evitable", a, r.choice([v for v in (-6, -4, 2, 3, 6, 8) if v % a == 0 and v != a * a]))
    if t == "p_asintota":
        return ("p_asintota", r.choice([2, 3]), r.choice([-1, -2]))
    return ("ab_continua", r.choice([1, 2, -1]), r.choice([3, 4, 5, 6]))


RECETAS = [
    {"id": "limites-indeterminaciones", "nivel": 1, "ejemplos": [1, 2, 3, 4, 5, 6],
     "descripcion": "Indeterminaciones 0/0, ∞/∞ e ∞ − ∞", "crear": _n1},
    {"id": "limites-potencias-parametro-asintotas", "nivel": 2, "ejemplos": [7, 8, 9, 10, 11, 12],
     "descripcion": "Límites con potencias, parámetro para un límite finito y asíntotas", "crear": _n2},
    {"id": "continuidad-discontinuidades-parametros", "nivel": 3, "ejemplos": [13, 14, 15, 16, 17, 18],
     "descripcion": "Clasificar discontinuidades y hallar parámetros de continuidad", "crear": _n3},
]


def valido(receta, item, lineas=None, resultado=None):
    try:
        solucion(*item)
    except (AssertionError, ZeroDivisionError, ValueError, TypeError):
        return False
    return True


def ejercicio(receta, item):
    if not valido(receta, item):
        return None
    e, sol, res = solucion(*item)[:3]
    return {"enunciado": e, "solucion": sol, "resumen": res}


FICHA_APROBADA = EJERCICIOS
