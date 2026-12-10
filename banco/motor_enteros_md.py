"""Motor de pasos para multiplicaciones y divisiones de números enteros (con corchetes).

Normas de las fichas de Mates para Noobs:
  1. Primero lo de dentro de los corchetes (todos a la vez).
  2. Después, de izquierda a derecha, en el orden en que aparecen (la división no espera a la multiplicación).
  3. Cada paso dice la regla de los signos que usa: signos iguales dan +, distintos dan -.
  4. Un resultado negativo que aún se va a operar se deja entre paréntesis: (-6) · (-5).
Cada línea reescribe la expresión entera, con lo que se calcula marcado (\x01 ... \x02),
y se comprueba que vale lo mismo que el enunciado. Las divisiones tienen que ser exactas.
"""
import re
from dataclasses import dataclass
from fractions import Fraction

h = lambda s: "\x01" + s + "\x02"
h2 = lambda s: "\x05" + s + "\x06"   # segunda cosa que se calcula en la misma línea: va en el color siguiente
CIERRA = {"(": ")", "[": "]"}


@dataclass(eq=False)
class N:            # número; par=True si va entre paréntesis con su signo: (-4), (+6)
    n: int
    par: bool = False


@dataclass(eq=False)
class G:            # corchete con operaciones dentro
    items: list
    br: str = "["


# items: lista de [op, nodo]; op es None en el primero, '·' o ':' en los demás

def leer(texto):
    toks = re.findall(r"\d+|[-+()\[\]·:*]", texto.replace("*", "·"))
    items, i = _nivel(toks, 0, None)
    assert i == len(toks), texto
    return items


def _nivel(toks, i, cierre):
    items = []
    while i < len(toks) and toks[i] != cierre:
        op = None
        if toks[i] in "·:":
            op, i = toks[i], i + 1
        t = toks[i]
        if t.isdigit():
            nodo, i = N(int(t)), i + 1
        elif t == "-" and toks[i + 1].isdigit():            # -8 al principio, sin paréntesis
            nodo, i = N(-int(toks[i + 1])), i + 2
        elif toks[i + 1] in "+-" and toks[i + 2].isdigit() and toks[i + 3] == CIERRA[t]:
            nodo, i = N(int(toks[i + 1] + toks[i + 2]), True), i + 4
        else:
            dentro, i = _nivel(toks, i + 1, CIERRA[t])
            nodo, i = G(dentro, t), i + 1
        items.append([op, nodo])
    return items, i


def valor_nodo(nodo):
    return valor(nodo.items) if isinstance(nodo, G) else Fraction(nodo.n)


def valor(items):
    acc = None
    for op, nodo in items:
        v = valor_nodo(nodo)
        if op is None:
            acc = v
        elif op == "·":
            acc *= v
        else:
            assert v != 0 and (acc / v).denominator == 1, "división no exacta"
            acc /= v
    return acc


def escribir(items, hl=(), tramo=None):
    """hl: corchetes que se calculan; tramo: (i, j) elementos seguidos del nivel principal que se calculan."""
    trozos = []
    for k, (op, nodo) in enumerate(items):
        if isinstance(nodo, G):
            s = nodo.br + escribir(nodo.items) + CIERRA[nodo.br]
            if nodo in hl:
                s = (h, h2)[list(hl).index(nodo)](s)
        elif nodo.par:
            s = "(" + ("+" if nodo.n > 0 else "-") + str(abs(nodo.n)) + ")"
        else:
            s = str(nodo.n)
        trozos.append(("" if op is None else f" {op} ", s))
    texto = ""
    for k, (op, s) in enumerate(trozos):
        if tramo and k == tramo[0]:
            texto += op + "\x01" + s
        else:
            texto += op + s
        if tramo and k == tramo[1]:
            texto += "\x02"
    return texto


def regla(a, op, c):
    """Regla de los signos de un paso, en LaTeX: «- \\cdot + = -»."""
    s = lambda x: "+" if x > 0 else "-"
    r = a * c if op == "·" else a / c
    # con espacios a mano: en las notas (letra pequeña) LaTeX quita el aire de · : =
    # signos entre paréntesis y el igual con aire: (-) · (+) = (-)
    return f"({s(a)})\\,{'\\cdot' if op == '·' else '{:}'}\\,({s(c)})\\ =\\ ({s(r)})"


def _como_nodo(v, queda_mas):
    v = int(v)
    assert v != 0, "un paso no puede dar 0"
    return N(v, par=v < 0 and queda_mas)


def resolver(items):
    """Devuelve (líneas, resultado). Cada línea: (texto con marcas, nota). Notas que empiezan por $ son LaTeX."""
    v0 = valor(items)
    lineas = []
    primera = True
    while True:
        hojas = [it for it in items if isinstance(it[1], G)]
        if hojas:
            for it in hojas:
                assert all(isinstance(n, N) for _, n in it[1].items) and len(it[1].items) == 2, "corchete con 2 números"
            if len(hojas) > 1:
                assert len(hojas) == 2, "como mucho dos corchetes a la vez"
                nota = r"\ \text{y}\ ".join(
                    (h, h2)[k](regla(it[1].items[0][1].n, it[1].items[1][0], it[1].items[1][1].n))
                    for k, it in enumerate(hojas))
            else:
                (_, a), (op, c) = hojas[0][1].items
                nota = r"\text{corchete:}\ \ " + regla(a.n, op, c.n)
            lineas.append((escribir(items, hl=[it[1] for it in hojas]), "$" + nota))
            for it in hojas:
                it[1] = _como_nodo(valor(it[1].items), len(items) > 1)
            continue
        if len(items) == 1:
            break
        (_, a), (op, c) = items[0], items[1]
        nota = regla(a.n, op, c.n)
        if primera and len(items) >= 3:
            nota = r"\text{de izquierda a derecha:}\ \ " + nota
        primera = False
        lineas.append((escribir(items, tramo=(0, 1)), "$" + nota))
        r = Fraction(a.n) * c.n if op == "·" else Fraction(a.n) / c.n
        assert r.denominator == 1, "división no exacta"
        items[:] = [[None, _como_nodo(r, len(items) > 2)]] + items[2:]

    for texto, _ in lineas:
        assert valor(leer(re.sub("[\x01-\x06]", "", texto))) == v0, texto
    return lineas, int(v0)


# ── LaTeX ──
COLORES = ("mpnBlue", "mpnGreen", "mpnAmberText", "mpnRed")


def _ops(t):
    return t.replace("·", r"\cdot").replace(" : ", r" \mathbin{:} ").replace("[", r"\bigl[").replace("]", r"\bigr]")


def _colorea(texto, paso):
    c, c2 = COLORES[paso % len(COLORES)], COLORES[(paso + 1) % len(COLORES)]
    return (texto.replace("\x01", r"\textcolor{" + c + "}{").replace("\x02", "}")
                 .replace("\x05", r"\textcolor{" + c2 + "}{").replace("\x06", "}"))


def a_latex(texto, paso):
    return _ops(_colorea(texto, paso))


def pasos_con_color(lineas):
    """Color de cada línea: una línea que hace dos cosas a la vez gasta dos colores."""
    paso, out = 0, []
    for texto, _ in lineas:
        out.append(paso)
        paso += 2 if "\x05" in texto else 1
    return out


def nota_latex(nota, paso=0):
    nota = _colorea(nota, paso)
    return nota[1:] if nota.startswith("$") else r"\text{" + nota + "}"


def enunciado_latex(texto):
    return _ops(texto)


if __name__ == "__main__":
    import sys
    sys.stdout.reconfigure(encoding="utf-8")
    for e in sys.argv[1:]:
        lineas, r = resolver(leer(e))
        print(e, "=", r)
        for t, n in lineas:
            print("   ", re.sub("[\x01\x02\x05\x06]", "|", t), "   ", n)
