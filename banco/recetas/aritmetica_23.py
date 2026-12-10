"""Ejercicios de la ficha aritmetica-23 · Significado de las fracciones y fracciones equivalentes (1º ESO).

Una fracción a/b: el denominador (azul) dice en cuántas partes iguales se divide la unidad, y el
numerador (rojo), cuántas se toman. Del dibujo a la fracción y al revés; decimales exactos a fracción;
fracciones equivalentes amplificando y simplificando; ¿son equivalentes? con los productos cruzados.

Los dibujos son TikZ (solo en ejercicios y soluciones, nunca en el «En un vistazo»). Para la web, cada
ejercicio con dibujo guarda también sus datos en "dibujo": forma, partes y coloreadas.
"""
from math import gcd, pi, cos, sin

MOTOR = None

FICHA = {
    "id": "aritmetica-23",
    "titulo": "Significado de las fracciones y fracciones equivalentes",
    "curso": "1º ESO",
    "bloque": "Aritmética y Números",
    "instruccion": "Resuelve",
}

NUM, DEN = "mpnRed", "mpnBlue"
PASO = ["mpnBlue", "mpnGreen", "mpnAmberText", "mpnRed"]
GRIS = r"\scriptstyle\color{mpnMuted}"

EJERCICIOS = {
    # Nivel 1: del dibujo a la fracción, y de la fracción al dibujo
    1: ("lee", ("circulo", 8, 3)),
    2: ("lee", ("rejilla", (2, 3), 5)),
    3: ("lee", ("barra", 5, 2)),
    4: ("lee", ("rejilla", (3, 3), 4)),
    5: ("colorea", ("circulo", 4, 3)),
    6: ("colorea", ("barra", 6, 5)),
    # Nivel 2: decimales exactos a fracción; amplificar y simplificar
    7: ("decimal", "0,5"),
    8: ("decimal", "0,75"),
    9: ("decimal", "1,25"),
    10: ("amplifica", (1, 3)),
    11: ("simplifica", (18, 24)),
    12: ("simplifica", (30, 45)),
    # Nivel 3: ¿son equivalentes?, completar, y más difíciles
    13: ("equivalentes", ((3, 4), (9, 12))),
    14: ("equivalentes", ((5, 6), (10, 15))),
    15: ("completa_num", ((2, 3), 12)),
    16: ("completa_den", ((3, 5), 15)),
    17: ("decimal", "3,75"),
    18: ("lee_simplifica", ("rejilla", (4, 4), 12)),
}


def col(c, x):
    return f"{{\\color{{{c}}}{x}}}"


def fr(a, b, ca=None, cb=None):
    """Fracción; con colores opcionales para numerador y denominador."""
    a = col(ca, a) if ca else a
    b = col(cb, b) if cb else b
    return f"\\dfrac{{{a}}}{{{b}}}"


def frc(a, b):
    """Fracción con numerador rojo y denominador azul."""
    return fr(a, b, NUM, DEN)


def tabla(filas):
    return r"{\renewcommand{\arraystretch}{2.1}$\begin{array}[t]{@{}l@{\quad}l@{}}" + r" \\[3pt] ".join(filas) + r"\end{array}$}"


def nota(c, t):
    return f"{{\\scriptstyle\\color{{{c}}}\\text{{{t}}}}}"


# ---------------------------------------------------------------------------
# Dibujos (TikZ)
# ---------------------------------------------------------------------------
RELLENO = "mpnBlue!35"


def figura(forma, n, k, escala=1.0):
    """Figura dividida en n partes iguales con k coloreadas. n es un entero, o (filas, columnas) en la rejilla."""
    t = [f"\\begin{{tikzpicture}}[scale={escala}, baseline=(current bounding box.center), line width=0.6pt]"]
    if forma == "circulo":
        r = 0.62
        for i in range(n):
            a0, a1 = 90 - 360 * i / n, 90 - 360 * (i + 1) / n
            relleno = RELLENO if i < k else "white"
            t.append(f"\\filldraw[fill={relleno}, draw=mpnSlate] (0,0) -- ({a0:.2f}:{r}) arc ({a0:.2f}:{a1:.2f}:{r}) -- cycle;")
    elif forma == "barra":
        ancho, alto = 2.7, 0.5
        w = ancho / n
        for i in range(n):
            relleno = RELLENO if i < k else "white"
            t.append(f"\\filldraw[fill={relleno}, draw=mpnSlate] ({i * w:.3f},0) rectangle ({(i + 1) * w:.3f},{alto});")
    elif forma == "rejilla":
        f, c = n
        lado = 0.42
        for i in range(f * c):
            x, y = i % c, f - 1 - i // c
            relleno = RELLENO if i < k else "white"
            t.append(f"\\filldraw[fill={relleno}, draw=mpnSlate] ({x * lado:.2f},{y * lado:.2f}) rectangle ({(x + 1) * lado:.2f},{(y + 1) * lado:.2f});")
    else:
        raise ValueError(forma)
    t.append(r"\end{tikzpicture}")
    return "".join(t)


def partes(forma, n):
    return n[0] * n[1] if forma == "rejilla" else n


# ---------------------------------------------------------------------------
# Decimales
# ---------------------------------------------------------------------------
def decimal_a_fraccion(s):
    ent, dec = s.split(",")
    num = int(ent + dec)
    den = 10 ** len(dec)
    return num, den, len(dec)


def cadena_simplifica(a, b, primera=None):
    """Filas «= a/b» dividiendo por primos pequeños hasta la irreducible; cada paso en su color con su nota."""
    filas, paso = [], 0
    while gcd(a, b) > 1:
        p = next(p for p in (2, 3, 5, 7, 11, 13) if a % p == 0 and b % p == 0) if any(
            a % p == 0 and b % p == 0 for p in (2, 3, 5, 7, 11, 13)) else gcd(a, b)
        a, b = a // p, b // p
        c = PASO[paso % 4]
        paso += 1
        filas.append((a, b, c, f"dividimos entre {p}"))
    return filas


def chain_tex(inicio, filas, final_res=True):
    """inicio: TeX de la primera fracción; filas: [(a, b, color, nota)]. La última, resultado."""
    out = []
    for i, (a, b, c, t) in enumerate(filas):
        ultima = i == len(filas) - 1
        f = f"\\res{{{fr(a, b)}}}" if (ultima and final_res) else fr(a, b, c, c)
        out.append((("" if i else inicio + " ") + f"= {f}", nota(c, t)))
    return out


def irreducible_txt(a, b):
    return nota("mpnMuted", "irreducible")


# ---------------------------------------------------------------------------
# Soluciones
# ---------------------------------------------------------------------------
def solucion(tipo, dato):
    if tipo in ("lee", "lee_simplifica"):
        forma, n, k = dato
        total = partes(forma, n)
        enun = "¿Qué fracción está coloreada?"
        texto = f"{col(DEN, total)}\\text{{ partes iguales, }}{col(NUM, k)}\\text{{ coloreadas}}"
        res = fr(k, total)
        if tipo == "lee_simplifica":
            enun = "¿Qué fracción está coloreada? Escríbela irreducible."
            filas = [(texto, "")]
            pasos = cadena_simplifica(k, total)
            for i, (a, b, c, t) in enumerate(pasos):
                ult = i == len(pasos) - 1
                filas.append(((frc(k, total) + " " if i == 0 else "") + "= "
                              + (f"\\res{{{fr(a, b)}}}" if ult else fr(a, b, c, c)), nota(c, t)))
            a, b = pasos[-1][:2]
            res = fr(a, b)
        else:
            filas = [(texto + f" \\to \\res{{{fr(k, total)}}}", "")]
        sol = tabla([f"{x} & {y}" for x, y in filas])
        return enun, sol, f"$\\res{{{res}}}$", figura(forma, n, k)
    if tipo == "colorea":
        forma, n, k = dato
        enun = f"Colorea ${fr(k, n)}$ de la figura."
        sol = (f"{figura(forma, n, k, 0.8)}\\quad "
               + tabla([f"\\text{{{n} partes: coloreamos }}\\res{{{k}}} & {nota(NUM, 'numerador')}"]))
        return enun, sol, f"Coloreamos $\\res{{{k}}}$ de {n} partes", figura(forma, n, 0)
    if tipo == "decimal":
        a, b, nd = decimal_a_fraccion(dato)
        s = dato.replace(",", "{,}")   # coma decimal sin espacio en modo matemático
        enun = f"Escribe ${s}$ como fracción irreducible."
        ceros = "un 1 y " + ("un cero" if nd == 1 else f"{nd} ceros")
        filas = [(f"{s} = {fr(a, b, None, DEN)}", nota(DEN, f"{nd} decimal{'es' if nd > 1 else ''}: {ceros}"))]
        pasos = cadena_simplifica(a, b)
        for i, (x, y, c, t) in enumerate(pasos):
            ult = i == len(pasos) - 1
            filas.append((f"= " + (f"\\res{{{fr(x, y)}}}" if ult else fr(x, y, c, c)), nota(c, t)))
        if not pasos:
            filas[-1] = (f"{s} = \\res{{{fr(a, b)}}}", filas[-1][1])
        x, y = (pasos[-1][:2] if pasos else (a, b))
        return enun, tabla([f"{p} & {q}" for p, q in filas]), f"$\\res{{{fr(x, y)}}}$", None
    if tipo == "amplifica":
        a, b = dato
        enun = f"Escribe tres fracciones equivalentes a ${fr(a, b)}$ amplificando."
        filas = []
        for i, m in enumerate((2, 3, 4)):
            c = PASO[i]
            filas.append(f"{fr(a, b)} = {fr(f'{a} {col(c, chr(92) + "cdot " + str(m))}', f'{b} {col(c, chr(92) + "cdot " + str(m))}')} "
                         f"= \\res{{{fr(a * m, b * m)}}} & {nota(c, f'multiplicamos por {m}')}")
        res = ", ".join(f"$\\res{{{fr(a * m, b * m)}}}$" for m in (2, 3, 4))
        return enun, tabla(filas), res, None
    if tipo == "simplifica":
        a, b = dato
        enun = f"Simplifica ${fr(a, b)}$ hasta la fracción irreducible."
        pasos = cadena_simplifica(a, b)
        filas = []
        for i, (x, y, c, t) in enumerate(pasos):
            ult = i == len(pasos) - 1
            filas.append(((fr(a, b) + " " if i == 0 else "") + "= " + (f"\\res{{{fr(x, y)}}}" if ult else fr(x, y, c, c)), nota(c, t)))
        x, y = pasos[-1][:2]
        return enun, tabla([f"{p} & {q}" for p, q in filas]), f"$\\res{{{fr(x, y)}}}$", None
    if tipo == "equivalentes":
        (a, b), (c, d) = dato
        enun = f"¿Son equivalentes ${fr(a, b)}$ y ${fr(c, d)}$?"
        p1, p2 = a * d, b * c
        si = p1 == p2
        filas = [f"{col('mpnGreen', a)} \\cdot {col('mpnGreen', d)} = {p1} & {nota('mpnGreen', 'productos cruzados')}",
                 f"{col('mpnAmberText', b)} \\cdot {col('mpnAmberText', c)} = {p2} & ",
                 (f"{p1} = {p2} \\to \\text{{\\textbf{{Sí, son equivalentes}}}}" if si
                  else f"{p1} \\neq {p2} \\to \\text{{\\textbf{{No son equivalentes}}}}") + " & "]
        return enun, tabla(filas), ("\\textbf{Sí, son equivalentes}" if si else "\\textbf{No son equivalentes}"), None
    if tipo == "completa_num":
        (a, b), d = dato
        m = d // b
        enun = f"Completa: ${fr(a, b)} = {fr(r'\ldots', d)}$"
        filas = [f"{d} : {b} = {col('mpnGreen', m)} & {nota('mpnGreen', 'por cuánto se multiplicó abajo')}",
                 f"{a} \\cdot {col('mpnGreen', m)} = {a * m} & {nota('mpnGreen', 'lo mismo arriba')}",
                 f"{fr(a, b)} = " + fr(f"\\res{{{a * m}}}", d) + " & "]
        return enun, tabla(filas), f"$\\res{{{a * m}}}$", None
    if tipo == "completa_den":
        (a, b), c = dato
        m = c // a
        enun = f"Completa: ${fr(c, r'\ldots')} = {fr(a, b)}$"
        filas = [f"{c} : {a} = {col('mpnGreen', m)} & {nota('mpnGreen', 'por cuánto se multiplicó arriba')}",
                 f"{b} \\cdot {col('mpnGreen', m)} = {b * m} & {nota('mpnGreen', 'lo mismo abajo')}",
                 fr(c, f"\\res{{{b * m}}}") + f" = {fr(a, b)} & "]
        return enun, tabla(filas), f"$\\res{{{b * m}}}$", None
    raise ValueError(tipo)


# ---------------------------------------------------------------------------
# Recetas para el generador de exámenes
# ---------------------------------------------------------------------------
FORMAS = [("circulo", n) for n in (3, 4, 5, 6, 8)] + [("barra", n) for n in (3, 4, 5, 6, 7, 8)] + \
         [("rejilla", fc) for fc in ((2, 2), (2, 3), (2, 4), (3, 3), (3, 4), (4, 4))]


def _lee(r, simplifica=False):
    while True:
        forma, n = r.choice(FORMAS)
        t = partes(forma, n)
        k = r.randint(1, t - 1)
        if not simplifica or gcd(k, t) > 1:
            return ("lee_simplifica" if simplifica else "lee", (forma, n, k))


def nivel1(r):
    if r.random() < 0.7:
        return _lee(r)
    forma, n = r.choice([f for f in FORMAS if f[0] != "rejilla"])
    return ("colorea", (forma, n, r.randint(1, n - 1)))


def _decimal(r, dificil=False):
    if dificil:
        # dos decimales y parte entera: la irreducible sale con denominador 4
        return ("decimal", f"{r.randint(1, 4)},{r.choice([25, 75])}")
    nd = r.choice([1, 2])
    if nd == 1:
        return ("decimal", f"{r.randint(0, 2)},{r.choice([2, 4, 5, 6, 8])}")
    return ("decimal", f"{r.randint(0, 1)},{r.choice([25, 75])}")


def nivel2(r):
    tipo = r.choice(["decimal", "amplifica", "simplifica"])
    if tipo == "decimal":
        return _decimal(r)
    if tipo == "amplifica":
        while True:
            a, b = r.randint(1, 2), r.randint(2, 3)   # · 4 abajo no pasa de 12
            if a < b and gcd(a, b) == 1:
                return ("amplifica", (a, b))
    while True:
        a, b = r.randint(1, 8), r.randint(2, 9)
        m = r.choice([4, 6, 8, 9, 10, 12, 15])
        if a < b and gcd(a, b) == 1:
            return ("simplifica", (a * m, b * m))


def nivel3(r):
    tipo = r.choice(["equivalentes", "completa_num", "completa_den", "decimal", "lee_simplifica"])
    if tipo == "decimal":
        return _decimal(r, True)
    if tipo == "lee_simplifica":
        return _lee(r, True)
    while True:
        a, b = r.randint(1, 8), r.randint(2, 9)
        if a < b and gcd(a, b) == 1:
            break
    m = r.randint(2, 6)
    if tipo == "equivalentes":
        c, d = a * m, b * m
        if r.random() < 0.5:   # casi equivalentes: cambia un número
            c += r.choice([-1, 1])
        return ("equivalentes", ((a, b), (c, d)))
    if tipo == "completa_num":
        return ("completa_num", ((a, b), b * m))
    return ("completa_den", ((a, b), a * m))


RECETAS = [
    {"id": "fraccion-y-dibujo", "nivel": 1, "ejemplos": [1, 2, 3, 4, 5, 6],
     "descripcion": "Del dibujo a la fracción y de la fracción al dibujo", "crear": nivel1},
    {"id": "decimales-y-equivalentes", "nivel": 2, "ejemplos": [7, 8, 9, 10, 11, 12],
     "descripcion": "Decimales exactos a fracción; amplificar y simplificar", "crear": nivel2},
    {"id": "son-equivalentes", "nivel": 3, "ejemplos": [13, 14, 15, 16, 17, 18],
     "descripcion": "¿Son equivalentes?, completar fracciones y fracción irreducible", "crear": nivel3},
]


def valido(receta, item, lineas=None, resultado=None):
    tipo, dato = item
    if tipo == "equivalentes":
        (a, b), (c, d) = dato
        return 0 < c and c != d
    if tipo == "decimal":
        a, b, _ = decimal_a_fraccion(dato)
        return a > 0
    return True


def ejercicio(receta, item):
    if not valido(receta, item):
        return None
    enun, sol, res, dib = solucion(*item)
    e = {"enunciado": enun, "solucion": sol, "resumen": res}
    if dib:
        forma, n, k = item[1]
        e["dibujo"] = {"forma": forma, "partes": list(n) if forma == "rejilla" else n,
                       "coloreadas": 0 if item[0] == "colorea" else k, "tikz": dib}
    return e


FICHA_APROBADA = EJERCICIOS
