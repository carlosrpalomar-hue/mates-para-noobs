"""Ejercicios de la ficha ecuaciones-18-3eso · Repaso general de ecuaciones (3º ESO). Ficha Nº 134.

Adaptación a 3º de la Nº 31 (ecuaciones-18, de 4º), sin repetir sus ejercicios. En 3º solo entran las
ecuaciones de 1.º y 2.º grado (las bicuadradas, racionales e irracionales son de 4º).

Motor propio para «preparar y resolver» una ecuación de grado 1 o 2, paso a paso:
  1. quitar denominadores (multiplicar por el m.c.m.);
  2. desarrollar productos e identidades notables;
  3. quitar paréntesis;  4. reducir;
  5. pasar todo a un lado (grado 2: ax² + bx + c = 0, con a > 0 y simplificada) o dejar ax = b (grado 1);
  6. resolver: despejar, x = ±√, factor común x o la fórmula con el discriminante;
  7. comprobar cada solución en la ecuación del enunciado (los dos miembros valen lo mismo).
Una ecuación es (izquierda, derecha); cada lado, una tupla de términos (k, factores, den) = k·(producto de
los factores)/den, y cada factor un polinomio (c0, c1, c2).

Todo son ecuaciones que resolver; lo único distinto es el ejercicio 12: cuántas soluciones tiene cada
ecuación, con el discriminante. El Nivel 3 junta todo: denominadores con paréntesis, productos e identidades.
"""
from fractions import Fraction as F
from math import gcd, isqrt, lcm

MOTOR = None

FICHA = {
    "id": "ecuaciones-18-3eso",
    "titulo": "Repaso general de ecuaciones",
    "curso": "3º ESO",
    "bloque": "Ecuaciones y Sistemas",
    "instruccion": "Resuelve",
}

AZUL, VERDE, ROJO, GRIS, AMBAR = "mpnBlue", "mpnGreen", "mpnRed", "mpnMuted", "mpnAmberText"


def nota(c, t):
    return f"{{\\scriptstyle\\color{{{c}}}\\text{{{t}}}}}"


def col(c, s):
    return f"{{\\color{{{c}}}{s}}}"


def op(c, s):
    """Un signo de operación en color, con su espacio de operación (: o ±)."""
    return f"\\mathbin{{\\color{{{c}}}{s}}}"


# ---------------------------------------------------------------- polinomios y términos
def p(c0=0, c1=0, c2=0):
    return (F(c0), F(c1), F(c2))


X = p(0, 1)


def pmul(a, b):
    out = [F(0)] * 5
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    assert out[3] == out[4] == 0, "grado mayor que 2"
    return tuple(out[:3])


def pval(a, x):
    return a[0] + a[1] * x + a[2] * x * x


def t(k, *factores, den=1):
    return (F(k), tuple(factores), den)


def tval(term, x):
    k, fs, den = term
    v = k
    for f in fs:
        v *= pval(f, x)
    return v / den


def lval(lado, x):
    return sum((tval(term, x) for term in lado), F(0))


def tpoly(term):
    k, fs, den = term
    out = p(1)
    for f in fs:
        out = pmul(out, f)
    return tuple(c * k / den for c in out)


def lpoly(lado):
    out = [F(0)] * 3
    for term in lado:
        for i, c in enumerate(tpoly(term)):
            out[i] += c
    return tuple(out)


def frac(v, tf="dfrac"):
    v = F(v)
    if v.denominator == 1:
        return str(v.numerator)
    s = "-" if v < 0 else ""
    return f"{s}\\{tf}{{{abs(v.numerator)}}}{{{v.denominator}}}"


def num_paren(v):
    """Un número dentro de una cuenta: los negativos van entre paréntesis."""
    return f"({frac(v, 'tfrac')})" if v < 0 else frac(v, "tfrac")


def mono(c, g, primero, color=None):
    """Un monomio con su signo; con color, el signo y el monomio van en ese color."""
    c = F(c)
    a = abs(c)
    if g == 0:
        body = frac(a, "tfrac")
    else:
        body = ("" if a == 1 else frac(a, "tfrac")) + ("x" if g == 1 else "x^2")
    if primero:
        out = ("-" if c < 0 else "") + body
        return col(color, out) if color else out
    sg = "-" if c < 0 else "+"
    if color:
        return f"\\mathbin{{\\color{{{color}}}{sg}}} {col(color, body)}"
    return f"{sg} {body}"


def monos_tex(ms):
    """ms: lista de (coef, grado) o (coef, grado, color), en ese orden, sin reducir."""
    ms = [m if len(m) == 3 else (m[0], m[1], None) for m in ms]
    ms = [m for m in ms if m[0] != 0]
    if not ms:
        return "0"
    return " ".join(mono(c, g, i == 0, cl) for i, (c, g, cl) in enumerate(ms))


def poly_monos(a):
    return [(a[g], g) for g in (2, 1, 0) if a[g] != 0]


def poly_tex(a):
    return monos_tex(poly_monos(a))


def es_mono(a):
    return sum(1 for c in a if c != 0) == 1


def fac_tex(a):
    return poly_tex(a) if es_mono(a) else f"({poly_tex(a)})"


def cuerpo(term, ccoef=None, cprod=None):
    """El término sin su signo. ccoef: color del coeficiente; cprod: color de lo que hay dentro del paréntesis."""
    k, fs, den = term
    a = abs(k)
    if not fs:
        num = frac(a, "tfrac") if den == 1 else str(a)
        if ccoef:
            num = col(ccoef, num)
    elif len(fs) == 1 and a == 1 and den > 1:
        num = poly_tex(fs[0])
        if cprod:
            num = col(cprod, num)
    else:
        if len(fs) == 2 and fs[0] == fs[1]:
            prod = f"({poly_tex(fs[0])})^2"
        elif len(fs) == 1 and cprod:
            prod = col(cprod, poly_tex(fs[0])) if es_mono(fs[0]) else f"({col(cprod, poly_tex(fs[0]))})"
        else:
            prod = "".join(fac_tex(f) for f in fs)
        coef = "" if a == 1 else str(a)
        if coef and ccoef:
            coef = col(ccoef, coef)
        num = coef + prod
    return f"\\dfrac{{{num}}}{{{den}}}" if den > 1 else num


def term_tex(term, primero, ccoef=None, cprod=None):
    k, fs, den = term
    if k == 1 and den == 1 and len(fs) == 1:          # un polinomio suelto: sus monomios, cada uno con su signo
        ms = poly_monos(fs[0])
        out = " ".join(mono(c, g, primero and i == 0, cprod) for i, (c, g) in enumerate(ms))
        return out if primero else " " + out
    if primero:
        return ("-" if k < 0 else "") + cuerpo(term, ccoef, cprod)
    return f" {'-' if k < 0 else '+'} " + cuerpo(term, ccoef, cprod)


def lado_tex(lado, cfg=None):
    """cfg: para cada término, (color del coeficiente, color del paréntesis)."""
    if not lado:
        return "0"
    cfg = cfg or [(None, None)] * len(lado)
    return "".join(term_tex(term, i == 0, *c) for i, (term, c) in enumerate(zip(lado, cfg))).strip()


def eq_tex(izq, der, ci=None, cd=None):
    return f"{lado_tex(izq, ci)} = {lado_tex(der, cd)}"


def eq_monos(mi, md):
    return f"{monos_tex(mi)} = {monos_tex(md)}"


# ---------------------------------------------------------------- soluciones limpias
def raiz(q):
    """√q si q ≥ 0 es un cuadrado de fracción; si no, None."""
    q = F(q)
    if q < 0:
        return None
    a, b = isqrt(q.numerator), isqrt(q.denominator)
    return F(a, b) if a * a == q.numerator and b * b == q.denominator else None


def soluciones(P):
    """Soluciones reales de P = 0 (grado 1 o 2), o None si no son racionales."""
    c, b, a = P
    if a == 0:
        assert b != 0
        return [-c / b]
    D = b * b - 4 * a * c
    if D < 0:
        return []
    s = raiz(D)
    if s is None:
        return None
    return sorted({(-b + s) / (2 * a), (-b - s) / (2 * a)}, reverse=True)


def limpia(v, maxden=12, maxabs=60):
    v = F(v)
    return v.denominator <= maxden and abs(v) <= maxabs


# ---------------------------------------------------------------- el motor
# Un color por paso, y la nota de la derecha en ese mismo color:
#   m.c.m. (verde) · productos e identidades (ámbar) · paréntesis (azul) · reducimos (verde) ·
#   transponemos / todo a un lado (rojo) · simplificamos (ámbar) · discriminante (verde) ·
#   despejamos y fórmula (azul). En cada línea va en color lo que ha cambiado en ese paso.
MCM, PROD, PAREN, RED, TRANS, SIMP, DISC, DESP = VERDE, AMBAR, AZUL, VERDE, ROJO, AMBAR, VERDE, AZUL


def reduce_col(ms):
    """Junta los monomios del mismo grado; en color, los que salen de juntar dos o más."""
    s, n = {}, {}
    for c, g in ms:
        s[g] = s.get(g, 0) + c
        n[g] = n.get(g, 0) + 1
    con = [(s[g], g, RED if n[g] > 1 else None) for g in (2, 1, 0) if g in s and s[g] != 0]
    return [(c, g) for c, g, _ in con], con


def pasos_preparar(izq, der):
    """Quita denominadores y paréntesis, desarrolla y reduce. Devuelve (filas, monos izq, monos der)."""
    filas = []
    dens = [term[2] for term in izq + der if term[2] > 1]
    if dens:
        m = 1
        for d_ in dens:
            m = lcm(m, d_)
        cfg = lambda lado: [(MCM if k * m / den != k else None, None) for k, fs, den in lado]
        ci, cd = cfg(izq), cfg(der)
        izq = tuple((k * m / den, fs, 1) for k, fs, den in izq)
        der = tuple((k * m / den, fs, 1) for k, fs, den in der)
        filas.append((eq_tex(izq, der, ci, cd), nota(MCM, f"por el m.c.m. = {m}")))
    if any(len(fs) >= 2 for _, fs, _ in izq + der):
        ident = any(len(fs) == 2 and (fs[0] == fs[1] or (fs[0][2] == fs[1][2] == 0 and fs[0][1] == fs[1][1]
                                                          and fs[0][0] == -fs[1][0] != 0)) for _, fs, _ in izq + der)

        def junta(lado):
            out, cfg = [], []
            for k, fs, den in lado:
                if len(fs) >= 2:
                    pr = p(1)
                    for f in fs:
                        pr = pmul(pr, f)
                    out.append((k, (pr,), den))
                    cfg.append((None, PROD))
                else:
                    out.append((k, fs, den))
                    cfg.append((None, None))
            return tuple(out), cfg
        (izq, ci), (der, cd) = junta(izq), junta(der)
        filas.append((eq_tex(izq, der, ci, cd), nota(PROD, "identidades notables" if ident else "multiplicamos")))

    def paren(k, fs):
        return bool(fs) and not es_mono(fs[0]) and k != 1

    def monos(lado, color=False):
        out = []
        for k, fs, den in lado:
            pr = p(1)
            for f in fs:
                pr = pmul(pr, f)
            cl = PAREN if color and paren(k, fs) else None
            out += [(k * c / den, g, cl) if color else (k * c / den, g) for c, g in poly_monos(pr)]
        return out
    hay_paren = any(paren(k, fs) for k, fs, _ in izq + der)
    mi, md = monos(izq), monos(der)
    if hay_paren:
        filas.append((eq_monos(monos(izq, True), monos(der, True)), nota(PAREN, "quitamos paréntesis")))
    (ri, ci), (rd, cd) = reduce_col(mi), reduce_col(md)
    if (ri, rd) != ([m_ for m_ in mi if m_[0] != 0], [m_ for m_ in md if m_[0] != 0]):
        filas.append((eq_monos(ci, cd), nota(RED, "reducimos")))
    return filas, ri, rd


def pasos_resolver(P, ri, rd):
    """P: polinomio (c0, c1, c2) con P = 0 (P = ri − rd). ri, rd: los dos miembros tal como están escritos ahora.
    Devuelve (filas, soluciones)."""
    filas = []
    if P[2] == 0:                                  # grado 1: x a la izquierda, números a la derecha
        izq = [(c, g, None) for c, g in ri if g >= 1] + [(-c, g, TRANS) for c, g in rd if g >= 1]
        der = [(c, g, None) for c, g in rd if g == 0] + [(-c, g, TRANS) for c, g in ri if g == 0]
        if any(m_[2] for m_ in izq + der):
            filas.append((eq_monos(izq, der), nota(TRANS, "transponemos")))
            A = sum((c for c, g, _ in izq if g == 1), F(0))
            B = sum((c for c, _, _ in der), F(0))
            if len(izq) > 1 or len(der) > 1:
                if A == 1:
                    filas.append((f"x = {col(AZUL, frac(B))}", nota(RED, "reducimos")))
                    return filas, [B]
                filas.append((eq_monos([(A, 1, RED if len(izq) > 1 else None)],
                                       [(B, 0, RED if len(der) > 1 else None)] if B != 0 else []), nota(RED, "reducimos")))
        else:
            A, B = P[1], -P[0]
        x = B / A
        if A == 1:
            return filas, [x]
        if A == -1:
            filas.append((f"x = {col(AZUL, frac(x))}", nota(DESP, "cambiamos el signo")))
            return filas, [x]
        div = (f"{frac(B)} {op(DESP, ':')} {col(DESP, num_paren(A))}" if x.denominator == 1
               else f"\\dfrac{{{frac(B, 'tfrac')}}}{{{col(DESP, frac(A, 'tfrac'))}}}")
        filas.append((f"x = {div} = {col(AZUL, frac(x))}", nota(DESP, "despejamos")))
        return filas, [x]
    # grado 2: todo a un lado, a la izquierda (o a la derecha, si así el x² queda positivo)
    c, b, a = P
    if rd:
        if a > 0:
            filas.append((eq_monos([(c_, g, None) for c_, g in ri] + [(-c_, g, TRANS) for c_, g in rd], []),
                          nota(TRANS, "todo a un lado")))
            ms = [(c_, g) for c_, g in ri] + [(-c_, g) for c_, g in rd]
        else:
            filas.append((f"0 = {monos_tex([(c_, g, None) for c_, g in rd] + [(-c_, g, TRANS) for c_, g in ri])}",
                          nota(TRANS, "todo a un lado")))
            ms = [(c_, g) for c_, g in rd] + [(-c_, g) for c_, g in ri]
            a, b, c = -a, -b, -c
        _, con = reduce_col(ms)
        if len(con) < len([m_ for m_ in ms if m_[0] != 0]):
            filas.append((eq_monos(con, []), nota(RED, "reducimos")))
    elif a < 0:
        a, b, c = -a, -b, -c
        filas.append((eq_monos([(v, g, SIMP) for v, g in poly_monos((c, b, a))], []), nota(SIMP, "cambiamos el signo")))
    g = gcd(gcd(int(a), int(b)), int(c)) if all(v.denominator == 1 for v in (a, b, c)) else 1
    if g > 1:
        a, b, c = a / g, b / g, c / g
        filas.append((eq_monos([(v, gr, SIMP) for v, gr in poly_monos((c, b, a))], []), nota(SIMP, f"simplificamos entre {g}")))
    if c == 0:                                     # ax² + bx = 0
        filas.append((f"{col(DISC, 'x')}\\,({poly_tex(p(b, a))}) = 0", nota(DISC, "factor común x")))
        x2 = -b / a
        filas.append((f"x = {col(AZUL, '0')}", nota(DESP, "un factor vale 0")))
        filas.append((f"{poly_tex(p(b, a))} = 0 \\;\\Rightarrow\\; x = {col(AZUL, frac(x2))}", nota(DESP, "el otro factor vale 0")))
        return filas, [F(0), x2]
    if b == 0:                                     # ax² + c = 0
        q = -c / a
        filas.append((f"{poly_tex(p(0, 0, a))} = {col(TRANS, frac(-c))}", nota(TRANS, "transponemos")))
        if a != 1:
            filas.append((f"x^2 = {frac(-c)} {op(DESP, ':')} {col(DESP, num_paren(a))} = {frac(q)}", nota(DESP, "despejamos")))
        if q < 0:
            filas.append((f"\\text{{ningún número al cuadrado da {frac(q)}}}" if q.denominator == 1 else
                          "\\text{ningún cuadrado es negativo}", ""))
            return filas, []
        s = raiz(q)
        filas.append((f"x = \\pm\\sqrt{{{frac(q)}}} = {col(AZUL, chr(92) + 'pm ' + frac(s))}", nota(DESP, "raíz cuadrada")))
        return filas, [s, -s]
    D = b * b - 4 * a * c
    filas.append((f"\\Delta = {num_paren(b)}^2 - 4 \\cdot {num_paren(a)} \\cdot {num_paren(c)} = {col(DISC, frac(D))}",
                  nota(DISC, "discriminante")))
    if D < 0:
        filas.append(("\\Delta < 0", nota(DISC, "no tiene solución")))
        return filas, []
    s = raiz(D)
    assert s is not None
    if D == 0:
        x = -b / (2 * a)
        filas.append((f"x = \\dfrac{{{frac(-b, 'tfrac')}}}{{{frac(2 * a, 'tfrac')}}} = {col(AZUL, frac(x))}",
                      nota(DESP, "solución doble")))
        return filas, [x]
    filas.append((f"x = \\dfrac{{{frac(-b, 'tfrac')} {op(DESP, chr(92) + 'pm')} {col(DESP, frac(s, 'tfrac'))}}}{{{frac(2 * a, 'tfrac')}}}",
                  nota(DESP, "fórmula")))
    xs, partes = [], []
    for sg in (1, -1):
        n = -b + sg * s
        x = n / (2 * a)
        xs.append(x)
        mid = f"\\dfrac{{{frac(n, 'tfrac')}}}{{{frac(2 * a, 'tfrac')}}} = " if (n != x) else ""
        partes.append(f"x = {mid}{col(AZUL, frac(x))}")
    filas.append((",\\quad ".join(partes), ""))
    return filas, xs


def plano(lado):
    """Solo monomios sueltos (sin paréntesis ni denominadores): la comprobación se escribe sustituyendo."""
    return all(den == 1 and (not fs or (len(fs) == 1 and (k == 1 or es_mono(fs[0])))) for k, fs, den in lado)


def lado_monos(lado):
    out = []
    for k, fs, den in lado:
        if not fs:
            out.append((k, 0))
        else:
            out += [(k * c, g) for c, g in poly_monos(fs[0])]
    return out


def sust_tex(ms, x, dentro=False):
    """dentro: va dentro de un paréntesis; si empieza por x, un negativo no necesita otro paréntesis."""
    if not ms:
        return "0"
    v = frac(x, "tfrac")
    vv = f"({v})" if x < 0 or x.denominator != 1 else v
    out = ""
    for i, (c, g) in enumerate(ms):
        s = "-" if c < 0 else ("" if i == 0 else "+")
        a = abs(c)
        if g == 0:
            body = frac(a, "tfrac")
        else:
            pot = (v if dentro and i == 0 and g == 1 and a == 1 and c > 0 else vv) + ("^2" if g == 2 else "")
            body = pot if a == 1 else f"{frac(a, 'tfrac')} \\cdot {pot}"
        out += (s if i == 0 else f" {s} ") + body
    return out


def term_sust(term, x, primero):
    """El término con x sustituida: 3(7 - 2), \\dfrac{(4 - 1)^2}{2}…"""
    k, fs, den = term
    a = abs(k)
    if not fs:
        body = frac(a, "tfrac") if den == 1 else str(a)
    else:
        partes = []
        for f in fs:
            st = sust_tex(poly_monos(f), x)
            if es_mono(f):
                partes.append(st)
            elif len(fs) == 1 and a == 1 and den > 1:      # numerador de una fracción, sin paréntesis
                partes.append(sust_tex(poly_monos(f), x, dentro=True))
            else:
                partes.append(f"({sust_tex(poly_monos(f), x, dentro=True)})")
        if len(fs) == 2 and fs[0] == fs[1]:
            prod = f"{partes[0]}^2" if partes[0].startswith("(") else f"({partes[0]})^2"
        else:
            prod = "".join(partes)
        if a != 1:
            prod = f"{frac(a, 'tfrac')}{prod}" if prod.startswith("(") else f"{frac(a, 'tfrac')} \\cdot {prod}"
        body = prod
    if den > 1:
        body = f"\\dfrac{{{body}}}{{{den}}}"
    if primero:
        return ("-" if k < 0 else "") + body
    return (" - " if k < 0 else " + ") + body


def lado_sust(lado, x):
    if not lado:
        return "0"
    if plano(lado):
        return sust_tex(lado_monos(lado), x)
    return "".join(term_sust(term, x, i == 0) for i, term in enumerate(lado))


def ancho(tex):
    import re
    tex = re.sub(r"\\dfrac\{([^{}]*)\}\{([^{}]*)\}", lambda m: max(m.group(1), m.group(2), key=len), tex)
    return len(re.sub(r"\\[a-zA-Z]+|[{}\s]", "", tex))


def comprobacion(izq, der, xs):
    filas = []
    for i, x in enumerate(xs):
        a, b = lval(izq, x), lval(der, x)
        assert a == b, "la comprobación no sale"
        si, sd = lado_sust(izq, x), lado_sust(der, x)
        va = "{" + frac(a, "tfrac") + "}"
        nt = nota(GRIS, "comprobación") if i == 0 else ""
        if len(der) <= 1 and (not der or not der[0][1]) and der == tuple(d_ for d_ in der if d_[2] == 1):
            filas.append((f"{si} = {sd} \\;\\checkmark", nt))
        elif ancho(si + sd) <= 20:
            filas.append((f"{si} = {va} = {sd} \\;\\checkmark", nt))
        else:
            filas.append((f"{si} = {va}", nt))
            filas.append((f"{sd} = {va} \\;\\checkmark", ""))
    return filas


def res_x(xs):
    if not xs:
        return r"\textbf{Sin solución}"
    if len(xs) == 2 and xs[0] == -xs[1]:
        return f"$\\res{{x = \\pm {frac(abs(xs[0]))}}}$"
    return "$\\res{" + ",\\; ".join(f"x = {frac(x)}" for x in xs) + "}$"


def arr(filas):
    out = ""
    for i, (a, b) in enumerate(filas):
        if i:
            prev = filas[i - 1][0]
            out += r" \\[10pt] " if r"\dfrac" in prev and r"\dfrac" in a else r" \\[7pt] " if r"\dfrac" in prev + a else r" \\[2pt] "
        out += f"{a} & {b}"
    return r"{\renewcommand{\arraystretch}{1.25}$\begin{array}[t]{@{}l@{\enskip}l@{}}" + out + r"\end{array}$}"


def resolver_eq(izq, der):
    f1, ri, rd = pasos_preparar(izq, der)
    P = [F(0)] * 3                                 # la ecuación ya preparada (sin denominadores), no la del enunciado
    for c, g in ri:
        P[g] += c
    for c, g in rd:
        P[g] -= c
    P = tuple(P)
    assert P[1] != 0 or P[2] != 0, "no queda x"
    f2, xs = pasos_resolver(P, ri, rd)
    return f1 + f2, xs, P


# ---------------------------------------------------------------- los ejercicios
def E(izq, der):
    return ("eq", tuple(izq), tuple(der))


EJERCICIOS = {
    # Nivel 1: un ejemplo de cada tipo
    1: E([t(3, p(-2, 1)), t(-2, p(1, 1))], [t(5), t(-2, p(-4, 1))]),
    2: E([t(1, p(1, 1), den=2), t(-1, p(-2, 1), den=3)], [t(2)]),
    3: E([t(2, p(0, 0, 1)), t(-50)], []),
    4: E([t(3, p(0, 0, 1))], [t(12, X)]),
    5: E([t(1, p(-12, -1, 1))], []),
    6: E([t(1, p(3, -7, 2))], []),
    # Nivel 2: hay que preparar la ecuación
    7: E([t(1, p(3, 1), den=4), t(-1, p(-1, 2), den=6)], [t(1, p(-5, 1), den=3), t(-2)]),
    8: E([t(1, X, p(-5, 1))], [t(2, p(-6, 1))]),
    9: E([t(1, p(2, 1), p(2, 1)), t(-1)], [t(4, p(3, 1))]),
    10: E([t(1, p(1, 1), p(-1, 1)), t(-1, X, p(-2, 1))], [t(3)]),
    11: None,            # se rellena abajo
    12: ("cuantas", (p(9, -6, 1), p(4, 3, 2), p(-1, -5, 3))),
    # Nivel 3: todo junto
    13: E([t(3, p(4, 1), den=4), t(-1, p(-1, 1), den=3)], [t(1, X, den=12), t(5)]),
    14: E([t(1, p(-1, 1), p(-1, 1)), t(1, p(-4, 1), p(-4, 1))], [t(9)]),
    15: E([t(1, p(1, 1), p(-5, 3)), t(-1, p(3, 1), p(-3, 1))], [t(1, p(1, 3))]),
    16: E([t(1, p(4, 1), p(4, 1), den=3), t(-1, p(2, 1), p(4, 1), den=3)], [t(1, p(1, 1))]),
    17: E([t(1, p(-1, 1), p(-1, 1), den=2), t(-1, p(1, 1), p(-1, 1), den=3)], [t(1, p(-7, 1), den=6)]),
    18: E([t(1, X, p(2, 1), den=2), t(-1, p(-1, 1), p(4, 1), den=6)], [t(1, p(-2, 1), den=6), t(5)]),
}
# 11: 2.º grado con denominadores
EJERCICIOS[11] = E([t(1, p(0, 0, 1), den=2), t(-1, p(1, 1), den=3)], [t(1, p(4, 1), den=6), t(2)])

EJEMPLO = E([t(1, X, p(-1, 1))], [t(2, p(2, 1))])


def enunciado(item):
    tipo = item[0]
    if tipo == "eq":
        return f"${eq_tex(item[1], item[2])}$"
    if tipo == "cuantas":
        partes = [f"{l})\\; ${poly_tex(e)} = 0$" for l, e in zip("abc", item[1])]
        return ("¿Cuántas soluciones tiene cada una? Usa el discriminante, sin resolverlas.\\par\n    "
                + "\\par ".join(partes))
    raise KeyError(tipo)


def solucion(item):
    """(enunciado, solución paso a paso, resultado del cuadro resumen)."""
    tipo = item[0]
    if tipo == "eq":
        izq, der = item[1], item[2]
        filas, xs, P = resolver_eq(izq, der)
        filas = [(eq_tex(izq, der), "")] + filas + comprobacion(izq, der, xs)   # primero, el enunciado
        cab = (f"Parece de 2.º grado, pero los $x^2$ se van: es de 1.er grado.\\par\\nobreak\\vspace{{4pt}}"
               if P[2] == 0 and any(len(fs) >= 2 or (fs and fs[0][2] != 0) for _, fs, _ in izq + der) else "")
        sol = cab + arr(filas) + "\\par\\nobreak\\vspace{4pt}Solución: " + res_x(xs)
        if not xs:
            sol = cab + arr(filas) + "\\par\\nobreak " + res_x(xs) + " real."
        return enunciado(item), sol, res_x(xs)
    if tipo == "cuantas":
        filas, res = [], []
        for l, e in zip("abc", item[1]):
            c, b, a = e
            D = b * b - 4 * a * c
            n = "dos" if D > 0 else "una (doble)" if D == 0 else "ninguna"
            signo = "> 0" if D > 0 else "= 0" if D == 0 else "< 0"
            filas.append((f"{l})\\; \\Delta = {num_paren(b)}^2 - 4 \\cdot {num_paren(a)} \\cdot {num_paren(c)} = {frac(D)}",
                          ""))
            filas.append((f"\\phantom{{{l})}}\\; \\Delta {signo} \\;\\Rightarrow\\; \\text{{{n}}}", ""))
            res.append(f"{l}) \\textbf{{{n.split(' ')[0]}}}")
        sol = arr(filas) + "\\par\\nobreak\\vspace{4pt}Solución: " + "; ".join(r.replace(r"\textbf{una}", r"\textbf{una}") for r in res) + "."
        return enunciado(item), sol, "; ".join(res)
    raise KeyError(tipo)


# ---------------------------------------------------------------- generadores para el banco
def _ri(r, a, b, sin0=True):
    while True:
        v = r.randint(a, b)
        if v or not sin0:
            return v


def _cierra(izq, der, x):
    """Añade (o ajusta) un número a la derecha para que x sea solución."""
    c = lval(izq, x) - lval(der, x)
    if c.denominator != 1 or c == 0 or abs(c) > 40:
        return None
    return E(izq, list(der) + [t(c)])


def _bin(r, a=1, rango=9):
    return p(_ri(r, -rango, rango), a)


def nuevo(r, tipo):
    x = F(_ri(r, -9, 9))
    if tipo == "p1paren":
        izq = [t(_ri(r, 2, 5), _bin(r)), t(-_ri(r, 1, 4), _bin(r))]
        der = [t(-_ri(r, 1, 4), _bin(r))]
        return _cierra(izq, der, x)
    if tipo == "p1den":
        d1, d2 = r.choice([(2, 3), (3, 4), (2, 5), (4, 6), (3, 6), (2, 4)])
        izq = [t(1, _bin(r), den=d1), t(-1, _bin(r, rango=6), den=d2)]
        return _cierra(izq, [], x)
    if tipo == "incB":
        a, s = r.randint(1, 5), r.randint(1, 9)
        return E([t(a, p(0, 0, 1)), t(-a * s * s)], [])
    if tipo == "incC":
        a, s = r.randint(2, 6), _ri(r, -8, 8)
        return E([t(a, p(0, 0, 1))], [t(a * s, X)])
    if tipo == "completa1":
        r1, r2 = _ri(r, -9, 9), _ri(r, -9, 9)
        return E([t(1, p(r1 * r2, -(r1 + r2), 1))], [])
    if tipo == "completaA":
        a = r.randint(2, 4)
        r1, q = _ri(r, -6, 6), _ri(r, -5, 5)          # (x − r1)(a·x − q)
        return E([t(1, pmul(p(-r1, 1), p(-q, a)))], [])
    if tipo == "p1den3":
        dens = r.choice([(4, 6, 3), (2, 3, 6), (3, 4, 2), (6, 4, 12), (5, 2, 10)])
        izq = [t(1, _bin(r, rango=5), den=dens[0]), t(-1, p(_ri(r, -5, 5), r.randint(2, 3)), den=dens[1])]
        der = [t(1, _bin(r, rango=6), den=dens[2])]
        return _cierra(izq, der, x)
    if tipo == "producto":
        a, b, c = _ri(r, -6, 6), r.randint(2, 4), _ri(r, -6, 6)
        return _cierra([t(1, X, p(a, 1))], [t(b, p(c, 1))], x)
    if tipo == "identidad":
        a, b, c = _ri(r, -5, 5), r.randint(2, 5), _ri(r, -4, 4)
        return _cierra([t(1, p(a, 1), p(a, 1))], [t(b, p(c, 1))], x)
    if tipo == "falsa2":
        a, b = r.randint(1, 5), _ri(r, -5, 5)
        return _cierra([t(1, p(a, 1), p(-a, 1)), t(-1, X, p(b, 1))], [], x)
    if tipo == "den2":
        d1, d2 = r.choice([(2, 3), (3, 2), (4, 2), (2, 4), (3, 6), (6, 3)])
        izq = [t(1, p(0, 0, 1), den=d1), t(-1, _bin(r, rango=5), den=d2)]
        der = [t(1, _bin(r, rango=6), den=lcm(d1, d2))]
        return _cierra(izq, der, x)
    if tipo == "cuantas":
        es = []
        for D in r.sample(["+", "0", "-"], 3):
            while True:
                a, b, c = r.randint(1, 4), _ri(r, -8, 8), _ri(r, -9, 9)
                if D == "0":
                    s = _ri(r, -5, 5)
                    a, b, c = 1, -2 * s, s * s
                Dv = b * b - 4 * a * c
                if (D == "+" and Dv > 0) or (D == "0" and Dv == 0) or (D == "-" and Dv < 0):
                    break
            es.append(p(c, b, a))
        return ("cuantas", tuple(es))
    if tipo == "identden":
        a, b, d1, d2 = _ri(r, -4, 4), r.randint(1, 4), *r.choice([(2, 3), (3, 2), (2, 4), (4, 6), (3, 6)])
        izq = [t(1, p(a, 1), p(a, 1), den=d1), t(-1, p(b, 1), p(-b, 1), den=d2)]
        der = [t(1, _bin(r, rango=9), den=lcm(d1, d2))]
        return _cierra(izq, der, x)
    if tipo == "den1paren":
        d1, d2 = r.choice([(4, 3), (3, 2), (2, 5), (3, 4), (5, 2), (4, 6)])
        izq = [t(r.randint(2, 3), _bin(r, rango=6), den=d1), t(-1, _bin(r, rango=6), den=d2)]
        return _cierra(izq, [t(1, X, den=lcm(d1, d2))], x)
    if tipo == "dosident":
        a, b = _bin(r, rango=6), _bin(r, rango=6)
        return _cierra([t(1, a, a), t(1, b, b)], [], x)
    if tipo == "proddos":
        d = r.randint(1, 5)
        izq = [t(1, _bin(r, rango=5), p(_ri(r, -6, 6), r.randint(2, 3))), t(-1, p(d, 1), p(-d, 1))]
        return _cierra(izq, [t(1, p(0, r.randint(2, 4)))], x)
    if tipo == "falsaden":
        a, d1, d2 = _ri(r, -5, 5), *r.choice([(2, 3), (3, 2), (4, 2), (2, 4), (3, 6), (6, 3)])
        izq = [t(1, p(a, 1), p(a, 1), den=d1), t(-1, _bin(r, rango=5), _bin(r, rango=5), den=d1)]
        return _cierra(izq, [t(1, _bin(r, rango=6), den=d2)], x)
    if tipo == "den2prod":
        d1, d2 = r.choice([(2, 3), (3, 2), (2, 6), (3, 4), (4, 6), (6, 4)])
        izq = [t(1, X, _bin(r, rango=5), den=d1), t(-1, _bin(r, rango=5), _bin(r, rango=5), den=d2)]
        return _cierra(izq, [t(1, _bin(r, rango=6), den=lcm(d1, d2))], x)
    raise KeyError(tipo)


NIVEL = {1: ["p1paren", "p1den", "incB", "incC", "completa1", "completaA"],
         2: ["p1den3", "producto", "identidad", "falsa2", "den2", "cuantas"],
         3: ["den1paren", "dosident", "proddos", "falsaden", "identden", "den2prod"]}

def _uno(r, n):
    """Elige el tipo primero y luego busca una variante que valga: así salen todos los tipos por igual."""
    tipo = r.choice(NIVEL[n])
    for _ in range(400):
        item = nuevo(r, tipo)
        if valido(None, item):
            return item
    return None


RECETAS = [
    {"id": "repaso-ecuaciones-tipos-3eso", "nivel": 1, "ejemplos": [1, 2, 3, 4, 5, 6],
     "descripcion": "Ecuaciones de 1.er grado y de 2.º grado incompletas y completas",
     "crear": lambda r: _uno(r, 1)},
    {"id": "repaso-ecuaciones-preparar-3eso", "nivel": 2, "ejemplos": [7, 8, 9, 10, 11, 12],
     "descripcion": "Ecuaciones con denominadores, productos e identidades notables; cuántas soluciones",
     "crear": lambda r: _uno(r, 2)},
    {"id": "repaso-ecuaciones-todo-3eso", "nivel": 3, "ejemplos": [13, 14, 15, 16, 17, 18],
     "descripcion": "Ecuaciones con todo junto: denominadores, paréntesis, productos e identidades notables",
     "crear": lambda r: _uno(r, 3)},
]


def valido(receta, item, lineas=None, resultado=None):
    if item is None:
        return False
    tipo = item[0]
    try:
        if tipo == "eq":
            ts = [(abs(k), fs) for k, fs, _ in item[1] + item[2] if fs]
            if len(ts) != len(set(ts)):            # dos términos iguales: se anularían sin hacer nada
                return False
            if any(den > 1 and gcd(int(abs(k)), den) > 1 for k, fs, den in item[1] + item[2] if fs):
                return False                       # 2(x − 3)/2: se simplificaría antes de empezar
            filas, xs, P = resolver_eq(item[1], item[2])
            if xs is None or not xs or not all(limpia(v) for v in xs):
                return False
            if any(abs(c) > 150 for c in P):
                return False
            if len(enunciado(item)) > 150:
                return False
        e, s, res = solucion(item)
        if len(s) > 5000:
            return False
    except (AssertionError, ValueError, ZeroDivisionError, TypeError, KeyError, IndexError):
        return False
    return True


def ejercicio(receta, item):
    if not valido(receta, item):
        return None
    e, sol, res = solucion(item)
    return {"enunciado": e, "solucion": sol, "resumen": res}


FICHA_APROBADA = EJERCICIOS
