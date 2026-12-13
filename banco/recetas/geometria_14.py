"""Ejercicios de la ficha geometria-14 · Semejanza y teorema de Tales (2º/3º ESO). Ficha Nº 129.

Una sola ficha para 2º y 3º (las dos filas del Excel tienen el mismo contenido).
- Nivel 1: teorema de Tales con rectas paralelas cortadas por dos secantes (hallar x).
- Nivel 2: triángulos en posición de Tales, triángulos semejantes, ¿son semejantes?, perímetro y área
  con la razón k (área · k²) y escala de un plano.
- Nivel 3: problemas dibujados como la escena real: sombra, rampa, mapa, espejo, foto ampliada y área en un plano.
Todas las cuentas se comprueban con Decimal; los datos se guardan completos y se marca lo que se pide.
"""
import math
import re
from decimal import Decimal as D

from recetas.geometria_11 import n, form, res, _tikz
from recetas.geometria_13 import tabla, resumen, nn

MOTOR = None

FICHA = {
    "id": "geometria-14",
    "titulo": "Semejanza y teorema de Tales",
    "curso": "2º/3º ESO",
    "bloque": "Geometría y Vectores",
    "instruccion": "Halla x",
}

ROJO, VERDE, AZUL, AMBAR, GRIS = "mpnRed", "mpnGreen", "mpnBlue", "mpnAmberText", "mpnMuted"


def E(tipo, enunciado=None, **datos):
    return {"tipo": tipo, **datos, "enunciado": enunciado or f"{tipo} " + " ".join(f"{k}={v}" for k, v in datos.items())}


EJERCICIOS = {
    # Nivel 1: Tales con paralelas y dos secantes (r = segmentos de una secante, s = de la otra)
    1: E("tales", r=[2, 3], s=[4, 6], inc=[("s", 1)]),
    2: E("tales", r=[3, 5], s=[6, 10], inc=[("s", 1)]),
    3: E("tales", r=[4, 6], s=[6, 9], inc=[("r", 1)]),
    4: E("tales", r=[6, 4], s=[9, 6], inc=[("s", 0)]),
    5: E("tales", r=[5, 10], s=[7, 14], inc=[("r", 1)]),
    6: E("tales", r=[3, 4, 5], s=[6, 8, 10], inc=[("s", 1), ("s", 2)]),
    # Nivel 2: semejanza
    7: E("ptales", AD=3, DB=6, DE=4, inc="BC"),
    8: E("ptales", AD=4, DB=6, AE=6, inc="EC"),
    9: E("semejantes", a=[3, 4, 5], k=3),
    10: E("son", r1=[4, 6], r2=[6, 10]),
    11: E("perimarea", P=12, A=6, k=3),
    12: E("escala", esc=200, l1="2.5", l2="2"),
    # Nivel 3: problemas
    13: E("sombra", palo="2", sp="1.5", sa="6"),
    14: E("rampa", d1="3", h1="0.6", d2="12"),
    15: E("mapa", esc=50000, cm="7", km="12"),
    16: E("espejo", ojos="1.6", dp="2", da="5"),
    17: E("foto", a="10", b="15", a2="25"),
    18: E("areaplano", esc=500, cm2="12"),
}


# ---------------------------------------------------------------------------
# Utilidades
# ---------------------------------------------------------------------------
def d(x):
    return D(str(x))


def fr(a, b):
    return f"\\dfrac{{{a}}}{{{b}}}"


def rojo(t):
    return f"{{\\color{{{ROJO}}}{t}}}"


def chk(x):
    """Los resultados tienen que ser exactos (como mucho dos decimales)."""
    assert x == x.quantize(D("0.01")), x
    return x


def lab(v, u=""):
    return f"{n(v)}{(' ' + u) if u else ''}"


def despeja(A, B, C, Dd, u):
    """A/B = C/D con una (y solo una) de las cuatro en None → (filas, valor). Cada dato es (texto, valor)."""
    tx = [t if v is not None else "x" for t, v in (A, B, C, Dd)]
    vals = [v for _, v in (A, B, C, Dd)]
    i = vals.index(None)
    a, b, c, dd = vals
    if i == 3:
        num, den, x = (tx[1], tx[2]), tx[0], b * c / a
    elif i == 2:
        num, den, x = (tx[0], tx[3]), tx[1], a * dd / b
    elif i == 1:
        num, den, x = (tx[0], tx[3]), tx[2], a * dd / c
    else:
        num, den, x = (tx[1], tx[2]), tx[3], b * c / dd
    chk(x)
    filas = [f"{form(fr(tx[0], tx[1]) + ' = ' + fr(tx[2], tx[3]))} \\;\\Rightarrow\\; x = {fr(num[0] + ' \\cdot ' + num[1], den)} = {res(f'x = {n(x)}' + (f'\\ \\text{{{u}}}' if u else ''))}"]
    return filas, x


# ---------------------------------------------------------------------------
# Dibujos
# ---------------------------------------------------------------------------
def fig_tales(e):
    """Paralelas horizontales a alturas proporcionales a los segmentos de r; las dos secantes son rectas,
    así que los segmentos de cada una quedan proporcionales (las etiquetas dan los valores)."""
    r = [float(d(x)) for x in e["r"]]
    tot = sum(r)
    ys = [0.0]
    for x in r:
        ys.append(ys[-1] + 2.4 * x / tot)
    H = ys[-1]
    m = 0.3
    pr = lambda y: (0.55 - 0.32 * (y + m), y)          # secante r: sube hacia la izquierda
    ps = lambda y: (1.15 + 0.38 * (y + m), y)          # secante s: sube hacia la derecha
    xmin, xmax = pr(H + m)[0] - 0.35, ps(H + m)[0] + 0.35
    letras = iter("xy")
    inc = set(map(tuple, e["inc"]))
    c = ""
    for y in ys:
        c += f"\\draw[{AZUL}, thick] ({xmin:.3f},{y:.3f}) -- ({xmax:.3f},{y:.3f});\n"
    for f in (pr, ps):
        (x1, y1), (x2, y2) = f(-m), f(H + m)
        c += f"\\draw[black!75, thick] ({x1:.3f},{y1:.3f}) -- ({x2:.3f},{y2:.3f});\n"
    for i in range(len(r)):
        ym = (ys[i] + ys[i + 1]) / 2
        for nom, f, lado, vals in (("r", pr, "left", e["r"]), ("s", ps, "right", e["s"])):
            x, y = f(ym)
            t = rojo(f"${next(letras)}$") if (nom, i) in inc else n(vals[i])
            c += f"\\node[{lado}, fill=white, inner sep=1pt] at ({x + (-0.08 if lado == 'left' else 0.08):.3f},{y:.3f}) {{{t}}};\n"
    return _tikz(c, xmax - xmin, H + 2 * m, 1.85)


def _seg_label(p, q, t, lado):
    return f"\\path ({p[0]:.3f},{p[1]:.3f}) -- ({q[0]:.3f},{q[1]:.3f}) node[midway, {lado}] {{{t}}};\n"


def fig_ptales(e):
    AD, DB = d(e["AD"]), d(e["DB"])
    t = float(AD / (AD + DB))
    W, Hh = 5.0, 4.2
    A, B, C = (1.6, Hh), (0.0, 0.0), (W, 0.0)
    Dp = (A[0] + (B[0] - A[0]) * t, A[1] + (B[1] - A[1]) * t)
    Ep = (A[0] + (C[0] - A[0]) * t, A[1] + (C[1] - A[1]) * t)
    v = valores_ptales(e)
    pon = lambda nom: rojo("$x$") if e["inc"] == nom else n(v[nom])
    c = (f"\\filldraw[draw={AZUL}, fill={AZUL}!8, thick] (0,0) -- ({C[0]},0) -- ({A[0]},{A[1]}) -- cycle;\n"
         f"\\filldraw[draw={AMBAR}, fill={AMBAR}!12, thick] ({A[0]},{A[1]}) -- ({Dp[0]:.3f},{Dp[1]:.3f}) -- ({Ep[0]:.3f},{Ep[1]:.3f}) -- cycle;\n")
    for nom, p in (("A", A), ("B", B), ("C", C), ("D", Dp), ("E", Ep)):
        pos = {"A": "above", "B": "below left", "C": "below right", "D": "left", "E": "right"}[nom]
        c += f"\\fill ({p[0]:.3f},{p[1]:.3f}) circle (0.05) node[{pos}, {GRIS}] {{\\tiny {nom}}};\n"
    etiquetas = {"AD": (A, Dp, "left"), "DB": (Dp, B, "left"), "AE": (A, Ep, "right"), "EC": (Ep, C, "right"),
                 "DE": (Dp, Ep, "below"), "BC": (B, C, "below")}
    for nom in e.get("ver") or mostrados_ptales(e):
        p, q, lado = etiquetas[nom]
        c += _seg_label(p, q, pon(nom), lado)
    return _tikz(c, W, Hh, 2.0)


def mostrados_ptales(e):
    return [k for k in ("AD", "DB", "AE", "EC", "DE", "BC") if k in e] + [e["inc"]]


def valores_ptales(e):
    AD, DB = d(e["AD"]), d(e["DB"])
    k = (AD + DB) / AD
    v = {"AD": AD, "DB": DB}
    if "DE" in e or e["inc"] in ("DE", "BC"):
        if "DE" in e:
            v["DE"] = d(e["DE"]); v["BC"] = v["DE"] * k
        else:
            v["BC"] = d(e["BC"]); v["DE"] = v["BC"] / k
    if "AE" in e or e["inc"] in ("AE", "EC"):
        if "AE" in e:
            v["AE"] = d(e["AE"]); v["EC"] = v["AE"] * DB / AD
        else:
            v["EC"] = d(e["EC"]); v["AE"] = v["EC"] * AD / DB
    return v


def tri(p0, a, b, c, escala, colr, etiq):
    """Triángulo de lados a (base), b, c con la base en p0; etiquetas en (base, izquierda, derecha)."""
    a, b, c = float(a) * escala, float(b) * escala, float(c) * escala
    x = (a * a + b * b - c * c) / (2 * a)
    y = math.sqrt(max(b * b - x * x, 0))
    P, Q, R = p0, (p0[0] + a, p0[1]), (p0[0] + x, p0[1] + y)
    s = f"\\filldraw[draw={colr}, fill={colr}!8, thick] ({P[0]:.3f},{P[1]:.3f}) -- ({Q[0]:.3f},{Q[1]:.3f}) -- ({R[0]:.3f},{R[1]:.3f}) -- cycle;\n"
    s += _seg_label(P, Q, etiq[0], "below") + _seg_label(P, R, etiq[1], "left") + _seg_label(Q, R, etiq[2], "right")
    return s, a, y


def fig_semejantes(e):
    a, k = [d(x) for x in e["a"]], d(e["k"])
    # base = lado 1, izquierda = lado 0 (cateto vertical), derecha = hipotenusa
    s1, w1, h1 = tri((0, 0), a[1], a[0], a[2], 0.32, AZUL, (n(a[1]), n(a[0]), n(a[2])))
    s2, w2, h2 = tri((w1 + 1.0, 0), a[1] * k, a[0] * k, a[2] * k, 0.32, AMBAR,
                     (rojo("$x$"), n(a[0] * k), rojo("$y$")))
    return _tikz(s1 + s2, w1 + 1.0 + w2, max(h1, h2), 3.4)


def rect(x0, w, h, colr, tw, th, esc=0.25):
    W, H = float(w) * esc, float(h) * esc
    return (f"\\filldraw[draw={colr}, fill={colr}!8, thick] ({x0:.3f},0) rectangle ({x0 + W:.3f},{H:.3f});\n"
            + _seg_label((x0, 0), (x0 + W, 0), tw, "below") + _seg_label((x0 + W, 0), (x0 + W, H), th, "right")), W, H


def fig_son(e):
    s1, w1, h1 = rect(0, e["r1"][0], e["r1"][1], AZUL, n(e["r1"][0]), n(e["r1"][1]))
    s2, w2, h2 = rect(w1 + 0.9, e["r2"][0], e["r2"][1], AMBAR, n(e["r2"][0]), n(e["r2"][1]))
    return _tikz(s1 + s2, w1 + 0.9 + w2, max(h1, h2), 2.2)


def fig_perimarea(e):
    k = d(e["k"])
    s1, w1, h1 = tri((0, 0), 4, 3, 5, 0.18, AZUL, ("", "", ""))
    s2, w2, h2 = tri((w1 + 0.5, 0), 4 * k, 3 * k, 5 * k, 0.18, AMBAR, ("", "", ""))
    s1 += f"\\node[{AZUL}] at ({w1 / 3:.3f},{h1 / 3:.3f}) {{\\tiny 1}};\n"
    s2 += f"\\node[{AMBAR}] at ({w1 + 0.5 + w2 / 3:.3f},{h2 / 3:.3f}) {{\\scriptsize $\\times {n(k)}$}};\n"
    return _tikz(s1 + s2, w1 + 0.5 + w2, max(h1, h2), 2.6)


def fig_escala(e):
    a, b = float(d(e["l1"])), float(d(e["l2"]))
    c = (f"\\draw[black!80, line width=2.4pt] (0,0) rectangle ({a},{b});\n"
         f"\\fill[white] ({a * 0.55:.2f},-0.1) rectangle ({a * 0.55 + 0.5:.2f},0.1);\n"
         f"\\draw[black!60] ({a * 0.55 + 0.5:.2f},0) arc (0:90:0.5);\n"
         f"\\fill[{AZUL}!20] (0.25,{b - 0.7:.2f}) rectangle (1.0,{b - 0.25:.2f});\n"
         f"\\node at ({a / 2:.2f},{b / 2:.2f}) {{\\tiny Escala 1:{e['esc']}}};\n"
         + _seg_label((0, 0), (a, 0), f"{n(e['l1'])} cm", "below") + _seg_label((a, 0), (a, b), f"{n(e['l2'])} cm", "right"))
    return _tikz(c, a, b, 1.8)


def suelo(x0, x1):
    return (f"\\fill[green!40!black!25] ({x0:.2f},-0.25) rectangle ({x1:.2f},0);\n"
            f"\\draw[green!35!black, thick] ({x0:.2f},0) -- ({x1:.2f},0);\n")


def arbol(x, h, etiq):
    return (f"\\fill[brown!65!black] ({x - 0.12:.2f},0) rectangle ({x + 0.12:.2f},{h * 0.6:.2f});\n"
            f"\\fill[green!50!black!70] ({x:.2f},{h * 0.72:.2f}) ellipse ({h * 0.22:.2f} and {h * 0.28:.2f});\n"
            f"\\draw[{GRIS}, dashed] ({x + h * 0.32:.2f},0) -- ({x + h * 0.32:.2f},{h:.2f}) node[midway, right] {{{etiq}}};\n")


def fig_sombra(e):
    """Dos escenas, cada una con su triángulo de sombra coloreado (misma forma, distinto tamaño)."""
    p, sp, sa = float(d(e["palo"])), float(d(e["sp"])), float(d(e["sa"]))
    r = sp / p                      # sombra / altura, igual en las dos
    hp, ha = 1.3, 2.6               # alturas dibujadas (no a escala entre escenas, sí la forma)
    x0 = 0.0
    xa = hp * r + 1.6
    tri_ = lambda x, h: (f"\\fill[{AMBAR}!15] ({x:.2f},0) -- ({x:.2f},{h:.2f}) -- ({x + h * r:.2f},0) -- cycle;\n"
                         f"\\draw[{AMBAR}, dashed, thick] ({x:.2f},{h:.2f}) -- ({x + h * r:.2f},0);\n"
                         f"\\draw[black!55, line width=2.2pt] ({x:.2f},-0.02) -- ({x + h * r:.2f},-0.02);\n")
    c = (f"\\fill[yellow!85!orange] (-0.7,{ha + 0.2:.2f}) circle (0.28);\n"
         + suelo(-0.9, xa + ha * r + 0.4)
         + tri_(x0, hp) + f"\\draw[brown!60!black, line width=2.4pt] ({x0:.2f},0) -- ({x0:.2f},{hp:.2f});\n"
         + tri_(xa, ha)
         + f"\\fill[brown!65!black] ({xa - 0.1:.2f},0) rectangle ({xa + 0.1:.2f},{ha * 0.62:.2f});\n"
         + f"\\fill[green!50!black!70] ({xa:.2f},{ha * 0.8:.2f}) ellipse (0.5 and 0.55);\n"
         + f"\\fill[black] ({xa:.2f},{ha:.2f}) circle (0.04);\n"
         + f"\\node[left] at ({x0 - 0.05:.2f},{hp / 2:.2f}) {{{n(e['palo'])} m}};\n"
         + f"\\node[below] at ({x0 + hp * r / 2:.2f},-0.25) {{{n(e['sp'])} m}};\n"
         + f"\\draw[{ROJO}, |<->|] ({xa - 0.75:.2f},0) -- ({xa - 0.75:.2f},{ha:.2f}) node[midway, left] {{$x$}};\n"
         + f"\\node[below] at ({xa + ha * r / 2:.2f},-0.25) {{{n(e['sa'])} m}};\n")
    return _tikz(c, xa + ha * r + 1.5, ha + 0.8, 2.9)


def fig_rampa(e):
    """Rampa con la altura exagerada para que se vea (las etiquetas dan las medidas)."""
    d1, h1, d2 = float(d(e["d1"])), float(d(e["h1"])), float(d(e["d2"]))
    L = 5.0
    a1 = L * d1 / d2
    H = 1.6
    h1d = H * d1 / d2
    c = (suelo(-0.3, L + 0.9)
         + f"\\filldraw[draw=black!60, fill=black!10, thick] (0,0) -- ({L},0) -- ({L},{H}) -- cycle;\n"
         + f"\\draw[{AZUL}, very thick] ({a1:.2f},0) -- ({a1:.2f},{h1d:.2f});\n"
         + f"\\node[{AZUL}, above, inner sep=2pt] at ({a1:.2f},{h1d + 0.05:.2f}) {{{n(e['h1'])} m}};\n"
         + f"\\draw[{ROJO}, very thick] ({L},0) -- ({L},{H}) node[midway, right] {{$x$}};\n"
         + f"\\draw[|<->|, {GRIS}] (0,-0.55) -- ({a1:.2f},-0.55) node[midway, below] {{{n(e['d1'])} m}};\n"
         + f"\\draw[|<->|, {GRIS}] (0,-1.55) -- ({L},-1.55) node[midway, below] {{{n(e['d2'])} m}};\n")
    return _tikz(c, L + 1.2, H + 1.9, 2.6)


def fig_mapa(e):
    c = (f"\\filldraw[draw=black!50, fill=green!10] (0,0) rectangle (5,3);\n"
         f"\\draw[{AZUL}!50, line width=2pt] (0,2.2) .. controls (1.5,1.6) and (3,3) .. (5,2.3);\n"
         f"\\draw[orange!80!black, thick] (0.3,0.4) .. controls (2,1.4) and (3,0.2) .. (4.7,1.1);\n"
         f"\\fill[{ROJO}] (0.8,0.9) circle (0.09) (4.1,0.9) circle (0.09);\n"
         f"\\draw[{ROJO}, dashed] (0.8,0.9) -- (4.1,0.9) node[midway, below] {{\\tiny {n(e['cm'])} cm}};\n"
         f"\\node[fill=white, draw=black!40, inner sep=1pt] at (3.9,2.7) {{\\tiny 1:{nn(e['esc'])}}};\n")
    return _tikz(c, 5, 3, 1.9)


def persona(x, h):
    """Monigote de altura total h (los ojos a 0,93 h)."""
    r = h * 0.09
    return (f"\\draw[black!75, thick] ({x:.2f},{h - r:.2f}) circle ({r:.2f});\n"
            f"\\draw[black!75, thick] ({x:.2f},{h - 2 * r:.2f}) -- ({x:.2f},{h * 0.42:.2f}) "
            f"({x - 0.25:.2f},0) -- ({x:.2f},{h * 0.42:.2f}) -- ({x + 0.25:.2f},0) "
            f"({x - 0.3:.2f},{h * 0.6:.2f}) -- ({x:.2f},{h * 0.72:.2f}) -- ({x + 0.3:.2f},{h * 0.6:.2f});\n")


def fig_espejo(e):
    o, dp, da = float(d(e["ojos"])), float(d(e["dp"])), float(d(e["da"]))
    h = o * da / dp
    xe = dp
    xa = dp + da
    c = (suelo(-0.6, xa + 1.0) + persona(0, o * 1.07)
         + f"\\fill[cyan!50] ({xe - 0.25:.2f},-0.04) rectangle ({xe + 0.25:.2f},0.08);\n"
         + arbol(xa, h, rojo("$x$"))
         + f"\\draw[{AMBAR}, thick, dashed] ({xa:.2f},{h:.2f}) -- ({xe:.2f},0.04) -- (0,{o:.2f});\n"
         + f"\\draw[{GRIS}, dashed] (-0.45,0) -- (-0.45,{o:.2f}) node[midway, left] {{{n(e['ojos'])} m}};\n"
         + f"\\draw[|<->|, {GRIS}] (0,-0.6) -- ({xe:.2f},-0.6) node[midway, below] {{{n(e['dp'])} m}};\n"
         + f"\\draw[|<->|, {GRIS}] ({xe:.2f},-0.6) -- ({xa:.2f},-0.6) node[midway, below] {{{n(e['da'])} m}};\n"
         + f"\\node[cyan!60!black, above] at ({xe:.2f},0.05) {{\\tiny espejo}};\n")
    return _tikz(c, xa + 2.0, h + 1.2, 3.0)


def fig_foto(e):
    a, b, a2 = float(d(e["a"])), float(d(e["b"])), float(d(e["a2"]))
    k = a2 / a

    def foto(x0, w, h, tw, th):
        return (f"\\filldraw[draw=black!60, fill=white, thick] ({x0:.2f},0) rectangle ({x0 + w:.2f},{h:.2f});\n"
                f"\\fill[cyan!15] ({x0 + 0.06 * w:.2f},{0.06 * w:.2f}) rectangle ({x0 + 0.94 * w:.2f},{h - 0.06 * w:.2f});\n"
                f"\\fill[green!45!black!60] ({x0 + 0.06 * w:.2f},{0.06 * w:.2f}) -- ({x0 + 0.4 * w:.2f},{0.5 * h:.2f}) -- "
                f"({x0 + 0.6 * w:.2f},{0.3 * h:.2f}) -- ({x0 + 0.75 * w:.2f},{0.45 * h:.2f}) -- ({x0 + 0.94 * w:.2f},{0.06 * w:.2f}) -- cycle;\n"
                f"\\fill[yellow!80!orange] ({x0 + 0.75 * w:.2f},{0.78 * h:.2f}) circle ({0.08 * w:.2f});\n"
                + _seg_label((x0, 0), (x0 + w, 0), tw, "below") + _seg_label((x0 + w, 0), (x0 + w, h), th, "right"))

    s = 0.12
    c = (foto(0, a * s, b * s, f"{n(e['a'])} cm", f"{n(e['b'])} cm")
         + f"\\draw[->, {GRIS}, thick] ({a * s + 1.3:.2f},{b * s / 2:.2f}) -- ({a * s + 2.0:.2f},{b * s / 2:.2f});\n"
         + foto(a * s + 2.3, a2 * s, b * k * s, f"{n(e['a2'])} cm", rojo("$x$")))
    return _tikz(c, a * s + 2.3 + a2 * s + 0.8, b * k * s, 2.6)


def fig_areaplano(e):
    c = (f"\\filldraw[draw=black!50, fill=black!4] (0,0) rectangle (5,3.2);\n"
         f"\\filldraw[draw=green!45!black, fill=green!35, thick] (0.6,0.5) rectangle (4,2.5);\n"
         f"\\fill[green!50!black] (1.1,1.0) circle (0.18) (1.6,2.0) circle (0.2) (3.4,1.1) circle (0.16);\n"
         f"\\node at (2.3,1.5) {{\\scriptsize {n(e['cm2'])} cm$^2$}};\n"
         f"\\node[fill=white, draw=black!40, inner sep=1pt] at (4.3,2.9) {{\\tiny 1:{e['esc']}}};\n")
    return _tikz(c, 5, 3.2, 1.8)


DIBUJO = {"tales": fig_tales, "ptales": fig_ptales, "semejantes": fig_semejantes, "son": fig_son,
          "perimarea": fig_perimarea, "escala": fig_escala, "sombra": fig_sombra, "rampa": fig_rampa,
          "mapa": fig_mapa, "espejo": fig_espejo, "foto": fig_foto, "areaplano": fig_areaplano}


def dibujo(e):
    return DIBUJO[e["tipo"]](e)


# ---------------------------------------------------------------------------
# Enunciados
# ---------------------------------------------------------------------------
def texto(e):
    t = e["tipo"]
    if t == "tales":
        return None
    if t == "ptales":
        return "$DE$ es paralelo a $BC$. Halla $x$."
    if t == "semejantes":
        return "Los triángulos son semejantes. Halla $x$ e $y$."
    if t == "son":
        return "¿Son semejantes estos dos rectángulos?"
    if t == "perimarea":
        return (f"Un triángulo tiene ${n(e['P'])}$ cm de perímetro y ${n(e['A'])}$ cm$^2$ de área. Otro semejante tiene "
                f"los lados ${n(e['k'])}$ veces más largos. Calcula su perímetro y su área.")
    if t == "escala":
        return (f"En un plano a escala $1:{e['esc']}$, una habitación mide ${n(e['l1'])}$ cm por ${n(e['l2'])}$ cm. "
                "¿Cuánto mide en la realidad? ¿Qué área tiene?")
    if t == "sombra":
        return (f"Un palo de ${n(e['palo'])}$ m da una sombra de ${n(e['sp'])}$ m. A la misma hora, la sombra de un árbol "
                f"mide ${n(e['sa'])}$ m. ¿Cuánto mide el árbol?")
    if t == "rampa":
        return (f"En una rampa recta, a ${n(e['d1'])}$ m del inicio (en horizontal) la altura es de ${n(e['h1'])}$ m. "
                f"¿Qué altura tiene a ${n(e['d2'])}$ m del inicio?")
    if t == "mapa":
        return (f"En un mapa a escala $1:{nn(e['esc'])}$, dos pueblos están a ${n(e['cm'])}$ cm. ¿A cuántos km están en "
                f"la realidad? Otro pueblo está a ${n(e['km'])}$ km: ¿a cuántos cm estará en el mapa?")
    if t == "espejo":
        return (f"Ana ve la copa de un árbol en un espejo que hay en el suelo. Sus ojos están a ${n(e['ojos'])}$ m del suelo, "
                f"ella está a ${n(e['dp'])}$ m del espejo y el árbol, a ${n(e['da'])}$ m. ¿Cuánto mide el árbol?")
    if t == "foto":
        return (f"Una foto de ${n(e['a'])}$ cm de ancho y ${n(e['b'])}$ cm de alto se amplía hasta ${n(e['a2'])}$ cm de ancho. "
                "¿Cuánto mide de alto? ¿Cuántas veces mayor es su área?")
    if t == "areaplano":
        return (f"En un plano a escala $1:{e['esc']}$, un jardín ocupa ${n(e['cm2'])}$ cm$^2$. "
                "¿Cuál es su área real en m$^2$?")
    raise ValueError(t)


def enunciado(e):
    t = texto(e)
    fig = dibujo(e)
    if t is None:
        return fig
    return f"\\parbox[t]{{\\linewidth}}{{\\raggedright {t}\\par\\vspace{{3pt}}\\centering {fig}\\par}}"


# ---------------------------------------------------------------------------
# Soluciones
# ---------------------------------------------------------------------------
def resolver(e):
    t = e["tipo"]
    if t == "tales":
        r, s = [d(x) for x in e["r"]], [d(x) for x in e["s"]]
        assert len(r) == len(s) and all(s[i] * r[0] == r[i] * s[0] for i in range(len(r)))
        inc = [tuple(x) for x in e["inc"]]
        if len(r) == 2:
            (lado, i), = inc
            A = (n(r[0]), None if ("r", 0) in inc else r[0]); B = (n(r[1]), None if ("r", 1) in inc else r[1])
            C = (n(s[0]), None if ("s", 0) in inc else s[0]); Dd = (n(s[1]), None if ("s", 1) in inc else s[1])
            filas, x = despeja(A, B, C, Dd, "cm")
            esperado = (r if lado == "r" else s)[i]
            assert x == esperado, (x, esperado)
            return filas
        # tres segmentos: con la razón
        k = chk(s[0] / r[0])
        assert all(l == "s" for l, _ in inc)
        filas = [f"\\text{{Razón: }} {form('k')} = {fr(n(s[0]), n(r[0]))} = {n(k)}"]
        for nom, (_, i) in zip("xy", inc):
            filas.append(f"{nom} = {n(r[i])} \\cdot {n(k)} = {res(f'{nom} = {n(r[i] * k)}\\ \\text{{cm}}')}")
        return filas
    if t == "ptales":
        v = valores_ptales(e)
        inc = e["inc"]
        if inc in ("BC", "DE"):
            AB = v["AD"] + v["DB"]
            A = ("AD", v["AD"])
            filas = [r"\text{Los triángulos } ADE \text{ y } ABC \text{ son semejantes.}",
                     f"AB = {n(v['AD'])} + {n(v['DB'])} = {n(AB)}"]
            f2, x = despeja((n(v["AD"]), v["AD"]), (n(AB), AB),
                            (n(v["DE"]), None if inc == "DE" else v["DE"]), (n(v["BC"]), None if inc == "BC" else v["BC"]), "")
            assert x == v[inc]
            return filas + [form(fr("AD", "AB") + " = " + fr("DE", "BC"))] + f2
        f2, x = despeja((n(v["AD"]), v["AD"]), (n(v["DB"]), v["DB"]),
                        (n(v["AE"]), None if inc == "AE" else v["AE"]), (n(v["EC"]), None if inc == "EC" else v["EC"]), "")
        assert x == v[inc]
        return [r"\text{Tales en los dos lados:}", form(fr("AD", "DB") + " = " + fr("AE", "EC"))] + f2
    if t == "semejantes":
        a, k = [d(x) for x in e["a"]], d(e["k"])
        ak = [x * k for x in a]
        return [r"\text{Lados correspondientes: el vertical con el vertical.}",
                f"\\text{{Razón: }} {form('k')} = {fr(n(ak[0]), n(a[0]))} = {n(k)}",
                f"x = {n(a[1])} \\cdot {n(k)} = {res(f'x = {n(ak[1])}')}",
                f"y = {n(a[2])} \\cdot {n(k)} = {res(f'y = {n(ak[2])}')}"]
    if t == "son":
        (a1, b1), (a2, b2) = [[d(x) for x in r] for r in (e["r1"], e["r2"])]
        k1, k2 = a2 / a1, b2 / b1
        from fractions import Fraction as F
        f1, f2 = F(int(a2), int(a1)), F(int(b2), int(b1))
        sim = f1 == f2
        q = lambda f: f"{f.numerator}" if f.denominator == 1 else fr(f.numerator, f.denominator)
        return [r"\text{Dividimos los lados correspondientes:}",
                f"{fr(n(a2), n(a1))} = {q(f1)}, \\qquad {fr(n(b2), n(b1))} = {q(f2)}",
                (r"\text{Las razones son iguales. \textbf{Sí son semejantes}.}" if sim else
                 r"\text{Las razones son distintas. \textbf{No son semejantes}.}")]
    if t == "perimarea":
        P, A, k = d(e["P"]), d(e["A"]), d(e["k"])
        return [r"\text{El perímetro se multiplica por } k \text{; el área, por } k^2.",
                f"{form('P = P_1 \\cdot k')} = {n(P)} \\cdot {n(k)} = {res(f'P = {n(P * k)}\\ \\text{{cm}}')}",
                f"{form('A = A_1 \\cdot k^2')} = {n(A)} \\cdot {n(k)}^2 = {n(A)} \\cdot {n(k * k)} = {res(f'A = {n(A * k * k)}\\ \\text{{cm}}^2')}"]
    if t == "escala":
        esc, l1, l2 = d(e["esc"]), d(e["l1"]), d(e["l2"])
        r1, r2 = l1 * esc / 100, l2 * esc / 100
        return [f"\\text{{Cada cm del plano son }} {e['esc']} \\text{{ cm reales.}}",
                f"{n(l1)} \\cdot {e['esc']} = {n(l1 * esc)}\\ \\text{{cm}} = {n(r1)}\\ \\text{{m}}",
                f"{n(l2)} \\cdot {e['esc']} = {n(l2 * esc)}\\ \\text{{cm}} = {n(r2)}\\ \\text{{m}}",
                f"\\text{{Mide }} {res(f'{n(r1)}\\ \\text{{m}} \\times {n(r2)}\\ \\text{{m}}')}",
                f"{form('A')} = {n(r1)} \\cdot {n(r2)} = {res(f'A = {n(r1 * r2)}\\ \\text{{m}}^2')}"]
    if t == "sombra":
        p, sp, sa = d(e["palo"]), d(e["sp"]), d(e["sa"])
        x = p * sa / sp
        chk(x)
        return [r"\text{A la misma hora, altura y sombra son proporcionales:}",
                form(fr("x", n(sa)) + " = " + fr(n(p), n(sp))) + f" \\;\\Rightarrow\\; x = {fr(n(sa) + ' \\cdot ' + n(p), n(sp))} = {fr(n(sa * p), n(sp))} = {res(f'x = {n(x)}\\ \\text{{m}}')}"]
    if t == "rampa":
        d1, h1, d2 = d(e["d1"]), d(e["h1"]), d(e["d2"])
        x = h1 * d2 / d1
        chk(x)
        return [r"\text{Triángulos en posición de Tales:}",
                form(fr("x", n(d2)) + " = " + fr(n(h1), n(d1))) + f" \\;\\Rightarrow\\; x = {fr(n(d2) + ' \\cdot ' + n(h1), n(d1))} = {fr(n(d2 * h1), n(d1))} = {res(f'x = {n(x)}\\ \\text{{m}}')}"]
    if t == "mapa":
        esc, cm, km = d(e["esc"]), d(e["cm"]), d(e["km"])
        real_cm = cm * esc
        real_km = real_cm / 100000
        mapa = km * 100000 / esc
        chk(real_km); chk(mapa)
        return [f"{n(cm)} \\cdot {nn(esc)} = {nn(real_cm)}\\ \\text{{cm}} = {res(f'{n(real_km)}\\ \\text{{km}}')}",
                f"{n(km)}\\ \\text{{km}} = {nn(km * 100000)}\\ \\text{{cm}}",
                f"{nn(km * 100000)} : {nn(esc)} = {res(f'{n(mapa)}\\ \\text{{cm}}')}"]
    if t == "espejo":
        o, dp, da = d(e["ojos"]), d(e["dp"]), d(e["da"])
        x = o * da / dp
        chk(x)
        return [r"\text{El rayo rebota con el mismo ángulo: triángulos semejantes.}",
                form(fr("x", n(da)) + " = " + fr(n(o), n(dp))) + f" \\;\\Rightarrow\\; x = {fr(n(da) + ' \\cdot ' + n(o), n(dp))} = {fr(n(da * o), n(dp))} = {res(f'x = {n(x)}\\ \\text{{m}}')}"]
    if t == "foto":
        a, b, a2 = d(e["a"]), d(e["b"]), d(e["a2"])
        k = a2 / a
        chk(k); chk(b * k); chk(k * k)
        return [f"\\text{{Razón: }} {form('k')} = {fr(n(a2), n(a))} = {n(k)}",
                f"x = {n(b)} \\cdot {n(k)} = {res(f'x = {n(b * k)}\\ \\text{{cm}}')}",
                f"\\text{{El área se multiplica por }} k^2 = {n(k)}^2 = {res(f'{n(k * k)}\\ \\text{{veces}}')}"]
    if t == "areaplano":
        esc, c2 = d(e["esc"]), d(e["cm2"])
        k2 = esc * esc
        cm2 = c2 * k2
        m2 = cm2 / 10000
        return [f"\\text{{Las áreas se multiplican por }} k^2 = {e['esc']}^2 = {nn(k2)}",
                f"{n(c2)} \\cdot {nn(k2)} = {nn(cm2)}\\ \\text{{cm}}^2",
                f"{nn(cm2)} : {nn(10000)} = {res(f'{nn(m2)}\\ \\text{{m}}^2')}"]
    raise ValueError(t)


def solucion(e):
    filas = resolver(e)
    if e["tipo"] == "son":
        palabra = re.search(r"\\textbf\{([^}]*)\}", filas[-1]).group(1)
        return enunciado(e), tabla(filas), f"\\textbf{{{palabra}}}"
    return enunciado(e), tabla(filas), resumen(filas)


# ---------------------------------------------------------------------------
# Recetas para el generador de exámenes
# ---------------------------------------------------------------------------
def nivel1(r):
    a = [r.randint(2, 8) for _ in range(r.choice([2, 2, 2, 3]))]
    num, den = r.choice([(3, 2), (2, 1), (5, 2), (4, 3), (3, 1), (1, 2), (2, 3)])
    if any(x * num % den for x in a):
        a = [x * den for x in a]
    s = [x * num // den for x in a]
    if len(a) == 3:
        return E("tales", r=a, s=s, inc=[("s", 1), ("s", 2)])
    return E("tales", r=a, s=s, inc=[(r.choice("rs"), r.randint(0, 1))])


def nivel2(r):
    t = r.choice(["ptales", "ptales", "semejantes", "son", "perimarea", "escala"])
    if t == "ptales":
        AD = r.randint(2, 6)
        k = r.choice([2, 3, 4])
        DB = AD * (k - 1)
        if r.random() < 0.5:
            DE = r.randint(2, 7)
            return E(t, AD=AD, DB=DB, DE=DE, inc="BC")
        AE = r.randint(2, 8)
        if AE * DB % AD:
            AE = AD
        return E(t, AD=AD, DB=DB, AE=AE, inc="EC")
    if t == "semejantes":
        a = r.choice([[3, 4, 5], [6, 8, 10], [5, 12, 13]])
        return E(t, a=a, k=r.choice([2, 3, 4]))
    if t == "son":
        a, b = r.randint(2, 6), r.randint(3, 9)
        k = r.choice([2, 3])
        if r.random() < 0.5:
            return E(t, r1=[a, b], r2=[a * k, b * k])
        return E(t, r1=[a, b], r2=[a * k, b * k + r.choice([-1, 1])])
    if t == "perimarea":
        return E(t, P=r.choice([12, 24, 30]), A=r.choice([6, 24, 30]), k=r.choice([2, 3, 4, 5]))
    return E(t, esc=r.choice([50, 100, 200, 500]), l1=str(r.choice([2, 3, 4, 5, 6])), l2=str(r.choice([1, 2, 3, 4])))


def nivel3(r):
    t = r.choice(["sombra", "rampa", "mapa", "espejo", "foto", "areaplano"])
    if t == "sombra":
        p, sp = r.choice([("2", "1.5"), ("1", "0.5"), ("2", "1"), ("1.5", "1"), ("3", "2")])
        sa = str(d(sp) * r.randint(2, 8))
        return E(t, palo=p, sp=sp, sa=sa)
    if t == "rampa":
        d1, h1 = r.choice([("3", "0.6"), ("2", "0.5"), ("4", "1"), ("5", "0.5")])
        return E(t, d1=d1, h1=h1, d2=str(d(d1) * r.randint(2, 5)))
    if t == "mapa":
        esc = r.choice([10000, 25000, 50000, 100000])
        return E(t, esc=esc, cm=str(r.randint(2, 12)), km=str(d(esc) * r.randint(2, 20) / 100000))
    if t == "espejo":
        o, dp = r.choice([("1.6", "2"), ("1.5", "1"), ("1.8", "2"), ("1.5", "3")])
        return E(t, ojos=o, dp=dp, da=str(d(dp) * r.choice([2, 3, 4, 5]) / (2 if dp == "2" and r.random() < 0.5 else 1)))
    if t == "foto":
        a, b = r.choice([("10", "15"), ("9", "13"), ("10", "16"), ("12", "18")])
        return E(t, a=a, b=b, a2=str(d(a) * r.choice([D("1.5"), D(2), D("2.5"), D(3)])))
    return E(t, esc=r.choice([100, 200, 500, 1000]), cm2=str(r.choice([4, 6, 8, 12, 15, 20])))


RECETAS = [
    {"id": "tales-paralelas", "nivel": 1, "ejemplos": [1, 2, 3, 4, 5, 6],
     "descripcion": "Teorema de Tales con rectas paralelas cortadas por dos secantes", "crear": nivel1},
    {"id": "semejanza", "nivel": 2, "ejemplos": [7, 8, 9, 10, 11, 12],
     "descripcion": "Posición de Tales, triángulos semejantes, razón k, perímetro y área, escala", "crear": nivel2},
    {"id": "problemas-semejanza", "nivel": 3, "ejemplos": [13, 14, 15, 16, 17, 18],
     "descripcion": "Problemas: sombras, rampas, mapas, espejo, foto ampliada y áreas en un plano", "crear": nivel3},
]


def limpio(x):
    x = d(x)
    return x == x.quantize(D("0.01"))


def valido(receta, item, lineas=None, resultado=None):
    try:
        filas = resolver(item)
    except (AssertionError, ValueError, KeyError, ZeroDivisionError):
        return False
    nums = re.findall(r"\$\\res\{(.*?)\}\$", resumen(filas))
    return all(len(re.sub(r"[^0-9]", "", x)) <= 9 for x in nums) and "{,}" not in "".join(
        re.findall(r"\d+\{,\}\d{3,}", " ".join(filas)))


def ejercicio(receta, item):
    if not valido(receta, item):
        return None
    e, sol, res_ = solucion(item)
    return {"enunciado": e, "solucion": sol, "resumen": res_}


FICHA_APROBADA = EJERCICIOS
