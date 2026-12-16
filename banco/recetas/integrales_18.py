"""Ejercicios de la ficha integrales-18 · Derivadas: reglas de derivación (2º Bachillerato CCSS). Ficha Nº 185.

Pedida por el usuario con su tabla de reglas (sin trigonometría, es de CCSS); el nivel avanzado, con ejercicios
grandes que combinan varias reglas.
- N1: reglas directas (potencias, raíces, exponenciales, logaritmos).
- N2: producto, cociente y regla de la cadena.
- N3 (cambiado a petición del usuario): regla de la cadena varias veces seguidas, de fuera hacia dentro,
  una capa por paso (fuera en rojo, medio en ámbar, dentro en azul).
Cada paso va en el color de lo que se hace (nota del mismo color, nunca gris):
reescribir en ámbar, regla en azul, cadena en rojo y simplificar en verde.
Cada derivada se comprueba con SymPy: f′ calculada = resultado escrito.
"""
import sympy as sp

from recetas.proporcionalidad_directa import AMBAR, AZUL, ROJO, VERDE

MOTOR = None
X = sp.Symbol("x", positive=True)

FICHA = {
    "id": "integrales-18",
    "titulo": "Derivadas: reglas de derivación",
    "curso": "2º Bachillerato",
    "bloque": "Integrales y Derivadas",
    "instruccion": "Deriva",
}

PREP, REGLA, CADENA, SIMP = AMBAR, AZUL, ROJO, VERDE


def nota(c, t):
    return rf"{{\scriptstyle\color{{{c}}}\text{{{t}}}}}"


def pasos(inicio, filas):
    out = [inicio + " &"]
    for c, t, nt in filas:
        out.append(rf"{{\color{{{c}}}{t}}} & " + (nota(c, nt) if nt else ""))
    s = out[0]
    for a, b in zip(out, out[1:]):
        s += (r" \\[8pt] " if ("frac" in a and "frac" in b) else r" \\[6pt] " if ("frac" in a or "frac" in b) else r" \\[3pt] ") + b
    return r"{\renewcommand{\arraystretch}{1.1}$\begin{array}[t]{@{}l@{\enskip}l@{}}" + s + r"\end{array}$}"


def comprueba(f, d):
    assert sp.simplify(sp.diff(f, X) - d) == 0, (f, d)


def sol(f, f_tex, filas, res_tex, d):
    comprueba(f, d)
    enun = f"$f(x) = {f_tex}$"
    cuerpo = pasos(f"f(x) = {f_tex}", filas) + rf"\par\nobreak\vspace{{2pt}}Solución: $\res{{f'(x) = {res_tex}}}$."
    return enun, cuerpo, rf"$\res{{f'(x) = {res_tex}}}$"


# ── tipos con parámetros (también para el banco) ──
def sg(v, primero=False):
    if primero:
        return "-" if v < 0 else ""
    return " - " if v < 0 else " + "


def poli_tex(cs):
    """cs = [(coef, exp)] → LaTeX."""
    out = ""
    for i, (c, e) in enumerate(cs):
        a = abs(c)
        mono = ("" if a == 1 and e else str(a)) + ("" if e == 0 else ("x" if e == 1 else f"x^{{{e}}}"))
        out += sg(c, i == 0) + mono
    return out


def sol_polinomio(*cs):
    f = sum(c * X**e for c, e in cs)
    paso = "".join(sg(c, i == 0) + (f"{abs(c)} \\cdot {e}x^{{{e - 1}}}" if e > 2 else
                                     (f"{abs(c)} \\cdot 2x" if e == 2 else str(abs(c))))
                   for i, (c, e) in enumerate([t for t in cs if t[1] > 0]))
    der = [(c * e, e - 1) for c, e in cs if e > 0]
    return sol(f, poli_tex(cs), [(REGLA, f"f'(x) = {paso}", r"potencia: $n x^{n-1}$"),
                                 (SIMP, f"= {poli_tex(der)}", "operamos")],
               poli_tex(der), sp.diff(f, X))


def lin_tex(a, b):
    return poli_tex([(a, 1)] + ([(b, 0)] if b else []))


def sol_cociente(a, b, c, d):
    """(ax + b)/(cx + d) → (ad − bc)/(cx + d)²."""
    k = a * d - b * c
    assert k != 0
    f = (a * X + b) / (c * X + d)
    num, den = lin_tex(a, b), lin_tex(c, d)
    filas = [(REGLA, rf"f'(x) = \dfrac{{{a}({den}) - ({num}) \cdot {c}}}{{({den})^2}}", r"cociente: $\frac{u'v - uv'}{v^2}$"),
             (SIMP, rf"= \dfrac{{{k}}}{{({den})^2}}", "operamos")]
    return sol(f, rf"\dfrac{{{num}}}{{{den}}}", filas, rf"\dfrac{{{k}}}{{({den})^2}}", k / (c * X + d) ** 2)


def sol_cadena_pot(cs, m):
    """(polinomio)^m."""
    g = sum(c * X**e for c, e in cs)
    gd = sp.diff(g, X)
    dt = poli_tex([(c * e, e - 1) for c, e in cs if e > 0])
    gt = poli_tex(cs)
    res = rf"{m}({gt})^{{{m - 1}}}({dt})"
    return sol(g**m, f"({gt})^{{{m}}}", [(CADENA, f"f'(x) = {res}", r"cadena: $n f^{n-1} \cdot f'$")], res, m * g ** (m - 1) * gd)


def sol_cadena_exp(cs):
    g = sum(c * X**e for c, e in cs)
    gt, dt = poli_tex(cs), poli_tex([(c * e, e - 1) for c, e in cs if e > 0])
    res = rf"({dt})\, e^{{{gt}}}"
    return sol(sp.exp(g), f"e^{{{gt}}}", [(CADENA, rf"f'(x) = e^{{{gt}}} \cdot ({dt})", r"cadena: $(e^f)' = e^f \cdot f'$")],
               res, sp.diff(g, X) * sp.exp(g))


# ── ejercicios de la ficha escritos a mano (los pasos se comprueban con el resultado) ──
def fijo(i):
    x = X
    E = sp.exp
    if i == 2:
        return sol(2 / x**3 + sp.sqrt(x), r"\dfrac{2}{x^3} + \sqrt{x}",
                   [(PREP, r"= 2x^{-3} + x^{1/2}", "en forma de potencia"),
                    (REGLA, r"f'(x) = -6x^{-4} + \tfrac{1}{2}x^{-1/2}", "potencia"),
                    (SIMP, r"= -\dfrac{6}{x^4} + \dfrac{1}{2\sqrt{x}}", "sin exponentes negativos")],
                   r"-\dfrac{6}{x^4} + \dfrac{1}{2\sqrt{x}}", -6 / x**4 + 1 / (2 * sp.sqrt(x)))
    if i == 3:
        return sol(sp.cbrt(x**2), r"\sqrt[3]{x^2}",
                   [(PREP, r"= x^{2/3}", "en forma de potencia"),
                    (REGLA, r"f'(x) = \tfrac{2}{3}x^{-1/3}", "potencia"),
                    (SIMP, r"= \dfrac{2}{3\sqrt[3]{x}}", "volvemos a la raíz")],
                   r"\dfrac{2}{3\sqrt[3]{x}}", 2 / (3 * sp.cbrt(x)))
    if i == 4:
        return sol(x**2 * sp.sqrt(x), r"x^2\sqrt{x}",
                   [(PREP, r"= x^{2} \cdot x^{1/2} = x^{5/2}", "sumamos exponentes"),
                    (REGLA, r"f'(x) = \tfrac{5}{2}x^{3/2}", "potencia"),
                    (SIMP, r"= \tfrac{5}{2}\,x\sqrt{x}", r"$x^{3/2} = x\sqrt{x}$")],
                   r"\tfrac{5}{2}\,x\sqrt{x}", sp.Rational(5, 2) * x * sp.sqrt(x))
    if i == 5:
        return sol(4 * E(x) - 3 * sp.log(x), r"4e^x - 3\ln x",
                   [(REGLA, r"f'(x) = 4e^x - 3 \cdot \dfrac{1}{x}", r"$(e^x)' = e^x$, $(\ln x)' = \frac{1}{x}$"),
                    (SIMP, r"= 4e^x - \dfrac{3}{x}", "operamos")],
                   r"4e^x - \dfrac{3}{x}", 4 * E(x) - 3 / x)
    if i == 6:
        return sol(5**x + sp.log(x, 2), r"5^x + \log_2 x",
                   [(REGLA, r"f'(x) = 5^x \ln 5 + \dfrac{1}{x \ln 2}", r"$(a^x)' = a^x \ln a$, $(\log_a x)' = \frac{1}{x \ln a}$")],
                   r"5^x \ln 5 + \dfrac{1}{x \ln 2}", 5**x * sp.log(5) + 1 / (x * sp.log(2)))
    if i == 7:
        return sol((x**2 + 1) * E(x), r"(x^2 + 1)\,e^x",
                   [(REGLA, r"f'(x) = 2x \cdot e^x + (x^2 + 1) \cdot e^x", "producto: $u'v + uv'$"),
                    (SIMP, r"= e^x(x^2 + 2x + 1)", "factor común $e^x$"),
                    (SIMP, r"= e^x(x + 1)^2", "cuadrado de una suma")],
                   r"e^x(x + 1)^2", E(x) * (x + 1)**2)
    if i == 8:
        return sol(x**2 * sp.log(x), r"x^2 \ln x",
                   [(REGLA, r"f'(x) = 2x \ln x + x^2 \cdot \dfrac{1}{x}", "producto: $u'v + uv'$"),
                    (SIMP, r"= 2x\ln x + x = x(2\ln x + 1)", "factor común $x$")],
                   r"x(2\ln x + 1)", x * (2 * sp.log(x) + 1))
    if i == 11:
        return sol(sp.sqrt(x**2 + 4 * x), r"\sqrt{x^2 + 4x}",
                   [(CADENA, r"f'(x) = \dfrac{2x + 4}{2\sqrt{x^2 + 4x}}", r"cadena: $(\sqrt{f})' = \frac{f'}{2\sqrt{f}}$"),
                    (SIMP, r"= \dfrac{x + 2}{\sqrt{x^2 + 4x}}", "simplificamos el $2$")],
                   r"\dfrac{x + 2}{\sqrt{x^2 + 4x}}", (x + 2) / sp.sqrt(x**2 + 4 * x))
    # Nivel 3: regla de la cadena varias veces seguidas, de fuera hacia dentro (una capa por paso, cada capa en su color)
    FUERA, MEDIO, DENTRO = CADENA, PREP, REGLA
    if i == 13:
        return sol(E(sp.sqrt(x**2 + 1)), r"e^{\sqrt{x^2 + 1}}",
                   [(FUERA, r"f'(x) = e^{\sqrt{x^2 + 1}} \cdot \big(\sqrt{x^2 + 1}\big)'", r"fuera: $(e^f)' = e^f \cdot f'$"),
                    (MEDIO, r"= e^{\sqrt{x^2 + 1}} \cdot \dfrac{(x^2 + 1)'}{2\sqrt{x^2 + 1}}", r"medio: $(\sqrt{f})' = \frac{f'}{2\sqrt{f}}$"),
                    (DENTRO, r"= e^{\sqrt{x^2 + 1}} \cdot \dfrac{2x}{2\sqrt{x^2 + 1}}", r"dentro: $(x^2 + 1)' = 2x$"),
                    (SIMP, r"= \dfrac{x\,e^{\sqrt{x^2 + 1}}}{\sqrt{x^2 + 1}}", "simplificamos el $2$")],
                   r"\dfrac{x\,e^{\sqrt{x^2 + 1}}}{\sqrt{x^2 + 1}}", x * E(sp.sqrt(x**2 + 1)) / sp.sqrt(x**2 + 1))
    if i == 14:
        return sol(sp.sqrt(sp.log(x**2 + 1)), r"\sqrt{\ln(x^2 + 1)}",
                   [(FUERA, r"f'(x) = \dfrac{\big(\ln(x^2 + 1)\big)'}{2\sqrt{\ln(x^2 + 1)}}", r"fuera: $(\sqrt{f})' = \frac{f'}{2\sqrt{f}}$"),
                    (MEDIO, r"= \dfrac{1}{2\sqrt{\ln(x^2 + 1)}} \cdot \dfrac{(x^2 + 1)'}{x^2 + 1}", r"medio: $(\ln f)' = \frac{f'}{f}$"),
                    (DENTRO, r"= \dfrac{1}{2\sqrt{\ln(x^2 + 1)}} \cdot \dfrac{2x}{x^2 + 1}", "dentro: $2x$"),
                    (SIMP, r"= \dfrac{x}{(x^2 + 1)\sqrt{\ln(x^2 + 1)}}", "simplificamos el $2$")],
                   r"\dfrac{x}{(x^2 + 1)\sqrt{\ln(x^2 + 1)}}", x / ((x**2 + 1) * sp.sqrt(sp.log(x**2 + 1))))
    if i == 15:
        return sol(sp.log(2 * x + 1)**3, r"\ln^3(2x + 1)",
                   [(PREP, r"= \big[\ln(2x + 1)\big]^3", "es una potencia"),
                    (FUERA, r"f'(x) = 3\ln^2(2x + 1) \cdot \big(\ln(2x + 1)\big)'", r"fuera: $(f^n)' = n f^{n-1} \cdot f'$"),
                    (REGLA, r"= 3\ln^2(2x + 1) \cdot \dfrac{2}{2x + 1}", r"medio y dentro: $\frac{(2x + 1)'}{2x + 1}$"),
                    (SIMP, r"= \dfrac{6\ln^2(2x + 1)}{2x + 1}", "operamos")],
                   r"\dfrac{6\ln^2(2x + 1)}{2x + 1}", 6 * sp.log(2 * x + 1)**2 / (2 * x + 1))
    if i == 16:
        return sol(sp.log(sp.log(x**2 + 3)), r"\ln\big(\ln(x^2 + 3)\big)",
                   [(FUERA, r"f'(x) = \dfrac{\big(\ln(x^2 + 3)\big)'}{\ln(x^2 + 3)}", r"fuera: $(\ln f)' = \frac{f'}{f}$"),
                    (MEDIO, r"= \dfrac{1}{\ln(x^2 + 3)} \cdot \dfrac{2x}{x^2 + 3}", r"medio y dentro: $\frac{2x}{x^2 + 3}$"),
                    (SIMP, r"= \dfrac{2x}{(x^2 + 3)\ln(x^2 + 3)}", "multiplicamos")],
                   r"\dfrac{2x}{(x^2 + 3)\ln(x^2 + 3)}", 2 * x / ((x**2 + 3) * sp.log(x**2 + 3)))
    if i == 17:
        return sol(E((x**2 - 1)**3), r"e^{(x^2 - 1)^3}",
                   [(FUERA, r"f'(x) = e^{(x^2 - 1)^3} \cdot \big((x^2 - 1)^3\big)'", r"fuera: $(e^f)' = e^f \cdot f'$"),
                    (MEDIO, r"= e^{(x^2 - 1)^3} \cdot 3(x^2 - 1)^2 \cdot (x^2 - 1)'", r"medio: $(f^3)' = 3f^2 \cdot f'$"),
                    (DENTRO, r"= e^{(x^2 - 1)^3} \cdot 3(x^2 - 1)^2 \cdot 2x", "dentro: $2x$"),
                    (SIMP, r"= 6x(x^2 - 1)^2 e^{(x^2 - 1)^3}", "ordenamos")],
                   r"6x(x^2 - 1)^2 e^{(x^2 - 1)^3}", 6 * x * (x**2 - 1)**2 * E((x**2 - 1)**3))
    if i == 18:
        return sol(sp.log(x**2 + E(3 * x))**2, r"\ln^2\big(x^2 + e^{3x}\big)",
                   [(PREP, r"= \big[\ln(x^2 + e^{3x})\big]^2", "es una potencia"),
                    (FUERA, r"f'(x) = 2\ln(x^2 + e^{3x}) \cdot \big(\ln(x^2 + e^{3x})\big)'", r"fuera: $(f^2)' = 2f \cdot f'$"),
                    (MEDIO, r"= 2\ln(x^2 + e^{3x}) \cdot \dfrac{(x^2 + e^{3x})'}{x^2 + e^{3x}}", r"medio: $(\ln f)' = \frac{f'}{f}$"),
                    (DENTRO, r"= 2\ln(x^2 + e^{3x}) \cdot \dfrac{2x + 3e^{3x}}{x^2 + e^{3x}}", r"dentro: $(e^{3x})' = 3e^{3x}$"),
                    (SIMP, r"= \dfrac{2(2x + 3e^{3x})\ln(x^2 + e^{3x})}{x^2 + e^{3x}}", "ordenamos")],
                   r"\frac{2(2x + 3e^{3x})\ln(x^2 + e^{3x})}{x^2 + e^{3x}}",
                   2 * (2 * x + 3 * E(3 * x)) * sp.log(x**2 + E(3 * x)) / (x**2 + E(3 * x)))
    if i == 0:   # ejemplo resuelto
        return sol(x**3 * E(2 * x), r"x^3 e^{2x}",
                   [(REGLA, r"f'(x) = 3x^2 e^{2x} + x^3 \cdot 2e^{2x}", "producto y cadena"),
                    (SIMP, r"= x^2 e^{2x}(3 + 2x)", "factor común")],
                   r"x^2 e^{2x}(3 + 2x)", x**2 * E(2 * x) * (3 + 2 * x))
    raise KeyError(i)


SOLVERS = {"polinomio": sol_polinomio, "cociente": sol_cociente, "cadena_pot": sol_cadena_pot,
           "cadena_exp": sol_cadena_exp, "fijo": fijo}


def solucion(tipo, *dato):
    return SOLVERS[tipo](*dato)


EJERCICIOS = {
    1: ("polinomio", (3, 4), (-5, 2), (7, 1), (-2, 0)),
    2: ("fijo", 2), 3: ("fijo", 3), 4: ("fijo", 4), 5: ("fijo", 5), 6: ("fijo", 6),
    7: ("fijo", 7), 8: ("fijo", 8),
    9: ("cociente", 2, -1, 1, 3),
    10: ("cadena_pot", ((1, 2), (-3, 1)), 5),
    11: ("fijo", 11),
    12: ("cadena_exp", ((1, 2), (-3, 1))),
    13: ("fijo", 13), 14: ("fijo", 14), 15: ("fijo", 15), 16: ("fijo", 16), 17: ("fijo", 17), 18: ("fijo", 18),
}
EJEMPLO = ("fijo", 0)


# ---------------------------------------------------------------------------
# Recetas para el generador de exámenes
# ---------------------------------------------------------------------------
def _n1(r):
    if r.random() < 0.7:
        g = sorted(r.sample([5, 4, 3, 2], 2), reverse=True)
        return ("polinomio", (r.choice([2, 3, 4, -2]), g[0]), (r.choice([-6, -5, 3, 7]), g[1]),
                (r.choice([-4, 5, 9]), 1), (r.choice([-3, 2, 8]), 0))
    return ("fijo", r.choice([2, 3, 4, 5, 6]))


def _n2(r):
    t = r.choice(["cociente", "cadena_pot", "cadena_exp", "fijo"])
    if t == "cociente":
        a, c = r.choice([1, 2, 3]), r.choice([1, 2])
        b, d = r.choice([-5, -1, 2, 4]), r.choice([-3, 1, 3, 5])
        return ("cociente", a, b, c, d) if a * d != b * c else ("cociente", 2, -1, 1, 3)
    if t == "cadena_pot":
        return ("cadena_pot", ((1, 2), (r.choice([-4, -1, 2, 5]), 1)), r.choice([3, 4, 6]))
    if t == "cadena_exp":
        return ("cadena_exp", ((r.choice([1, 2, -1]), 2), (r.choice([-5, 3, 4]), 1)))
    return ("fijo", r.choice([7, 8, 11]))


RECETAS = [
    {"id": "derivadas-reglas-directas", "nivel": 1, "ejemplos": [1, 2, 3, 4, 5, 6],
     "descripcion": "Reglas directas: potencias, raíces, exponenciales y logaritmos", "crear": _n1},
    {"id": "derivadas-producto-cociente-cadena", "nivel": 2, "ejemplos": [7, 8, 9, 10, 11, 12],
     "descripcion": "Producto, cociente y regla de la cadena", "crear": _n2},
    {"id": "derivadas-cadena-encadenada", "nivel": 3, "ejemplos": [13, 14, 15, 16, 17, 18],
     "descripcion": "Regla de la cadena varias veces seguidas (funciones dentro de funciones)", "crear": lambda r: ("fijo", r.randint(13, 18))},
]


def valido(receta, item, lineas=None, resultado=None):
    try:
        solucion(*item)
    except (AssertionError, KeyError, ZeroDivisionError):
        return False
    return True


def ejercicio(receta, item):
    if not valido(receta, item):
        return None
    e, s, res = solucion(*item)
    return {"enunciado": e, "solucion": s, "resumen": res}


FICHA_APROBADA = EJERCICIOS
