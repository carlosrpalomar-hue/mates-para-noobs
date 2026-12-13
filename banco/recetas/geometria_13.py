"""Ejercicios de la ficha geometria-13 · Áreas y perímetros de figuras planas (2º ESO). Ficha Nº 128.

Indicación del usuario (13-12-2026): el nivel básico usa lo de la Nº 111 (1º) y luego se avanza.
- Nivel 1: las figuras de 1º con todas las medidas (números nuevos); usa recetas/geometria_11.py.
- Nivel 2: falta una medida y se halla con Pitágoras (altura, lado), y el sector y la corona circular.
- Nivel 3: figuras compuestas y problemas dibujados como la escena real (ventana, pista, terreno, rueda).
Con el círculo se usa π ≈ 3,14 (resultado exacto con π y el aproximado).
"""
import math
import re
from decimal import Decimal as D

from recetas import geometria_11 as G
from recetas.geometria_11 import n, u1, u2, form, res, _tikz, _poli, _cota, _altura, partir, PI, FIG, RELLENO, AUX


def tabla(filas):
    """Como la de geometria-11, algo más junta (las soluciones de 2º son más largas)."""
    filas = [x for f in filas for x in partir(f)]
    cuerpo = filas[0]
    for a, b in zip(filas, filas[1:]):   # más aire si alguna de las dos filas lleva fracciones
        cuerpo += (r" \\[8pt] " if r"\dfrac" in a or r"\dfrac" in b else r" \\[1pt] ") + b
    return r"{\renewcommand{\arraystretch}{1.35}$\begin{array}[t]{@{}l@{}}" + cuerpo + r"\end{array}$}"

MOTOR = None

FICHA = {
    "id": "geometria-13",
    "titulo": "Áreas y perímetros de figuras planas",
    "curso": "2º ESO",
    "bloque": "Geometría y Vectores",
    "instruccion": "Calcula el perímetro y el área",
}

ROJO, VERDE, AMBAR = "mpnRed", "mpnGreen", "mpnAmberText"
E = G.E

NOMBRE2 = {"pit_rect": "Rectángulo", "pit_iso": "Triángulo isósceles", "pit_rombo": "Rombo",
           "pit_trap": "Trapecio isósceles", "sector": "Sector circular", "corona": "Corona circular (solo el área)"}

NUEVOS = {"pit_rect", "pit_rombo", "pit_iso", "pit_trap", "sector", "corona",
          "ele", "ventana", "inscrito", "pista", "terreno", "rueda"}

EJERCICIOS = {
    # Nivel 1: las figuras de 1º con todas las medidas
    1: E("rectangulo", b=9, h=4),
    2: E("isosceles", b=8, h=3, lado=5),
    3: E("rombo", D=24, d=18, lado=15),
    4: E("trapecio", B=12, b=6, h=4, lado=5),
    5: E("regular", n=6, l=6, ap="5.2"),
    6: E("circulo", r=4),
    # Nivel 2: Pitágoras para la medida que falta; sector y corona
    7: E("pit_rect", b=12, diag=13),
    8: E("pit_iso", b=16, lado=10),
    9: E("pit_rombo", D=30, d=16),
    10: E("pit_trap", B=20, b=8, lado=10),
    11: E("sector", r=6, ang=120),
    12: E("corona", R=7, r=4),
    # Nivel 3: figuras compuestas y problemas
    13: E("ele", W=10, H=8, top=4, der=3),
    14: E("inscrito", r=5),
    15: E("ventana", b=120, h=150),
    16: E("pista", u="m", L=100, a=60),
    17: E("terreno", u="m", B=30, b=18, h=16, precio=12),
    18: E("rueda", d=70, dist=2198),
}


def nn(x):
    """Como n(), con los miles separados por espacio fino a partir de 10 000."""
    t = n(x)
    ent, _, dec = t.partition("{,}")
    if len(ent.lstrip("-")) > 4:
        ent = f"{int(ent):,}".replace(",", "\\,")
    return ent + ("{,}" + dec if dec else "")


def raiz(x2):
    r = math.isqrt(x2)
    assert r * r == x2, x2
    return r


# ---------------------------------------------------------------------------
# Dibujos
# ---------------------------------------------------------------------------
def q(txt):
    return f"{{\\color{{{ROJO}}}{txt}}}"


def escala(tikz, f=0.82):
    return re.sub(r"scale=([0-9.]+)", lambda m: f"scale={float(m.group(1)) * f:.3f}", tikz, count=1)


def dibujo(e):
    t = e["tipo"]
    if t not in NUEVOS:
        return escala(G.dibujo(e))
    if t in NOMBRE2:
        return escala(_dibujo(e))
    return _dibujo(e)


def _dibujo(e):
    t = e["tipo"]
    u = e["u"]
    m = lambda v: f"{n(v)} {u}"
    if t == "pit_rect":
        b, d = e["b"], e["diag"]
        h = raiz(d * d - b * b)
        c = (_poli([(0, 0), (b, 0), (b, h), (0, h)]) + _cota((0, 0), (b, 0), m(b)) + _cota((b, 0), (b, h), q("?"), "right")
             + f"\\draw[{ROJO}, dashed] (0,0) -- ({b},{h}) node[midway, above left] {{{m(d)}}};\n")
        return _tikz(c, b, h)
    if t == "pit_iso":
        b, l = e["b"], e["lado"]
        h = raiz(l * l - (b // 2) ** 2)
        c = (_poli([(0, 0), (b, 0), (b / 2, h)]) + _cota((0, 0), (b, 0), m(b)) + _altura(b / 2, 0, h, q("?"))
             + _cota((0, 0), (b / 2, h), m(l), "above left"))
        return _tikz(c, b, h)
    if t == "pit_rombo":
        Dg, d = e["D"], e["d"]
        c = (_poli([(0, d / 2), (Dg / 2, 0), (Dg, d / 2), (Dg / 2, d)])
             + f"\\draw[{AUX}, dashed] (0,{d / 2:.3f}) -- ({Dg:.3f},{d / 2:.3f}) node[pos=0.8, above] {{{m(Dg)}}};\n"
             + f"\\draw[{AUX}, dashed] ({Dg / 2:.3f},0) -- ({Dg / 2:.3f},{d:.3f}) node[pos=0.2, right] {{{m(d)}}};\n"
             + _cota((0, d / 2), (Dg / 2, d), q("?"), "above left"))
        return _tikz(c, Dg, d)
    if t == "pit_trap":
        B, b, l = e["B"], e["b"], e["lado"]
        o = (B - b) / 2
        h = raiz(l * l - int(o) ** 2)
        c = (_poli([(0, 0), (B, 0), (o + b, h), (o, h)]) + _cota((0, 0), (B, 0), m(B))
             + _cota((o, h), (o + b, h), m(b), "above") + _altura(o, 0, h, q("?"), "right")
             + _cota((B, 0), (o + b, h), m(l), "right"))
        return _tikz(c, B, h)
    if t == "sector":
        r, a = e["r"], e["ang"]
        c = (f"\\filldraw[draw={FIG}, fill={RELLENO}, thick] (0,0) -- ({r},0) arc (0:{a}:{r}) -- cycle;\n"
             f"\\path (0,0) -- ({r},0) node[midway, below] {{{m(r)}}};\n"
             f"\\draw[{AUX}] ({r * 0.22:.3f},0) arc (0:{a}:{r * 0.22:.3f});\n"
             f"\\node at ({a / 2}:{r * 0.38:.3f}) {{${a}^\\circ$}};\n")
        return _tikz(c, 2 * r, r, 1.9)
    if t == "corona":
        R, r = e["R"], e["r"]
        c = (f"\\filldraw[draw={FIG}, fill={RELLENO}, thick, even odd rule] (0,0) circle ({R}) (0,0) circle ({r});\n"
             f"\\draw[{AUX}, dashed] (0,0) -- ({R},0) node[right] {{{m(R)}}};\n"
             f"\\draw[{AUX}, dashed] (0,0) -- ({-r},0) node[pos=0.5, above] {{\\tiny {n(r)}}};\n"
             f"\\node[{AUX}, left] at ({-R},0) {{r = {m(r)}}};\n"
             f"\\fill[{AUX}] (0,0) circle ({R * 0.04:.3f});\n")
        return _tikz(c, 2 * R, 2 * R, 1.8)
    if t == "ele":
        W, H, tp, dr = e["W"], e["H"], e["top"], e["der"]
        c = (_poli([(0, 0), (W, 0), (W, dr), (tp, dr), (tp, H), (0, H)])
             + _cota((0, 0), (W, 0), m(W)) + _cota((0, 0), (0, H), m(H), "left")
             + _cota((0, H), (tp, H), m(tp), "above") + _cota((W, 0), (W, dr), m(dr), "right")
             + _cota((tp, dr), (W, dr), q("?"), "above") + _cota((tp, dr), (tp, H), q("?"), "right"))
        return _tikz(c, W, H, 1.7)
    if t == "inscrito":
        r = e["r"]
        c = (f"\\filldraw[draw={FIG}, fill={AMBAR}!30, thick] (0,0) circle ({r});\n"
             f"\\filldraw[draw={FIG}, fill=white, thick] ({r},0) -- (0,{r}) -- ({-r},0) -- (0,{-r}) -- cycle;\n"
             f"\\draw[{AUX}, dashed] (0,0) -- ({r},0) node[midway, below] {{{m(r)}}};\n"
             f"\\fill[{AUX}] (0,0) circle ({r * 0.04:.3f});\n")
        return _tikz(c, 2 * r, 2 * r, 1.5)
    if t == "ventana":
        b, h = e["b"], e["h"]
        r = b / 2
        marco = "brown!70!black"
        c = (f"\\fill[gray!12] ({-0.25 * b},{-0.12 * h}) rectangle ({1.25 * b},{h + r + 0.12 * h});\n"
             f"\\filldraw[draw={marco}, fill=cyan!12, line width=1.6pt] (0,0) -- ({b},0) -- ({b},{h}) arc (0:180:{r}) -- cycle;\n"
             f"\\draw[{marco}, line width=0.8pt] ({r},0) -- ({r},{h + r}) (0,{h}) -- ({b},{h});\n"
             f"\\draw[white, line width=1pt] ({0.12 * b},{0.55 * h}) -- ({0.3 * b},{0.8 * h});\n"
             f"\\path (0,0) -- ({b},0) node[midway, below] {{{m(b)}}};\n"
             f"\\path ({b},0) -- ({b},{h}) node[midway, right] {{{m(h)}}};\n")
        return _tikz(c, 1.5 * b, h + r + 0.24 * h, 1.9)
    if t == "pista":
        L, a = e["L"], e["a"]
        r = a / 2
        w = a * 0.12
        c = (f"\\fill[green!55!black!35] ({-r - w - 4},{-w - 4}) rectangle ({L + r + w + 4},{a + w + 4});\n"
             f"\\filldraw[draw=white, fill=orange!60!red!70, thick] (0,{-w}) -- ({L},{-w}) arc (-90:90:{r + w}) -- (0,{a + w}) arc (90:270:{r + w}) -- cycle;\n"
             f"\\filldraw[draw=white, fill=green!50!black!45, thick] (0,0) -- ({L},0) arc (-90:90:{r}) -- (0,{a}) arc (90:270:{r}) -- cycle;\n"
             f"\\draw[white, thin] (0,{-w / 2}) -- ({L},{-w / 2}) arc (-90:90:{r + w / 2}) -- (0,{a + w / 2}) arc (90:270:{r + w / 2}) -- cycle;\n"
             f"\\draw[white, thin] ({L / 2},0) -- ({L / 2},{a}) ({L / 2},{a / 2}) circle ({a * 0.12});\n"
             f"\\draw[{AUX}, dashed, thick, black!70] ({L},0) -- ({L},{a}) node[midway, right, black] {{{m(a)}}};\n"
             f"\\path (0,{a}) -- ({L},{a}) node[midway, below, black] {{{m(L)}}};\n")
        return _tikz(c, L + a + 2 * w + 8, a + 2 * w + 8, 2.6)
    if t == "terreno":
        B, b, h = e["B"], e["b"], e["h"]
        pts = [(0, 0), (B, 0), (b, h), (0, h)]
        postes = ""
        for (x1, y1), (x2, y2) in zip(pts, pts[1:] + pts[:1]):
            k = max(2, int(math.hypot(x2 - x1, y2 - y1) / 4))
            for i in range(k):
                x, y = x1 + (x2 - x1) * i / k, y1 + (y2 - y1) * i / k
                postes += f"\\fill[brown!70!black] ({x:.2f},{y:.2f}) circle (0.45);\n"
        c = (f"\\filldraw[draw=brown!70!black, fill=green!45!black!30, line width=1.2pt] (0,0) -- ({B},0) -- ({b},{h}) -- (0,{h}) -- cycle;\n"
             + postes
             + _cota((0, 0), (B, 0), m(B)) + _cota((0, h), (b, h), m(b), "above")
             + _cota((0, 0), (0, h), m(h), "left") + _cota((B, 0), (b, h), q("?"), "right"))
        return _tikz(c, B, h, 2.0)
    if t == "rueda":
        d = e["d"]
        r = d / 2
        radios = "".join(f"\\draw[gray!70, very thin] (0,0) -- ({ang}:{r * 0.82:.2f});\n" for ang in range(0, 360, 20))
        c = (f"\\draw[black!85, line width=3.2pt] (0,0) circle ({r * 0.92:.2f});\n"
             f"\\draw[gray!60, line width=0.8pt] (0,0) circle ({r * 0.82:.2f});\n" + radios
             + f"\\fill[gray!70] (0,0) circle ({r * 0.08:.2f});\n"
             f"\\draw[{ROJO}, dashed, thick] ({-r * 0.97:.2f},0) -- ({r * 0.97:.2f},0) node[pos=0.78, above] {{{m(d)}}};\n"
             f"\\draw[gray!50, thick] ({-r * 1.2:.2f},{-r * 0.97:.2f}) -- ({r * 1.2:.2f},{-r * 0.97:.2f});\n")
        return _tikz(c, 2.4 * r, 2 * r, 1.5)
    return ""


# ---------------------------------------------------------------------------
# Enunciados
# ---------------------------------------------------------------------------
def texto(e):
    t = e["tipo"]
    if t not in NUEVOS:
        return G.texto(e)
    U1, U2 = u1(e), u2(e)
    if t == "pit_rect":
        return "Rectángulo: halla la altura con Pitágoras."
    if t == "pit_iso":
        return "Triángulo isósceles: halla la altura con Pitágoras."
    if t == "pit_rombo":
        return "Rombo: halla el lado con Pitágoras."
    if t == "pit_trap":
        return "Trapecio isósceles: halla la altura con Pitágoras."
    if t == "sector":
        return "Sector circular: calcula la longitud del arco y el área."
    if t == "corona":
        return "Corona circular: calcula su área."
    if t == "ele":
        return "Calcula el perímetro y el área de esta figura (halla antes las medidas «?»)."
    if t == "inscrito":
        return (f"Dentro de un círculo de ${n(e['r'])}{U1}$ de radio se dibuja un cuadrado con sus cuatro vértices en la "
                "circunferencia. Calcula el área de la zona coloreada, entre los dos.")
    if t == "ventana":
        return (f"Una ventana tiene una parte rectangular de ${n(e['b'])}{U1}$ de ancho y ${n(e['h'])}{U1}$ de alto, "
                "y encima un semicírculo. ¿Cuántos cm$^2$ de cristal tiene? ¿Cuánto mide el marco de todo el borde?")
    if t == "pista":
        return (f"Una pista de atletismo tiene dos rectas de ${n(e['L'])}{U1}$ y en cada extremo un semicírculo de "
                f"${n(e['a'])}{U1}$ de diámetro. ¿Cuánto mide una vuelta a la pista (por el borde interior)? "
                "¿Cuál es el área del césped de dentro?")
    if t == "terreno":
        return (f"Un terreno tiene forma de trapecio rectángulo: bases de ${n(e['B'])}{U1}$ y ${n(e['b'])}{U1}$, "
                f"y ${n(e['h'])}{U1}$ de altura. ¿Cuánto cuesta vallarlo a ${e['precio']}$~€ el metro? ¿Cuál es su área?")
    if t == "rueda":
        return (f"La rueda de una bici mide ${n(e['d'])}{U1}$ de diámetro. ¿Cuántas vueltas da para recorrer "
                f"${n(e['dist'])}$ m?")
    return None


def enunciado(e):
    t = texto(e)
    if t is None:
        return G.enunciado(e)
    fig = dibujo(e)
    if e["tipo"] in NOMBRE2:
        return f"{fig}\\par\\nobreak\\vspace{{2pt}}{{\\small {NOMBRE2[e['tipo']]}}}"
    return f"\\parbox[t]{{\\linewidth}}{{\\raggedright {t}\\par\\vspace{{3pt}}\\centering {fig}\\par}}"


# ---------------------------------------------------------------------------
# Soluciones
# ---------------------------------------------------------------------------
def pit(nombre, a, b, signo, U):
    """Fila de Pitágoras: x² = a² ± b²."""
    x2 = a * a + b * b if signo == "+" else a * a - b * b
    x = raiz(x2)
    return (f"{form(f'{nombre}^2 = {n(a)}^2 {signo} {n(b)}^2')} = {a * a} {signo} {b * b} = {x2}"
            f" \\;\\Rightarrow\\; {nombre} = \\sqrt{{{x2}}} = {n(x)}{U}"), x


def pi_aprox(k, U):
    """kπ ≈ k · 3,14 = …"""
    v = D(str(k)) * PI
    return f"{n(k)}\\pi \\approx {n(k)} \\cdot 3{{,}}14 = ", v


def resolver(e):
    t = e["tipo"]
    if t not in NUEVOS:
        return G.resolver(e)
    U1, U2 = u1(e), u2(e)
    if t == "pit_rect":
        b, d = e["b"], e["diag"]
        f0, h = pit("h", d, b, "-", U1)
        P, A = 2 * b + 2 * h, b * h
        return [r"\text{La diagonal es la hipotenusa:}", f0,
                f"{form('P')} = 2 \\cdot {b} + 2 \\cdot {h} = {res(f'P = {P}{U1}')}",
                f"{form('A = b \\cdot h')} = {b} \\cdot {h} = {res(f'A = {A}{U2}')}"]
    if t == "pit_iso":
        b, l = e["b"], e["lado"]
        f0, h = pit("h", l, b // 2, "-", U1)
        P, A = b + 2 * l, D(b * h) / 2
        return [f"\\text{{La altura parte la base en dos: }} {b} : 2 = {b // 2}", f0,
                f"{form('P')} = {l} + {l} + {b} = {res(f'P = {P}{U1}')}",
                f"{form('A = \\dfrac{b \\cdot h}{2}')} = \\dfrac{{{b} \\cdot {h}}}{{2}} = {res(f'A = {n(A)}{U2}')}"]
    if t == "pit_rombo":
        Dg, d = e["D"], e["d"]
        f0, l = pit("l", Dg // 2, d // 2, "+", U1)
        P, A = 4 * l, D(Dg * d) / 2
        return [f"\\text{{Las semidiagonales: }} {Dg} : 2 = {Dg // 2},\\ {d} : 2 = {d // 2}", f0,
                f"{form('P = 4 \\cdot l')} = 4 \\cdot {l} = {res(f'P = {P}{U1}')}",
                f"{form('A = \\dfrac{D \\cdot d}{2}')} = \\dfrac{{{Dg} \\cdot {d}}}{{2}} = {res(f'A = {n(A)}{U2}')}"]
    if t == "pit_trap":
        B, b, l = e["B"], e["b"], e["lado"]
        o = (B - b) // 2
        f0, h = pit("h", l, o, "-", U1)
        P, A = B + b + 2 * l, D((B + b) * h) / 2
        return [f"\\text{{Lo que sobresale a cada lado: }} ({B} - {b}) : 2 = {o}", f0,
                f"{form('P')} = {B} + {b} + {l} + {l} = {res(f'P = {P}{U1}')}",
                f"{form('A = \\dfrac{(B + b) \\cdot h}{2}')} = \\dfrac{{{B + b} \\cdot {h}}}{{2}} = {res(f'A = {n(A)}{U2}')}"]
    if t == "sector":
        r, a = e["r"], e["ang"]
        kL = D(2 * r * a) / 360
        kA = D(r * r * a) / 360
        L, A = kL * PI, kA * PI
        return [f"\\text{{El sector es }} \\dfrac{{{a}}}{{360}} \\text{{ del círculo.}}",
                f"{form(f'L = \\dfrac{{2 \\cdot \\pi \\cdot r \\cdot {a}}}{{360}}')} = \\dfrac{{2 \\cdot \\pi \\cdot {r} \\cdot {a}}}{{360}} = "
                f"{n(kL)}\\pi \\approx {res(f'L \\approx {n(L)}{U1}')}",
                f"{form(f'A = \\dfrac{{\\pi \\cdot r^2 \\cdot {a}}}{{360}}')} = \\dfrac{{\\pi \\cdot {r * r} \\cdot {a}}}{{360}} = "
                f"{n(kA)}\\pi \\approx {res(f'A \\approx {n(A)}{U2}')}"]
    if t == "corona":
        R, r = e["R"], e["r"]
        k = R * R - r * r
        A = D(k) * PI
        return [r"\text{Al círculo grande le quitamos el pequeño:}",
                f"{form('A = \\pi \\cdot R^2 - \\pi \\cdot r^2')} = {R * R}\\pi - {r * r}\\pi = {k}\\pi",
                f"\\qquad \\approx {k} \\cdot 3{{,}}14 = {res(f'A \\approx {n(A)}{U2}')}"]
    if t == "ele":
        W, H, tp, dr = e["W"], e["H"], e["top"], e["der"]
        x, y = W - tp, H - dr
        P = W + H + tp + dr + x + y
        A1, A2 = tp * H, x * dr
        return [f"\\text{{Las que faltan: }} {W} - {tp} = {x},\\quad {H} - {dr} = {y}",
                f"{form('P')} = {W} + {H} + {tp} + {dr} + {x} + {y} = {res(f'P = {P}{U1}')}",
                r"\text{La partimos en dos rectángulos:}",
                f"{form('A')} = {tp} \\cdot {H} + {x} \\cdot {dr} = {A1} + {A2} = {res(f'A = {A1 + A2}{U2}')}"]
    if t == "inscrito":
        r = e["r"]
        Dg = 2 * r
        Ac = D(r * r) * PI
        As = D(Dg * Dg) / 2
        return [f"\\text{{Círculo menos cuadrado (diagonales de }} {Dg}{U1}\\text{{):}}",
                f"{form('A_{{\\text{{círculo}}}} = \\pi \\cdot r^2')} = \\pi \\cdot {r}^2 \\approx {r * r} \\cdot 3{{,}}14 = {n(Ac)}{U2}",
                f"{form('A_{{\\text{{cuadrado}}}} = \\dfrac{D \\cdot d}{2}')} = \\dfrac{{{Dg} \\cdot {Dg}}}{{2}} = {n(As)}{U2}",
                f"A = {n(Ac)} - {n(As)} = {res(f'A \\approx {n(Ac - As)}{U2}')}"]
    if t == "ventana":
        b, h = e["b"], e["h"]
        r = b // 2
        Ar = b * h
        As = D(r * r) * PI / 2
        Ls = D(r) * PI
        return [f"\\text{{Semicírculo de radio }} {b} : 2 = {r}{U1}",
                f"{form('A')} = {b} \\cdot {h} + \\dfrac{{\\pi \\cdot {r}^2}}{{2}}",
                f"\\qquad \\approx {nn(Ar)} + {nn(As)} = {res(f'A \\approx {nn(Ar + As)}{U2}')}",
                r"\text{Marco: los tres lados rectos y media circunferencia:}",
                f"{form('P')} = {h} + {h} + {b} + \\dfrac{{2 \\cdot \\pi \\cdot {r}}}{{2}}",
                f"\\qquad \\approx {2 * h + b} + {n(Ls)} = {res(f'P \\approx {n(2 * h + b + Ls)}{U1}')}"]
    if t == "pista":
        L, a = e["L"], e["a"]
        r = D(a) / 2
        Lc = D(a) * PI
        Ac = r * r * PI
        return [f"\\text{{Los dos semicírculos son un círculo de radio }} {a} : 2 = {n(r)}{U1}",
                f"{form('P')} = 2 \\cdot {L} + \\pi \\cdot {a} \\approx {2 * L} + {n(Lc)} = {res(f'P \\approx {n(2 * L + Lc)}{U1}')}",
                f"{form('A')} = {L} \\cdot {a} + \\pi \\cdot {n(r)}^2 \\approx {nn(L * a)} + {nn(Ac)} = {res(f'A \\approx {nn(L * a + Ac)}{U2}')}"]
    if t == "terreno":
        B, b, h, pr = e["B"], e["b"], e["h"], e["precio"]
        o = B - b
        f0, l = pit("x", h, o, "+", U1)
        P = B + b + h + l
        A = D((B + b) * h) / 2
        return [f"\\text{{Lado inclinado (Pitágoras): sobresale }} {B} - {b} = {o}", f0,
                f"{form('P')} = {B} + {b} + {h} + {l} = {P}{U1} \\;\\to\\; \\text{{valla: }} {P} \\cdot {pr} = {res(f'{P * pr}\\ \\text{{€}}')}",
                f"{form('A = \\dfrac{(B + b) \\cdot h}{2}')} = \\dfrac{{{B + b} \\cdot {h}}}{{2}} = {res(f'A = {n(A)}{U2}')}"]
    if t == "rueda":
        d, dist = e["d"], e["dist"]
        L = D(d) * PI
        cm = dist * 100
        v = D(cm) / L
        assert v == v.to_integral_value(), v
        return [r"\text{En cada vuelta avanza la longitud de la rueda:}",
                f"{form('L = \\pi \\cdot d')} \\approx 3{{,}}14 \\cdot {d} = {n(L)}{U1}",
                f"\\text{{Vueltas (en cm)}} = {nn(cm)} : {n(L)} = {res(f'{nn(int(v))}\\ \\text{{vueltas}}')}"]
    raise ValueError(t)


def resumen(filas):
    """Los resultados destacados; dos cortos van en la misma línea (el cuadro resumen ocupa menos)."""
    partes = G.resumen(filas).split(r"\par ")
    visible = lambda x: len(re.sub(r"\\[a-zA-Z]+|[{}$^ ]|\\,", "", x))
    if len(partes) == 2 and visible(partes[0]) + visible(partes[1]) <= 17:
        return partes[0] + r",\enspace " + partes[1]
    return r"\par ".join(partes)


def solucion(e):
    filas = resolver(e)
    return enunciado(e), tabla(filas), resumen(filas)


# ---------------------------------------------------------------------------
# Recetas para el generador de exámenes
# ---------------------------------------------------------------------------
TRIPLES = [(3, 4, 5), (6, 8, 10), (5, 12, 13), (9, 12, 15), (8, 15, 17), (12, 16, 20)]


def nivel1(r):
    return G.nivel1(r) if r.random() < 0.6 else G.nivel2(r)


def nivel2(r):
    t = r.choice(["pit_rect", "pit_iso", "pit_rombo", "pit_trap", "sector", "corona"])
    a, b, c = r.choice(TRIPLES)
    if t == "pit_rect":
        return E(t, b=a, diag=c) if r.random() < 0.5 else E(t, b=b, diag=c)
    if t == "pit_iso":
        return E(t, b=2 * a, lado=c) if r.random() < 0.5 else E(t, b=2 * b, lado=c)
    if t == "pit_rombo":
        return E(t, D=2 * b, d=2 * a)
    if t == "pit_trap":
        bm = r.randint(2, 12)
        return E(t, B=bm + 2 * a, b=bm, lado=c)
    if t == "sector":
        return E(t, r=r.choice([2, 3, 4, 5, 6, 8, 9, 10, 12]), ang=r.choice([30, 45, 60, 90, 120, 180, 270]))
    R = r.randint(4, 12)
    return E(t, R=R, r=r.randint(1, R - 1))


def nivel3(r):
    t = r.choice(["ele", "inscrito", "ventana", "pista", "terreno", "rueda"])
    if t == "ele":
        W, H = r.randint(6, 14), r.randint(6, 12)
        return E(t, W=W, H=H, top=r.randint(2, W - 2), der=r.randint(2, H - 2))
    if t == "inscrito":
        return E(t, r=r.randint(2, 12))
    if t == "ventana":
        return E(t, b=r.choice([60, 80, 100, 120, 140]), h=r.choice([90, 100, 120, 150, 180]))
    if t == "pista":
        return E(t, u="m", L=r.choice([80, 90, 100, 110]), a=r.choice([40, 50, 60, 70]))
    if t == "terreno":
        a, b, c = r.choice(TRIPLES)
        bm = r.randint(5, 30)
        return E(t, u="m", B=bm + a, b=bm, h=b, precio=r.choice([5, 8, 10, 12, 15, 20]))
    d = r.choice([50, 60, 70, 80])
    return E(t, d=d, dist=int(D(d) * PI * r.choice([100, 200, 500, 1000, 1500, 2000]) / 100))


RECETAS = [
    {"id": "figuras-con-medidas-2", "nivel": 1, "ejemplos": [1, 2, 3, 4, 5, 6],
     "descripcion": "Perímetro y área de las figuras de 1º con todas las medidas", "crear": nivel1},
    {"id": "pitagoras-sector-corona", "nivel": 2, "ejemplos": [7, 8, 9, 10, 11, 12],
     "descripcion": "Falta una medida (Pitágoras), sector y corona circular", "crear": nivel2},
    {"id": "compuestas-y-problemas", "nivel": 3, "ejemplos": [13, 14, 15, 16, 17, 18],
     "descripcion": "Figuras compuestas y problemas (ventana, pista, terreno, rueda)", "crear": nivel3},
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
