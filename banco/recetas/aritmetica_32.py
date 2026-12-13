"""Ejercicios de la ficha aritmetica-32 · Números decimales y fracción generatriz (2º/3º ESO). Ficha Nº 126.

Decisión del usuario (13-12-2026): una sola ficha para 2º y 3º; fracción generatriz con la regla (nada de ecuaciones)
y sin operaciones con decimales periódicos.
- Nivel 1 · div: de fracción a decimal con la división; el resto 0 da exacto y un resto que se repite, periódico.
- Nivel 2 · gen: fracción generatriz con la regla (arriba, el número sin coma menos lo de antes del periodo;
  abajo, un 9 por cifra del periodo y un 0 por cifra del anteperiodo) y simplificar.
- Nivel 3 · gen más difícil (decisión del usuario: solo fracción generatriz): periodos largos, ceros en el anteperiodo
  o en el periodo (0,0 45 periódico, 0,037 periódico) y negativos (el signo se pone delante).
El periodo se escribe con un arco encima: \\per{36} (macro de la ficha, en el preámbulo editable).
"""
from fractions import Fraction as F
from math import gcd

from recetas.proporcionalidad_directa import col, nota

MOTOR = None

FICHA = {
    "id": "aritmetica-32",
    "titulo": "Números decimales y fracción generatriz",
    "curso": "2º/3º ESO",
    "bloque": "Aritmética y Números",
    "instruccion": "Pasa a decimal y di de qué tipo es",
}

AZUL, VERDE, ROJO, GRIS, AMBAR = "mpnBlue", "mpnGreen", "mpnRed", "mpnMuted", "mpnAmberText"

# Macro del arco del periodo (va antes de \begin{document}); \perb es la versión en negrita para \res.
MACROS = (r"\newcommand{\per}[1]{\tikz[baseline=(p.base)]{\node[inner sep=0pt, outer sep=0pt] (p) {$#1$};"
          r"\draw[line width=0.45pt] ([xshift=0.3pt, yshift=1.3pt]p.north west) .. controls +(0.04,0.11) and +(-0.04,0.11) .. "
          r"([xshift=-0.3pt, yshift=1.3pt]p.north east);}}" "\n"
          r"\newcommand{\perb}[1]{\tikz[baseline=(p.base)]{\node[inner sep=0pt, outer sep=0pt] (p) {$\boldsymbol{#1}$};"
          r"\draw[line width=0.6pt] ([xshift=0.3pt, yshift=1.3pt]p.north west) .. controls +(0.04,0.11) and +(-0.04,0.11) .. "
          r"([xshift=-0.3pt, yshift=1.3pt]p.north east);}}" "\n"
          r"\newcommand{\divdec}[3]{{\setlength{\arraycolsep}{2.5pt}\renewcommand{\arraystretch}{1.05}"
          r"\begin{array}[t]{@{}r|l@{}}#1\end{array}}}" "\n")


def E(tipo, **datos):
    return {"tipo": tipo, **datos, "enunciado": f"{tipo} " + " ".join(f"{k}={v}" for k, v in sorted(datos.items()))}


# ---------------------------------------------------------------------------
# Cálculo del decimal
# ---------------------------------------------------------------------------
def decimal(p, q):
    """(parte entera, anteperiodo, periodo, restos) de p/q > 0, por la división larga."""
    ent, r = divmod(p, q)
    vistos, cifras, restos = {}, [], []
    while r and r not in vistos:
        vistos[r] = len(cifras)
        restos.append(r)
        c, r = divmod(r * 10, q)
        cifras.append(str(c))
    if not r:
        return str(ent), "".join(cifras), "", restos + [0]
    i = vistos[r]
    return str(ent), "".join(cifras[:i]), "".join(cifras[i:]), restos + [r]


def tipo_dec(a, p_):
    if not p_:
        return "exacto"
    return "periódico mixto" if a else "periódico puro"


def dtex(e, a, p_, bold=False):
    """Decimal con el periodo bajo un arco: 0{,}41\\per{6}."""
    s = e + ("{,}" + a if a or p_ else "")
    if p_:
        s += ("\\perb{" if bold else "\\per{") + p_ + "}"
    return s


def frac(n, m):
    return f"\\dfrac{{{n}}}{{{m}}}"


def fr(x):
    x = F(x)
    if x < 0:
        return "-" + fr(-x)
    return str(x.numerator) if x.denominator == 1 else frac(x.numerator, x.denominator)


def generatriz(e, a, p_):
    num_ = int(e + a + p_) - (int(e + a) if p_ else 0)
    den = int("9" * len(p_) + "0" * len(a)) if p_ else 10 ** len(a)
    return num_, den


def factores(n):
    out, k = [], 2
    while n > 1:
        e = 0
        while n % k == 0:
            n //= k
            e += 1
        if e:
            out.append((k, e))
        k += 1
    return out


def ftex(n):
    return " \\cdot ".join(f"{p}^{{{e}}}" if e > 1 else str(p) for p, e in factores(n)) or "1"


def tipo_por_den(q):
    ps = {p for p, _ in factores(q)}
    if ps <= {2, 5}:
        return "exacto"
    return "periódico mixto" if ps & {2, 5} else "periódico puro"


def arr(filas, sep=r" \\[3pt] "):
    return r"{\renewcommand{\arraystretch}{1.25}$\begin{array}[t]{@{}l@{\quad}l@{}}" + sep.join(filas) + r"\end{array}$}"


# ---------------------------------------------------------------------------
# Ejercicios de la ficha
# ---------------------------------------------------------------------------
EJERCICIOS = {
    # Nivel 1: de fracción a decimal
    1: E("div", p=3, q=4),
    2: E("div", p=2, q=3),
    3: E("div", p=7, q=8),
    4: E("div", p=5, q=6),
    5: E("div", p=4, q=11),
    6: E("div", p=5, q=12),
    # Nivel 2: fracción generatriz
    7: E("gen", d=("0", "625", "")),
    8: E("gen", d=("0", "", "7")),
    9: E("gen", d=("2", "", "45")),
    10: E("gen", d=("0", "1", "6")),
    11: E("gen", d=("1", "8", "3")),
    12: E("gen", d=("0", "91", "6")),
    # Nivel 3: decimales más largos, ceros en el anteperiodo o en el periodo, y negativos
    13: E("gen", d=("1", "58", "3")),
    14: E("gen", d=("3", "", "09")),
    15: E("gen", d=("2", "08", "3")),
    16: E("gen", d=("0", "", "142857")),
    17: E("gen", d=("0", "", "72"), neg=True),
    18: E("gen", d=("2", "1", "6"), neg=True),
}


def galera(p, q):
    """Filas de la división larga: dividendo, cada resto con su cero y el último resto (0 en verde o repetido en rojo)."""
    e, a, p_, restos = decimal(p, q)
    fin = restos[-1]
    rep = fin if p_ else None

    def c(r, cero=True):
        t = f"{r}" if r else "0"
        if rep is not None and r == rep:
            t = col(ROJO, t)
        return t + ("0" if cero else "")
    izq = [str(p) if p >= q else c(p, False)]
    izq += [c(r) for r in restos[:-1]]
    izq.append(col(VERDE, "0") if fin == 0 else col(ROJO, str(fin)))
    coc = e + "{,}" + a + p_ + ("\\ldots" if p_ else "")
    filas = [f"{izq[0]} & {q}", r"\cline{2-2}", f"{izq[1]} & {coc}"] + [f"{x} &" for x in izq[2:]]
    out = filas[0] + r"\\ " + filas[1] + " " + r"\\ ".join(filas[2:])
    return f"\\divdec{{{out}}}{{}}{{}}", (e, a, p_), fin


def resolver(e):
    t = e["tipo"]
    if t == "div":
        p, q = e["p"], e["q"]
        g, (en, a, p_), fin = galera(p, q)
        tp = tipo_dec(a, p_)
        en_ = f"$\\dfrac{{{p}}}{{{q}}}$"
        if fin == 0:
            expl = f"Resto {col(VERDE, '$0$')}: decimal \\textbf{{{tp}}}."
        else:
            expl = (f"Se repite el resto {col(ROJO, f'${fin}$')}: se repite"
                    f" {'la cifra' if len(p_) == 1 else 'el grupo'} ${p_}$. Decimal \\textbf{{{tp}}}.")
        sol = (f"${g}$\\par\\nobreak\\vspace{{3pt}}{expl}\\par\\nobreak"
               f"$\\dfrac{{{p}}}{{{q}}} = \\res{{{dtex(en, a, p_, True)}}}$")
        return en_, sol, f"$\\res{{{dtex(en, a, p_, True)}}}$, \\textbf{{{tp.replace('periódico ', '')}}}"
    if t == "gen":
        en, a, p_ = e["d"]
        n_, m_ = generatriz(en, a, p_)
        x = F(n_, m_)
        k = gcd(n_, m_)
        sg = "-" if e.get("neg") else ""
        if sg:
            x = -x
        en_ = f"${sg}{dtex(en, a, p_)}$"
        if not p_:
            sin = str(int(en + a))
            filas = [f"{col(ROJO, sg)}{dtex(en, a, p_)} = {col(ROJO, sg)}{frac(col(AZUL, sin), col(VERDE, m_))}"
                     f" & {nota(AZUL, 'sin la coma')}\\ {nota(VERDE, f'{len(a)} decimal' + ('es' if len(a) > 1 else '') + f': {m_}')}"]
        else:
            sin = str(int(en + a + p_))
            antes = str(int(en + a))
            nueves, ceros = "9" * len(p_), "0" * len(a)
            n9 = nota(VERDE, f'{len(p_)} cifra' + ('s' if len(p_) > 1 else '') + ' en el periodo: ' + nueves) \
                + (f"\\ {nota(GRIS, f'{len(a)} antes: ' + ceros)}" if ceros else "")
            if antes == "0":
                # no hay nada antes del periodo que restar
                filas = [f"{col(ROJO, sg)}{dtex(en, a, p_)} = {col(ROJO, sg)}{frac(col(AZUL, sin), col(VERDE, nueves))} & {nota(AZUL, 'sin la coma')}\\ {n9}"]
            else:
                filas = [f"{col(ROJO, sg)}{dtex(en, a, p_)} = {col(ROJO, sg)}\\dfrac{{{col(AZUL, sin)} - {col(AMBAR, antes)}}}"
                         f"{{{col(VERDE, nueves)}{col(GRIS, ceros) if ceros else ''}}}"
                         f" & {nota(AZUL, 'sin la coma')}\\ {nota(AMBAR, 'menos lo de antes del periodo')}",
                         f"= {col(ROJO, sg)}{frac(n_, m_)} & {n9}"]
        if k > 1:
            filas.append(f"= \\res{{{fr(x)}}} & {nota(ROJO, f'simplificamos (: {k})')}")
        else:
            izq, der = filas[-1].split(" & ", 1)
            izq = (f"{col(ROJO, sg)}{dtex(en, a, p_)} = " if len(filas) == 1 else "= ") + f"\\res{{{fr(x)}}}"
            filas[-1] = izq + " & " + der
        pre = f"Se hace sin el signo y el {col(ROJO, '$-$')} se pone delante.\\par\\nobreak\\vspace{{2pt}}" if sg else ""
        return en_, pre + arr(filas, r" \\[8pt] "), f"$\\res{{{fr(x)}}}$"
    raise ValueError(t)


def solucion(e):
    return resolver(e)


# ---------------------------------------------------------------------------
# Recetas para el generador de exámenes
# ---------------------------------------------------------------------------
DENS = [2, 3, 4, 5, 6, 7, 8, 9, 11, 12, 15, 18, 20, 22, 24, 25, 30, 33, 36, 40]


def nivel1(r):
    q = r.choice([3, 4, 5, 6, 8, 9, 11, 12, 15, 16, 18, 20, 22, 25, 30, 40])
    p = r.randint(1, 2 * q)
    while gcd(p, q) != 1 or p % q == 0:
        p = r.randint(1, 2 * q)
    return E("div", p=p, q=q)


def desde_fraccion(r, dens, maxent):
    q = r.choice(dens)
    p = r.randint(1, (maxent + 1) * q - 1)
    while gcd(p, q) != 1:
        p = r.randint(1, (maxent + 1) * q - 1)
    e2, a2, p2, _ = decimal(p, q)
    return (e2, a2, p2)


def nivel2(r):
    """Decimales de fracciones con denominador hasta 12 (resultados limpios)."""
    return E("gen", d=desde_fraccion(r, [2, 4, 5, 8, 10, 3, 9, 6, 11, 12, 9, 3, 6], 6))


def nivel3(r):
    """Más difícil: periodos largos (séptimos), ceros, partes enteras mayores o negativos."""
    t = r.choice(["septimos", "once", "doce", "neg", "neg"])
    if t == "septimos":
        return E("gen", d=desde_fraccion(r, [7], 3))
    if t == "once":
        return E("gen", d=desde_fraccion(r, [11], 4))
    if t == "doce":
        return E("gen", d=desde_fraccion(r, [12, 6], 4))
    d_ = desde_fraccion(r, [3, 6, 9, 11, 12, 7], 3)
    return E("gen", d=d_, neg=True)


RECETAS = [
    {"id": "fraccion-a-decimal", "nivel": 1, "ejemplos": [1, 2, 3, 4, 5, 6],
     "descripcion": "Pasa una fracción a decimal con la división y di si es exacto, periódico puro o mixto", "crear": nivel1},
    {"id": "fraccion-generatriz", "nivel": 2, "ejemplos": [7, 8, 9, 10, 11, 12],
     "descripcion": "Fracción generatriz de decimales exactos, periódicos puros y mixtos (con la regla)", "crear": nivel2},
    {"id": "fraccion-generatriz-dificil", "nivel": 3, "ejemplos": [13, 14, 15, 16, 17, 18],
     "descripcion": "Fracción generatriz de decimales largos, con ceros en el anteperiodo o en el periodo y negativos",
     "crear": nivel3},
]


def valido(receta, item, lineas=None, resultado=None):
    try:
        t = item["tipo"]
        if t == "div":
            _, a, p_, _ = decimal(item["p"], item["q"])
            if len(a + p_) > 6:
                return False
        if t == "gen":
            en, a, p_ = item["d"]
            n_, m_ = generatriz(en, a, p_)
            x = F(n_, m_)
            if x.denominator > 12 or x.denominator == 1 or not p_ and len(a) > 3:
                return False
            if decimal(x.numerator, x.denominator)[:3] != (en, a, p_):
                return False  # periodo o anteperiodo mal escrito (3,5555… es 3,5 periódico, no 3,55 periódico)
        solucion(item)
    except (AssertionError, ValueError, KeyError, ZeroDivisionError, IndexError):
        return False
    return True


def ejercicio(receta, item):
    if not valido(receta, item):
        return None
    e, sol, res = solucion(item)
    return {"enunciado": e, "solucion": sol, "resumen": res}


FICHA_APROBADA = EJERCICIOS
