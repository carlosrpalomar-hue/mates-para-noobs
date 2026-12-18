"""Piezas comunes de las fichas de probabilidad (estadistica-04, -05 y -06): pasos en color con su nota, tabla 6 × 6
de dos dados y diagrama de árbol en TikZ, y contar casos con Fraction."""
from fractions import Fraction as F
from itertools import permutations, product

from recetas.proporcionalidad_directa import AMBAR, AZUL, ROJO, VERDE



POS, FAV, REGLA, SUMA, CONTRA = AZUL, VERDE, AMBAR, VERDE, ROJO


def fr(v):
    v = F(v)
    return str(v.numerator) if v.denominator == 1 else rf"\dfrac{{{v.numerator}}}{{{v.denominator}}}"


def frs(a, b):
    """a/b sin simplificar."""
    return rf"\dfrac{{{a}}}{{{b}}}"


def nota(c, t):
    return rf"{{\scriptstyle\color{{{c}}}\text{{{t}}}}}"


def pasos(filas):
    out = [rf"{{\color{{{c}}}{t}}} & " + (nota(c, nt) if nt else "") for c, t, nt in filas]
    s = out[0]
    for a, b in zip(out, out[1:]):
        s += (r" \\[6pt] " if ("frac" in a or "frac" in b) else r" \\[3pt] ") + b
    return r"{\renewcommand{\arraystretch}{1.1}$\begin{array}[t]{@{}l@{\enskip}l@{}}" + s + r"\end{array}$}"


def res(v):
    return rf"$\res{{{fr(v)}}}$"


# ── dibujos (TikZ) ──
def rejilla_dados(cond, color=VERDE, c=0.24):
    """Tabla 6 × 6 de dos dados: filas = 1.er dado, columnas = 2.º dado; casillas favorables en color."""
    t = [r"\begin{tikzpicture}[baseline={([yshift=-1.6ex]current bounding box.north)}]"]
    for i in range(1, 7):
        for j in range(1, 7):
            if cond(i, j):
                t.append(rf"\fill[{color}!45] ({(j - 1) * c:.2f},{-(i) * c:.2f}) rectangle ++({c},{c});")
    t.append(rf"\draw[mpnMuted, very thin] (0,{-6 * c:.2f}) grid[step={c}] ({6 * c:.2f},0);")
    for k in range(1, 7):
        t.append(rf"\node[font=\tiny, mpnMuted] at ({(k - 0.5) * c:.2f},{0.15:.2f}) {{{k}}};")
        t.append(rf"\node[font=\tiny, mpnMuted] at ({-0.15:.2f},{-(k - 0.5) * c:.2f}) {{{k}}};")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


def arbol(ramas, marcadas=(), color=AMBAR, dx=1.35, dy=0.64):
    """ramas = [(etiqueta, probabilidad_tex, hijos)]; marcadas = caminos (tuplas de índices) que se pintan.
    Árbol horizontal: cada probabilidad encima (o debajo) de su rama, sin inclinar."""
    nodos, hojas = [], [0]

    def lay(rs, depth, path):
        ys = []
        for k, (lab, p, hijos) in enumerate(rs):
            pth = path + (k,)
            if hijos:
                y = lay(hijos, depth + 1, pth)
            else:
                y = -hojas[0] * dy
                hojas[0] += 1
            nodos.append((pth, depth, y, lab, p))
            ys.append(y)
        return sum(ys) / len(ys)

    y0 = lay(ramas, 1, ())
    pos = {(): (0, y0)}
    for pth, depth, y, _, _ in nodos:
        pos[pth] = (depth * dx, y)
    marca = lambda pth: any(m[:len(pth)] == pth for m in marcadas)
    t = [r"\begin{tikzpicture}[baseline={([yshift=-1.6ex]current bounding box.north)}]"]
    nombre = lambda pth: "r" + "".join(str(k) for k in pth)
    t.append(rf"\fill[mpnNavy] (0,{y0:.2f}) circle (1.2pt) coordinate (r);")
    for pth, depth, y, lab, p in nodos:                       # primero los nodos (con su nombre)
        x2, y2 = pos[pth]
        t.append(rf"\node[font=\scriptsize, inner sep=1.5pt, text={color if marca(pth) else 'black'}] ({nombre(pth)}) at ({x2:.2f},{y2:.2f}) {{{lab}}};")
    for pth, depth, y, lab, p in sorted(nodos, key=lambda n: marca(n[0])):   # luego las ramas, de borde a borde
        y1, y2 = pos[pth[:-1]][1], pos[pth][1]
        m = marca(pth)
        estilo = f"{color}, very thick" if m else "mpnMuted"
        lado = "above" if y2 >= y1 else "below"
        ini = "(r)" if len(pth) == 1 else f"({nombre(pth[:-1])}.east)"
        t.append(rf"\draw[{estilo}] {ini} -- ({nombre(pth)}.west) "
                 + (rf"node[midway, {lado}, font=\scriptsize, inner sep=1.5pt, text={color if m else 'black'}] {{${p[0] if p[1] == 1 else rf'\tfrac{{{p[0]}}}{{{p[1]}}}'}$}}" if p else "") + ";")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


def al_lado(cuerpo, dibujo):
    """Tabla de dados a la derecha de los pasos (es pequeña y así la pareja no crece)."""
    return (r"\begin{minipage}[t]{0.66\linewidth}\raggedright " + cuerpo + r"\end{minipage}\hfill"
            r"\begin{minipage}[t]{0.32\linewidth}\raggedleft " + dibujo + r"\end{minipage}")


def con_dibujo(cuerpo, dibujo):
    """El dibujo debajo de los pasos, a la derecha; «Solución» a su izquierda (así la fila es más baja)."""
    k = cuerpo.rindex(r"\par\nobreak\vspace{2pt}Solución")
    sol = cuerpo[k + len(r"\par\nobreak\vspace{2pt}"):]
    return (cuerpo[:k] + r"\par\nobreak\vspace{4pt}"
            r"\begin{minipage}[c]{0.3\linewidth}\raggedright " + sol + r"\end{minipage}\hfill"
            r"\begin{minipage}[c]{0.68\linewidth}\centering " + dibujo.replace("[baseline={([yshift=-1.6ex]current bounding box.north)}]", "[baseline=(current bounding box.center)]") + r"\end{minipage}")


def cierre(v):
    return rf"\par\nobreak\vspace{{2pt}}Solución: {res(v)}."


def comprueba(a, b):
    assert F(a) == F(b), (a, b)


# ── contar casos ──
DADO = range(1, 7)
DOS_DADOS = list(product(DADO, DADO))


def laplace(cond, casos):
    return F(sum(1 for c in casos if cond(c)), len(casos))
