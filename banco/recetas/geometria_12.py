"""Ejercicios de la ficha geometria-12 · Teorema de Pitágoras y aplicaciones (2º ESO). Ficha Nº 122.

Modelo de la Nº 111: el ejercicio es el dibujo (TikZ) con sus medidas y el lado que falta marcado con «?» en rojo;
la solución pone la fórmula en ámbar, después los números y el resultado destacado.
- a es la hipotenusa (el lado opuesto al ángulo recto); b y c, los catetos.
- Hipotenusa: a² = b² + c². Cateto: b² = a² − c² (se resta).
- ¿Es rectángulo? El lado mayor al cuadrado tiene que ser igual a la suma de los cuadrados de los otros dos.
Si la raíz no es exacta, se da la raíz y su valor aproximado con dos decimales (√13 ≈ 3,61).
- Nivel 1: hallar la hipotenusa.
- Nivel 2: hallar un cateto y comprobar si un triángulo es rectángulo.
- Nivel 3: problemas (escalera, pantalla, altura del isósceles, diagonal del cuadrado, cometa, parque).
"""
import math
from decimal import Decimal as D, ROUND_HALF_UP

from recetas.geometria_11 import n as _n


def n(x):
    """Como en la Nº 111, con punto de los miles: 6.400, 10.000."""
    t = _n(x)
    ent, _, dec = t.partition("{,}")
    if len(ent) > 3:
        ent = ent[:-3] + "{.}" + ent[-3:]
    return ent + ("{,}" + dec if dec else "")

MOTOR = None

FICHA = {
    "id": "geometria-12",
    "titulo": "Teorema de Pitágoras y aplicaciones",
    "curso": "2º ESO",
    "bloque": "Geometría y Vectores",
    "instruccion": "Halla el lado que falta",
}

FORM = "mpnAmberText"
FIG, RELLENO, AUX, ROJO = "mpnBlue", "mpnBlue!8", "mpnMuted", "mpnRed"


def E(tipo, u="cm", **datos):
    return {"tipo": tipo, "u": u, **datos, "enunciado": f"{tipo} {u} " + " ".join(f"{k}={v}" for k, v in datos.items())}


EJERCICIOS = {
    # Nivel 1: la hipotenusa
    1: E("hip", b=3, c=4),
    2: E("hip", b=6, c=8),
    3: E("hip", b=5, c=12),
    4: E("hip", b=8, c=15),
    5: E("hip", b=9, c=12),
    6: E("hip", b=2, c=3),
    # Nivel 2: un cateto y ¿es rectángulo?
    7: E("cat", a=13, c=5),
    8: E("cat", a=25, c=7),
    9: E("cat", a=10, c=6),
    10: E("cat", a=6, c=4),
    11: E("es", lados=(9, 12, 15)),
    12: E("es", lados=(6, 7, 9), forma=1),
    # Nivel 3: problemas
    13: E("escalera", u="m", l="6.5", pie="2.5"),
    14: E("pantalla", b=80, h=60),
    15: E("isosceles", lado=10, base=12),
    16: E("diag_cuadrado", l=5),
    17: E("cometa", u="m", cuerda=25, sep=15),
    18: E("parque", u="m", b=40, h=30),
}


# ---------------------------------------------------------------------------
# Números y piezas
# ---------------------------------------------------------------------------
def form(t):
    return f"{{\\color{{{FORM}}}{t}}}"


def res(t):
    return f"\\res{{{t}}}"


def U(e):
    return f"\\ \\text{{{e['u']}}}"


def cuad(v):
    """«6{,}5^2» o «(6{,}5)^2»: los decimales se escriben sin paréntesis, como en el libro."""
    return f"{n(v)}^2"


def raiz(N, e, letra):
    """«a = √25 = 5 cm» o «a = √13 ≈ 3,61 cm». Devuelve (texto del resultado, valor)."""
    N = D(str(N))
    r = N.sqrt()
    if r.quantize(D("0.01")) ** 2 == N:
        return f"{letra} = \\sqrt{{{n(N)}}} = {res(f'{letra} = {n(r)}{U(e)}')}", r
    ap = r.quantize(D("0.01"), rounding=ROUND_HALF_UP)
    return f"{letra} = \\sqrt{{{n(N)}}} \\approx {res(f'{letra} \\approx {n(ap)}{U(e)}')}", ap


def exacta(N):
    N = D(str(N))
    r = N.sqrt()
    return r * r == N and (r * 100) == (r * 100).to_integral_value()


def hipotenusa(b, c, e, letra="a", nombre=None):
    b, c = D(str(b)), D(str(c))
    N = b * b + c * c
    f0 = form(f"{letra}^2 = b^2 + c^2") if nombre is None else form(nombre)
    filas = [f"{f0} = {cuad(b)} + {cuad(c)} = {n(b * b)} + {n(c * c)} = {n(N)}"]
    t, v = raiz(N, e, letra)
    filas.append(t)
    return filas, v


def cateto(a, c, e, letra="b", nombre=None):
    a, c = D(str(a)), D(str(c))
    N = a * a - c * c
    f0 = form(f"{letra}^2 = a^2 - c^2") if nombre is None else form(nombre)
    filas = [f"{f0} = {cuad(a)} - {cuad(c)} = {n(a * a)} - {n(c * c)} = {n(N)}"]
    t, v = raiz(N, e, letra)
    filas.append(t)
    return filas, v


# ---------------------------------------------------------------------------
# Dibujos (TikZ)
# ---------------------------------------------------------------------------
def _tikz(cuerpo, ancho, alto, tam=1.9):
    s = tam / max(ancho, alto)
    return (f"\\begin{{tikzpicture}}[scale={s:.3f}, baseline=(current bounding box.north), "
            f"every node/.style={{font=\\scriptsize, inner sep=1.5pt}}]\n{cuerpo}\\end{{tikzpicture}}")


def _et(t, falta=False):
    return f"{{\\color{{{ROJO}}}\\textbf{{?}}}}" if falta else t


def _recto(x, y, s, dx=1, dy=1):
    return f"\\draw[{AUX}] ({x:.3f},{y + dy * s:.3f}) -- ({x + dx * s:.3f},{y + dy * s:.3f}) -- ({x + dx * s:.3f},{y:.3f});\n"


def triangulo(b, c, lb, lc, la, extra=""):
    """Triángulo rectángulo: cateto b horizontal, cateto c vertical (ángulo recto abajo a la izquierda)."""
    b, c = float(b), float(c)
    cu = (f"\\filldraw[draw={FIG}, fill={RELLENO}, thick] (0,0) -- ({b:.3f},0) -- (0,{c:.3f}) -- cycle;\n"
          + _recto(0, 0, 0.1 * max(b, c))
          + f"\\path (0,0) -- ({b:.3f},0) node[midway, below] {{{lb}}};\n"
          + f"\\path (0,0) -- (0,{c:.3f}) node[midway, left] {{{lc}}};\n"
          + f"\\path ({b:.3f},0) -- (0,{c:.3f}) node[midway, above right] {{{la}}};\n" + extra)
    return _tikz(cu, b, c)


def _q(x, y):
    return f"({x:.3f},{y:.3f})"


def cometa(e):
    """La cometa arriba, la cuerda tensa hasta la mano de la niña y la altura en rojo hasta el suelo."""
    c, sp = e["cuerda"], e["sep"]
    h = math.sqrt(c * c - sp * sp)
    k = 10 / max(h, sp)                      # se dibuja en un cuadro de 10 unidades
    H, S = h * k, sp * k
    w = 0.9                                  # medio ancho de la cometa
    cu = (f"\\fill[{AUX}!35] {_q(-1.2, -0.45)} rectangle {_q(S + 2.2, 0)};\n"                       # suelo
          f"\\draw[{ROJO}, dashed, thick] {_q(0, 0)} -- {_q(0, H)};\n"
          + _recto(0, 0, 0.7)
          + f"\\draw[{FIG}, thick] {_q(S, 1.7)} -- {_q(0, H)};\n"                                       # cuerda
          f"\\filldraw[draw=mpnAmberText, fill=mpnAmberBorder!60, thick] {_q(0, H + 1.5)} -- {_q(w, H)} -- {_q(0, H - 1.0)} -- {_q(-w, H)} -- cycle;\n"
          f"\\draw[mpnAmberText] {_q(0, H + 1.5)} -- {_q(0, H - 1.0)} {_q(-w, H)} -- {_q(w, H)};\n"
          f"\\draw[mpnAmberText] {_q(0, H - 1.0)} -- {_q(-0.5, H - 1.5)} -- {_q(-0.2, H - 2.1)} -- {_q(-0.7, H - 2.6)} -- {_q(-0.4, H - 3.2)};\n"
          # la niña: cabeza, cuerpo, brazo hacia la cuerda y piernas
          f"\\draw[mpnSlate, thick] {_q(S + 0.3, 2.9)} circle (0.42);\n"
          f"\\draw[mpnSlate, thick] {_q(S + 0.3, 2.45)} -- {_q(S + 0.3, 0.95)} -- {_q(S - 0.2, 0)} "
          f"{_q(S + 0.3, 0.95)} -- {_q(S + 0.8, 0)} {_q(S + 0.3, 2.1)} -- {_q(S, 1.7)};\n"
          f"\\path {_q(S, 1.7)} -- {_q(0, H)} node[midway, above right] {{{m(c, e)}}};\n"
          f"\\path {_q(0, -0.45)} -- {_q(S, -0.45)} node[midway, below] {{{m(sp, e)}}};\n"
          f"\\node[left=1pt] at {_q(0, H / 2)} {{{_et('', True)}}};\n")
    return _tikz(cu, S + 2.2, H + 1.5, 2.1)


def pantalla(e):
    """Una pantalla con su marco y su pie; la diagonal en rojo."""
    b, h = e["b"], e["h"]
    k = 10 / max(b, h)
    B, Hh = b * k, h * k
    cu = (f"\\fill[mpnSlate] {_q(-0.4, -0.4)} rectangle {_q(B + 0.4, Hh + 0.4)};\n"                    # marco
          f"\\fill[mpnBlue!12] {_q(0, 0)} rectangle {_q(B, Hh)};\n"                                     # pantalla
          f"\\fill[mpnSlate] {_q(B / 2 - 0.5, -0.4)} rectangle {_q(B / 2 + 0.5, -1.6)};\n"              # pie
          f"\\fill[mpnSlate] {_q(B / 2 - 2.2, -1.6)} rectangle {_q(B / 2 + 2.2, -2.0)};\n"
          f"\\draw[{ROJO}, dashed, thick] {_q(0, 0)} -- {_q(B, Hh)} node[pos=0.42, above left] {{{_et('', True)}}};\n"
          f"\\path {_q(0, Hh + 0.4)} -- {_q(B, Hh + 0.4)} node[midway, above] {{{m(b, e)}}};\n"
          f"\\path {_q(B + 0.4, 0)} -- {_q(B + 0.4, Hh)} node[midway, right] {{{m(h, e)}}};\n")
    return _tikz(cu, B + 0.8, Hh + 2.4, 2.0)


def parque(e):
    """Un parque con césped, árboles y el camino por los lados; la diagonal en rojo."""
    b, h = e["b"], e["h"]
    k = 10 / max(b, h)
    B, Hh = b * k, h * k
    arboles = "".join(f"\\fill[mpnGreen!75] {_q(x, y)} circle (0.55);\n\\fill[mpnGreen!45] {_q(x - 0.15, y + 0.15)} circle (0.25);\n"
                      for x, y in ((0.2 * B, 0.78 * Hh), (0.12 * B, 0.45 * Hh), (0.72 * B, 0.22 * Hh), (0.86 * B, 0.5 * Hh), (0.5 * B, 0.8 * Hh)))
    cu = (f"\\filldraw[draw=mpnGreen, fill=mpnGreen!15, thick] {_q(0, 0)} rectangle {_q(B, Hh)};\n" + arboles
          + f"\\draw[mpnAmberText, line width=1.6pt, line cap=round] {_q(0, 0)} -- {_q(B, 0)} -- {_q(B, Hh)};\n"  # por los lados
          f"\\draw[{ROJO}, dashed, thick] {_q(0, 0)} -- {_q(B, Hh)} node[pos=0.45, above left] {{{_et('', True)}}};\n"
          f"\\fill[{ROJO}] {_q(0, 0)} circle (0.22) {_q(B, Hh)} circle (0.22);\n"
          f"\\path {_q(0, 0)} -- {_q(B, 0)} node[midway, below] {{{m(b, e)}}};\n"
          f"\\path {_q(B, 0)} -- {_q(B, Hh)} node[midway, right] {{{m(h, e)}}};\n")
    return _tikz(cu, B, Hh, 2.0)


def m(v, e):
    return f"{n(v)} {e['u']}"


def dibujo(e):
    t = e["tipo"]
    if t == "hip":
        return triangulo(e["b"], e["c"], m(e["b"], e), m(e["c"], e), _et("", True))
    if t == "cat":
        a, c = e["a"], e["c"]
        b = math.sqrt(a * a - c * c)
        return triangulo(b, c, _et("", True), m(c, e), m(a, e))
    if t in ("escalera", "cometa"):
        if t == "escalera":
            l, p = D(e["l"]), D(e["pie"])
            h = (l * l - p * p).sqrt()
            p, h = float(p), float(h)
            g = 0.06 * h                     # grosor de la pared y del suelo
            L = math.hypot(p, h)
            nx, ny = h / L * 0.07 * h, p / L * 0.07 * h     # separación entre los dos largueros
            A, B = (p, 0.0), (0.0, h)                          # pie y punta de la escalera (eje)
            peld = "".join(
                f"\\draw[{FIG}, thick] ({A[0] + (B[0] - A[0]) * k / 7:.3f},{A[1] + (B[1] - A[1]) * k / 7:.3f}) -- "
                f"({A[0] + (B[0] - A[0]) * k / 7 + nx:.3f},{A[1] + (B[1] - A[1]) * k / 7 + ny:.3f});\n" for k in range(1, 7))
            peld += "".join(f"\\draw[{FIG}, thick] ({A[0] + sg * nx:.3f},0) -- "
                            f"({B[0] + sg * nx:.3f},{B[1] + sg * ny:.3f});\n" for sg in (0, 1))
            cu = (f"\\fill[{AUX}!35] ({-g:.3f},{-g:.3f}) rectangle (0,{h * 1.12:.3f});\n"            # pared
                  f"\\fill[{AUX}!35] ({-g:.3f},{-g:.3f}) rectangle ({p * 1.6:.3f},0);\n"           # suelo
                  f"\\draw[{ROJO}, dashed, thick] (0,0) -- (0,{h:.3f});\n"
                  + _recto(0, 0, 0.07 * h)
                  + peld
                  + f"\\path ({p:.3f},0) -- (0,{h:.3f}) node[midway, right=6pt] {{{m(l, e)}}};\n"
                  f"\\path (0,0) -- ({p:.3f},0) node[midway, below={g * 0.5:.2f}] {{{m(p, e)}}};\n"
                  f"\\node[left=1pt] at ({-g:.3f},{h / 2:.3f}) {{{_et('', True)}}};\n")
            return _tikz(cu, p * 1.6, h, 2.2)
        return cometa(e)
    if t == "pantalla":
        return pantalla(e)
    if t == "parque":
        return parque(e)
    if t == "diag_cuadrado":
        l = e["l"]
        cu = (f"\\filldraw[draw={FIG}, fill={RELLENO}, thick] (0,0) rectangle ({l},{l});\n"
              f"\\draw[{ROJO}, dashed, thick] (0,0) -- ({l},{l}) node[pos=0.4, above left] {{{_et('', True)}}};\n"
              f"\\path (0,0) -- ({l},0) node[midway, below] {{{m(l, e)}}};\n")
        return _tikz(cu, l, l, 1.6)
    if t == "isosceles":
        l, b = e["lado"], e["base"]
        h = math.sqrt(l * l - (b / 2) ** 2)
        cu = (f"\\filldraw[draw={FIG}, fill={RELLENO}, thick] (0,0) -- ({b},0) -- ({b / 2},{h:.3f}) -- cycle;\n"
              f"\\draw[{ROJO}, dashed, thick] ({b / 2},0) -- ({b / 2},{h:.3f}) node[midway, right] {{{_et('', True)}}};\n"
              + _recto(b / 2, 0, 0.08 * b)
              + f"\\path (0,0) -- ({b},0) node[midway, below] {{{m(b, e)}}};\n"
              f"\\path (0,0) -- ({b / 2},{h:.3f}) node[midway, above left] {{{m(l, e)}}};\n")
        return _tikz(cu, b, h)
    return ""


# ---------------------------------------------------------------------------
# Enunciados y soluciones
# ---------------------------------------------------------------------------
def texto(e):
    t, u = e["tipo"], e["u"]
    if t == "es":
        x, y, z = e["lados"]
        if e.get("forma", 0) == 0:
            return f"Los lados de un triángulo miden ${x}$, ${y}$ y ${z}$~cm. ¿Es rectángulo?"
        return f"¿Forman un triángulo rectángulo tres varillas de ${x}$, ${y}$ y ${z}$~cm?"
    if t == "escalera":
        return (f"Una escalera de ${n(D(e['l']))}$~m está apoyada en una pared. Su pie está a ${n(D(e['pie']))}$~m de la pared. "
                "¿A qué altura llega la escalera?")
    if t == "pantalla":
        return (f"Una pantalla mide ${e['b']}$~cm de ancho y ${e['h']}$~cm de alto. Las pantallas se miden por su diagonal: "
                "¿cuánto mide la diagonal?")
    if t == "isosceles":
        return (f"Un triángulo isósceles tiene dos lados iguales de ${e['lado']}$~cm y una base de ${e['base']}$~cm. "
                "Calcula su altura y su área.")
    if t == "diag_cuadrado":
        return f"¿Cuánto mide la diagonal de un cuadrado de ${e['l']}$~cm de lado?"
    if t == "cometa":
        return (f"Una cometa está atada con una cuerda de ${e['cuerda']}$~m, que está tensa. La niña que la sujeta está a "
                f"${e['sep']}$~m del punto del suelo que queda justo debajo de la cometa. ¿A qué altura vuela la cometa?")
    if t == "parque":
        return (f"Un parque rectangular mide ${e['b']}$~m de largo y ${e['h']}$~m de ancho. Para ir de una esquina a la opuesta, "
                "¿cuántos metros te ahorras si cruzas en diagonal en lugar de ir por los lados?")
    return None


def enunciado(e):
    t = texto(e)
    if t is None:
        return dibujo(e)
    fig = dibujo(e) if e["tipo"] != "es" else ""
    if e["tipo"] not in ("escalera", "cometa", "pantalla", "parque"):
        fig = fig.replace("[scale=", "[scale=0.75*", 1)
    if not fig:
        return t
    return (f"\\begin{{minipage}}[t]{{0.62\\linewidth}}\\raggedright {t}\\end{{minipage}}\\hfill"
            f"\\begin{{minipage}}[t]{{0.36\\linewidth}}\\centering {fig}\\end{{minipage}}")


def resolver(e):
    """(filas, resumen). Comprueba las cuentas."""
    t = e["tipo"]
    if t == "hip":
        filas, v = hipotenusa(e["b"], e["c"], e)
        return filas
    if t == "cat":
        filas, v = cateto(e["a"], e["c"], e)
        return filas
    if t == "es":
        x, y, z = sorted(e["lados"])
        s, zz = x * x + y * y, z * z
        filas = [r"\text{El lado mayor es la posible hipotenusa:}",
                 f"{form('a^2')} = {z}^2 = {zz}",
                 f"{form('b^2 + c^2')} = {x}^2 + {y}^2 = {x * x} + {y * y} = {s}"]
        if s == zz:
            filas.append(f"{zz} = {s} \\Rightarrow \\text{{\\textbf{{Sí es rectángulo}}}}")
        else:
            filas.append(f"{zz} \\neq {s} \\Rightarrow \\text{{\\textbf{{No es rectángulo}}}}")
        return filas
    if t == "escalera":
        f, v = cateto(D(e["l"]), D(e["pie"]), e, "h", "h^2 = a^2 - c^2")
        return [r"\text{La escalera es la hipotenusa; la altura, un cateto:}"] + f
    if t == "pantalla":
        f, v = hipotenusa(e["b"], e["h"], e, "d", "d^2 = b^2 + h^2")
        return [r"\text{La diagonal es la hipotenusa:}"] + f
    if t == "isosceles":
        l, b = e["lado"], e["base"]
        f, h = cateto(l, D(b) / 2, e, "h", "h^2 = l^2 - \\left(\\tfrac{b}{2}\\right)^2")
        A = D(b) * h / 2
        return ([f"\\text{{La altura parte la base por la mitad: }} {b} : 2 = {n(D(b) / 2)}"] + f
                + [f"{form('A = \\dfrac{b \\cdot h}{2}')} = \\dfrac{{{b} \\cdot {n(h)}}}{{2}} = {res(f'A = {n(A)}{U(e)}^2')}"])
    if t == "diag_cuadrado":
        f, v = hipotenusa(e["l"], e["l"], e, "d", "d^2 = l^2 + l^2")
        return [r"\text{La diagonal es la hipotenusa:}"] + f
    if t == "cometa":
        f, v = cateto(e["cuerda"], e["sep"], e, "h", "h^2 = a^2 - c^2")
        return [r"\text{La cuerda es la hipotenusa; la altura, un cateto:}"] + f
    if t == "parque":
        b, h = e["b"], e["h"]
        f, d_ = hipotenusa(b, h, e, "d", "d^2 = b^2 + h^2")
        lados = b + h
        return (f + [f"\\text{{Por los lados: }} {b} + {h} = {lados}{U(e)}",
                     f"{lados} - {n(d_)} = {res(f'{n(lados - d_)}{U(e)}\\ \\text{{de ahorro}}')}"])
    raise ValueError(t)


def _cortes(fila, sep):
    out, nivel, k = [], 0, 0
    while k < len(fila):
        ch = fila[k]
        if ch == "{":
            nivel += 1
        elif ch == "}":
            nivel -= 1
        elif nivel == 0 and fila.startswith(sep, k):
            out.append(k)
        k += 1
    return out


def partir(fila):
    """Cadenas largas en dos líneas, partiendo por un «=» del nivel de arriba."""
    cortes = _cortes(fila, " = ")
    if len(cortes) < 4:
        return [fila]
    k = cortes[1]
    return [fila[:k], r"\qquad = " + fila[k + 3:]]


def tabla(filas):
    filas = [x for f in filas for x in partir(f)]
    return (r"{\renewcommand{\arraystretch}{1.5}$\begin{array}[t]{@{}l@{}}" + r" \\[2pt] ".join(filas)
            + r"\end{array}$}")


def resumen(filas):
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
        if "textbf{Sí es" in f:
            out.append(r"\textbf{Sí es rectángulo}")
        if "textbf{No es" in f:
            out.append(r"\textbf{No es rectángulo}")
    return r"\par ".join(out)


def solucion(e):
    filas = resolver(e)
    return enunciado(e), tabla(filas), resumen(filas)


# ---------------------------------------------------------------------------
# Recetas para el generador de exámenes
# ---------------------------------------------------------------------------
TRIPLES = [(3, 4, 5), (6, 8, 10), (5, 12, 13), (9, 12, 15), (8, 15, 17), (12, 16, 20), (7, 24, 25), (15, 20, 25),
           (10, 24, 26), (20, 21, 29), (12, 35, 37), (9, 40, 41)]


def nivel1(r):
    if r.random() < 0.7:
        b, c, _ = r.choice(TRIPLES)
        k = r.choice([1, 1, 2, 3])
        b, c = (b * k, c * k) if b * k < 60 else (b, c)
        if r.random() < 0.5:
            b, c = c, b
        return E("hip", b=b, c=c)
    return E("hip", b=r.randint(1, 12), c=r.randint(1, 12))


def nivel2(r):
    x = r.random()
    if x < 0.5:
        b, c, a = r.choice(TRIPLES)
        k = r.choice([1, 1, 2])
        return E("cat", a=a * k, c=r.choice([b, c]) * k)
    if x < 0.65:
        a = r.randint(4, 15)
        return E("cat", a=a, c=r.randint(1, a - 1))
    if r.random() < 0.5:
        k = r.choice([1, 2, 3])
        t = r.choice(TRIPLES[:6])
        return E("es", lados=tuple(k * v for v in t), forma=r.randint(0, 1))
    return E("es", lados=tuple(sorted(r.sample(range(3, 20), 3))), forma=r.randint(0, 1))


def nivel3(r):
    t = r.choice(["escalera", "pantalla", "isosceles", "diag_cuadrado", "cometa", "parque"])
    b, c, a = r.choice(TRIPLES[:8])
    if t == "escalera":
        k = r.choice([D("0.5"), D(1), D("1.5"), D(2)])
        return E(t, u="m", l=str(a * k), pie=str(min(b, c) * k))
    if t == "pantalla":
        k = r.choice([2, 4, 5, 6, 8, 10])
        return E(t, b=max(b, c) * k, h=min(b, c) * k)
    if t == "isosceles":
        k = r.choice([1, 2, 3])
        return E(t, lado=a * k, base=2 * r.choice([b, c]) * k)
    if t == "diag_cuadrado":
        return E(t, l=r.randint(2, 20))
    if t == "cometa":
        k = r.choice([1, 2, 3, 4, 5])
        return E(t, u="m", cuerda=a * k, sep=r.choice([b, c]) * k)
    k = r.choice([2, 4, 5, 10, 20])
    return E(t, u="m", b=max(b, c) * k, h=min(b, c) * k)


RECETAS = [
    {"id": "pitagoras-hipotenusa", "nivel": 1, "ejemplos": [1, 2, 3, 4, 5, 6],
     "descripcion": "Teorema de Pitágoras: hallar la hipotenusa", "crear": nivel1},
    {"id": "pitagoras-cateto-y-comprobar", "nivel": 2, "ejemplos": [7, 8, 9, 10, 11, 12],
     "descripcion": "Teorema de Pitágoras: hallar un cateto y comprobar si un triángulo es rectángulo", "crear": nivel2},
    {"id": "pitagoras-problemas", "nivel": 3, "ejemplos": [13, 14, 15, 16, 17, 18],
     "descripcion": "Problemas con el teorema de Pitágoras", "crear": nivel3},
]


def valido(receta, item, lineas=None, resultado=None):
    try:
        resolver(item)
        if item["tipo"] == "es":
            x, y, z = sorted(item["lados"])
            return x + y > z and len(set(item["lados"])) == 3
    except (AssertionError, ValueError, KeyError, ArithmeticError):
        return False
    return True


def ejercicio(receta, item):
    if not valido(receta, item):
        return None
    e, sol, res_ = solucion(item)
    return {"enunciado": e, "solucion": sol, "resumen": res_}


FICHA_APROBADA = EJERCICIOS
