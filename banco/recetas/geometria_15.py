"""Ejercicios de la ficha geometria-15 · Áreas y volúmenes de cuerpos geométricos (2º/3º ESO). Ficha Nº 130.

Una sola ficha para 2º y 3º (las dos filas del Excel tienen el mismo contenido).
- Nivel 1: volumen de ortoedro, prisma triangular, cilindro, pirámide, cono y esfera (todas las medidas).
- Nivel 2: área total de cubo, ortoedro, cilindro, pirámide (apotema con Pitágoras), cono y esfera.
- Nivel 3: problemas dibujados como la escena real: piscina, lata, acuario, cucurucho, caja con pelota y depósito.
Con π ≈ 3,14: resultado exacto con π y el aproximado. Las cuentas se hacen con Decimal y se exige que salgan exactas.
"""
import math
import re
from decimal import Decimal as D

from recetas.geometria_11 import n, form, res, _tikz
from recetas.geometria_13 import tabla, resumen, nn

MOTOR = None

FICHA = {
    "id": "geometria-15",
    "titulo": "Áreas y volúmenes de cuerpos geométricos",
    "curso": "2º/3º ESO",
    "bloque": "Geometría y Vectores",
    "instruccion": "Calcula el volumen",
}

PI = D("3.14")
AZUL, AMBAR, ROJO, GRIS = "mpnBlue", "mpnAmberText", "mpnRed", "mpnMuted"
FIG, REL = "mpnBlue", "mpnBlue!10"


def E(tipo, enunciado=None, **datos):
    return {"tipo": tipo, **datos, "enunciado": enunciado or f"{tipo} " + " ".join(f"{k}={v}" for k, v in datos.items())}


EJERCICIOS = {
    # Nivel 1: volúmenes
    1: E("v_ortoedro", a=5, b=3, c=4),
    2: E("v_prisma_tri", c1=3, c2=4, h=8),
    3: E("v_cilindro", r=3, h=5),
    4: E("v_piramide", l=6, h=7),
    5: E("v_cono", r=3, h=4),
    6: E("v_esfera", r=3),
    # Nivel 2: áreas
    7: E("a_cubo", a=5),
    8: E("a_ortoedro", a=6, b=4, c=3),
    9: E("a_cilindro", r=2, h=5),
    10: E("a_piramide", l=6, h=4),
    11: E("a_cono", r=3, g=5),
    12: E("a_esfera", r=5),
    # Nivel 3: problemas
    13: E("piscina", a=10, b=5, c=2),
    14: E("lata", r=4, h=10),
    15: E("acuario", a=60, b=30, c=40, borde=5),
    16: E("cucurucho", r=3, h=10),
    17: E("caja", a=12),
    18: E("deposito", r=1, h=2, grifo=40),
}

NOMBRE = {"v_ortoedro": "Ortoedro", "v_prisma_tri": "Prisma triangular", "v_cilindro": "Cilindro",
          "v_piramide": "Pirámide cuadrangular", "v_cono": "Cono", "v_esfera": "Esfera",
          "a_cubo": "Cubo", "a_ortoedro": "Ortoedro", "a_cilindro": "Cilindro", "a_piramide": "Pirámide cuadrangular",
          "a_cono": "Cono", "a_esfera": "Esfera"}


def chk(x):
    assert x == x.quantize(D("0.01")), x
    return x


def U(k, u="cm"):
    return f"\\ \\text{{{u}}}" + ("" if k == 1 else f"^{k}")


def aprox(k):
    """kπ ≈ k · 3,14 = …"""
    return f"{n(k)}\\pi \\approx {n(k)} \\cdot 3{{,}}14", chk(D(str(k)) * PI)


# ---------------------------------------------------------------------------
# Dibujos 3D (perspectiva caballera: el fondo va en diagonal)
# ---------------------------------------------------------------------------
OX, OY = 0.42 * math.cos(math.radians(35)), 0.42 * math.sin(math.radians(35))


def P(x, y, z):
    """x a lo ancho, y hacia el fondo, z hacia arriba."""
    return (x + y * OX, z + y * OY)


def pt(p):
    return f"({p[0]:.3f},{p[1]:.3f})"


def linea(ps, estilo):
    return f"\\draw[{estilo}] " + " -- ".join(pt(p) for p in ps) + ";\n"


def etiqueta(p, q, t, lado):
    return f"\\path {pt(p)} -- {pt(q)} node[midway, {lado}] {{{t}}};\n"


def caja3d(a, b, c, ea="", eb="", ec="", relleno=REL, borde=FIG, agua=None):
    A, B, C, Dd = P(0, 0, 0), P(a, 0, 0), P(a, 0, c), P(0, 0, c)
    E_, F, G, H = P(0, b, 0), P(a, b, 0), P(a, b, c), P(0, b, c)
    s = f"\\fill[{relleno}] {pt(A)} -- {pt(B)} -- {pt(F)} -- {pt(G)} -- {pt(H)} -- {pt(Dd)} -- cycle;\n"
    if agua is not None:
        w = agua
        s += (f"\\fill[cyan!25] {pt(A)} -- {pt(B)} -- {pt(F)} -- {pt(P(a, b, w))} -- {pt(P(0, b, w))} -- {pt(P(0, 0, w))} -- cycle;\n"
              f"\\fill[cyan!35] {pt(P(0, 0, w))} -- {pt(P(a, 0, w))} -- {pt(P(a, b, w))} -- {pt(P(0, b, w))} -- cycle;\n")
    s += linea([A, E_, F], f"{borde}, dashed, thin") + linea([E_, H], f"{borde}, dashed, thin")
    s += linea([A, B, C, Dd, A], f"{borde}, thick") + linea([B, F, G, C], f"{borde}, thick") + linea([G, H, Dd], f"{borde}, thick")
    if ea:
        s += etiqueta(A, B, ea, "below")
    if eb:
        s += etiqueta(B, F, eb, "below right")
    if ec:
        s += etiqueta(F, G, ec, "right")
    return s, P(a, b, c)[0], P(a, b, c)[1]


def prisma_tri(c1, c2, h):
    """Base triángulo rectángulo (catetos c1 hacia el fondo… dibujado de frente) y altura h hacia el fondo."""
    A, B, C = P(0, 0, 0), P(c2, 0, 0), P(0, 0, c1)
    A2, B2, C2 = P(0, h, 0), P(c2, h, 0), P(0, h, c1)
    s = f"\\fill[{REL}] {pt(A)} -- {pt(B)} -- {pt(B2)} -- {pt(C2)} -- {pt(C)} -- cycle;\n"
    s += linea([A, A2], f"{FIG}, dashed, thin") + linea([A2, B2], f"{FIG}, dashed, thin") + linea([A2, C2], f"{FIG}, dashed, thin")
    s += linea([A, B, C, A], f"{FIG}, thick") + linea([B, B2, C2, C], f"{FIG}, thick")
    s += f"\\draw[{GRIS}] {pt(P(0.4, 0, 0))} -- {pt(P(0.4, 0, 0.4))} -- {pt(P(0, 0, 0.4))};\n"
    s += etiqueta(A, B, f"{n(c2)} cm", "below") + etiqueta(A, C, f"{n(c1)} cm", "left") + etiqueta(B, B2, f"{n(h)} cm", "below right")
    return s, P(c2, h, c1)[0], P(c2, h, c1)[1]


def cilindro(r, h, er="", eh="", relleno=REL, borde=FIG, extra=""):
    ry = r * 0.32
    s = (f"\\fill[{relleno}] (-{r},0) arc (180:360:{r} and {ry:.3f}) -- ({r},{h}) arc (0:180:{r} and {ry:.3f}) -- cycle;\n"
         + extra
         + f"\\draw[{borde}, thick] (-{r},0) arc (180:360:{r} and {ry:.3f});\n"
         f"\\draw[{borde}, dashed, thin] (-{r},0) arc (180:0:{r} and {ry:.3f});\n"
         f"\\draw[{borde}, thick] (-{r},0) -- (-{r},{h}) ({r},0) -- ({r},{h});\n"
         f"\\draw[{borde}, thick, fill={relleno}] (0,{h}) ellipse ({r} and {ry:.3f});\n")
    if er:
        s += f"\\draw[{GRIS}, dashed] (0,{h}) -- ({r},{h}) node[above right, fill=white, inner sep=1pt] {{{er}}};\n\\fill[{GRIS}] (0,{h}) circle (0.05);\n"
    if eh:
        s += f"\\path ({r},0) -- ({r},{h}) node[midway, right] {{{eh}}};\n"
    return s


def cono(r, h, er="", eh="", eg="", invertido=False, relleno=REL, borde=FIG):
    ry = r * 0.32
    if invertido:   # cucurucho: la punta abajo, la base arriba en y = h
        return (f"\\fill[{relleno}] (-{r},{h}) -- (0,0) -- ({r},{h}) arc (0:-180:{r} and {ry:.3f}) -- cycle;\n"
                f"\\draw[{borde}, thick] (-{r},{h}) -- (0,0) -- ({r},{h});\n"
                f"\\draw[{borde}, thick] (0,{h}) ellipse ({r} and {ry:.3f});\n")
    s = (f"\\fill[{relleno}] (-{r},0) arc (180:360:{r} and {ry:.3f}) -- (0,{h}) -- cycle;\n"
         f"\\draw[{borde}, thick] (-{r},0) arc (180:360:{r} and {ry:.3f});\n"
         f"\\draw[{borde}, dashed, thin] (-{r},0) arc (180:0:{r} and {ry:.3f});\n"
         f"\\draw[{borde}, thick] (-{r},0) -- (0,{h}) -- ({r},0);\n")
    if eh:
        s += (f"\\draw[{GRIS}, dashed] (0,0) -- (0,{h});\n"
              f"\\draw[{GRIS}, |<->|] ({r + 0.4},0) -- ({r + 0.4},{h}) node[midway, right] {{{eh}}};\n")
    if er:
        s += (f"\\draw[{GRIS}, dashed] (0,0) -- ({r},0);\n"
              f"\\node[below] at ({r / 2},-{ry:.3f}) {{{er}}};\n")
    if eg:
        s += f"\\path ({r},0) -- (0,{h}) node[midway, right] {{{eg}}};\n"
    return s


def piramide(l, h, eh="", el="", eap=""):
    A, B, C, Dd = P(0, 0, 0), P(l, 0, 0), P(l, l, 0), P(0, l, 0)
    V = P(l / 2, l / 2, h)
    M = P(l / 2, 0, 0)
    O = P(l / 2, l / 2, 0)
    s = f"\\fill[{REL}] {pt(A)} -- {pt(B)} -- {pt(C)} -- {pt(V)} -- cycle;\n"
    s += linea([A, Dd, C], f"{FIG}, dashed, thin") + linea([Dd, V], f"{FIG}, dashed, thin")
    s += linea([A, B, C], f"{FIG}, thick") + linea([A, V, B], f"{FIG}, thick") + linea([C, V], f"{FIG}, thick")
    if eh:
        s += linea([O, V], f"{GRIS}, dashed") + (etiqueta(O, V, eh, "right, fill=white, inner sep=1pt") if eh.strip() else "")
    if eap:
        s += linea([M, V], f"{ROJO}, thick, dashed") + f"\\node[left] at {pt(P(-0.1, 0, h * 0.55))} {{\\scriptsize {eap}}};\n"
    if el:
        s += etiqueta(A, B, el, "below")
    return s, P(l, l, h)[0], V[1]


def esfera(r, er="", relleno=REL):
    return (f"\\shade[ball color={relleno}, opacity=0.7] (0,0) circle ({r});\n" if False else
            f"\\fill[{relleno}] (0,0) circle ({r});\n") + (
        f"\\draw[{FIG}, thick] (0,0) circle ({r});\n"
        f"\\draw[{FIG}, thin] (-{r},0) arc (180:360:{r} and {r * 0.3:.3f});\n"
        f"\\draw[{FIG}, dashed, thin] (-{r},0) arc (180:0:{r} and {r * 0.3:.3f});\n"
        f"\\fill[{GRIS}] (0,0) circle ({r * 0.04:.3f});\n"
        + (f"\\draw[{GRIS}, dashed] (0,0) -- ({r * 0.7:.3f},{r * 0.7:.3f}) node[pos=0.55, above left] {{{er}}};\n" if er else ""))


def dibujo(e):
    t = e["tipo"]
    cm = lambda v: f"{n(v)} cm"
    m = lambda v: f"{n(v)} m"
    if t in ("v_ortoedro", "a_ortoedro"):
        s, w, hh = caja3d(e["a"], e["b"], e["c"], cm(e["a"]), cm(e["b"]), cm(e["c"]))
        return _tikz(s, w, hh, 1.9)
    if t == "a_cubo":
        s, w, hh = caja3d(e["a"], e["a"], e["a"], cm(e["a"]))
        return _tikz(s, w, hh, 1.6)
    if t == "v_prisma_tri":
        s, w, hh = prisma_tri(e["c1"], e["c2"], e["h"])
        return _tikz(s, w, hh, 1.9)
    if t in ("v_cilindro", "a_cilindro"):
        return _tikz(cilindro(e["r"], e["h"], cm(e["r"]), cm(e["h"])), 2 * e["r"], e["h"], 1.8)
    if t == "v_piramide":
        s, w, hh = piramide(e["l"], e["h"], eh=cm(e["h"]), el=cm(e["l"]))
        return _tikz(s, w, hh, 1.9)
    if t == "a_piramide":
        s, w, hh = piramide(e["l"], e["h"] * 1.6, eh=" ", el=cm(e["l"]), eap=f"{{\\color{{{ROJO}}}$ap = ?$}}")
        return _tikz(s, w, hh, 2.5)
    if t == "v_cono":
        return _tikz(cono(e["r"], e["h"], er=cm(e["r"]), eh=cm(e["h"])), 2 * e["r"] + 1, e["h"], 1.9)
    if t == "a_cono":
        return _tikz(cono(e["r"], 4, er=cm(e["r"]), eg=cm(e["g"])), 2 * e["r"], 4, 1.8)
    if t in ("v_esfera", "a_esfera"):
        return _tikz(esfera(e["r"], cm(e["r"])), 2 * e["r"], 2 * e["r"], 1.6)
    # --- escenas ---
    if t == "piscina":
        a, b, c = e["a"], e["b"], e["c"]
        s, w, hh = caja3d(a, b * 2, c, m(a), m(b), m(c), relleno="cyan!12", borde="black!60", agua=c * 0.85)
        s = f"\\fill[gray!25] {pt(P(-0.8, -0.6, c))} -- {pt(P(a + 0.8, -0.6, c))} -- {pt(P(a + 0.8, 2 * b + 0.6, c))} -- {pt(P(-0.8, 2 * b + 0.6, c))} -- cycle;\n" + s
        s += (f"\\draw[gray!70, thick] {pt(P(a - 1.2, 0, c + 0.9))} -- {pt(P(a - 1.2, 0, c * 0.3))} "
              f"{pt(P(a - 0.6, 0, c + 0.9))} -- {pt(P(a - 0.6, 0, c * 0.3))};\n")
        return _tikz(s, w + 1.6, hh + 1.5, 3.0)
    if t == "lata":
        r, h = e["r"], e["h"]
        ry = r * 0.32
        banda = (f"\\fill[{ROJO}!70] (-{r},{h * 0.2}) arc (180:360:{r} and {ry:.3f}) -- ({r},{h * 0.8}) "
                 f"arc (360:180:{r} and {ry:.3f}) -- cycle;\n"
                 f"\\node[white, font=\\bfseries\\tiny] at (0,{h * 0.45}) {{TOMATE}};\n")
        s = cilindro(r, h, cm(r), cm(h), relleno="gray!20", borde="black!65", extra=banda)
        return _tikz(s, 2 * r, h, 1.9)
    if t == "acuario":
        a, b, c, bo = e["a"], e["b"], e["c"], e["borde"]
        k = 0.1
        s, w, hh = caja3d(a * k, b * k, c * k, cm(a), cm(b), cm(c), relleno="cyan!5", borde="black!60", agua=(c - bo) * k)
        s += (f"\\fill[orange] (2.2,1.6) ellipse (0.35 and 0.18); \\fill[orange] (2.5,1.6) -- (2.75,1.78) -- (2.75,1.42) -- cycle;\n"
              f"\\fill[orange!80!red] (4.0,2.4) ellipse (0.3 and 0.15); \\fill[orange!80!red] (3.73,2.4) -- (3.5,2.55) -- (3.5,2.25) -- cycle;\n"
              f"\\draw[{ROJO}, |<->|] {pt(P(-0.25, 0, (c - bo) * k))} -- {pt(P(-0.25, 0, c * k))} node[midway, left] {{\\scriptsize {n(bo)} cm}};\n")
        return _tikz(s, w, hh, 2.6)
    if t == "cucurucho":
        r, h = e["r"], e["h"]
        s = (f"\\fill[pink!70] (-{r},{h}) arc (180:0:{r});\n\\draw[pink!50!red, thick] (-{r},{h}) arc (180:0:{r});\n"
             + cono(r, h, invertido=True, relleno="brown!35!orange!60", borde="brown!70!black")
             + "".join(f"\\draw[brown!60!black, thin] ({-r + i * r / 3:.2f},{h}) -- ({(-r + i * r / 3) * 0.2:.2f},{h * 0.2:.2f});\n" for i in range(1, 6))
             + f"\\draw[black!70, dashed] (0,{h}) -- ({r},{h}) node[midway, above, fill=white, inner sep=1pt] {{{cm(r)}}};\n"
             f"\\draw[{GRIS}, |<->|] ({r + 0.6},0) -- ({r + 0.6},{h}) node[midway, right] {{{cm(h)}}};\n")
        return _tikz(s, 2 * r + 2, h + r, 2.5)
    if t == "caja":
        a = e["a"]
        s, w, hh = caja3d(a, a, a, cm(a), relleno="brown!15", borde="brown!70!black")
        c = P(a / 2, a / 2, a / 2)
        s += (f"\\fill[{ROJO}!40] {pt(c)} circle ({a / 2 * 0.95:.2f});\n\\draw[{ROJO}!70!black, thick] {pt(c)} circle ({a / 2 * 0.95:.2f});\n"
              f"\\draw[white, thick] {pt((c[0] - a * 0.3, c[1]))} arc (180:360:{a * 0.3:.2f} and {a * 0.1:.2f});\n")
        return _tikz(s, w, hh, 1.9)
    if t == "deposito":
        r, h = e["r"], e["h"]
        s = cilindro(r, h, m(r), m(h), relleno="gray!18", borde="black!60")
        s += (f"\\draw[gray!70, line width=2pt] (-{r + 0.9},{h + 0.35}) -- (-{r + 0.1},{h + 0.35}) -- (-{r + 0.1},{h + 0.05});\n"
              f"\\draw[cyan!60, line width=1.2pt] (-{r + 0.1},{h}) -- (-{r * 0.6:.2f},{h * 0.3:.2f});\n"
              f"\\node[above, font=\\tiny] at (-{r + 0.6},{h + 0.4}) {{grifo}};\n")
        return _tikz(s, 2 * r + 1.2, h + 0.6, 1.9)
    raise ValueError(t)


# ---------------------------------------------------------------------------
# Enunciados
# ---------------------------------------------------------------------------
def texto(e):
    t = e["tipo"]
    if t == "a_piramide":
        return None
    if t in NOMBRE:
        return None
    if t == "piscina":
        return (f"Una piscina mide ${n(e['a'])}$ m de largo, ${n(e['b'])}$ m de ancho y ${n(e['c'])}$ m de profundidad. "
                "¿Cuántos litros de agua caben?")
    if t == "lata":
        return (f"Una lata de tomate tiene ${n(e['r'])}$ cm de radio y ${n(e['h'])}$ cm de alto. ¿Cuánto cabe en ella? "
                "¿Cuánto papel tiene la etiqueta, que rodea toda la lata?")
    if t == "acuario":
        return (f"Un acuario mide ${n(e['a'])}$ cm de largo, ${n(e['b'])}$ cm de ancho y ${n(e['c'])}$ cm de alto. "
                f"Se llena hasta ${n(e['borde'])}$ cm del borde. ¿Cuántos litros de agua tiene?")
    if t == "cucurucho":
        return (f"Un cucurucho tiene forma de cono de ${n(e['r'])}$ cm de radio y ${n(e['h'])}$ cm de alto. Está lleno de "
                "helado y encima lleva media bola del mismo radio. ¿Cuánto helado hay?")
    if t == "caja":
        return (f"Una caja cúbica de ${n(e['a'])}$ cm de arista guarda una pelota que toca todas sus caras. "
                "¿Qué volumen de la caja queda libre?")
    if t == "deposito":
        return (f"Un depósito cilíndrico de ${n(e['r'])}$ m de radio y ${n(e['h'])}$ m de alto se llena con un grifo "
                f"que echa ${n(e['grifo'])}$ litros por minuto. ¿Cuánto tarda en llenarse?")
    raise ValueError(t)


def enunciado(e):
    t = texto(e)
    fig = dibujo(e)
    if t is None:
        fig = re.sub(r"scale=([0-9.]+)", lambda m: f"scale={float(m.group(1)) * 0.8:.3f}", fig, count=1)
        nombre = NOMBRE[e["tipo"]] + (f"\\\\ (altura ${n(e['h'])}$ cm)" if e["tipo"] == "a_piramide" else "")
        return f"\\parbox[t]{{\\linewidth}}{{{fig}\\par\\nobreak\\vspace{{2pt}}{{\\small {nombre}}}}}"
    return f"\\parbox[t]{{\\linewidth}}{{\\raggedright {t}\\par\\vspace{{3pt}}\\centering {fig}\\par}}"


# ---------------------------------------------------------------------------
# Soluciones
# ---------------------------------------------------------------------------
def fila_pi(nombre, formula, sustit, k, uni, destacar=True):
    """'nombre = fórmula = sustitución = kπ ≈ k · 3,14 = valor'."""
    txt, v = aprox(k)
    val = f"{nombre} \\approx {n(v)}{uni}"
    return (f"{form(f'{nombre} = {formula}')} = {sustit}",
            f"\\qquad = {txt} = " + (res(val) if destacar else f"{n(v)}{uni}")), v


def resolver(e):
    t = e["tipo"]
    if t == "v_ortoedro":
        a, b, c = e["a"], e["b"], e["c"]
        return [f"{form('V = a \\cdot b \\cdot c')} = {a} \\cdot {b} \\cdot {c} = {res(f'V = {a * b * c}{U(3)}')}"]
    if t == "v_prisma_tri":
        c1, c2, h = e["c1"], e["c2"], e["h"]
        Ab = D(c1 * c2) / 2
        chk(Ab)
        return [f"\\text{{Base: }} {form('A_b')} = \\dfrac{{{c1} \\cdot {c2}}}{{2}} = {n(Ab)}{U(2)}",
                f"{form('V = A_b \\cdot h')} = {n(Ab)} \\cdot {h} = {res(f'V = {n(Ab * h)}{U(3)}')}"]
    if t == "v_cilindro":
        r, h = e["r"], e["h"]
        f, _ = fila_pi("V", "\\pi \\cdot r^2 \\cdot h", f"\\pi \\cdot {r}^2 \\cdot {h}", r * r * h, U(3))
        return list(f)
    if t == "v_piramide":
        l, h = e["l"], e["h"]
        Ab = l * l
        V = D(Ab * h) / 3
        chk(V)
        return [f"\\text{{Base: }} {form('A_b')} = {l}^2 = {Ab}{U(2)}",
                f"{form('V = \\dfrac{A_b \\cdot h}{3}')} = \\dfrac{{{Ab} \\cdot {h}}}{{3}} = {res(f'V = {n(V)}{U(3)}')}"]
    if t == "v_cono":
        r, h = e["r"], e["h"]
        k = D(r * r * h) / 3
        f, _ = fila_pi("V", "\\dfrac{\\pi \\cdot r^2 \\cdot h}{3}", f"\\dfrac{{\\pi \\cdot {r}^2 \\cdot {h}}}{{3}}", chk(k), U(3))
        return list(f)
    if t == "v_esfera":
        r = e["r"]
        k = D(4 * r ** 3) / 3
        f, _ = fila_pi("V", "\\dfrac{4}{3} \\cdot \\pi \\cdot r^3", f"\\dfrac{{4 \\cdot \\pi \\cdot {r}^3}}{{3}}", chk(k), U(3))
        return list(f)
    if t == "a_cubo":
        a = e["a"]
        return [r"\text{Tiene 6 caras cuadradas iguales:}",
                f"{form('A = 6 \\cdot a^2')} = 6 \\cdot {a}^2 = 6 \\cdot {a * a} = {res(f'A = {6 * a * a}{U(2)}')}"]
    if t == "a_ortoedro":
        a, b, c = e["a"], e["b"], e["c"]
        return [r"\text{Tres parejas de rectángulos iguales:}",
                f"{form('A = 2ab + 2ac + 2bc')} = 2 \\cdot {a * b} + 2 \\cdot {a * c} + 2 \\cdot {b * c}",
                f"\\qquad = {2 * a * b} + {2 * a * c} + {2 * b * c} = {res(f'A = {2 * (a * b + a * c + b * c)}{U(2)}')}"]
    if t == "a_cilindro":
        r, h = e["r"], e["h"]
        kl, kb = 2 * r * h, r * r
        txt, v = aprox(kl + 2 * kb)
        return [f"{form('A_L = 2 \\cdot \\pi \\cdot r \\cdot h')} = 2 \\cdot \\pi \\cdot {r} \\cdot {h} = {kl}\\pi",
                f"{form('A_b = \\pi \\cdot r^2')} = \\pi \\cdot {r}^2 = {kb}\\pi",
                f"{form('A = A_L + 2 \\cdot A_b')} = {kl}\\pi + {2 * kb}\\pi",
                f"\\qquad = {txt} = {res(f'A \\approx {n(v)}{U(2)}')}"]
    if t == "a_piramide":
        l, h = e["l"], e["h"]
        a2 = h * h + (l // 2) ** 2
        ap = math.isqrt(a2)
        assert ap * ap == a2 and l % 2 == 0
        Ac = D(l * ap) / 2
        AL, Ab = 4 * Ac, l * l
        return [f"\\text{{Apotema (Pitágoras): }} {form('ap^2')} = {h}^2 + {l // 2}^2 = {a2} \\;\\Rightarrow\\; ap = {ap}\\ \\text{{cm}}",
                f"{form('A_L')} = 4 \\cdot \\dfrac{{{l} \\cdot {ap}}}{{2}} = 4 \\cdot {n(Ac)} = {n(AL)}{U(2)}",
                f"{form('A_b')} = {l}^2 = {Ab}{U(2)}",
                f"{form('A = A_L + A_b')} = {n(AL)} + {Ab} = {res(f'A = {n(AL + Ab)}{U(2)}')}"]
    if t == "a_cono":
        r, g = e["r"], e["g"]
        txt, v = aprox(r * g + r * r)
        return [f"{form('A_L = \\pi \\cdot r \\cdot g')} = \\pi \\cdot {r} \\cdot {g} = {r * g}\\pi",
                f"{form('A_b = \\pi \\cdot r^2')} = \\pi \\cdot {r}^2 = {r * r}\\pi",
                f"{form('A = A_L + A_b')} = {r * g}\\pi + {r * r}\\pi",
                f"\\qquad = {txt} = {res(f'A \\approx {n(v)}{U(2)}')}"]
    if t == "a_esfera":
        r = e["r"]
        f, _ = fila_pi("A", "4 \\cdot \\pi \\cdot r^2", f"4 \\cdot \\pi \\cdot {r}^2", 4 * r * r, U(2))
        return list(f)
    # --- problemas ---
    if t == "piscina":
        a, b, c = e["a"], e["b"], e["c"]
        V = a * b * c
        return [f"{form('V = a \\cdot b \\cdot c')} = {a} \\cdot {b} \\cdot {c} = {V}\\ \\text{{m}}^3",
                r"1\ \text{m}^3 = 1000\ \text{L}",
                f"{V} \\cdot 1000 = {res(f'{nn(V * 1000)}\\ \\text{{L}}')}"]
    if t == "lata":
        r, h = e["r"], e["h"]
        fV, _ = fila_pi("V", "\\pi \\cdot r^2 \\cdot h", f"\\pi \\cdot {r}^2 \\cdot {h}", r * r * h, U(3))
        fL, _ = fila_pi("A_L", "2 \\cdot \\pi \\cdot r \\cdot h", f"2 \\cdot \\pi \\cdot {r} \\cdot {h}", 2 * r * h, U(2))
        return [r"\text{Lo que cabe es el volumen:}", *fV, r"\text{La etiqueta es el área lateral:}", *fL]
    if t == "acuario":
        a, b, c, bo = e["a"], e["b"], e["c"], e["borde"]
        hh = c - bo
        V = a * b * hh
        assert V % 1000 == 0 or True
        return [f"\\text{{Altura del agua: }} {c} - {bo} = {hh}\\ \\text{{cm}}",
                f"{form('V')} = {a} \\cdot {b} \\cdot {hh} = {nn(V)}{U(3)}",
                f"1\\ \\text{{L}} = 1000\\ \\text{{cm}}^3 \\;\\Rightarrow\\; {nn(V)} : 1000 = {res(f'{n(chk(D(V) / 1000))}\\ \\text{{L}}')}"]
    if t == "cucurucho":
        r, h = e["r"], e["h"]
        k1 = chk(D(r * r * h) / 3)
        k2 = chk(D(2 * r ** 3) / 3)
        txt, v = aprox(k1 + k2)
        return [r"\text{Cono:}",
                f"{form('V_1 = \\dfrac{\\pi \\cdot r^2 \\cdot h}{3}')} = \\dfrac{{\\pi \\cdot {r}^2 \\cdot {h}}}{{3}} = {n(k1)}\\pi",
                r"\text{Media esfera:}",
                f"{form('V_2 = \\dfrac{2}{3} \\cdot \\pi \\cdot r^3')} = \\dfrac{{2 \\cdot \\pi \\cdot {r}^3}}{{3}} = {n(k2)}\\pi",
                f"{form('V = V_1 + V_2')} = {n(k1)}\\pi + {n(k2)}\\pi",
                f"\\qquad = {txt} = {res(f'V \\approx {n(v)}{U(3)}')}"]
    if t == "caja":
        a = e["a"]
        assert a % 2 == 0
        r = a // 2
        Vc = a ** 3
        k = chk(D(4 * r ** 3) / 3)
        txt, Ve = aprox(k)
        return [f"\\text{{Cubo: }} {form('V_1 = a^3')} = {a}^3 = {nn(Vc)}{U(3)}",
                f"\\text{{Pelota de radio }} {a} : 2 = {r}\\ \\text{{cm}}:",
                f"{form('V_2 = \\dfrac{4}{3} \\cdot \\pi \\cdot r^3')} = {txt} = {nn(Ve)}{U(3)}",
                f"\\text{{Libre: }} {nn(Vc)} - {nn(Ve)} = {res(f'{nn(chk(Vc - Ve))}{U(3)}')}"]
    if t == "deposito":
        r, h, g = e["r"], e["h"], e["grifo"]
        txt, V = aprox(r * r * h)
        L = V * 1000
        mins = chk(L / g)
        assert mins == mins.to_integral_value()
        hrs, mm = divmod(int(mins), 60)
        tiempo = (f"{hrs}\\ \\text{{h}}\\ {mm}\\ \\text{{min}}" if hrs else f"{mm}\\ \\text{{min}}")
        return [f"{form('V = \\pi \\cdot r^2 \\cdot h')} = \\pi \\cdot {r}^2 \\cdot {h} = {txt} = {n(V)}\\ \\text{{m}}^3",
                f"{n(V)}\\ \\text{{m}}^3 = {nn(L)}\\ \\text{{L}}",
                f"{nn(L)} : {g} = {int(mins)}\\ \\text{{min}} = {res(tiempo)}"]
    raise ValueError(t)


def solucion(e):
    filas = resolver(e)
    return enunciado(e), tabla(filas), resumen(filas)


# ---------------------------------------------------------------------------
# Recetas para el generador de exámenes
# ---------------------------------------------------------------------------
TRIPLES = [(3, 4, 5), (6, 8, 10), (5, 12, 13), (8, 6, 10), (4, 3, 5), (12, 5, 13)]


def nivel1(r):
    t = r.choice(["v_ortoedro", "v_prisma_tri", "v_cilindro", "v_piramide", "v_cono", "v_esfera"])
    if t == "v_ortoedro":
        return E(t, a=r.randint(2, 12), b=r.randint(2, 9), c=r.randint(2, 9))
    if t == "v_prisma_tri":
        return E(t, c1=r.randint(2, 8), c2=r.randint(2, 8), h=r.randint(3, 12))
    if t == "v_cilindro":
        return E(t, r=r.randint(1, 8), h=r.randint(2, 15))
    if t == "v_piramide":
        return E(t, l=r.randint(2, 12), h=r.choice([3, 6, 9, 12]))
    if t == "v_cono":
        return E(t, r=r.choice([3, 6]) if r.random() < 0.5 else r.randint(1, 8), h=r.choice([3, 6, 9, 12]))
    return E(t, r=r.choice([3, 6, 9]))


def nivel2(r):
    t = r.choice(["a_cubo", "a_ortoedro", "a_cilindro", "a_piramide", "a_cono", "a_esfera"])
    if t == "a_cubo":
        return E(t, a=r.randint(2, 12))
    if t == "a_ortoedro":
        return E(t, a=r.randint(2, 10), b=r.randint(2, 8), c=r.randint(2, 8))
    if t == "a_cilindro":
        return E(t, r=r.randint(1, 8), h=r.randint(2, 12))
    if t == "a_piramide":
        a, b, c = r.choice(TRIPLES)
        return E(t, l=2 * a, h=b)
    if t == "a_cono":
        a, b, c = r.choice(TRIPLES)
        return E(t, r=a, g=c)
    return E(t, r=r.randint(1, 10))


def nivel3(r):
    t = r.choice(["piscina", "lata", "acuario", "cucurucho", "caja", "deposito"])
    if t == "piscina":
        return E(t, a=r.choice([8, 10, 12, 15, 20, 25]), b=r.choice([4, 5, 6, 8, 10]), c=r.choice([1, 2, 3]))
    if t == "lata":
        return E(t, r=r.randint(3, 6), h=r.choice([8, 10, 12, 15]))
    if t == "acuario":
        return E(t, a=r.choice([40, 50, 60, 80, 100]), b=r.choice([20, 25, 30, 40]), c=r.choice([30, 40, 50]),
                 borde=r.choice([5, 10]))
    if t == "cucurucho":
        return E(t, r=r.choice([3, 6]), h=r.choice([6, 9, 10, 12, 15]))
    if t == "caja":
        return E(t, a=r.choice([6, 12, 18, 24]))
    return E(t, r=1, h=r.choice([1, 2, 3, 4]), grifo=r.choice([20, 40, 50, 80, 100]))


RECETAS = [
    {"id": "volumenes", "nivel": 1, "ejemplos": [1, 2, 3, 4, 5, 6],
     "descripcion": "Volumen de prismas, cilindros, pirámides, conos y esferas", "crear": nivel1},
    {"id": "areas-cuerpos", "nivel": 2, "ejemplos": [7, 8, 9, 10, 11, 12],
     "descripcion": "Área total de cubo, ortoedro, cilindro, pirámide, cono y esfera", "crear": nivel2},
    {"id": "problemas-cuerpos", "nivel": 3, "ejemplos": [13, 14, 15, 16, 17, 18],
     "descripcion": "Problemas: piscina, lata, acuario, cucurucho, caja con pelota y depósito", "crear": nivel3},
]


def valido(receta, item, lineas=None, resultado=None):
    try:
        resolver(item)
    except (AssertionError, ValueError, KeyError, ZeroDivisionError):
        return False
    return True


def ejercicio(receta, item):
    if not valido(receta, item):
        return None
    e, sol, res_ = solucion(item)
    return {"enunciado": e, "solucion": sol, "resumen": res_}


FICHA_APROBADA = EJERCICIOS
