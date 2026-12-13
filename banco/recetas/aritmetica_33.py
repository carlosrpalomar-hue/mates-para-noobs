"""Ejercicios de la ficha aritmetica-33 · Notación científica (2º/3º ESO). Ficha Nº 127.

Una sola ficha para 2º y 3º (decisión del usuario, 13-12-2026, como la Nº 126).
- Nivel 1 · nc / num: pasar a notación científica (la coma salta n lugares) y al revés.
- Nivel 2 · prod: productos y cocientes: números con números y potencias con potencias; después se ajusta
  el número para que quede entre 1 y 10.
- Nivel 3 · suma / comb / prob: sumas y restas (todo con la misma potencia de 10), una combinada y un problema.
Las soluciones van en cadena vertical, como las combinadas de Aritmética: cada paso en su color con una nota.
"""
from fractions import Fraction as F

from recetas.proporcionalidad_directa import col, nota

MOTOR = None

FICHA = {
    "id": "aritmetica-33",
    "titulo": "Notación científica",
    "curso": "2º/3º ESO",
    "bloque": "Aritmética y Números",
    "instruccion": "Escribe en notación científica",
}

AZUL, VERDE, ROJO, GRIS, AMBAR = "mpnBlue", "mpnGreen", "mpnRed", "mpnMuted", "mpnAmberText"
PASOS = [AZUL, VERDE, AMBAR, ROJO]


def E(tipo, **datos):
    return {"tipo": tipo, **datos, "enunciado": f"{tipo} " + " ".join(f"{k}={v}" for k, v in sorted(datos.items()))}


# ---------------------------------------------------------------------------
# Números
# ---------------------------------------------------------------------------
def dec(x):
    """Decimal exacto con coma y punto de millar: 45.000.000 · 0,000072 · 4,5."""
    x = F(x)
    neg = x < 0
    x = abs(x)
    ent, fr_ = divmod(x, 1)
    s = f"{int(ent):,}".replace(",", "\\,")
    if fr_:
        cif = ""
        while fr_:
            fr_ *= 10
            c, fr_ = divmod(fr_, 1)
            cif += str(int(c))
            assert len(cif) < 15
        s += "{,}" + cif
    return ("-" if neg else "") + s


def nc(x):
    """(m, e) con 1 <= m < 10 y x = m · 10^e."""
    x = F(x)
    assert x > 0
    e = 0
    while x >= 10:
        x /= 10
        e += 1
    while x < 1:
        x *= 10
        e -= 1
    return x, e


def p10(e):
    return f"10^{{{e}}}"


def t(m, e):
    return f"{dec(m)} \\cdot {p10(e)}"


def exp_suma(es, signos):
    """5 + 4 · 8 + (-3) - 2."""
    out = str(es[0])
    for e, s in zip(es[1:], signos):
        out += f" {s} " + (f"({e})" if e < 0 else str(e))
    return out


def arr(filas, sep=r" \\[4pt] "):
    return r"{\renewcommand{\arraystretch}{1.3}$\begin{array}[t]{@{}l@{\quad}l@{}}" + sep.join(filas) + r"\end{array}$}"


def ajuste(c, E_, color):
    """Fila que pasa c · 10^E a notación científica (o None si ya lo está) y el resultado (m, e)."""
    m, k = nc(c)
    if k == 0:
        return None, (m, E_)
    pot = "10" if k == 1 else f"10^{{{k}}}"
    return f"= {t(m, E_ + k)} & {nota(color, 'ajustamos: ')}{{\\scriptstyle\\color{{{color}}}{dec(c)} = {dec(m)} \\cdot {pot}}}", (m, E_ + k)


# ---------------------------------------------------------------------------
# Ejercicios de la ficha
# ---------------------------------------------------------------------------
EJERCICIOS = {
    # Nivel 1: pasar a notación científica y al revés
    1: E("nc", x=45000000),
    2: E("nc", x=380000),
    3: E("nc", x=F(6, 10000)),
    4: E("nc", x=F(72, 1000000)),
    5: E("num", m=F(205, 100), e=6),
    6: E("num", m=F(34, 10), e=-5),
    # Nivel 2: productos y cocientes
    7: E("prod", fs=((3, 5), (2, 4)), ops=("·",)),
    8: E("prod", fs=((8, 9), (2, 3)), ops=(":",)),
    9: E("prod", fs=((5, 6), (6, -2)), ops=("·",)),
    10: E("prod", fs=((F(12, 10), -4), (4, 3)), ops=(":",)),
    11: E("prod", fs=((F(25, 10), -3), (F(4, 1), -5)), ops=("·",)),
    12: E("prod", fs=((6, 8), (4, -3), (8, 2)), ops=("·", ":")),
    # Nivel 3: sumas y restas, combinada y problema
    13: E("suma", ts=((3, 5), (2, 4)), sg=("+",)),
    14: E("suma", ts=((F(52, 10), 6), (4, 5)), sg=("-",)),
    15: E("suma", ts=((7, -3), (5, -4)), sg=("+",)),
    16: E("suma", ts=((F(25, 10), 8), (3, 7), (8, 6)), sg=("+", "-")),
    17: E("comb", ts=((6, 4), (2, 4)), f=(3, -2)),
    18: E("luz", v=(3, 5), s=(F(315, 100), 7)),
}


def resolver(e):
    tp = e["tipo"]
    if tp == "nc":
        x = F(e["x"])
        m, k = nc(x)
        en_ = f"${dec(x)}$"
        if k > 0:
            expl = f"La coma salta {col(AZUL, str(k))} lugares a la izquierda: exponente {col(AZUL, f'${k}$')}."
        else:
            expl = f"La coma salta {col(ROJO, str(-k))} lugares a la derecha: exponente {col(ROJO, f'${k}$')}."
        return en_, (f"Dejamos una cifra delante de la coma: ${dec(m)}$.\\par\\nobreak {expl}\\par\\nobreak"
                     f"${dec(x)} = \\res{{{t(m, k)}}}$"), f"$\\res{{{t(m, k)}}}$"
    if tp == "num":
        m, k = F(e["m"]), e["e"]
        x = m * F(10) ** k
        en_ = f"A número: ${t(m, k)}$"
        if k > 0:
            expl = f"Exponente {col(AZUL, f'${k}$')}: la coma salta {k} lugares a la derecha (número grande)."
        else:
            expl = f"Exponente {col(ROJO, f'${k}$')}: la coma salta {-k} lugares a la izquierda (número pequeño)."
        return en_, f"{expl}\\par\\nobreak${t(m, k)} = \\res{{{dec(x)}}}$", f"$\\res{{{dec(x)}}}$"
    if tp == "prod":
        fs, ops = [(F(a), b) for a, b in e["fs"]], e["ops"]
        par = [f"({t(a, b)})" for a, b in fs]
        en_ = "$" + par[0] + "".join(f" {'\\cdot' if o == '·' else ':'} {q}" for o, q in zip(ops, par[1:])) + "$"
        nums = dec(fs[0][0]) + "".join(f" {'\\cdot' if o == '·' else ':'} {dec(a)}" for o, (a, _) in zip(ops, fs[1:]))
        exps = exp_suma([b for _, b in fs], ["+" if o == "·" else "-" for o in ops])
        c = fs[0][0]
        E_ = fs[0][1]
        for o, (a, b) in zip(ops, fs[1:]):
            c, E_ = (c * a, E_ + b) if o == "·" else (c / a, E_ - b)
        filas = [f"= ({col(AZUL, nums)}) \\cdot 10^{{{col(VERDE, exps)}}} & {nota(AZUL, 'los números')}\\ "
                 f"{nota(VERDE, 'las potencias')}",
                 f"= {dec(c)} \\cdot {p10(E_)} & {nota(VERDE, 'al multiplicar se suman los exponentes' if ops == ('·',) else ('al dividir se restan' if ops == (':',) else 'se suman y se restan'))}"]
        fila, (m, k) = ajuste(c, E_, AMBAR)
        if fila:
            filas.append(fila)
        filas[-1] = filas[-1].replace(f"= {t(m, k)}", f"= \\res{{{t(m, k)}}}", 1)
        return en_, arr(filas), f"$\\res{{{t(m, k)}}}$"
    if tp == "suma":
        ts, sg = [(F(a), b) for a, b in e["ts"]], e["sg"]
        en_ = "$" + t(*ts[0]) + "".join(f" {s} {t(a, b)}" for s, (a, b) in zip(sg, ts[1:])) + "$"
        emin = min(b for _, b in ts)
        nuevos = [(a * F(10) ** (b - emin), emin) for a, b in ts]
        c = nuevos[0][0]
        for s, (a, _) in zip(sg, nuevos[1:]):
            c = c + a if s == "+" else c - a
        f1 = "= " + col(AZUL, t(*nuevos[0])) + "".join(f" {s} {col(AZUL, t(a, b))}" for s, (a, b) in zip(sg, nuevos[1:]))
        f2 = f"= ({dec(nuevos[0][0])}" + "".join(f" {s} {dec(a)}" for s, (a, _) in zip(sg, nuevos[1:])) + f") \\cdot {p10(emin)} = {dec(c)} \\cdot {p10(emin)}"
        filas = [f1 + f" & {nota(AZUL, 'todo con ')}{{\\scriptstyle\\color{{{AZUL}}}{p10(emin)}}}", f2 + f" & {nota(VERDE, 'sumamos los números')}"]
        fila, (m, k) = ajuste(c, emin, AMBAR)
        if fila:
            filas.append(fila)
        filas[-1] = filas[-1].replace(f"= {t(m, k)}", f"= \\res{{{t(m, k)}}}", 1) if fila else filas[-1].replace(f"= {dec(c)} \\cdot {p10(emin)} &", f"= \\res{{{t(m, k)}}} &")
        return en_, arr(filas), f"$\\res{{{t(m, k)}}}$"
    if tp == "comb":
        (a1, b1), (a2, b2) = [(F(a), b) for a, b in e["ts"]]
        fa, fb = F(e["f"][0]), e["f"][1]
        assert b1 == b2
        en_ = f"$({t(a1, b1)} + {t(a2, b2)}) \\cdot ({t(fa, fb)})$"
        s_ = a1 + a2
        c, E_ = s_ * fa, b1 + fb
        filas = [f"= {col(AZUL, t(s_, b1))} \\cdot {t(fa, fb)} & {nota(AZUL, 'paréntesis: se suman los números')}",
                 f"= ({col(VERDE, dec(s_) + ' \\cdot ' + dec(fa))}) \\cdot 10^{{{col(VERDE, exp_suma([b1, fb], ['+']))}}} = {dec(c)} \\cdot {p10(E_)}"
                 f" & {nota(VERDE, 'multiplicamos')}"]
        fila, (m, k) = ajuste(c, E_, AMBAR)
        if fila:
            filas.append(fila)
        filas[-1] = filas[-1].replace(f"= {t(m, k)}", f"= \\res{{{t(m, k)}}}", 1)
        return en_, arr(filas), f"$\\res{{{t(m, k)}}}$"
    if tp == "luz":
        (va, vb), (sa, sb) = [(F(a), b) for a, b in (e["v"], e["s"])]
        en_ = (f"La luz recorre ${t(va, vb)}$~km cada segundo y un año tiene unos ${t(sa, sb)}$ segundos. "
               "¿Cuántos kilómetros recorre la luz en un año? (Esa distancia es un año luz.)")
        c, E_ = va * sa, vb + sb
        filas = [
                 f"= ({col(AZUL, dec(va) + ' \\cdot ' + dec(sa))}) \\cdot 10^{{{col(VERDE, exp_suma([vb, sb], ['+']))}}} & "
                 f"{nota(AZUL, 'los números')}\\ {nota(VERDE, 'las potencias')}",
                 f"= {dec(c)} \\cdot {p10(E_)}\\ \\text{{km}}"]
        fila, (m, k) = ajuste(c, E_, AMBAR)
        if fila:
            filas.append(fila + "\\ \\text{km}")
        filas[-1] = filas[-1].replace(f"= {t(m, k)}", f"= \\res{{{t(m, k)}}}", 1)
        return en_, ("Distancia = lo de cada segundo $\\cdot$ segundos:\\par\\nobreak" + arr(filas)), f"$\\res{{{t(m, k)}}}$~km"
    raise ValueError(tp)


def solucion(e):
    return resolver(e)


# ---------------------------------------------------------------------------
# Recetas para el generador de exámenes
# ---------------------------------------------------------------------------
MANT = [F(n, 10) for n in range(11, 100) if n % 10] + [F(n) for n in range(1, 10)]


def nivel1(r):
    if r.random() < 0.65:
        m = r.choice(MANT + [F(n, 100) for n in (125, 205, 375, 408, 715)])
        k = r.choice([3, 4, 5, 6, 7, 8, 9, -2, -3, -4, -5, -6, -7])
        return E("nc", x=m * F(10) ** k)
    return E("num", m=r.choice(MANT), e=r.choice([3, 4, 5, 6, -2, -3, -4, -5]))


def nivel2(r):
    n = 3 if r.random() < 0.2 else 2
    fs, ops = [], []
    for i in range(n):
        fs.append((r.choice([F(x) for x in range(1, 10)] + [F(12, 10), F(25, 10), F(15, 10), F(45, 10)]), r.randint(-6, 9)))
        if i:
            ops.append(r.choice(["·", "·", ":"]))
    return E("prod", fs=tuple(fs), ops=tuple(ops))


def nivel3(r):
    tp = r.choice(["suma", "suma", "suma", "comb", "luz"])
    if tp == "suma":
        n = 3 if r.random() < 0.25 else 2
        b = r.randint(-6, 8)
        ts = [(r.choice(MANT[:40] + [F(x) for x in range(1, 10)]), b - (0 if i == 0 else r.randint(0, 2))) for i in range(n)]
        return E("suma", ts=tuple(ts), sg=tuple(r.choice("+-") for _ in range(n - 1)))
    if tp == "comb":
        b = r.randint(-3, 7)
        return E("comb", ts=((F(r.randint(1, 6)), b), (F(r.randint(1, 3)), b)), f=(F(r.randint(2, 9)), r.randint(-5, 5)))
    return E("luz", v=(3, 5), s=(r.choice([F(315, 100), F(36, 10), F(864, 100), F(6048, 1000)]), r.choice([4, 5, 6, 7])))


RECETAS = [
    {"id": "pasar-notacion-cientifica", "nivel": 1, "ejemplos": [1, 2, 3, 4, 5, 6],
     "descripcion": "Pasa números a notación científica y de notación científica a número", "crear": nivel1},
    {"id": "producto-cociente-nc", "nivel": 2, "ejemplos": [7, 8, 9, 10, 11, 12],
     "descripcion": "Productos y cocientes en notación científica", "crear": nivel2},
    {"id": "suma-resta-nc", "nivel": 3, "ejemplos": [13, 14, 15, 16, 17, 18],
     "descripcion": "Sumas y restas en notación científica, una combinada y el año luz", "crear": nivel3},
]


def valido(receta, item, lineas=None, resultado=None):
    try:
        e, sol, res = solucion(item)
        tp = item["tipo"]
        if tp == "suma":
            ts, sg = item["ts"], item["sg"]
            emin = min(b for _, b in ts)
            c = F(ts[0][0]) * F(10) ** (ts[0][1] - emin)
            for s, (a, b) in zip(sg, ts[1:]):
                c = c + F(a) * F(10) ** (b - emin) if s == "+" else c - F(a) * F(10) ** (b - emin)
            if c <= 0:
                return False
        if len(res) > 60:
            return False
    except (AssertionError, ValueError, KeyError, ZeroDivisionError):
        return False
    return True


def ejercicio(receta, item):
    if not valido(receta, item):
        return None
    e, sol, res = solucion(item)
    return {"enunciado": e, "solucion": sol, "resumen": res}


FICHA_APROBADA = EJERCICIOS
