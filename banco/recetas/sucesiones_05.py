"""Ejercicios de la ficha sucesiones-05 · Progresiones geométricas (3º ESO). Ficha Nº 138, sin vídeo.

Tema nuevo, pareja de las aritméticas (sucesiones-01 a 03):
Nivel 1: hallar la razón r y los tres términos siguientes.
Nivel 2: término general a_n = a_1 · r^(n−1), r desde dos términos, si un número es término y la suma de n términos.
Nivel 3: problemas (bacterias, coche que se devalúa, pelota que rebota, cadena de mensajes, ahorro, intercalar).
Las cadenas de casillas con flechas son las de sucesiones-01 (las flechas de multiplicar, en azul).
Cada ejercicio es una tupla (forma, datos...); `solucion` da el enunciado, el desarrollo y el resumen.
"""
from fractions import Fraction as F
from math import gcd

from recetas.sucesiones_01_2eso import cadena

def dec(x):
    """Decimal exacto con coma: 0,512 · 0,729 (r^n de un porcentaje)."""
    x = F(x)
    for k in range(0, 9):
        if (x * 10 ** k).denominator == 1:
            ent, frac = divmod(abs(int(x * 10 ** k)), 10 ** k)
            t = str(ent) + (("{,}" + f"{frac:0{k}d}") if k else "")
            return ("-" if x < 0 else "") + t
    raise ValueError(f"no es decimal exacto: {x}")


FICHA = {
    "id": "sucesiones-05",
    "titulo": "Progresiones geométricas",
    "curso": "3º ESO",
    "bloque": "Sucesiones y Progresiones",
    "instruccion": "Calcula",
}

P = r"\par\nobreak "


def q(x):
    """Número o fracción: 3 · −5 · \\dfrac{5}{2} · −\\dfrac{1}{3}."""
    x = F(x)
    if x.denominator == 1:
        n = int(x)
        return f"{n:,}".replace(",", "{.}") if abs(n) >= 10000 else str(n)
    s = "-" if x < 0 else ""
    return rf"{s}\dfrac{{{abs(x.numerator)}}}{{{x.denominator}}}"


def pq(x):
    """Entre paréntesis si es negativo o fracción (para potencias y productos)."""
    x = F(x)
    return rf"\left({q(x)}\right)" if x < 0 or x.denominator != 1 else q(x)


def R(x):
    return rf"\res{{{x}}}"


def lista(xs, dots=True):
    return r",\ ".join(q(x) for x in xs) + (r",\ \dots" if dots else "")


def term(a1, r):
    """Término general escrito: 5 · 2^{n−1}."""
    return rf"{q(a1) if a1 != 1 else ''}{r' \cdot ' if a1 != 1 else ''}{pq(r)}^{{\,n - 1}}"


def arr(lineas):
    cuerpo = lineas[0]
    for a, b in zip(lineas, lineas[1:]):
        cuerpo += (r" \\[7pt] " if r"\dfrac" in a + b else r" \\[3pt] ") + b
    return r"$\begin{array}{@{}l@{}}" + cuerpo + r"\end{array}$"


def cad(xs, r, etiquetas=True, extra=0):
    """Cadena de casillas con flechas «· r»; `extra` casillas con «?» al final."""
    nodos = [(f"a_{{{k + 1}}}" if etiquetas else "", q(x)) for k, x in enumerate(xs)] + [("", "?")] * extra
    arcos = [(k, k + 1, flecha(r), "x") for k in range(len(nodos) - 1)]
    return cadena(nodos, arcos)


def flecha(r):
    """Texto de la flecha «· r», con la fracción pequeña para que quepa encima de la cadena."""
    return rf"\cdot {pq(r)}".replace(r"\dfrac", r"\tfrac")


def comprueba(t):
    return rf"{{\footnotesize\color{{mpnGreen}}Comprobación: {t}}}"


# ── Nivel 1: la razón y los términos siguientes ─────────────────────────────
def sol_razon(xs):
    xs = [F(x) for x in xs]
    r = xs[1] / xs[0]
    assert all(b == a * r for a, b in zip(xs, xs[1:])), "no es geométrica"
    sig = [xs[-1] * r ** k for k in (1, 2, 3)]
    if r < 0:
        txt = "los signos se alternan porque $r$ es negativa"
    elif r < 1:
        txt = "con $0 < r < 1$ los términos se hacen más pequeños"
    else:
        txt = "con $r > 1$ los términos crecen"
    cuerpo = (rf"$r = {q(xs[1])} : {pq(xs[0])} = {R(q(r))}$" + P + r"\vspace{3pt}"
              + cad(xs, r, False, 1) + P + r"\vspace{2pt}"
              + rf"Siguientes: ${R(lista(sig, False))}$" + P
              + rf"{{\footnotesize\color{{mpnBlue}}{txt[0].upper() + txt[1:]}.}}")
    return rf"${lista(xs)}$", cuerpo, rf"$r = {R(q(r))}$; ${R(lista(sig, False))}$"


# ── Nivel 2: término general, razón desde dos términos, ¿es término?, suma ─
def sol_general(xs, k):
    xs = [F(x) for x in xs]
    a1, r = xs[0], xs[1] / xs[0]
    ak = a1 * r ** (k - 1)
    enun = rf"Halla $r$, el término general $a_n$ y $a_{{{k}}}$ de ${lista(xs)}$"
    lin = [rf"a_n = a_1 \cdot r^{{\,n - 1}} = {R(term(a1, r))}",
           rf"a_{{{k}}} = {q(a1)} \cdot {pq(r)}^{{{k - 1}}} = {q(a1)} \cdot {pq(r ** (k - 1))} = {R(q(ak))}"]
    cuerpo = (rf"$r = {q(xs[1])} : {pq(xs[0])} = {R(q(r))}$ y $a_1 = {q(a1)}$:" + P + r"\vspace{3pt}"
              + cad(xs, r) + P + r"\vspace{2pt}" + arr(lin) + P
              + comprueba(rf"$a_4 = {q(a1)} \cdot {pq(r)}^{{3}} = {q(a1 * r ** 3)}$, como en la lista."))
    return enun, cuerpo, rf"$r = {R(q(r))}$; $a_n = {R(term(a1, r))}$; $a_{{{k}}} = {R(q(ak))}$"


def raiz_entera(v, e):
    """Raíz e-ésima exacta de una fracción (o None). Con e par devuelve la positiva."""
    v = F(v)
    s = -1 if v < 0 else 1
    if s < 0 and e % 2 == 0:
        return None
    def r_int(n):
        b = round(abs(n) ** (1 / e))
        for c in (b - 1, b, b + 1):
            if c >= 0 and c ** e == abs(n):
                return c
        return None
    p, d_ = r_int(v.numerator), r_int(v.denominator)
    if p is None or d_ is None:
        return None
    return s * F(p, d_)


def sol_dos(i, ai, j, aj):
    """Razón desde dos términos a_i y a_j."""
    ai, aj = F(ai), F(aj)
    saltos = j - i
    rr = aj / ai
    r = raiz_entera(rr, saltos)
    assert r is not None and r ** saltos == rr
    a1 = ai / r ** (i - 1)
    enun = rf"En una progresión geométrica $a_{{{i}}} = {q(ai)}$ y $a_{{{j}}} = {q(aj)}$. Halla $r$, $a_1$ y $a_n$."
    nodos = [(f"a_{{{i}}}", q(ai))] + [(f"a_{{{i + t + 1}}}", "?") for t in range(saltos - 1)] + [(f"a_{{{j}}}", q(aj))]
    arcos = [(t, t + 1, r"\cdot r", "x") for t in range(saltos)]
    par_ = saltos % 2 == 0
    lin = [rf"{q(ai)} \cdot r^{{{saltos}}} = {q(aj)} \;\Rightarrow\; r^{{{saltos}}} = {q(aj)} : {pq(ai)} = {q(rr)}",
           rf"r = {'\\pm' if par_ else ''}\sqrt[{saltos}]{{{q(rr)}}} = {R(('\\pm' if par_ else '') + q(r))}"]
    if i == 2:
        lin.append(rf"a_1 = {q(ai)} : {pq(r)} = {R(q(a1))}")
    elif i > 2:
        lin.append(rf"a_1 = {q(ai)} : {pq(r)}^{{{i - 1}}} = {q(ai)} : {pq(r ** (i - 1))} = {R(q(a1))}")
    lin.append(rf"a_n = {R(term(a1, r))}")
    cuerpo = (rf"De $a_{{{i}}}$ a $a_{{{j}}}$ hay ${saltos}$ multiplicaciones por $r$:" + P + r"\vspace{3pt}"
              + cadena(nodos, arcos) + P + r"\vspace{2pt}" + arr(lin) + P
              + comprueba(rf"$a_{{{j}}} = {q(a1)} \cdot {pq(r)}^{{{j - 1}}} = {q(a1 * r ** (j - 1))}$"))
    return enun, cuerpo, rf"$r = {R(q(r))}$; $a_1 = {R(q(a1))}$; $a_n = {R(term(a1, r))}$"


def sol_pertenece(a1, r, si, no):
    """¿Son si y no términos de la progresión a1, a1·r, …? (r entero > 1)."""
    xs = [a1 * r ** t for t in range(3)]
    enun = rf"¿Son ${q(si)}$ y ${q(no)}$ términos de la progresión ${lista(xs)}$?"

    def prueba(v):
        cociente = F(v, a1)
        k, pot = 0, 1
        while pot < cociente:
            pot *= r
            k += 1
        if pot == cociente:
            return (rf"${term(a1, r)} = {q(v)} \;\Rightarrow\; {q(r)}^{{\,n - 1}} = {q(cociente)} = {q(r)}^{{{k}}}$" + P
                    + rf"\hspace*{{1em}}$n - 1 = {k} \;\Rightarrow\; n = {k + 1}$ $\to$ \textbf{{sí}}, es $a_{{{k + 1}}}$",
                    rf"\textbf{{sí}} ($a_{{{k + 1}}}$)")
        return (rf"${term(a1, r)} = {q(v)} \;\Rightarrow\; {q(r)}^{{\,n - 1}} = {q(cociente)}$" + P
                + rf"\hspace*{{1em}}${q(cociente)}$ no es potencia de ${q(r)}$ "
                + rf"(${q(r)}^{{{k - 1}}} = {q(r ** (k - 1))}$, ${q(r)}^{{{k}}} = {q(r ** k)}$) $\to$ \textbf{{no}}",
                r"\textbf{no}")
    l1, r1 = prueba(si)
    l2, r2 = prueba(no)
    cuerpo = (rf"$r = {q(r)}$, $a_n = {term(a1, r)}$" + P + r"\vspace{2pt}"
              + rf"${q(si)}$: " + l1 + P + r"\vspace{2pt}" + rf"${q(no)}$: " + l2)
    return enun, cuerpo, rf"${q(si)}$: {r1}; ${q(no)}$: {r2}"


def suma(a1, r, n):
    a1, r = F(a1), F(r)
    return sum(a1 * r ** t for t in range(n))


def sol_suma(xs, n):
    xs = [F(x) for x in xs]
    a1, r = xs[0], xs[1] / xs[0]
    S = suma(a1, r, n)
    assert S == a1 * (r ** n - 1) / (r - 1)
    enun = rf"Calcula la suma de los {n} primeros términos de ${lista(xs)}$"
    lin = [rf"S_n = \dfrac{{a_1 \cdot (r^{{\,n}} - 1)}}{{r - 1}}",
           rf"S_{{{n}}} = \dfrac{{{q(a1)} \cdot ({pq(r)}^{{{n}}} - 1)}}{{{q(r)} - 1}} = \dfrac{{{q(a1)} \cdot {pq(r ** n - 1)}}}{{{q(r - 1)}}} = {R(q(S))}"]
    terms = [a1 * r ** t for t in range(n)]
    cuerpo = (rf"$a_1 = {q(a1)}$ y $r = {q(xs[1])} : {pq(a1)} = {q(r)}$:" + P + r"\vspace{2pt}" + arr(lin) + P
              + comprueba("$" + " + ".join(q(t) for t in terms) + f" = {q(S)}$"))
    return enun, cuerpo, rf"$S_{{{n}}} = {R(q(S))}$"


# ── Nivel 3: problemas ──────────────────────────────────────────────────────
def sol_bacterias(n0, h0, h1):
    saltos = h1 - h0
    v = n0 * 2 ** saltos
    enun = (rf"En un cultivo hay ${q(n0)}$ bacterias a las {h0}:00 h y su número se duplica cada hora. "
            rf"¿Cuántas habrá a las {h1}:00 h?")
    nodos = [(f"{h0}\\text{{ h}}", q(n0)), ("", None), (f"{h1}\\text{{ h}}", "?")]
    cuerpo = (rf"Cada hora se multiplica por $r = 2$. De las {h0}:00 a las {h1}:00 hay ${saltos}$ horas:" + P + r"\vspace{3pt}"
              + cadena(nodos, [(0, 2, rf"{saltos} \text{{ veces}} \cdot 2", "x")]) + P + r"\vspace{2pt}"
              + rf"${q(n0)} \cdot 2^{{{saltos}}} = {q(n0)} \cdot {2 ** saltos} = {R(q(v) + r'\text{ bacterias}')}$")
    return enun, cuerpo, rf"${R(q(v) + r'\text{ bacterias}')}$"


def sol_coche(precio, pct, anos):
    r = 1 - F(pct, 100)
    vals = [precio * r ** t for t in range(anos + 1)]
    enun = (rf"Un coche cuesta ${q(precio)}$ \euro{{}} y cada año pierde el ${pct}\%$ de su valor. "
            rf"¿Cuánto valdrá dentro de {anos} años?")
    rdec = f"0{{,}}{int(r * 10)}" if (r * 10).denominator == 1 else f"0{{,}}{int(r * 100):02d}"
    cuerpo = (rf"Perder el ${pct}\%$ es quedarse con el ${100 - pct}\%$: cada año se multiplica por $r = {rdec}$." + P
              + r"\vspace{2pt}" + arr([rf"{q(precio)} \cdot {rdec}^{{{anos}}} = {q(precio)} \cdot {dec(r ** anos)} = {R(q(vals[-1]) + r'\text{ \euro}')}"])
              + P + comprueba("año a año: $" + r" \to ".join(q(v) for v in vals) + "$"))
    return enun, cuerpo, rf"${R(q(vals[-1]) + r'\text{ \euro}')}$"


def sol_pelota(h, r, bote):
    r = F(r)
    alturas = [h * r ** t for t in range(1, bote + 1)]
    enun = (rf"Dejamos caer una pelota desde ${q(h)}$ cm y en cada bote sube ${q(r)}$ de la altura anterior. "
            rf"¿A qué altura sube después del {bote}.º bote?")
    nodos = [("\\text{suelo}", q(h))] + [(f"{t}.\\text{{º}}", q(a)) for t, a in enumerate(alturas[:-1], 1)] + [(f"{bote}.\\text{{º}}", "?")]
    cuerpo = (rf"Cada bote multiplica la altura por $r = {q(r)}$:" + P + r"\vspace{3pt}"
              + cadena(nodos, [(t, t + 1, flecha(r), "x") for t in range(bote)]) + P + r"\vspace{2pt}"
              + rf"${q(h)} \cdot {pq(r)}^{{{bote}}} = {q(h)} \cdot {pq(r ** bote)} = {R(q(alturas[-1]) + r'\text{ cm}')}$")
    return enun, cuerpo, rf"${R(q(alturas[-1]) + r'\text{ cm}')}$"


def sol_mensajes(r, rondas):
    recib = [r ** t for t in range(1, rondas + 1)]
    S = sum(recib)
    enun = (rf"Ana envía un mensaje a {r} amigos; en la segunda ronda, cada uno lo reenvía a otros {r}, y así sucesivamente. "
            rf"¿Cuántas personas lo reciben en la ronda {rondas}? ¿Cuántas lo han recibido en total?")
    lin = [rf"a_n = {r} \cdot {r}^{{\,n - 1}} = {r}^{{\,n}} \;\Rightarrow\; a_{{{rondas}}} = {r}^{{{rondas}}} = {R(q(recib[-1]))}",
           rf"S_{{{rondas}}} = \dfrac{{{r} \cdot ({r}^{{{rondas}}} - 1)}}{{{r} - 1}} = \dfrac{{{r} \cdot {r ** rondas - 1}}}{{{r - 1}}} = {R(q(S))}"]
    cuerpo = (rf"Las personas de cada ronda forman una progresión con $a_1 = {r}$ y $r = {r}$:" + P + r"\vspace{3pt}"
              + cad(recib[:3], r) + P + r"\vspace{2pt}" + arr(lin) + P
              + comprueba("$" + " + ".join(map(str, recib)) + f" = {S}$"))
    return enun, cuerpo, rf"${R(q(recib[-1]))}$; en total ${R(q(S))}$"


def sol_ahorro(nombre, a1, semanas):
    S = a1 * (2 ** semanas - 1)
    enun = (rf"{nombre} ahorra ${a1}$ \euro{{}} la primera semana y cada semana ahorra el doble que la anterior. "
            rf"¿Cuánto ahorra la semana {semanas}? ¿Cuánto ha ahorrado en total en esas {semanas} semanas?")
    lin = [rf"a_{{{semanas}}} = {a1} \cdot 2^{{{semanas - 1}}} = {a1} \cdot {2 ** (semanas - 1)} = {R(q(a1 * 2 ** (semanas - 1)) + r'\text{ \euro}')}",
           rf"S_{{{semanas}}} = \dfrac{{{a1} \cdot (2^{{{semanas}}} - 1)}}{{2 - 1}} = {a1} \cdot {2 ** semanas - 1} = {R(q(S) + r'\text{ \euro}')}"]
    cuerpo = (rf"Progresión con $a_1 = {a1}$ y $r = 2$:" + P + r"\vspace{3pt}"
              + cad([a1 * 2 ** t for t in range(3)], 2) + P + r"\vspace{2pt}" + arr(lin))
    return enun, cuerpo, rf"${R(q(a1 * 2 ** (semanas - 1)) + r'\text{ \euro}')}$; ${R(q(S) + r'\text{ \euro}')}$"


def sol_intercalar(a, b, k):
    a, b = F(a), F(b)
    saltos = k + 1
    rr = b / a
    r = raiz_entera(rr, saltos)
    assert r is not None
    xs = [a * r ** t for t in range(1, saltos)]
    par_ = saltos % 2 == 0
    enun = rf"Escribe {k} números entre ${q(a)}$ y ${q(b)}$ para que los {k + 2} formen una progresión geométrica."
    nodos = [("a_1", q(a))] + [(f"a_{{{t + 2}}}", "?") for t in range(k)] + [(f"a_{{{k + 2}}}", q(b))]
    lin = [rf"{q(a)} \cdot r^{{{saltos}}} = {q(b)} \;\Rightarrow\; r^{{{saltos}}} = {q(rr)} \;\Rightarrow\; r = {'\\pm' if par_ else ''}{q(r)}"]
    final = rf"Con $r = {q(r)}$: ${R(lista(xs, False))}$"
    res = rf"${R(lista(xs, False))}$"
    if par_:
        xs2 = [a * (-r) ** t for t in range(1, saltos)]
        final += P + rf"Con $r = {q(-r)}$: ${R(lista(xs2, False))}$ {{\footnotesize\color{{mpnAmberText}}(también vale: el exponente es par)}}"
        res += rf" o ${R(lista(xs2, False))}$"
    cuerpo = (rf"Con {k} números en medio hay {k + 2} términos y ${saltos}$ multiplicaciones por $r$:" + P + r"\vspace{3pt}"
              + cadena(nodos, [(t, t + 1, r"\cdot r", "x") for t in range(saltos)]) + P + r"\vspace{2pt}"
              + arr(lin) + P + final)
    return enun, cuerpo, res


SOLVERS = {"razon": sol_razon, "general": sol_general, "dos": sol_dos, "pertenece": sol_pertenece,
           "suma": sol_suma, "bacterias": sol_bacterias, "coche": sol_coche, "pelota": sol_pelota,
           "mensajes": sol_mensajes, "ahorro": sol_ahorro, "intercalar": sol_intercalar}


def solucion(item):
    return SOLVERS[item[0]](*item[1:])


EJERCICIOS = {
    # Nivel 1: la razón y los tres términos siguientes
    1: ("razon", (3, 6, 12, 24)),
    2: ("razon", (80, 40, 20, 10)),
    3: ("razon", (1, -2, 4, -8)),
    4: ("razon", (F(1, 9), F(1, 3), 1, 3)),
    5: ("razon", (81, -27, 9, -3)),
    6: ("razon", (7, -7, 7, -7)),
    # Nivel 2: término general, razón desde dos términos, ¿es término?, suma
    7: ("general", (5, 10, 20, 40), 8),
    8: ("general", (96, 48, 24, 12), 7),
    9: ("dos", 3, 12, 6, 96),
    10: ("dos", 2, 6, 5, -48),
    11: ("pertenece", 3, 2, 384, 300),
    12: ("suma", (2, 6, 18, 54), 6),
    # Nivel 3: problemas
    13: ("bacterias", 50, 9, 15),
    14: ("coche", 20000, 20, 3),
    15: ("pelota", 81, F(2, 3), 4),
    16: ("mensajes", 3, 5),
    17: ("ahorro", "Pablo", 2, 8),
    18: ("intercalar", 2, 162, 3),
}

EJEMPLO = ("general", (2, 6, 18, 54), 6)


# ---------------------------------------------------------------------------
# Recetas para el generador de exámenes
# ---------------------------------------------------------------------------
def _r(rnd, fracciones=True):
    op = [2, 3, -2, -3, 4, -1]
    if fracciones:
        op += [F(1, 2), F(1, 3), F(-1, 2), F(2, 3), F(3, 2)]
    return rnd.choice(op)


def _a1_para(r, rnd, n=4):
    """a1 que deja los n primeros términos enteros (o con denominador pequeño)."""
    den = F(r).denominator
    return rnd.choice([1, 2, 3, 5]) * den ** (n - 1) * rnd.choice([1, -1, 1])


def nivel1(rnd):
    r = rnd.choice([2, 3, 4, 5, -2, -3, -4, -1, F(1, 2), F(1, 3), F(1, 4), F(-1, 2), F(-1, 3), F(2, 3), F(3, 2)])
    if F(r).denominator != 1:
        a1 = rnd.randint(1, 5) * rnd.choice([1, -1]) * F(r).denominator ** 3
    else:
        a1 = rnd.choice([1, 2, 3, 4, 5, 6, 7, -1, -2, -3, F(1, 2), F(1, 3), F(1, 4), F(1, 9)])
    return ("razon", tuple(F(a1) * F(r) ** t for t in range(4)))


def nivel2(rnd):
    forma = rnd.choice(["general", "dos", "pertenece", "suma"])
    if forma == "general":
        r = _r(rnd)
        a1 = _a1_para(r, rnd, 6) if F(r).denominator != 1 else rnd.choice([1, 2, 3, 5, -2])
        return ("general", tuple(F(a1) * F(r) ** t for t in range(4)), rnd.randint(5, 8))
    if forma == "dos":
        r = rnd.choice([2, 3, -2, -3, F(1, 2)])
        a1 = rnd.choice([1, 2, 3, -1, 4]) * F(r).denominator ** 4
        i = rnd.randint(1, 2)
        j = i + rnd.randint(2, 3)
        return ("dos", i, F(a1) * F(r) ** (i - 1), j, F(a1) * F(r) ** (j - 1))
    if forma == "pertenece":
        a1, r = rnd.choice([1, 2, 3, 5]), rnd.choice([2, 3])
        si = a1 * r ** rnd.randint(4, 7)
        no = si + a1 * rnd.randint(1, r ** 3)
        return ("pertenece", a1, r, si, no)
    a1, r = rnd.choice([1, 2, 3, 4, 5]), rnd.choice([2, 3, -2])
    return ("suma", tuple(a1 * r ** t for t in range(4)), rnd.randint(4, 7))


def nivel3(rnd):
    forma = rnd.choice(["bacterias", "coche", "pelota", "mensajes", "ahorro", "intercalar"])
    if forma == "bacterias":
        h0 = rnd.randint(8, 11)
        return ("bacterias", rnd.choice([10, 20, 25, 50, 100]), h0, h0 + rnd.randint(3, 7))
    if forma == "coche":
        return ("coche", rnd.choice([10000, 15000, 20000, 25000, 30000]), rnd.choice([10, 20, 25, 50]), rnd.randint(2, 3))
    if forma == "pelota":
        r = rnd.choice([F(1, 2), F(2, 3), F(3, 4)])
        b = rnd.randint(2, 4)
        return ("pelota", rnd.choice([1, 2, 3]) * F(r).denominator ** b, r, b)
    if forma == "mensajes":
        return ("mensajes", rnd.choice([2, 3, 4]), rnd.randint(3, 5))
    if forma == "ahorro":
        return ("ahorro", rnd.choice(["Pablo", "Lucía", "Mario", "Ana"]), rnd.choice([1, 2, 3, 5]), rnd.randint(5, 9))
    k = rnd.randint(1, 3)
    r = rnd.choice([2, 3, -2, -3])
    a = rnd.choice([1, 2, 3, 5])
    return ("intercalar", a, a * r ** (k + 1), k)


RECETAS = [
    {"id": "razon-geometrica", "nivel": 1, "ejemplos": [1, 2, 3, 4, 5, 6],
     "descripcion": "Razón de una progresión geométrica y los tres términos siguientes", "crear": nivel1},
    {"id": "termino-general-geometrica", "nivel": 2, "ejemplos": [7, 8, 9, 10, 11, 12],
     "descripcion": "Término general, razón desde dos términos, si un número es término y suma de n términos", "crear": nivel2},
    {"id": "problemas-geometricas", "nivel": 3, "ejemplos": [13, 14, 15, 16, 17, 18],
     "descripcion": "Problemas de progresiones geométricas", "crear": nivel3},
]


def _limpio(x, tope=100000):
    x = F(x)
    return x.denominator <= 12 and abs(x.numerator) <= tope


def valido(receta, item, lineas=None, resultado=None):
    forma = item[0]
    try:
        if forma == "razon":
            xs = [F(x) for x in item[1]]
            r = xs[1] / xs[0]
            sig = [xs[-1] * r ** k for k in (1, 2, 3)]
            return all(_limpio(x, 2000) for x in xs + sig) and r != 1
        if forma == "general":
            xs, k = [F(x) for x in item[1]], item[2]
            r = xs[1] / xs[0]
            return r != 1 and _limpio(xs[0] * r ** (k - 1), 5000) and all(_limpio(x, 500) for x in xs)
        if forma == "dos":
            solucion(item)
            return all(_limpio(x, 2000) for x in (item[2], item[4]))
        if forma == "pertenece":
            a1, r, si, no = item[1:]
            c = F(no, a1)
            potencias = {r ** t for t in range(20)}
            return si != no and no % a1 == 0 and c not in potencias and _limpio(si, 5000)
        if forma == "suma":
            xs, n = [F(x) for x in item[1]], item[2]
            return _limpio(suma(xs[0], xs[1] / xs[0], n), 5000)
        if forma == "coche":
            precio, pct, anos = item[1:]
            return _limpio(precio * (1 - F(pct, 100)) ** anos) and (precio * (1 - F(pct, 100)) ** anos).denominator == 1
        if forma == "pelota":
            h, r, b = item[1:]
            return (h * F(r) ** b).denominator == 1
        if forma == "intercalar":
            solucion(item)
            return True
        return True
    except (ValueError, KeyError, TypeError, ZeroDivisionError, IndexError, AssertionError):
        return False


def ejercicio(receta, item):
    if not valido(receta, item):
        return None
    try:
        e, sol, res = solucion(item)
    except (ValueError, AssertionError):
        return None
    return {"enunciado": e, "solucion": sol, "resumen": res}


FICHA_APROBADA = EJERCICIOS
