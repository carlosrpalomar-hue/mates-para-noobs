"""Ejercicios de la ficha geometria-11 · Áreas y perímetros de figuras planas (1º ESO).

Polígonos (cuadrado, rectángulo, triángulos, romboide, rombo, trapecio, polígonos regulares) y círculo.
Cada ejercicio es un dict con su tipo y sus medidas; la receta dibuja la figura (TikZ), escribe la
solución (fórmula en ámbar, después los números y el resultado destacado) y comprueba las cuentas.
Con el círculo se usa π ≈ 3,14: se da el resultado exacto (6π) y el aproximado (≈ 18,84).
"""
import math
from decimal import Decimal as D

MOTOR = None

FICHA = {
    "id": "geometria-11",
    "titulo": "Áreas y perímetros de figuras planas",
    "curso": "1º ESO",
    "bloque": "Geometría y Vectores",
    "instruccion": "Calcula el perímetro y el área",
}

PI = D("3.14")
FORM = "mpnAmberText"      # las fórmulas
FIG, RELLENO, AUX = "mpnBlue", "mpnBlue!8", "mpnMuted"


def E(tipo, enunciado=None, u="cm", **datos):
    return {"tipo": tipo, "u": u, **datos, "enunciado": enunciado or f"{tipo} " + " ".join(f"{k}={v}" for k, v in datos.items())}


EJERCICIOS = {
    # Nivel 1: figuras con todas las medidas
    1: E("cuadrado", l=5),
    2: E("rectangulo", b=8, h=3),
    3: E("isosceles", b=6, h=4, lado=5),
    4: E("rectangulo_tri", a=9, b=12, c=15),
    5: E("romboide", b=7, h=4, lado=5),
    6: E("rombo", D=8, d=6, lado=5),
    # Nivel 2: trapecio, polígonos regulares y círculo
    7: E("trapecio", B=14, b=8, h=4, lado=5),
    8: E("regular", n=6, l=4, ap="3.5"),
    9: E("regular", n=8, l=5, ap="6"),
    10: E("circulo", r=3),
    11: E("circulo", diametro=10),
    12: E("regular", n=5, l=6, ap="4.1"),
    # Nivel 3: al revés y problemas
    13: E("cuadrado_inv", P=36),
    14: E("rectangulo_inv", A=48, b=8),
    15: E("rombo_inv", A=24, D=8, lado=5),
    16: E("jardin", u="m", b=12, h=8),
    17: E("mesa", r=50),
    18: E("baldosa", l=10),
}

NOMBRE = {"cuadrado": "Cuadrado", "rectangulo": "Rectángulo", "isosceles": "Triángulo isósceles",
          "rectangulo_tri": "Triángulo rectángulo", "romboide": "Romboide", "rombo": "Rombo",
          "trapecio": "Trapecio isósceles", "circulo": "Círculo"}
POLIGONO = {5: "Pentágono regular", 6: "Hexágono regular", 8: "Octógono regular"}


# ---------------------------------------------------------------------------
# Números
# ---------------------------------------------------------------------------
def n(x):
    """Número en LaTeX con coma decimal y sin ceros sobrantes: 18{,}84, 42."""
    x = D(str(x)).quantize(D("0.01")).normalize()
    s = f"{x:f}"
    if "." in s:
        s = s.rstrip("0").rstrip(".")
    return s.replace(".", "{,}")


def u1(e):
    return f"\\ \\text{{{e['u']}}}"


def u2(e):
    return f"\\ \\text{{{e['u']}}}^2"


def form(t):
    return f"{{\\color{{{FORM}}}{t}}}"


def res(t):
    return f"\\res{{{t}}}"


# ---------------------------------------------------------------------------
# Dibujos (TikZ): la figura en azul con relleno suave, alturas y radios en gris discontinuo
# ---------------------------------------------------------------------------
def _tikz(cuerpo, ancho, alto, tam=2.1):
    s = tam / max(ancho, alto)
    return (f"\\begin{{tikzpicture}}[scale={s:.3f}, baseline=(current bounding box.north), "
            f"every node/.style={{font=\\scriptsize, inner sep=1.5pt}}]\n{cuerpo}\\end{{tikzpicture}}")


def _poli(puntos):
    camino = " -- ".join(f"({x:.3f},{y:.3f})" for x, y in puntos)
    return f"\\filldraw[draw={FIG}, fill={RELLENO}, thick] {camino} -- cycle;\n"


def _cota(p, q, txt, lado="below"):
    (x1, y1), (x2, y2) = p, q
    return f"\\path ({x1:.3f},{y1:.3f}) -- ({x2:.3f},{y2:.3f}) node[midway, {lado}] {{{txt}}};\n"


def _altura(x, y0, y1, txt, lado="right"):
    return (f"\\draw[{AUX}, dashed] ({x:.3f},{y0:.3f}) -- ({x:.3f},{y1:.3f}) node[midway, {lado}] {{{txt}}};\n"
            f"\\draw[{AUX}] ({x:.3f},{y0:.3f}) ++(0.0,0.0) rectangle ++(0.45,0.45);\n")


def dibujo(e):
    t, u = e["tipo"], e["u"]
    m = lambda v: f"{n(v)} {u}"
    if t in ("cuadrado", "rectangulo", "jardin"):
        b, h = (e["l"], e["l"]) if t == "cuadrado" else (e["b"], e["h"])
        c = _poli([(0, 0), (b, 0), (b, h), (0, h)]) + _cota((0, 0), (b, 0), m(b))
        if t != "cuadrado":
            c += _cota((b, 0), (b, h), m(h), "right")
        return _tikz(c, b, h)
    if t == "isosceles":
        b, h, l = e["b"], e["h"], e["lado"]
        c = (_poli([(0, 0), (b, 0), (b / 2, h)]) + _cota((0, 0), (b, 0), m(b))
             + _altura(b / 2, 0, h, m(h)) + _cota((0, 0), (b / 2, h), m(l), "above left"))
        return _tikz(c, b, h)
    if t == "rectangulo_tri":
        a, b, cc = e["a"], e["b"], e["c"]
        c = (_poli([(0, 0), (a, 0), (0, b)]) + f"\\draw[{AUX}] (0,0) rectangle ({a * 0.08:.3f},{a * 0.08:.3f});\n"
             + _cota((0, 0), (a, 0), m(a)) + _cota((0, 0), (0, b), m(b), "left")
             + _cota((a, 0), (0, b), m(cc), "above right"))
        return _tikz(c, a, b)
    if t == "romboide":
        b, h, l = e["b"], e["h"], e["lado"]
        o = math.sqrt(l * l - h * h)
        c = (_poli([(0, 0), (b, 0), (b + o, h), (o, h)]) + _cota((0, 0), (b, 0), m(b))
             + _altura(o, 0, h, m(h)) + _cota((0, 0), (o, h), m(l), "left"))
        return _tikz(c, b + o, h)
    if t == "rombo":
        Dg, d, l = e["D"], e["d"], e["lado"]
        c = (_poli([(0, d / 2), (Dg / 2, 0), (Dg, d / 2), (Dg / 2, d)])
             + f"\\draw[{AUX}, dashed] (0,{d / 2:.3f}) -- ({Dg:.3f},{d / 2:.3f}) node[pos=0.82, above] {{{m(Dg)}}};\n"
             + f"\\draw[{AUX}, dashed] ({Dg / 2:.3f},0) -- ({Dg / 2:.3f},{d:.3f}) node[pos=0.18, right] {{{m(d)}}};\n"
             + _cota((0, d / 2), (Dg / 2, d), m(l), "above left"))
        return _tikz(c, Dg, d)
    if t == "trapecio":
        B, b, h, l = e["B"], e["b"], e["h"], e["lado"]
        o = (B - b) / 2
        c = (_poli([(0, 0), (B, 0), (o + b, h), (o, h)]) + _cota((0, 0), (B, 0), m(B))
             + _cota((o, h), (o + b, h), m(b), "above") + _altura(o, 0, h, m(h), "right")
             + _cota((B, 0), (o + b, h), m(l), "right"))
        return _tikz(c, B, h)
    if t == "regular":
        k, l, ap = e["n"], e["l"], D(e["ap"])
        R = l / (2 * math.sin(math.pi / k))
        a0 = -math.pi / 2 - math.pi / k
        pts = [(R * math.cos(a0 + 2 * math.pi * i / k), R * math.sin(a0 + 2 * math.pi * i / k)) for i in range(k)]
        y = pts[0][1]
        c = (_poli(pts) + _cota(pts[0], pts[1], m(l))
             + f"\\draw[{AUX}, dashed] (0,0) -- (0,{y:.3f}) node[midway, right] {{ap $= {n(ap)}$}};\n"
             + f"\\fill[{AUX}] (0,0) circle (0.06);\n")
        return _tikz(c, 2 * R, 2 * R)
    if t in ("circulo", "mesa"):
        if "diametro" in e:
            r = e["diametro"] / 2
            linea = f"\\draw[{AUX}, dashed] ({-r},0) -- ({r},0) node[pos=0.75, above] {{{m(e['diametro'])}}};\n"
        else:
            r = e["r"]
            linea = f"\\draw[{AUX}, dashed] (0,0) -- ({r},0) node[midway, above] {{{m(r)}}};\n"
        c = (f"\\filldraw[draw={FIG}, fill={RELLENO}, thick] (0,0) circle ({r});\n" + linea
             + f"\\fill[{AUX}] (0,0) circle ({r * 0.04:.3f});\n")
        return _tikz(c, 2 * r, 2 * r, 1.7)
    if t == "baldosa":
        l = e["l"]
        c = (f"\\filldraw[draw={FIG}, fill=white, thick] (0,0) rectangle ({l},{l});\n"
             f"\\filldraw[draw=mpnAmberText, fill=mpnAmberText!25, thick] ({l / 2},{l / 2}) circle ({l / 2});\n"
             + _cota((0, 0), (l, 0), m(l)))
        return _tikz(c, l, l, 1.7)
    return ""


# ---------------------------------------------------------------------------
# Enunciados y soluciones
# ---------------------------------------------------------------------------
def texto(e):
    """Enunciado en palabras (solo los del nivel 3)."""
    t, u = e["tipo"], e["u"]
    if t == "cuadrado_inv":
        return f"Un cuadrado tiene ${n(e['P'])}{u1(e)}$ de perímetro. ¿Cuánto mide su lado? ¿Y su área?"
    if t == "rectangulo_inv":
        return (f"Un rectángulo tiene ${n(e['A'])}{u2(e)}$ de área y su base mide ${n(e['b'])}{u1(e)}$. "
                "Calcula su altura y su perímetro.")
    if t == "rombo_inv":
        return (f"Un rombo tiene ${n(e['A'])}{u2(e)}$ de área, su diagonal mayor mide ${n(e['D'])}{u1(e)}$ y su lado, "
                f"${n(e['lado'])}{u1(e)}$. Calcula la diagonal menor y el perímetro.")
    if t == "jardin":
        return (f"Un jardín rectangular mide ${n(e['b'])}{u1(e)}$ de largo y ${n(e['h'])}{u1(e)}$ de ancho. "
                "¿Cuántos metros de valla hacen falta para rodearlo? ¿Cuántos metros cuadrados de césped?")
    if t == "mesa":
        return (f"Una mesa redonda tiene ${n(e['r'])}{u1(e)}$ de radio. ¿Cuánto mide su borde? "
                "¿Y la superficie de la mesa?")
    if t == "baldosa":
        return (f"Una baldosa cuadrada de ${n(e['l'])}{u1(e)}$ de lado tiene pintado un círculo que toca los cuatro lados. "
                "¿Cuál es el área de la parte sin pintar?")
    return None


def enunciado(e):
    """Lo que se imprime en el ejercicio: el nombre de la figura y su dibujo, o el texto del problema."""
    t = texto(e)
    if t is None:
        nombre = POLIGONO[e["n"]] if e["tipo"] == "regular" else NOMBRE[e["tipo"]]
        return f"{dibujo(e)}\\par\\nobreak\\vspace{{2pt}}{{\\small {nombre}}}"
    fig = dibujo(e)
    if not fig:
        return t
    return (f"\\begin{{minipage}}[t]{{0.6\\linewidth}}\\raggedright {t}\\end{{minipage}}\\hfill"
            f"\\begin{{minipage}}[t]{{0.38\\linewidth}}\\centering {fig}\\end{{minipage}}")


def _circulo(e, r, etiqL="L", etiqA="A"):
    """Líneas de la longitud y el área del círculo de radio r: (filas, (L, A), resúmenes)."""
    L, A = 2 * PI * D(r), PI * D(r) ** 2
    filas = [f"{form(f'{etiqL} = 2 \\cdot \\pi \\cdot r')} = 2 \\cdot \\pi \\cdot {n(r)} = {n(2 * r)}\\pi "
             f"\\approx {n(2 * r)} \\cdot 3{{,}}14 = {res(f'{n(L)}{u1(e)}')}",
             f"{form(f'{etiqA} = \\pi \\cdot r^2')} = \\pi \\cdot {n(r)}^2 = {n(r * r)}\\pi "
             f"\\approx {n(r * r)} \\cdot 3{{,}}14 = {res(f'{n(A)}{u2(e)}')}"]
    return filas, (L, A), [f"{n(L)}{u1(e)}", f"{n(A)}{u2(e)}"]


def resolver(e):
    """(filas de la solución, resultados que se destacan). Comprueba las cuentas con Decimal."""
    t = e["tipo"]
    P = A = None
    if t == "cuadrado":
        l = e["l"]
        P, A = 4 * l, l * l
        filas = [f"{form('P = 4 \\cdot l')} = 4 \\cdot {l} = {res(f'P = {P}{u1(e)}')}",
                 f"{form('A = l^2')} = {l}^2 = {res(f'A = {A}{u2(e)}')}"]
    elif t in ("rectangulo", "jardin"):
        b, h = e["b"], e["h"]
        P, A = 2 * b + 2 * h, b * h
        filas = [f"{form('P = 2 \\cdot b + 2 \\cdot h')} = 2 \\cdot {b} + 2 \\cdot {h} = {2 * b} + {2 * h} = {res(f'P = {P}{u1(e)}')}",
                 f"{form('A = b \\cdot h')} = {b} \\cdot {h} = {res(f'A = {A}{u2(e)}')}"]
        if t == "jardin":
            filas = [r"\text{Valla} = \text{perímetro:}", filas[0], r"\text{Césped} = \text{área:}", filas[1]]
    elif t == "isosceles":
        b, h, l = e["b"], e["h"], e["lado"]
        P, A = b + 2 * l, D(b * h) / 2
        filas = [f"{form('P')} = {l} + {l} + {b} = {res(f'P = {P}{u1(e)}')}",
                 f"{form('A = \\dfrac{b \\cdot h}{2}')} = \\dfrac{{{b} \\cdot {h}}}{{2}} = \\dfrac{{{b * h}}}{{2}} = {res(f'A = {n(A)}{u2(e)}')}"]
    elif t == "rectangulo_tri":
        a, b, c = e["a"], e["b"], e["c"]
        assert a * a + b * b == c * c
        P, A = a + b + c, D(a * b) / 2
        filas = [f"{form('P')} = {a} + {b} + {c} = {res(f'P = {P}{u1(e)}')}",
                 r"\text{Los catetos son la base y la altura:}",
                 f"{form('A = \\dfrac{b \\cdot h}{2}')} = \\dfrac{{{a} \\cdot {b}}}{{2}} = \\dfrac{{{a * b}}}{{2}} = {res(f'A = {n(A)}{u2(e)}')}"]
    elif t == "romboide":
        b, h, l = e["b"], e["h"], e["lado"]
        P, A = 2 * b + 2 * l, b * h
        filas = [f"{form('P')} = 2 \\cdot {b} + 2 \\cdot {l} = {2 * b} + {2 * l} = {res(f'P = {P}{u1(e)}')}",
                 f"{form('A = b \\cdot h')} = {b} \\cdot {h} = {res(f'A = {A}{u2(e)}')}"]
    elif t == "rombo":
        Dg, d, l = e["D"], e["d"], e["lado"]
        assert (Dg / 2) ** 2 + (d / 2) ** 2 == l * l
        P, A = 4 * l, D(Dg * d) / 2
        filas = [f"{form('P = 4 \\cdot l')} = 4 \\cdot {l} = {res(f'P = {P}{u1(e)}')}",
                 f"{form('A = \\dfrac{D \\cdot d}{2}')} = \\dfrac{{{Dg} \\cdot {d}}}{{2}} = \\dfrac{{{Dg * d}}}{{2}} = {res(f'A = {n(A)}{u2(e)}')}"]
    elif t == "trapecio":
        B, b, h, l = e["B"], e["b"], e["h"], e["lado"]
        assert ((B - b) / 2) ** 2 + h * h == l * l
        P, A = B + b + 2 * l, D((B + b) * h) / 2
        filas = [f"{form('P')} = {B} + {b} + {l} + {l} = {res(f'P = {P}{u1(e)}')}",
                 f"{form('A = \\dfrac{(B + b) \\cdot h}{2}')} = \\dfrac{{({B} + {b}) \\cdot {h}}}{{2}} = "
                 f"\\dfrac{{{B + b} \\cdot {h}}}{{2}} = \\dfrac{{{(B + b) * h}}}{{2}} = {res(f'A = {n(A)}{u2(e)}')}"]
    elif t == "regular":
        k, l, ap = e["n"], e["l"], D(e["ap"])
        real = l / (2 * math.tan(math.pi / k))
        assert abs(float(ap) - real) < 0.15, (ap, real)
        P = k * l
        A = D(P) * ap / 2
        filas = [f"{form('P = n \\cdot l')} = {k} \\cdot {l} = {res(f'P = {P}{u1(e)}')}",
                 f"{form('A = \\dfrac{P \\cdot ap}{2}')} = \\dfrac{{{P} \\cdot {n(ap)}}}{{2}} = \\dfrac{{{n(P * ap)}}}{{2}} = {res(f'A = {n(A)}{u2(e)}')}"]
    elif t in ("circulo", "mesa"):
        filas = []
        r = e.get("r")
        if "diametro" in e:
            r = D(e["diametro"]) / 2
            filas.append(f"\\text{{El radio es la mitad del diámetro: }} r = {n(e['diametro'])} : 2 = {n(r)}{u1(e)}")
        f2, (P, A), _ = _circulo(e, r)
        filas += f2
        filas = [x.replace(res(f"{n(P)}{u1(e)}"), res(f"L \\approx {n(P)}{u1(e)}"))
                 .replace(res(f"{n(A)}{u2(e)}"), res(f"A \\approx {n(A)}{u2(e)}")) for x in filas]
        if t == "mesa":
            filas = [r"\text{Borde} = \text{longitud de la circunferencia:}", filas[0],
                     r"\text{Superficie} = \text{área del círculo:}", filas[1]]
    elif t == "cuadrado_inv":
        Pd = e["P"]
        assert Pd % 4 == 0
        l = Pd // 4
        A = l * l
        filas = [f"{form('P = 4 \\cdot l')} \\;\\Rightarrow\\; 4 \\cdot l = {Pd} \\;\\Rightarrow\\; l = {Pd} : 4 = {res(f'l = {l}{u1(e)}')}",
                 f"{form('A = l^2')} = {l}^2 = {res(f'A = {A}{u2(e)}')}"]
        P = Pd
    elif t == "rectangulo_inv":
        Ad, b = e["A"], e["b"]
        assert Ad % b == 0
        h = Ad // b
        P = 2 * b + 2 * h
        filas = [f"{form('A = b \\cdot h')} \\;\\Rightarrow\\; {b} \\cdot h = {Ad} \\;\\Rightarrow\\; h = {Ad} : {b} = {res(f'h = {h}{u1(e)}')}",
                 f"{form('P = 2 \\cdot b + 2 \\cdot h')} = 2 \\cdot {b} + 2 \\cdot {h} = {2 * b} + {2 * h} = {res(f'P = {P}{u1(e)}')}"]
        A = Ad
    elif t == "rombo_inv":
        Ad, Dg, l = e["A"], e["D"], e["lado"]
        assert (2 * Ad) % Dg == 0
        d = 2 * Ad // Dg
        assert (Dg / 2) ** 2 + (d / 2) ** 2 == l * l
        P = 4 * l
        filas = [f"{form('A = \\dfrac{D \\cdot d}{2}')} \\;\\Rightarrow\\; \\dfrac{{{Dg} \\cdot d}}{{2}} = {Ad} "
                 f"\\;\\Rightarrow\\; {Dg} \\cdot d = {2 * Ad} \\;\\Rightarrow\\; d = {2 * Ad} : {Dg} = {res(f'd = {d}{u1(e)}')}",
                 f"{form('P = 4 \\cdot l')} = 4 \\cdot {l} = {res(f'P = {P}{u1(e)}')}"]
        A = Ad
    elif t == "baldosa":
        l = e["l"]
        r = D(l) / 2
        Ac, Ab = l * l, PI * r * r
        A = Ac - Ab
        filas = [r"\text{Al cuadrado le quitamos el círculo.}",
                 f"\\text{{Radio: }} r = {n(l)} : 2 = {n(r)}{u1(e)}",
                 f"{form('A_{{\\text{{cuadrado}}}} = l^2')} = {l}^2 = {Ac}{u2(e)}",
                 f"{form('A_{{\\text{{círculo}}}} = \\pi \\cdot r^2')} = \\pi \\cdot {n(r)}^2 \\approx {n(r * r)} \\cdot 3{{,}}14 = {n(Ab)}{u2(e)}",
                 f"A = {Ac} - {n(Ab)} = {res(f'A \\approx {n(A)}{u2(e)}')}"]
    else:
        raise ValueError(t)
    return filas


def _cortes(fila, sep):
    """Posiciones de sep fuera de llaves (no se parte dentro de una fórmula en color ni de \res)."""
    out, nivel, k = [], 0, 0
    while k < len(fila):
        c = fila[k]
        if c == "{":
            nivel += 1
        elif c == "}":
            nivel -= 1
        elif nivel == 0 and fila.startswith(sep, k):
            out.append(k)
        k += 1
    return out


def partir(fila):
    """Las cadenas largas, en dos líneas: hasta el primer paso arriba; el resto debajo, empezando por «=»
    (o por «⇒» si es un despeje)."""
    sep = r" \;\Rightarrow\; " if r"\Rightarrow" in fila else " = "
    cortes = _cortes(fila, sep)
    if len(cortes) < (3 if sep != " = " else 4):
        return [fila]
    k = cortes[1]
    signo = r"\Rightarrow" if sep != " = " else "="
    return [fila[:k], r"\qquad " + signo + " " + fila[k + len(sep):]]


def tabla(filas):
    filas = [x for f in filas for x in partir(f)]
    return (r"{\renewcommand{\arraystretch}{1.6}$\begin{array}[t]{@{}l@{}}" + r" \\[2pt] ".join(filas)
            + r"\end{array}$}")


def resumen(filas):
    """Los resultados destacados de la solución, en el mismo orden (para el cuadro resumen)."""
    import re
    out = []
    for f in filas:
        i = f.find("\\res{")
        while i >= 0:
            nivel, j = 0, i + 4
            while True:
                if f[j] == "{":
                    nivel += 1
                elif f[j] == "}":
                    nivel -= 1
                    if nivel == 0:
                        break
                j += 1
            out.append(f"$\\res{{{f[i + 5:j]}}}$")
            i = f.find("\\res{", j)
    return r"\par ".join(out)


def solucion(e):
    """(enunciado LaTeX, solución paso a paso, resultado para el cuadro resumen)."""
    filas = resolver(e)
    return enunciado(e), tabla(filas), resumen(filas)


# ---------------------------------------------------------------------------
# Recetas para el generador de exámenes
# ---------------------------------------------------------------------------
TRIPLES = [(3, 4, 5), (6, 8, 10), (5, 12, 13), (9, 12, 15), (8, 15, 17), (12, 16, 20)]
APOTEMA = {5: lambda l: l / (2 * math.tan(math.pi / 5)), 6: lambda l: l / (2 * math.tan(math.pi / 6)),
           8: lambda l: l / (2 * math.tan(math.pi / 8))}


def nivel1(r):
    t = r.choice(["cuadrado", "rectangulo", "isosceles", "rectangulo_tri", "romboide", "rombo"])
    if t == "cuadrado":
        return E(t, l=r.randint(3, 12))
    if t == "rectangulo":
        b = r.randint(4, 12)
        return E(t, b=b, h=r.randint(2, b - 1))
    a, b, c = r.choice(TRIPLES[:4])
    if t == "isosceles":
        return E(t, b=2 * a, h=b, lado=c)
    if t == "rectangulo_tri":
        return E(t, a=a, b=b, c=c)
    if t == "romboide":
        return E(t, b=r.randint(c + 1, c + 6), h=b, lado=c)
    return E(t, D=2 * b, d=2 * a, lado=c)


def nivel2(r):
    t = r.choice(["trapecio", "regular", "circulo", "circulo"])
    if t == "trapecio":
        a, b, c = r.choice(TRIPLES[:3])
        bm = r.randint(2, 8)
        return E(t, B=bm + 2 * a, b=bm, h=b, lado=c)
    if t == "regular":
        k = r.choice([5, 6, 8])
        l = r.randint(2, 10)
        ap = round(APOTEMA[k](l), 1)
        return E(t, n=k, l=l, ap=str(ap))
    if r.random() < 0.5:
        return E(t, r=r.randint(1, 10))
    return E(t, diametro=2 * r.randint(1, 10))


def nivel3(r):
    t = r.choice(["cuadrado_inv", "rectangulo_inv", "rombo_inv", "jardin", "mesa", "baldosa"])
    if t == "cuadrado_inv":
        return E(t, P=4 * r.randint(3, 15))
    if t == "rectangulo_inv":
        b, h = r.randint(3, 12), r.randint(2, 12)
        return E(t, A=b * h, b=b)
    if t == "rombo_inv":
        a, b, c = r.choice(TRIPLES[:4])
        return E(t, A=2 * a * b, D=2 * b, lado=c)
    if t == "jardin":
        b = r.randint(6, 30)
        return E(t, u="m", b=b, h=r.randint(3, b - 1))
    if t == "mesa":
        return E(t, r=r.choice([30, 40, 50, 60, 70, 80]))
    return E(t, l=r.choice([2, 4, 6, 8, 10, 12, 20]))


RECETAS = [
    {"id": "figuras-con-medidas", "nivel": 1, "ejemplos": [1, 2, 3, 4, 5, 6],
     "descripcion": "Perímetro y área de cuadrados, rectángulos, triángulos, romboides y rombos", "crear": nivel1},
    {"id": "trapecio-regulares-circulo", "nivel": 2, "ejemplos": [7, 8, 9, 10, 11, 12],
     "descripcion": "Trapecio, polígonos regulares y círculo", "crear": nivel2},
    {"id": "al-reves-y-problemas", "nivel": 3, "ejemplos": [13, 14, 15, 16, 17, 18],
     "descripcion": "Hallar una medida a partir del perímetro o del área, y problemas", "crear": nivel3},
]


def valido(receta, item, lineas=None, resultado=None):
    try:
        resolver(item)
    except (AssertionError, ValueError, KeyError):
        return False
    return True


def ejercicio(receta, item):
    if not valido(receta, item):
        return None
    e, sol, res_ = solucion(item)
    return {"enunciado": e, "solucion": sol, "resumen": res_}


FICHA_APROBADA = EJERCICIOS
