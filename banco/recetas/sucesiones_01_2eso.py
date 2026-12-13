"""Ejercicios de la ficha sucesiones-01-2eso · Progresiones aritméticas: término general (2º ESO).

Adaptación a 2º del vídeo UnhS3NvLpuA (la de 3º es sucesiones-01), sin repetir sus ejercicios:
Nivel 1: patrones (los tres términos siguientes y la regla).
Nivel 2: términos desde el término general, hallar d y a_n, figuras con palillos y si un número es término.
Nivel 3: problemas (ahorro, asientos, temperatura, entrenamiento, números intercalados y torre de latas).
Las cadenas de casillas con flechas son las de la ficha de 3º (sucesiones-01).
Cada ejercicio es una tupla (forma, datos...); `solucion` da el enunciado, el desarrollo y el resumen.
"""
from fractions import Fraction as F

from recetas.proporcionalidad_directa import d as _d

MOTOR = None

FICHA = {
    "id": "sucesiones-01-2eso",
    "titulo": "Progresiones aritméticas: término general",
    "curso": "2º ESO",
    "bloque": "Sucesiones y Progresiones",
    "instruccion": "Calcula",
}

P = r"\par\nobreak "
SEP = 1.0


def d(x):
    t = _d(x)
    return t.replace("{.}", "") if abs(F(x)) < 10000 else t


def R(x):
    return rf"\res{{{x}}}"


def sg(x):
    """Salto con signo: +3, −2."""
    return f"+{d(x)}" if x >= 0 else d(x)


def par(x):
    return f"({d(x)})" if x < 0 else d(x)


def lista(xs, dots=True):
    return r",\ ".join(d(x) for x in xs) + (r",\ \dots" if dots else "")


def sust(e, dd, k):
    """El término general con n cambiada por k: 3n + 1 → 3 · 10 + 1."""
    return e.replace("n", str(k)) if abs(dd) == 1 else e.replace(f"{d(abs(dd))}n", rf"{d(abs(dd))} \cdot {k}")


def expr(dd, c):
    """d·n + c escrito como en la ficha de 3º: 4n + 2, 28 − 3n, −2n − 1, 3n."""
    nn = "n" if dd == 1 else "-n" if dd == -1 else f"{d(dd)}n"
    if c == 0:
        return nn
    if dd < 0 < c:
        return f"{d(c)} - {nn[1:]}"
    return f"{nn} {'+' if c > 0 else '-'} {d(abs(c))}"


# ── Cadena de casillas (la de sucesiones-01) ────────────────────────────────
def cadena(nodos, arcos):
    """nodos: [(etiqueta, valor)] (None → \\cdots; '?' → incógnita); arcos: [(i, j, texto, '+' o '-')]."""
    out = [r"\begin{tikzpicture}[baseline=(base)]", r"\coordinate (base) at (0,-0.1);"]
    for i, (lab, val) in enumerate(nodos):
        X = SEP * i
        if val is None:
            out.append(rf"\node (n{i}) at ({X:.2f},0) {{$\cdots$}};")
            continue
        if val == "?":
            out.append(rf"\node[draw=mpnAmberBorder, fill=mpnAmberBg, rounded corners=2pt, minimum width=0.8cm, minimum height=0.5cm, inner sep=1pt] (n{i}) at ({X:.2f},0) {{\small\color{{mpnAmberText}}$\boldsymbol{{?}}$}};")
        else:
            out.append(rf"\node[draw=mpnBorder, fill=mpnIce, rounded corners=2pt, minimum width=0.8cm, minimum height=0.5cm, inner sep=1pt] (n{i}) at ({X:.2f},0) {{\small ${val}$}};")
        if lab:
            out.append(rf"\node[below, inner sep=1pt] at (n{i}.south) {{\scriptsize\color{{mpnMuted}}${lab}$}};")
    for i, j, txt, s in arcos:
        col = "mpnGreen" if s == "+" else "mpnRed" if s == "-" else "mpnBlue"
        out.append(rf"\draw[->, {col}, thick] (n{i}.north) to[bend left={45 if j - i == 1 else 28}] node[above, inner sep=1pt] {{\scriptsize\color{{{col}}}${txt}$}} (n{j}.north);")
    out.append(r"\end{tikzpicture}")
    return "".join(out)


def cad_saltos(xs, saltos, etiquetas=True):
    nodos = [(f"a_{{{k + 1}}}" if etiquetas else "", d(x)) for k, x in enumerate(xs)]
    arcos = [(k, k + 1, t, "+" if t.startswith("+") else "-" if t.startswith("-") else "x")
             for k, t in enumerate(saltos)]
    return cadena(nodos, arcos)


def arr(lineas):
    cuerpo = lineas[0]
    for a, b in zip(lineas, lineas[1:]):
        cuerpo += (r" \\[7pt] " if r"\dfrac" in a + b else r" \\[3pt] ") + b
    return r"$\begin{array}{@{}l@{}}" + cuerpo + r"\end{array}$"


def con_cadena(texto, cad, lineas, final):
    return texto + P + r"\vspace{3pt}" + cad + P + r"\vspace{2pt}" + (arr(lineas) + P if lineas else "") + final


# ── Nivel 1: patrones ───────────────────────────────────────────────────────
def regla(xs):
    """(tipo, siguientes tres, saltos de la cadena, texto de la regla)."""
    difs = [b - a for a, b in zip(xs, xs[1:])]
    if len(set(difs)) == 1:
        dd = difs[0]
        sig = [xs[-1] + dd * k for k in (1, 2, 3)]
        return "arit", sig, [sg(dd)] * (len(xs) - 1), rf"cada término es el anterior ${sg(dd)}$ (progresión aritmética, $d = {d(dd)}$)"
    if all(a != 0 for a in xs) and len({F(b, a) for a, b in zip(xs, xs[1:])}) == 1:
        r = F(xs[1], xs[0])
        sig = [xs[-1] * r ** k for k in (1, 2, 3)]
        return "geom", sig, [rf"\cdot {d(r)}"] * (len(xs) - 1), rf"cada término es el anterior ${r'\cdot'} {d(r)}$ (no es aritmética: multiplica)"
    if all(round(x ** 0.5) ** 2 == x for x in xs) and [round(x ** 0.5) for x in xs] == list(range(1, len(xs) + 1)):
        n = len(xs)
        sig = [(n + k) ** 2 for k in (1, 2, 3)]
        return "cuad", sig, [sg(t) for t in difs], r"son los cuadrados: $1^2,\ 2^2,\ 3^2,\ 4^2$"
    d2 = [b - a for a, b in zip(difs, difs[1:])]
    if len(set(d2)) == 1:
        sig, ult, dif = [], xs[-1], difs[-1]
        for _ in range(3):
            dif += d2[0]
            ult += dif
            sig.append(ult)
        return "salto", sig, [sg(t) for t in difs], rf"el salto crece ${sg(d2[0])}$ cada vez (no es aritmética)"
    raise ValueError("sin regla")


def sol_patron(xs):
    tipo, sig, saltos, txt = regla(xs)
    nodos = [("", d(x)) for x in xs] + [("", "?")]
    arcos = [(k, k + 1, t, "+" if t.startswith("+") else "-" if t.startswith("-") else "x") for k, t in enumerate(saltos)]
    if tipo == "salto":
        nxt = sig[0] - xs[-1]
    elif tipo == "cuad":
        nxt = sig[0] - xs[-1]
    else:
        nxt = None
    t = saltos[-1] if tipo in ("arit", "geom") else sg(nxt)
    arcos.append((len(xs) - 1, len(xs), t, "+" if t.startswith("+") else "-" if t.startswith("-") else "x"))
    cuerpo = (cadena(nodos, arcos) + P + r"\vspace{2pt}" + txt[0].upper() + txt[1:] + "." + P
              + rf"Siguientes: ${R(lista(sig, False))}$")
    return rf"${lista(xs)}$", cuerpo, rf"${R(lista(sig, False))}$"


# ── Nivel 2: término general ────────────────────────────────────────────────
def sol_terminos(dd, c, k):
    """Términos desde a_n = dd·n + c: los cuatro primeros y a_k."""
    e = expr(dd, c)
    xs = [dd * n + c for n in range(1, 5)]
    enun = rf"Calcula los cuatro primeros términos y $a_{{{k}}}$ de $a_n = {e}$."
    lin = [rf"a_1 = {sust(e, dd, 1)} = {d(xs[0])}", rf"a_{{{k}}} = {sust(e, dd, k)} = {R(d(dd * k + c))}"]
    cuerpo = ("Sustituimos $n$ por la posición:" + P + arr(lin) + P + r"\vspace{3pt}"
              + cad_saltos(xs, [sg(dd)] * 3) + P + r"\vspace{2pt}"
              + rf"Términos: ${R(lista(xs, False))}$ {{\footnotesize\color{{mpnBlue}}(cada uno ${sg(dd)}$: $d = {d(dd)}$)}}")
    return enun, cuerpo, rf"${R(lista(xs, False))}$; $a_{{{k}}} = {R(d(dd * k + c))}$"


def sol_general(xs, k):
    """Hallar d y a_n de una progresión, y un término lejano."""
    dd, a1 = xs[1] - xs[0], xs[0]
    c = a1 - dd
    e = expr(dd, c)
    enun = rf"Halla $d$, el término general $a_n$ y $a_{{{k}}}$ en ${lista(xs)}$"
    lin = [rf"a_n = {d(a1)} + (n - 1) \cdot {par(dd)}",
           rf"\phantom{{a_n}} = {d(a1)} {'+' if dd > 0 else '-'} {d(abs(dd))}n {'-' if dd > 0 else '+'} {d(abs(dd))} = {R(e)}",
           rf"a_{{{k}}} = {sust(e, dd, k)} = {R(d(dd * k + c))}"]
    cuerpo = con_cadena(rf"$d = {d(xs[1])} - {par(xs[0])} = {R(d(dd))}$ y $a_1 = {d(a1)}$:",
                        cad_saltos(xs, [sg(dd)] * (len(xs) - 1)), lin,
                        rf"{{\footnotesize\color{{mpnGreen}}Comprobación: $a_{{{len(xs)}}} = {d(dd * len(xs) + c)}$, como en la lista.}}")
    return enun, cuerpo, rf"$d = {R(d(dd))}$; $a_n = {R(e)}$; $a_{{{k}}} = {R(d(dd * k + c))}$"


def palillos(m):
    """Figura con m cuadrados de palillos en fila (TikZ)."""
    t = [r"\begin{tikzpicture}[scale=0.42, baseline=(b)]\coordinate (b) at (0,0);"]
    for i in range(m):
        if i == 0:
            t.append(r"\draw[mpnAmberText, line width=1.6pt, line cap=round] (0,0) -- (0,1);")
        t.append(rf"\draw[mpnAmberText, line width=1.6pt, line cap=round] ({i},0) -- ({i + 1},0) ({i},1) -- ({i + 1},1) ({i + 1},0) -- ({i + 1},1);")
    t.append(rf"\node[below, font=\tiny] at ({m / 2},-0.05) {{Figura {m}}};")
    t.append(r"\end{tikzpicture}")
    return "".join(t)


def sol_palillos(k):
    xs = [3 * n + 1 for n in (1, 2, 3)]
    enun = (r"Con palillos se forman cuadrados en fila. ¿Cuántos palillos tiene la figura $n$? "
            rf"¿Y la figura {k}?\par\nobreak\vspace{{3pt}}" + r"\hspace{0.5em}".join(palillos(m) for m in (1, 2, 3)))
    lin = [r"a_n = 4 + (n - 1) \cdot 3 = 4 + 3n - 3 = " + R("3n + 1"),
           rf"a_{{{k}}} = 3 \cdot {k} + 1 = {R(d(3 * k + 1))}"]
    cuerpo = con_cadena(r"Contamos: $4,\ 7,\ 10$. Cada cuadrado nuevo añade 3 palillos:",
                        cad_saltos(xs, ["+3", "+3"]), lin,
                        r"{\footnotesize\color{mpnGreen}Comprobación: figura 3: $3 \cdot 3 + 1 = 10$ palillos.}")
    return enun, cuerpo, rf"$a_n = {R('3n + 1')}$; $a_{{{k}}} = {R(d(3 * k + 1))}$"


def sol_pertenece(xs, si, no):
    dd, a1 = xs[1] - xs[0], xs[0]
    c = a1 - dd
    e = expr(dd, c)
    enun = rf"¿Son ${d(si)}$ y ${d(no)}$ términos de la progresión ${lista(xs)}$?"

    def prueba(v):
        n = F(v - c, dd)
        paso = (rf"{e} = {d(v)} \;\Rightarrow\; {d(dd)}n = {d(v - c)}" if c else rf"{d(dd)}n = {d(v)}")
        if n.denominator == 1:
            return rf"${paso} \;\Rightarrow\; n = {d(n)}$", rf"\textbf{{sí}}, es $a_{{{d(n)}}}$"
        return rf"${paso}$, y ${d(v - c)} : {par(dd)}$ no es exacto", r"\textbf{no}"
    l1, r1 = prueba(si)
    l2, r2 = prueba(no)
    cuerpo = (rf"$d = {d(dd)}$, $a_n = {d(a1)} + (n - 1) \cdot {par(dd)} = {e}$" + P + r"\vspace{2pt}"
              + rf"${d(si)}$: {l1}" + P + rf"\hspace*{{1em}}$\to$ {r1}" + P + r"\vspace{2pt}"
              + rf"${d(no)}$: {l2}" + P + rf"\hspace*{{1em}}$\to$ {r2} {{\footnotesize\color{{mpnAmberText}}(la posición $n$ tiene que ser un número natural)}}")
    return enun, cuerpo, rf"${d(si)}$: {r1}; ${d(no)}$: {r2}"


# ── Nivel 3: problemas ──────────────────────────────────────────────────────
def sol_ahorro(nombre, a1, dd, k):
    v = a1 + (k - 1) * dd
    enun = (rf"{nombre} tiene ${d(a1)}$ \euro{{}} en la hucha la semana 1 y cada semana mete ${d(dd)}$ \euro{{}}. "
            rf"¿Cuánto dinero tendrá en la semana {k}?")
    cuerpo = con_cadena(rf"Es una progresión con $a_1 = {d(a1)}$ y $d = {d(dd)}$. De la semana 1 a la {k} hay ${k - 1}$ saltos:",
                        cadena([("a_1", d(a1)), ("", None), (f"a_{{{k}}}", "?")], [(0, 2, rf"{k - 1} \cdot (+{d(dd)})", "+")]),
                        [rf"a_{{{k}}} = {d(a1)} + {k - 1} \cdot {d(dd)} = {d(a1)} + {d((k - 1) * dd)} = {R(d(v))}\text{{ \euro}}"], "")
    return enun, cuerpo, rf"${R(d(v))}\text{{ \euro}}$"


def sol_asientos(a1, dd, k, v):
    n = F(v - a1, dd) + 1
    c = a1 - dd
    enun = (rf"En un teatro la fila 1 tiene ${a1}$ asientos y cada fila tiene ${dd}$ más que la anterior. "
            rf"¿Cuántos asientos tiene la fila {k}? ¿Qué fila tiene ${v}$ asientos?")
    lin = [rf"a_n = {a1} + (n - 1) \cdot {dd} = {expr(dd, c)}",
           rf"a_{{{k}}} = {dd} \cdot {k} + {c} = {R(d(dd * k + c))}\text{{ asientos}}",
           rf"{expr(dd, c)} = {v} \;\Rightarrow\; {dd}n = {v - c} \;\Rightarrow\; n = {R(d(n))}"]
    cuerpo = (rf"Progresión con $a_1 = {a1}$ y $d = {dd}$:" + P + arr(lin) + P
              + rf"{{\footnotesize\color{{mpnGreen}}Comprobación: fila {d(n)}: ${dd} \cdot {d(n)} + {c} = {v}$}}")
    return enun, cuerpo, rf"${R(d(dd * k + c))}\text{{ asientos}}$; fila ${R(d(n))}$"


def sol_temperatura(h0, t0, dd, t1):
    horas = F(t1 - t0, dd)
    h1 = h0 + horas
    enun = (rf"A las {h0}:00 h el termómetro marca ${d(t0)}\,^\circ$C y la temperatura sube ${dd}\,^\circ$C cada hora. "
            rf"¿A qué hora marcará ${d(t1)}\,^\circ$C?")
    cuerpo = (rf"Tiene que subir ${d(t1)} - {par(t0)} = {d(t1 - t0)}\,^\circ$C" + P
              + rf"Saltos de ${dd}\,^\circ$C: ${d(t1 - t0)} : {dd} = {d(horas)}$ horas" + P
              + rf"${h0} + {d(horas)} = {d(h1)}$ $\Rightarrow$ a las ${R(d(h1) + r'\text{:00 h}')}$" + P
              + rf"{{\footnotesize\color{{mpnGreen}}Comprobación: ${d(t0)} + {d(horas)} \cdot {dd} = {d(t1)}$}}")
    return enun, cuerpo, rf"${R(d(h1) + r'\text{:00 h}')}$"


def sol_correr(a1, dd, meta):
    n = F(meta - a1, dd) + 1
    c = a1 - dd
    enun = (rf"Marta empieza a entrenar: el día 1 corre ${d(a1)}$ m y cada día corre ${d(dd)}$ m más. "
            rf"¿Qué día correrá ${d(meta)}$ m? ¿Cuánto corre el día 20?")
    lin = [rf"a_n = {d(a1)} + (n - 1) \cdot {d(dd)} = {expr(dd, c)}",
           rf"{expr(dd, c)} = {d(meta)} \;\Rightarrow\; {d(dd)}n = {d(meta - c)} \;\Rightarrow\; n = {R(d(n))}",
           rf"a_{{20}} = {d(dd)} \cdot 20 + {d(c)} = {R(d(20 * dd + c) + r'\text{ m}')}"]
    cuerpo = rf"Progresión con $a_1 = {d(a1)}$ y $d = {d(dd)}$:" + P + arr(lin)
    return enun, cuerpo, rf"el día ${R(d(n))}$; ${R(d(20 * dd + c) + r'\text{ m}')}$"


def sol_intercalar(a, b, k):
    saltos = k + 1
    dd = F(b - a, saltos)
    xs = [a + dd * i for i in range(saltos + 1)]
    enun = rf"Escribe {k} números entre ${d(a)}$ y ${d(b)}$ para que los {k + 2} formen una progresión aritmética."
    nodos = [("a_1", d(a))] + [(f"a_{{{i + 2}}}", "?") for i in range(k)] + [(f"a_{{{k + 2}}}", d(b))]
    cuerpo = con_cadena(rf"Con {k} números en medio hay {k + 2} términos y ${saltos}$ saltos iguales:",
                        cadena(nodos, [(i, i + 1, "d", "+") for i in range(saltos)]),
                        [rf"{d(a)} + {saltos}d = {d(b)} \;\Rightarrow\; {saltos}d = {d(b - a)} \;\Rightarrow\; d = {d(dd)}"],
                        rf"Los números: ${R(lista(xs[1:-1], False))}$")
    return enun, cuerpo, rf"${R(lista(xs[1:-1], False))}$"


def latas(filas, a1, dd):
    t = [r"\begin{tikzpicture}[scale=0.34, baseline=(b)]\coordinate (b) at (0,0);"]
    for i in range(filas):
        m = a1 + i * dd
        for j in range(m):
            x = j - (m - 1) / 2
            t.append(rf"\draw[mpnBlue, fill=mpnBlue!20] ({x:.2f},{-i}) circle (0.45);")
    t.append(r"\end{tikzpicture}")
    return "".join(t)


def sol_latas(a1, dd, k, filas):
    xs = [a1 + i * dd for i in range(filas)]
    c = a1 - dd
    total = sum(xs)
    enun = (rf"En una torre de latas la fila de arriba tiene ${a1}$ latas y cada fila tiene ${dd}$ más que la de encima. "
            rf"¿Cuántas latas tiene la fila {k}? ¿Cuántas latas hacen falta para una torre de {filas} filas?"
            r"\par\nobreak\vspace{3pt}\hspace*{2em}" + latas(3, a1, dd))
    lin = [rf"a_n = {a1} + (n - 1) \cdot {dd} = {expr(dd, c)}",
           rf"a_{{{k}}} = {dd} \cdot {k} {'+' if c >= 0 else '-'} {abs(c)} = {R(d(dd * k + c))}\text{{ latas}}"]
    cuerpo = ("Progresión con $a_1 = " + str(a1) + "$ y $d = " + str(dd) + "$:" + P + arr(lin) + P + r"\vspace{2pt}"
              + rf"Las {filas} filas: ${lista(xs, False)}$" + P
              + rf"${' + '.join(map(str, xs))} = {R(d(total))}\text{{ latas}}$")
    return enun, cuerpo, rf"${R(d(dd * k + c))}\text{{ latas}}$; ${R(d(total))}\text{{ latas}}$"


SOLVERS = {"patron": sol_patron, "terminos": sol_terminos, "general": sol_general, "palillos": sol_palillos,
           "pertenece": sol_pertenece, "ahorro": sol_ahorro, "asientos": sol_asientos,
           "temperatura": sol_temperatura, "correr": sol_correr, "intercalar": sol_intercalar, "latas": sol_latas}


def solucion(item):
    return SOLVERS[item[0]](*item[1:])


EJERCICIOS = {
    # Nivel 1: patrones
    1: ("patron", (4, 7, 10, 13)),
    2: ("patron", (30, 26, 22, 18)),
    3: ("patron", (-7, -4, -1, 2)),
    4: ("patron", (1, 2, 4, 8)),
    5: ("patron", (1, 4, 9, 16)),
    6: ("patron", (2, 5, 10, 17)),
    # Nivel 2: término general
    7: ("terminos", 3, 1, 10),
    8: ("terminos", -2, 20, 15),
    9: ("general", (7, 12, 17, 22), 20),
    10: ("general", (25, 22, 19, 16), 20),
    11: ("palillos", 10),
    12: ("pertenece", (2, 5, 8, 11), 50, 60),
    # Nivel 3: problemas
    13: ("ahorro", "Lucía", 15, 4, 10),
    14: ("asientos", 12, 2, 15, 30),
    15: ("temperatura", 8, -6, 2, 10),
    16: ("correr", 500, 250, 3000),
    17: ("intercalar", 5, 25, 3),
    18: ("latas", 2, 3, 10, 6),
}


# ---------------------------------------------------------------------------
# Recetas para el generador de exámenes
# ---------------------------------------------------------------------------
def nivel1(r):
    tipo = r.choice(["arit", "arit", "arit", "geom", "cuad", "salto"])
    if tipo == "arit":
        a, dd = r.randint(-15, 40), r.choice([x for x in range(-7, 8) if x])
        return ("patron", tuple(a + dd * i for i in range(4)))
    if tipo == "geom":
        a, q = r.randint(1, 5), r.choice([2, 3])
        return ("patron", tuple(a * q ** i for i in range(4)))
    if tipo == "cuad":
        return ("patron", (1, 4, 9, 16))
    a, s, s2 = r.randint(1, 10), r.randint(1, 4), r.randint(1, 3)
    xs = [a]
    for i in range(3):
        xs.append(xs[-1] + s + i * s2)
    return ("patron", tuple(xs))


def nivel2(r):
    forma = r.choice(["terminos", "general", "palillos", "pertenece"])
    if forma == "terminos":
        return ("terminos", r.choice([x for x in range(-5, 7) if x not in (0,)]), r.randint(-10, 25), r.randint(8, 30))
    if forma == "general":
        a, dd = r.randint(-10, 40), r.choice([x for x in range(-6, 7) if x])
        return ("general", tuple(a + dd * i for i in range(4)), r.choice([15, 20, 25, 30]))
    if forma == "palillos":
        return ("palillos", r.randint(8, 30))
    a, dd = r.randint(1, 10), r.randint(2, 6)
    xs = tuple(a + dd * i for i in range(4))
    si = a + dd * r.randint(10, 25)
    no = a + dd * r.randint(10, 25) + r.randint(1, dd - 1)
    return ("pertenece", xs, si, no)


def nivel3(r):
    forma = r.choice(["ahorro", "asientos", "temperatura", "correr", "intercalar", "latas"])
    if forma == "ahorro":
        return ("ahorro", r.choice(["Lucía", "Mario", "Ana", "Hugo"]), r.randint(5, 30), r.randint(2, 10), r.randint(8, 20))
    if forma == "asientos":
        a1, dd = r.randint(8, 20), r.randint(1, 3)
        return ("asientos", a1, dd, r.randint(10, 25), a1 + dd * r.randint(5, 15))
    if forma == "temperatura":
        dd = r.randint(1, 3)
        t0 = r.randint(-10, -1)
        return ("temperatura", r.randint(6, 9), t0, dd, t0 + dd * r.randint(3, 8))
    if forma == "correr":
        a1, dd = r.choice([200, 300, 400, 500]), r.choice([100, 150, 200, 250])
        return ("correr", a1, dd, a1 + dd * r.randint(5, 15))
    if forma == "intercalar":
        k = r.randint(2, 4)
        a = r.randint(-10, 20)
        return ("intercalar", a, a + (k + 1) * r.randint(2, 9), k)
    return ("latas", r.randint(1, 4), r.randint(1, 3), r.randint(8, 15), r.randint(4, 6))


RECETAS = [
    {"id": "patrones", "nivel": 1, "ejemplos": [1, 2, 3, 4, 5, 6],
     "descripcion": "Patrones: los tres términos siguientes y la regla", "crear": nivel1},
    {"id": "termino-general-2eso", "nivel": 2, "ejemplos": [7, 8, 9, 10, 11, 12],
     "descripcion": "Términos desde a_n, hallar d y a_n, figuras de palillos y si un número es término", "crear": nivel2},
    {"id": "problemas-progresiones-2eso", "nivel": 3, "ejemplos": [13, 14, 15, 16, 17, 18],
     "descripcion": "Problemas de progresiones aritméticas", "crear": nivel3},
]


def valido(receta, item, lineas=None, resultado=None):
    forma = item[0]
    try:
        if forma == "patron":
            regla(item[1])
            return len(set(item[1])) == 4
        if forma == "terminos":
            return abs(item[1] * item[3] + item[2]) <= 200
        if forma == "general":
            xs, k = item[1], item[2]
            return xs[0] - (xs[1] - xs[0]) != 0 and abs(xs[0] + (k - 1) * (xs[1] - xs[0])) <= 200
        if forma == "pertenece":
            xs, si, no = item[1:]
            return si != no and (si - xs[0]) % (xs[1] - xs[0]) == 0 and (no - xs[0]) % (xs[1] - xs[0]) != 0
        if forma == "palillos":
            return True
        if forma == "ahorro":
            return True
        if forma == "asientos":
            a1, dd, k, v = item[1:]
            return (v - a1) % dd == 0 and a1 - dd > 0
        if forma == "temperatura":
            h0, t0, dd, t1 = item[1:]
            return (t1 - t0) % dd == 0 and t1 > 0 and h0 + (t1 - t0) // dd <= 20
        if forma == "correr":
            a1, dd, meta = item[1:]
            return (meta - a1) % dd == 0 and a1 - dd > 0
        if forma == "intercalar":
            a, b, k = item[1:]
            return (b - a) % (k + 1) == 0
        if forma == "latas":
            return item[2] > 0
    except (ValueError, KeyError, TypeError, ZeroDivisionError, IndexError):
        return False
    return False


def ejercicio(receta, item):
    if not valido(receta, item):
        return None
    try:
        e, sol, res = solucion(item)
    except ValueError:
        return None
    return {"enunciado": e, "solucion": sol, "resumen": res}


FICHA_APROBADA = EJERCICIOS
