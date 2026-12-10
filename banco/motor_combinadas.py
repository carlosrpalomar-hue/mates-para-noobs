"""Motor de pasos para operaciones combinadas con números enteros (+, -, ·, :, paréntesis y corchetes).

Normas de las fichas de Mates para Noobs:
  1. Primero lo de dentro de los paréntesis más interiores. Si hay dos a la vez, cada uno en su color.
  2. Después, multiplicaciones y divisiones, de izquierda a derecha (dos a la vez, cada una en su color).
  3. Después se quitan los paréntesis con la regla de los signos, marcando solo los signos.
  4. Por último, sumas y restas de izquierda a derecha.
  Un resultado negativo que aún hay que operar se deja entre paréntesis: 5 - (-6).
Cada línea reescribe la expresión entera y se comprueba que vale lo mismo que el enunciado.

Marcas: \x01..\x02 lo que se calcula (color del paso), \x05..\x06 lo segundo que se calcula
a la vez (color siguiente), \x03..\x04 un signo de operación que se marca.
"""
import re
from dataclasses import dataclass
from fractions import Fraction

M1, M2 = ("\x01", "\x02"), ("\x05", "\x06")
CIERRA = {"(": ")", "[": "]"}


@dataclass(eq=False)
class N:            # número; par=True si va entre paréntesis con su signo
    n: int
    par: bool = False


@dataclass(eq=False)
class G:            # paréntesis o corchete con operaciones dentro; e = expresión
    e: list
    br: str = "("


@dataclass(eq=False)
class T:            # término de una suma: op None (primero), '+', '-'; c = cadena [[mop, factor], ...]
    op: object
    c: list


# ── Leer ──
def leer(texto):
    toks = re.findall(r"\d+|[-+()\[\]·:*]", texto.replace("*", "·"))
    e, i = _expr(toks, 0, None)
    assert i == len(toks), texto
    return e


def _expr(toks, i, cierre):
    terms = []
    while i < len(toks) and toks[i] != cierre:
        op = None
        if toks[i] in "+-" and not (not terms and toks[i] == "-" and toks[i + 1].isdigit()):
            op, i = toks[i], i + 1
        cadena, mop = [], None
        while True:
            f, i = _factor(toks, i)
            cadena.append([mop, f])
            if i < len(toks) and toks[i] in "·:":
                mop, i = toks[i], i + 1
            else:
                break
        if not terms and op == "+":
            op = None
        terms.append(T(op, cadena))
    return terms, i


def _factor(toks, i):
    t = toks[i]
    if t.isdigit():
        return N(int(t)), i + 1
    if t == "-" and toks[i + 1].isdigit():             # -8 al principio, sin paréntesis
        return N(-int(toks[i + 1])), i + 2
    if toks[i + 1] in "+-" and toks[i + 2].isdigit() and toks[i + 3] == CIERRA[t]:
        return N(int(toks[i + 1] + toks[i + 2]), True), i + 4
    e, i = _expr(toks, i + 1, CIERRA[t])
    return G(e, t), i + 1


# ── Valor ──
def v_factor(f):
    return valor(f.e) if isinstance(f, G) else Fraction(f.n)


def v_cadena(c):
    acc = None
    for mop, f in c:
        v = v_factor(f)
        if mop is None:
            acc = v
        elif mop == "·":
            acc *= v
        else:
            assert v != 0 and (acc / v).denominator == 1, "división no exacta"
            acc /= v
    return acc


def valor(e):
    return sum((-1 if t.op == "-" else 1) * v_cadena(t.c) for t in e)


def n_ops(e):
    return (len(e) - 1) + sum(len(t.c) - 1 + sum(n_ops(f.e) for _, f in t.c if isinstance(f, G)) for t in e)


# ── Escribir ──
def escribir(e, marcas=None, signos=()):
    """marcas: {id(objeto): (abre, cierra)}; objeto = G (entero), cadena (sus dos primeros factores)
    o expresión (sus dos primeros términos). signos: términos cuyos signos se marcan."""
    marcas = marcas or {}
    trozos = []
    for k, t in enumerate(e):
        marca_s = t in signos
        if k == 0:
            op = ("\x01-\x02" if marca_s else "-") if t.op == "-" else ""
        else:
            op = " " + (("\x03" + t.op + "\x04") if marca_s else t.op) + " "
        trozos.append((op, _cadena(t.c, marcas, signos, marca_s)))
    if id(e) in marcas:
        a, z = marcas[id(e)]
        (op0, s0), (op1, s1) = trozos[0], trozos[1]
        trozos[0] = (a + op0, s0)
        trozos[1] = (op1, s1 + z)
    return "".join(op + s for op, s in trozos)


def _cadena(c, marcas, signos, marca_s):
    partes = []
    for k, (mop, f) in enumerate(c):
        if isinstance(f, G):
            s = f.br + escribir(f.e, marcas, signos) + CIERRA[f.br]
            if id(f) in marcas:
                s = marcas[id(f)][0] + s + marcas[id(f)][1]
        elif f.par:
            signo = "+" if f.n > 0 else "-"
            s = "(" + (("\x01" + signo + "\x02") if marca_s else signo) + str(abs(f.n)) + ")"
        else:
            s = str(f.n)
        partes.append(("" if mop is None else f" {mop} ") + s)
    if id(c) in marcas:
        a, z = marcas[id(c)]
        partes[0] = a + partes[0]
        partes[1] = partes[1] + z
    return "".join(partes)


# ── Notas (LaTeX; empiezan por $) ──
sg = lambda x: "+" if x > 0 else "-"


def regla(a, mop, c):
    r = Fraction(a) * c if mop == "·" else Fraction(a) / c
    return f"({sg(a)})\\,{'\\cdot' if mop == '·' else '{:}'}\\,({sg(c)})\\ =\\ ({sg(r)})"


def nota_suma(a, c):
    assert a != 0 and c != 0 and a + c != 0, (a, c)
    if (a > 0) == (c > 0):
        return r"\text{mismo signo: sumamos}"
    return r"\text{restamos y signo del " + str(max(abs(a), abs(c))) + "}"


def nota_signos(reglas):
    if len(reglas) > 2:
        return r"\text{quitamos paréntesis}"
    return r"\ \ \text{y}\ \ ".join(f"{a}({b})\\ =\\ {c}" for a, b, c in reglas)


# ── Un paso dentro de una expresión (sin grupos con operaciones dentro) ──
def _paso_nivel(e, izq):
    """Devuelve ('calc', [(objeto, nota, aplicar)]) o ('signos', términos, nota, aplicar) o None.
    izq: dict compartido para poner «de izquierda a derecha» solo la primera vez."""
    # 1. Multiplicaciones y divisiones (hasta dos cadenas a la vez)
    cadenas = [t for t in e if len(t.c) >= 2]
    if cadenas:
        hay_sumas = len(e) > 1
        calc = []
        for t in cadenas[:2]:
            (_, a), (mop, c) = t.c[0], t.c[1]
            r = v_factor(a) * v_factor(c) if mop == "·" else v_factor(a) / v_factor(c)
            assert r.denominator == 1, "división no exacta"
            r = int(r)
            assert r != 0, "un paso no puede dar 0"
            nota = regla(int(v_factor(a)), mop, int(v_factor(c)))

            def aplicar(t=t, r=r):
                queda = len(t.c) > 2 or len(e) > 1
                t.c[:2] = [[None, N(r, par=r < 0 and queda)]]
            calc.append((t.c, nota, aplicar))
        if len(calc) == 1 and len(cadenas[0].c) >= 3 and not hay_sumas and not izq.get("md"):
            calc[0] = (calc[0][0], r"\text{de izquierda a derecha:}\ \ " + calc[0][1], calc[0][2])
            izq["md"] = True
        return ("calc", calc)

    # 2. Quitar paréntesis con la regla de los signos
    pares = [t for k, t in enumerate(e) if isinstance(t.c[0][1], N) and t.c[0][1].par and (k > 0 or t.op == "-")]
    if pares:
        reglas = []
        for t in pares:
            r = ((t.op or "+"), sg(t.c[0][1].n), "+" if (t.op or "+") == sg(t.c[0][1].n) else "-")
            if r not in reglas:
                reglas.append(r)

        def aplicar():
            for k, t in enumerate(e):
                f = t.c[0][1]
                if t in pares:
                    s = (-1 if t.op == "-" else 1) * (1 if f.n > 0 else -1)
                    if k == 0:
                        t.op, t.c[0][1] = None, N(s * abs(f.n))
                    else:
                        t.op, t.c[0][1] = ("+" if s > 0 else "-"), N(abs(f.n))
                elif k == 0 and isinstance(f, N) and f.par:
                    t.c[0][1] = N(f.n)
        return ("signos", pares, nota_signos(reglas), aplicar)

    # 3. Sumas y restas, de izquierda a derecha
    if len(e) >= 2:
        signo = lambda t: (-1 if t.op == "-" else 1) * int(v_factor(t.c[0][1]))
        a, c = signo(e[0]), signo(e[1])
        nota = nota_suma(a, c)
        if len(e) >= 3 and not izq.get("suma"):
            nota = r"\text{de izquierda a derecha}"
            izq["suma"] = True

        def aplicar():
            e[:2] = [T(None, [[None, N(a + c)]])]
        return ("calc", [(e, nota, aplicar)])
    return None


def sin_prefijo(nota):
    """Quita «multiplicamos primero:» o similar: con dos notas juntas no cabe."""
    return re.sub(r"^\\text\{[^}]*:\}\\ \\ ", "", nota)


def _grupos(e, prof=0):
    for t in e:
        for _, f in t.c:
            if isinstance(f, G):
                yield f, prof, t
                yield from _grupos(f.e, prof + 1)


def _reemplazar_grupo(raiz, g, v, queda):
    for t in _todos_terminos(raiz):
        for par in t.c:
            if par[1] is g:
                par[1] = N(v, par=v < 0)
                return
    raise AssertionError("grupo no encontrado")


def _todos_terminos(e):
    for t in e:
        yield t
        for _, f in t.c:
            if isinstance(f, G):
                yield from _todos_terminos(f.e)


def resolver(e):
    """Devuelve (líneas, resultado). Cada línea: (texto con marcas, nota LaTeX con $ delante)."""
    v0 = valor(e)
    lineas = []
    izq = {}
    while True:
        abiertos = [(g, p) for g, p, _ in _grupos(e) if n_ops(g.e) > 0]
        if abiertos:
            pmax = max(p for _, p in abiertos)
            hondos = [g for g, p in abiertos if p == pmax]
            pasos = []
            for g in hondos:
                # [5 - (-3)]: antes de calcularlo hay que quitar el paréntesis de dentro
                con_signos = any(isinstance(t.c[0][1], N) and t.c[0][1].par and (k > 0 or t.op == "-")
                                 for k, t in enumerate(g.e) if len(t.c) == 1)
                if n_ops(g.e) == 1 and not con_signos:
                    v = valor(g.e)
                    assert v.denominator == 1 and v != 0, "paréntesis no entero o 0"
                    # una sola operación: el paréntesis entero de una vez
                    sub = _paso_nivel(g.e, {"prim": True, "suma": True, "md": True})
                    nota = sub[1][0][1] if sub[0] == "calc" else sub[2]
                    pasos.append(("grupo", g, nota, int(v)))
                else:
                    pasos.append(("dentro", g, _paso_nivel(g.e, izq), None))
            # dos a la vez solo si los dos son cálculos sencillos de un solo trozo
            if len(pasos) > 1 and all(p[0] == "grupo" or (p[2][0] == "calc" and len(p[2][1]) == 1) for p in pasos[:2]):
                pasos = pasos[:2]
            else:
                pasos = pasos[:1]
            marcas, notas, aplicar, signos = {}, [], [], ()
            for k, (tipo, g, x, v) in enumerate(pasos):
                m = (M1, M2)[k]
                if tipo == "grupo":
                    marcas[id(g)] = m
                    notas.append(x)
                    aplicar.append(lambda g=g, v=v: _reemplazar_grupo(e, g, v, True))
                elif x[0] == "calc":
                    for j, (obj, nota, ap) in enumerate(x[1]):
                        marcas[id(obj)] = (M1, M2)[k + j]
                        notas.append(nota)
                        aplicar.append(ap)
                else:
                    signos = x[1]
                    notas.append(x[2])
                    aplicar.append(x[3])
            if len(notas) == 2 and any(r"\text" in sin_prefijo(n) for n in notas):
                # alguna es una suma o resta: las dos notas juntas no caben
                nota = r"\text{dentro de cada " + ("corchete" if all(p[1].br == "[" for p in pasos) else "paréntesis") + "}"
            elif len(notas) == 2:
                notas = [sin_prefijo(n) for n in notas]
                nota = r"\ \text{y}\ ".join(m[0] + n + m[1] for m, n in zip((M1, M2), notas))
            elif len(pasos) == 1 and pasos[0][0] == "grupo":
                nota = (r"\text{corchete:}\ \ " if pasos[0][1].br == "[" else r"\text{paréntesis:}\ \ ") + notas[0]
            else:
                nota = notas[0]
            lineas.append((escribir(e, marcas, signos), "$" + nota))
            for ap in aplicar:
                ap()
            continue

        paso = _paso_nivel(e, izq)
        if paso is None:
            break
        if paso[0] == "calc":
            marcas = {id(obj): (M1, M2)[j] for j, (obj, _, _) in enumerate(paso[1])}
            if len(paso[1]) == 2:
                nota = r"\ \text{y}\ ".join(m[0] + n + m[1] for m, (_, n, _) in zip((M1, M2), paso[1]))
            else:
                nota = paso[1][0][1]
            lineas.append((escribir(e, marcas), "$" + nota))
            for _, _, ap in paso[1]:
                ap()
        else:
            _, pares, nota, ap = paso
            lineas.append((escribir(e, signos=set(pares)), "$" + nota))
            ap()

    for texto, _ in lineas:
        assert valor(leer(re.sub("[\x01-\x06]", "", texto))) == v0, texto
    assert len(e) == 1 and len(e[0].c) == 1
    return lineas, int(v0)


# ── LaTeX ──
COLORES = ("mpnBlue", "mpnGreen", "mpnAmberText", "mpnRed")


def _colorea(texto, paso):
    c, c2 = COLORES[paso % len(COLORES)], COLORES[(paso + 1) % len(COLORES)]
    return (texto.replace("\x01", r"\textcolor{" + c + "}{").replace("\x02", "}")
                 .replace("\x05", r"\textcolor{" + c2 + "}{").replace("\x06", "}")
                 .replace("\x03", r"\mathbin{\textcolor{" + c + "}{").replace("\x04", "}}"))


def _ops(t):
    return t.replace("·", r"\cdot").replace(" : ", r" \mathbin{:} ").replace("[", r"\bigl[").replace("]", r"\bigr]")


def a_latex(texto, paso):
    return _ops(_colorea(texto, paso))


def pasos_con_color(lineas):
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
    for x in sys.argv[1:]:
        lineas, r = resolver(leer(x))
        print(x, "=", r)
        for t, n in lineas:
            print("   ", re.sub("[\x01\x02\x05\x06\x03\x04]", "|", t), "   ", re.sub(r"\\text\{([^}]*)\}", r"\1", n))
