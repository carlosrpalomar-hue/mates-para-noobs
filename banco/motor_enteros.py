"""Motor de pasos para sumas y restas de números enteros (con paréntesis y corchetes).

Resuelve una expresión paso a paso con las normas de las fichas de Mates para Noobs:
  1. Primero, las operaciones de dentro de los paréntesis más interiores (todas a la vez).
     Si el resultado es negativo se deja entre paréntesis: 3 - (2 - 7) = 3 - (-5).
  2. Después se quitan los paréntesis con la regla de los signos, marcando SOLO los signos.
  3. Un corchete con dos números se calcula entero ("corchete").
  4. Al final, de izquierda a derecha (o juntando positivos y negativos, si se pide).
Cada línea reescribe la expresión entera; lo que se calcula en esa línea va marcado y la nota
dice qué se hace. Todas las líneas se comprueban: valen lo mismo que el enunciado.

Marcas en el texto (las convierte a color quien pinta la ficha o la web):
  \x01 ... \x02  parte que se calcula en esa línea
  \x03 ... \x04  signo de una operación (entre dos números) que se marca
"""
import re
from dataclasses import dataclass, field

h = lambda s: "\x01" + s + "\x02"
b = lambda s: "\x03" + s + "\x04"


@dataclass(eq=False)
class Num:          # número sin paréntesis (solo el primero de la expresión puede ser negativo)
    n: int


@dataclass(eq=False)
class PNum:         # número entre paréntesis o corchetes con su signo a la vista: (-4), (+6), [-7]
    n: int
    br: str = "("


@dataclass(eq=False)
class Grp:          # paréntesis o corchete con operaciones dentro
    terms: list
    br: str = "("


@dataclass(eq=False)
class Term:         # op: None (primero), '+', '-'; en el primero, '-' es un menos delante: -(7 - 12)
    op: object
    node: object


CIERRA = {"(": ")", "[": "]"}


def valor_nodo(nodo):
    return valor(nodo.terms) if isinstance(nodo, Grp) else nodo.n


def valor(terms):
    return sum((-1 if t.op == "-" else 1) * valor_nodo(t.node) for t in terms)


# ── Leer una expresión escrita como "8 - [5 - (2 - 7)]" ─────────────────────────
def leer(texto):
    toks = re.findall(r"\d+|[-+()\[\]]", texto)
    terms, i = _nivel(toks, 0, None)
    assert i == len(toks), texto
    return terms


def _nivel(toks, i, cierre):
    terms = []
    while i < len(toks) and toks[i] != cierre:
        op = None
        if toks[i] in "+-":
            op, i = toks[i], i + 1
        t = toks[i]
        if t.isdigit():
            n, i = int(t), i + 1
            if not terms and op == "-":
                node, op = Num(-n), None
            else:
                node = Num(n)
        else:
            br, i = t, i + 1
            if toks[i] in "+-" and toks[i + 1].isdigit() and toks[i + 2] == CIERRA[br]:
                node = PNum(int(toks[i] + toks[i + 1]), br)
                i += 3
            else:
                dentro, i = _nivel(toks, i, CIERRA[br])
                node, i = Grp(dentro, br), i + 1
        if not terms and op == "+":
            op = None
        terms.append(Term(op, node))
    return terms, i


# ── Escribir la expresión con las marcas de la línea ─────────────────────────────
def escribir(terms, hl=(), signos=(), tramo=None):
    """hl: nodos que se calculan; signos: términos cuyos signos se marcan (quitar paréntesis);
    tramo: (lista, i, j) términos seguidos que se calculan juntos."""
    trozos = []
    for k, t in enumerate(terms):
        marca = t in signos
        if k == 0:
            op = (h("-") if marca else "-") if t.op == "-" else ""
        else:
            op = " " + (b(t.op) if marca else t.op) + " "
        nodo = _nodo(t.node, hl, signos, tramo, marca)
        if t.node in hl:
            nodo = h(nodo)
        trozos.append([op, nodo])
    if tramo and tramo[0] is terms:
        # marca desde el término i hasta el j, con los signos que los unen dentro
        _, i, j = tramo
        texto = ""
        for k, (op, nodo) in enumerate(trozos):
            if k == i:
                texto += ("\x01" + op + nodo) if k == 0 else (op + "\x01" + nodo)
            else:
                texto += op + nodo
            if k == j:
                texto += "\x02"
        return texto
    return "".join(op + nodo for op, nodo in trozos)


def _nodo(nodo, hl, signos, tramo, marca):
    if isinstance(nodo, Num):
        return str(nodo.n)
    if isinstance(nodo, PNum):
        s = "+" if nodo.n > 0 else "-"
        return nodo.br + (h(s) if marca else s) + str(abs(nodo.n)) + CIERRA[nodo.br]
    return nodo.br + escribir(nodo.terms, hl, signos, tramo) + CIERRA[nodo.br]


# ── Notas ───────────────────────────────────────────────────────────────────────
def nota_dos(a, c):
    """Nota de una suma o resta de dos números ya sin paréntesis: a y c con su signo."""
    assert a + c != 0 and a != 0 and c != 0, (a, c)
    if (a > 0) == (c > 0):
        return "mismo signo: sumamos"
    return f"restamos y signo del {max(abs(a), abs(c))}"


def nota_signos(reglas):
    if len(reglas) > 2:
        return "quitamos paréntesis"
    return "$" + r"\ \ \text{y}\ \ ".join(f"{a}({b}) = {c}" for a, b, c in reglas)


# ── Resolver paso a paso ────────────────────────────────────────────────────────
def _grupos(terms, prof=0, padre=None):
    """(grupo, profundidad, lista_que_lo_contiene, término) de todos los grupos."""
    for t in terms:
        if isinstance(t.node, Grp):
            yield t.node, prof, terms, t
            yield from _grupos(t.node.terms, prof + 1, t.node)


def _hoja(g):
    # solo números sueltos: si dentro queda un (-5), antes hay que quitar ese paréntesis
    return len(g.terms) >= 2 and all(isinstance(t.node, Num) for t in g.terms)


def _sustituir(term, v, br):
    """El grupo de 'term' pasa a valer v: si es negativo se queda entre paréntesis."""
    assert v != 0, "un paréntesis no puede dar 0"
    term.node = PNum(v, br) if v < 0 else Num(v)


def resolver(terms, agrupar=False):
    """Devuelve (líneas, resultado). Cada línea: (texto con marcas, nota)."""
    v0 = valor(terms)
    lineas = []
    agrupado = None          # notas para el paso siguiente a «juntar positivos y negativos»
    izq_der = False          # la nota «de izquierda a derecha» solo la primera vez

    def anota(texto, nota):
        lineas.append((texto, nota))

    while True:
        # 1. Paréntesis interiores con operación (todos a la vez)
        hojas = [(g, p, t) for g, p, _, t in _grupos(terms) if _hoja(g)]
        if hojas:
            if agrupado:
                nota = agrupado
                agrupado = None
            elif len(hojas) > 1:
                nota = "dentro de cada paréntesis"
            elif hojas[0][0].br == "[":
                nota = "corchete"
            else:
                nota = "paréntesis de dentro" if hojas[0][1] > 0 else "paréntesis primero"
            if nota == "sumamos cada grupo":      # (6 + 20) - (15 + 4): se marca todo junto
                anota(escribir(terms, tramo=(terms, 0, 1)), nota)
            else:
                anota(escribir(terms, hl={g for g, _, _ in hojas}), nota)
            for g, _, t in hojas:
                _sustituir(t, valor(g.terms), g.br)
            continue

        # 2. Nivel donde se trabaja: el grupo más interior que aún tiene operación
        abiertos = [(g, p, t) for g, p, _, t in _grupos(terms) if len(g.terms) >= 2]
        nivel, gterm = (max(abiertos, key=lambda x: x[1])[0], max(abiertos, key=lambda x: x[1])[2]) \
            if abiertos else (None, None)
        lista = nivel.terms if nivel else terms

        # 3. Quitar paréntesis con la regla de los signos (solo se marcan los signos)
        pares = [t for k, t in enumerate(lista) if isinstance(t.node, PNum) and (k > 0 or t.op == "-")]
        if pares:
            reglas = []
            for t in pares:
                fuera = t.op or "+"
                dentro = "+" if t.node.n > 0 else "-"
                sale = "+" if (fuera == dentro) else "-"
                if (fuera, dentro, sale) not in reglas:
                    reglas.append((fuera, dentro, sale))
            anota(escribir(terms, signos=set(pares)), nota_signos(reglas))
            for k, t in enumerate(lista):
                if t in pares:
                    s = (-1 if t.op == "-" else 1) * (1 if t.node.n > 0 else -1)
                    if k == 0:
                        t.op, t.node = None, Num(s * abs(t.node.n))
                    else:
                        t.op, t.node = ("+" if s > 0 else "-"), Num(abs(t.node.n))
                elif k == 0 and isinstance(t.node, PNum):
                    t.node = Num(t.node.n)      # el primero sin signo delante: se quita sin más
            continue

        # 4. Un corchete (o paréntesis) que ya solo tiene números: se calcula entero
        if nivel is not None:
            anota(escribir(terms, hl={nivel}), "corchete" if nivel.br == "[" else "paréntesis")
            _sustituir(gterm, valor(nivel.terms), nivel.br)
            continue

        # 5. Nivel principal, sin paréntesis
        if len(terms) == 1:
            break
        signo = lambda t: (-1 if t.op == "-" else 1) * valor_nodo(t.node)
        if agrupar and len(terms) >= 3:
            pos = [signo(t) for t in terms if signo(t) > 0]
            neg = [-signo(t) for t in terms if signo(t) < 0]
            if pos and neg and (len(pos) > 1 or len(neg) > 1):
                if len(pos) > 1 and len(neg) > 1:
                    n1, n2 = "juntamos positivos y negativos", "sumamos cada grupo"
                elif len(neg) > 1:
                    n1, n2 = "juntamos negativos", "sumamos los negativos"
                else:
                    n1, n2 = "juntamos positivos", "sumamos los positivos"
                anota(escribir(terms, tramo=(terms, 0, len(terms) - 1)), n1)
                g = lambda xs: Grp([Term(None if k == 0 else "+", Num(x)) for k, x in enumerate(xs)]) \
                    if len(xs) > 1 else Num(xs[0])
                terms[:] = [Term(None, g(pos)), Term("-", g(neg))]
                agrupado = n2
                agrupar = False
                continue
        a, c = signo(terms[0]), signo(terms[1])
        if len(terms) >= 3 and not izq_der:
            nota = "de izquierda a derecha"
        else:
            nota = nota_dos(a, c)
        izq_der = True
        anota(escribir(terms, tramo=(terms, 0, 1)), nota)
        terms[:] = [Term(None, Num(a + c))] + terms[2:]

    for texto, _ in lineas:
        assert valor(leer(re.sub("[\x01-\x04]", "", texto))) == v0, texto
    assert valor(terms) == v0
    return lineas, v0


# ── Pasar a LaTeX (lo usan la ficha y el banco de la web) ───────────────────────
COLORES = ("mpnBlue", "mpnGreen", "mpnAmberText", "mpnRed")   # un color por paso, en este orden


def a_latex(texto, paso):
    """Línea con marcas -> LaTeX con el color del paso. Corchetes con bigl/bigr."""
    c = COLORES[paso % len(COLORES)]
    t = (texto.replace("\x01", r"\textcolor{" + c + "}{").replace("\x02", "}")
              .replace("\x03", r"\mathbin{\textcolor{" + c + "}{").replace("\x04", "}}"))
    return t.replace("[", r"\bigl[").replace("]", r"\bigr]")


def nota_latex(nota):
    """Las notas que empiezan por $ son reglas de signos (modo matemático); el resto, texto."""
    return nota[1:] if nota.startswith("$") else r"\text{" + nota + "}"


def enunciado_latex(texto):
    return texto.replace("[", r"\bigl[").replace("]", r"\bigr]")
