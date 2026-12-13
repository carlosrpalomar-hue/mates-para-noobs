"""Ejercicios de la ficha funciones-12 · Funciones lineales y constantes (2º ESO). Ficha Nº 125.

Sigue la explicación del vídeo Ql4FhQ9mlgg y de la ficha funciones-02 (3º/4º), sin repetir sus ejercicios:
- Función lineal y = mx + n: m es la pendiente (avanza 1 y sube m) y n la ordenada en el origen (corta al eje Y en (0, n)).
- Si n = 0 es de proporcionalidad directa (Nº 124): pasa por el origen. Si m = 0, y = n es constante: recta horizontal.
- Para representarla: se marca (0, n) y desde ahí se dibuja el escalón de la pendiente.
- Nivel 1: m, n, tipo y gráfica. Nivel 2: de la gráfica, la tabla o los datos a la ecuación.
- Nivel 3: clasificar y problemas en los que n es lo fijo y m lo que se suma (o se resta) cada vez.
"""
from fractions import Fraction as Fr

from recetas.proporcionalidad_directa import d, col
from recetas.funciones_10 import plano, tabla
from recetas.funciones_11 import fr, num, par, P, res, arr

MOTOR = None

FICHA = {
    "id": "funciones-12",
    "titulo": "Funciones lineales y constantes",
    "curso": "2º ESO",
    "bloque": "Funciones y Límites",
    "instruccion": "Di la pendiente, la ordenada en el origen y el tipo, y represéntala",
}

AZUL, VERDE, ROJO, AMBAR, GRIS, NAVY = "mpnBlue", "mpnGreen", "mpnRed", "mpnAmberText", "mpnMuted", "mpnNavy"


def E(tipo, **datos):
    return {"tipo": tipo, **datos, "enunciado": f"{tipo} " + " ".join(f"{k}={v}" for k, v in datos.items())}


def mx(m):
    m = Fr(m)
    if m == 1:
        return "x"
    if m == -1:
        return "-x"
    return f"{fr(m)}x"


def ec(m, n, orden="mn"):
    """y = mx + n (o y = n - 2x si orden = 'nm')."""
    m, n = Fr(m), Fr(n)
    if m == 0:
        return f"y = {fr(n)}"
    if n == 0:
        return f"y = {mx(m)}"
    if orden == "nm":
        return f"y = {fr(n)} {'+' if m > 0 else '-'} {mx(abs(m))}"
    return f"y = {mx(m)} {'+' if n > 0 else '-'} {fr(abs(n))}"


def ecd(m, n):
    """Como ec, pero con decimales exactos (para los problemas: y = 0,5x)."""
    m, n = Fr(m), Fr(n)
    sm = "x" if m == 1 else ("-x" if m == -1 else f"{num(m)}x")
    if m == 0:
        return f"y = {num(n)}"
    if n == 0:
        return f"y = {sm}"
    return f"y = {sm} {'+' if n > 0 else '-'} {num(abs(n))}"


def tipo(m, n):
    if m == 0:
        return r"\textbf{constante}"
    if n == 0:
        return r"\textbf{de proporcionalidad}"
    return r"\textbf{lineal}"


def crece(m):
    return r"\textbf{creciente}" if m > 0 else (r"\textbf{decreciente}" if m < 0 else r"\textbf{constante}")


def grafica(rectas, xr=(-3, 3), escalon=None, puntos=(), w=2.3, h=2.3, nombres=("x", "y"), yr=None):
    """rectas: [(m, n, color)]. escalon: (m, n): desde (0, n) avanza q y sube p."""
    x0, x1 = xr
    if yr is None:
        ys = [m * x + n for m, n, _ in rectas for x in (x0, x1)] + [n for m, n, _ in rectas]
        y0, y1 = int(min(min(ys), -1) // 1), int(-(-max(max(ys), 1) // 1))
        y0, y1 = max(y0, -8), min(y1, 8)
        planas = [n for m, n, _ in rectas if m == 0]          # una recta horizontal no va pegada al borde
        if planas:
            y0, y1 = min(y0, min(planas) - 1), max(y1, max(planas) + 1)
    else:
        y0, y1 = yr

    def paso_bonito(rango):
        for p_ in (1, 2, 5, 10, 20, 25, 50, 100):
            if rango / p_ <= 6:
                return p_
        return 100
    paso_y = 1 if y1 - y0 <= 8 else paso_bonito(y1 - y0)
    paso_x = 1 if x1 - x0 <= 7 else paso_bonito(x1 - x0)
    y0 = (y0 // paso_y) * paso_y
    y1 = -(-y1 // paso_y) * paso_y
    curvas = [([(x0, m * x0 + n), (x1, m * x1 + n)], c, "thick") for m, n, c in rectas]
    pts = list(puntos)
    extra = ""
    if escalon is not None:
        m, n = Fr(escalon[0]), Fr(escalon[1])
        q = m.denominator
        p = m * q
        if m == 0:
            pts += [(0, n, "", VERDE, "")]
        else:
            cs = VERDE if p > 0 else ROJO

            def extra(Pf, q=q, p=p, cs=cs, n=n):
                return (rf"\draw[{GRIS}, thick] {Pf(0, n)} -- {Pf(q, n)};"
                        rf"\draw[{cs}, very thick] {Pf(q, n)} -- {Pf(q, n + p)} node[midway, right=1pt, font=\tiny] "
                        rf"{{\color{{{cs}}}${'+' if p > 0 else ''}{d(p)}$}};")
            pts += [(0, n, "", VERDE, ""), (q, n + p, "", ROJO, "")]
    return plano((x0, x1), (y0, y1), curvas, puntos=pts, w=w, h=h, paso=(paso_x, paso_y),
                 nombres=nombres, extra=extra, rejilla=(paso_x if paso_x > 2 else 1, paso_y if paso_y > 2 else 1))


# ---------------------------------------------------------------------------
# Ejercicios de la ficha
# ---------------------------------------------------------------------------
EJERCICIOS = {
    # Nivel 1: m, n, tipo y gráfica
    1: E("mn", m=2, n=3),
    2: E("mn", m=-1, n=4),
    3: E("mn", m=0, n=3),
    4: E("mn", m=-2, n=5, orden="nm"),
    5: E("mn", m=Fr(1, 2), n=-2),
    6: E("mn", m=-3, n=0),
    # Nivel 2: de la gráfica, la tabla o los datos a la ecuación
    7: E("graf", m=2, n=-1, px=2),
    8: E("graf", m=Fr(-2, 3), n=3, px=3),
    9: E("graf", m=0, n=-2, px=2),
    10: E("tabla", m=3, n=5, xs=(0, 1, 2, 3)),
    11: E("tabla", m=-2, n=3, xs=(1, 2, 3)),
    12: E("datos", m=-3, n=2, q=(-1, 4)),
    # Nivel 3: clasificar y problemas
    13: E("clasifica", fs=((0, 7), (2, 0), (-1, 1), (Fr(1, 2), -3))),
    14: E("gimnasio", fijo=20, cuota=15, meses=6, dinero=200),
    15: E("vela", alto=20, gasto=2, horas=3),
    16: E("tarifa", plana=10, minuto=Fr(1, 2)),
    17: E("agua", ini=15, sube=5, meta=100),
    18: E("alquiler", fijo=30, dia_a=10, dia_b=20),
}


def resolver(e):
    """(enunciado, filas, gráfica de la solución, resumen, gráfica del enunciado)."""
    t = e["tipo"]
    if t == "mn":
        m, n = Fr(e["m"]), Fr(e["n"])
        en = f"${ec(m, n, e.get('orden', 'mn'))}$"
        filas = []
        if e.get("orden") == "nm":
            filas.append(f"\\text{{Ordenamos: }} {ec(m, n)}")
        filas.append(f"{res(f'm = {fr(m)}')},\\quad {res(f'n = {fr(n)}')}")
        if m == 0:
            filas.append(f"m = 0:\\enskip {tipo(m, n)}")
            filas.append(r"\text{recta horizontal}")
            filas.append(f"\\text{{todos sus puntos, }} y = {fr(n)}")
        else:
            q, p = m.denominator, m * m.denominator
            filas.append(f"{tipo(m, n)},\\ {crece(m)}")
            filas.append(f"\\text{{corta al eje Y en }} {P(0, n)}")
            filas.append(f"\\text{{avanza {q}, {'sube' if p > 0 else 'baja'} {d(abs(p))}}}")
        xr = (-3, 3) if (m.denominator <= 1 and abs(m) <= 2) or m == 0 else ((-2, 2) if m.denominator == 1 else (-2, 4))
        g = "LADO" + grafica([(m, n, NAVY)], xr=xr, escalon=(m, n), w=2.0, h=2.0)
        return en, filas, g, f"${res(f'm = {fr(m)}')}$, ${res(f'n = {fr(n)}')}$, {tipo(m, n)}", ""
    if t == "graf":
        m, n, px = Fr(e["m"]), Fr(e["n"]), e["px"]
        py = m * px + n
        g = grafica([(m, n, NAVY)], xr=(-1, 4), puntos=[(0, n, "", VERDE, ""), (px, py, "", ROJO, "")], w=2.2, h=2.2,
                    yr=(min(n, py, 0) - 1, max(n, py, 0) + 1) if m == 0 else None)
        en = r"Escribe la ecuación de la recta de la gráfica."
        if m == 0:
            filas = [f"\\text{{Recta horizontal: todos los puntos tienen }} y = {fr(n)}", res(ec(m, n))]
        else:
            filas = [f"\\text{{Corta al eje Y en }} {P(0, n)}:\\enskip n = {fr(n)}",
                     f"\\text{{De }} {P(0, n)} \\text{{ a }} {P(px, py)}\\text{{: avanza {px}, {'sube' if py > n else 'baja'} {d(abs(py - n))}}}",
                     f"m = {d(py - n)} : {px} = {fr(m)}\\enskip\\Rightarrow\\enskip {res(ec(m, n))}"]
        return en, filas, "", f"${res(ec(m, n))}$", g
    if t == "tabla":
        m, n, xs = Fr(e["m"]), Fr(e["n"]), e["xs"]
        ys = [m * x + n for x in xs]
        en = r"Escribe la ecuación de la función lineal de esta tabla.\par\nobreak\vspace{3pt}" + tabla(xs, ys)
        salto = ys[1] - ys[0]
        filas = [f"\\text{{Cada vez que $x$ avanza 1, $y$ {'sube' if salto > 0 else 'baja'} {d(abs(salto))}:}}\\enskip m = {fr(m)}"]
        if xs[0] == 0:
            filas.append(f"\\text{{Para }} x = 0,\\ y = {fr(n)}:\\enskip n = {fr(n)}")
        else:
            filas.append(f"\\text{{Volvemos a }} x = 0\\text{{: }} {fr(ys[0])} {'-' if m > 0 else '+'} {fr(abs(m))} = {fr(n)}:\\enskip n = {fr(n)}")
        filas.append(res(ec(m, n)))
        return en, filas, "", f"${res(ec(m, n))}$", ""
    if t == "datos":
        m, n, (a, b) = Fr(e["m"]), Fr(e["n"]), e["q"]
        ok = m * a + n == b
        en = (f"Una recta tiene pendiente ${fr(m)}$ y corta al eje Y en ${fr(n)}$. Escribe su ecuación. ¿Pasa por el punto ${P(a, b)}$?")
        filas = [f"m = {fr(m)},\\ n = {fr(n)}\\enskip\\Rightarrow\\enskip {res(ec(m, n))}",
                 f"x = {fr(a)}:\\enskip y = {fr(m)} \\cdot {par(a)} {'+' if n > 0 else '-'} {fr(abs(n))} = {col(VERDE if ok else ROJO, fr(m * a + n))}"
                 + (f" = {fr(b)}\\ \\checkmark\\ \\text{{\\textbf{{sí}}}}" if ok else f" \\neq {fr(b)}\\ \\text{{\\textbf{{no}}}}")]
        return en, filas, "", f"${res(ec(m, n))}$; \\textbf{{{'sí' if ok else 'no'}}}", ""
    if t == "clasifica":
        fs = [(Fr(m), Fr(n)) for m, n in e["fs"]]
        en = ("Di de qué tipo es cada función: lineal, de proporcionalidad o constante. ¿Cuál pasa por el origen? "
              + ",\\ ".join(f"${ecd(m, n)}$" for m, n in fs))
        filas = [f"{ecd(m, n)}:\\enskip m = {num(m)},\\ n = {num(n)}\\ \\Rightarrow\\ {tipo(m, n)}" for m, n in fs]
        orig = [ecd(m, n) for m, n in fs if n == 0]
        filas.append(f"\\text{{Pasa por el origen la que tiene }} n = 0\\text{{: }} {res(orig[0])}")
        resumen = ", ".join(tipo(m, n) for m, n in fs)
        return en, filas, "", resumen + f"; origen: ${res(orig[0])}$", ""
    if t == "gimnasio":
        a, c, mes, din = e["fijo"], e["cuota"], e["meses"], e["dinero"]
        k = Fr(din - a, c)
        assert k.denominator == 1
        en = (f"Un gimnasio cobra ${a}$~€ de matrícula y ${c}$~€ cada mes. Escribe la ecuación de lo que pagas, $y$, en $x$ meses. "
              f"¿Cuánto pagas en ${mes}$ meses? ¿Cuántos meses puedes ir con ${din}$~€? ¿Qué significan $m$ y $n$?")
        filas = [f"\\text{{Lo fijo es }} n = {a}\\text{{; lo de cada mes, }} m = {c}:\\enskip {res(ecd(c, a))}",
                 f"x = {mes}:\\enskip y = {c} \\cdot {mes} + {a} = {res(f'{c * mes + a}\\ \\text{{€}}')}",
                 f"y = {din}:\\enskip {c}x + {a} = {din} \\Rightarrow {c}x = {din - a} \\Rightarrow {res(f'x = {d(k)}\\ \\text{{meses}}')}",
                 r"\text{$n$ es la matrícula y $m$, la cuota de cada mes.}"]
        return en, filas, "", f"${res(ecd(c, a))}$; ${res(f'{c * mes + a}\\ \\text{{€}}')}$; ${res(f'x = {d(k)}\\ \\text{{meses}}')}$", ""
    if t == "vela":
        L, g_, h = e["alto"], e["gasto"], e["horas"]
        fin = Fr(L, g_)
        assert fin.denominator == 1
        en = (f"Una vela mide ${L}$~cm y cada hora encendida se gasta ${g_}$~cm. Escribe la ecuación de su altura $y$ a las $x$ horas. "
              f"¿Cuánto mide a las ${h}$ horas? ¿Cuándo se acaba? ¿Es creciente o decreciente?")
        filas = [f"n = {L}\\text{{ (al empezar)}},\\ m = -{g_}\\text{{ (baja {g_} cada hora)}}",
                 res(ecd(-g_, L)),
                 f"x = {h}:\\enskip y = -{g_} \\cdot {h} + {L} = {res(f'{L - g_ * h}\\ \\text{{cm}}')}",
                 f"y = 0:\\enskip -{g_}x + {L} = 0 \\Rightarrow {g_}x = {L} \\Rightarrow {res(f'x = {d(fin)}\\ \\text{{h}}')}",
                 r"m < 0:\enskip \textbf{decreciente}"]
        return en, filas, "", (f"${res(ecd(-g_, L))}$; ${res(f'{L - g_ * h}\\ \\text{{cm}}')}$; ${res(f'x = {d(fin)}\\ \\text{{h}}')}$; "
                               r"\textbf{decreciente}"), ""
    if t == "tarifa":
        pl, pm = e["plana"], Fr(e["minuto"])
        k = Fr(pl) / pm
        assert k.denominator == 1
        en = (f"Una tarifa de móvil cuesta ${pl}$~€ al mes hables lo que hables. Otra cobra ${num(pm)}$~€ por minuto. "
              "Escribe la ecuación de cada una y represéntalas. ¿A partir de cuántos minutos sale mejor la tarifa plana?")
        filas = [f"{col(AZUL, r'\text{Plana: }')} {res(f'y = {pl}')}\\ \\text{{(constante)}},\\quad {col(AMBAR, r'\text{por minutos: }')} {res(ecd(pm, 0))}",
                 f"\\text{{Cuestan lo mismo si }} {num(pm)}x = {pl} \\Rightarrow x = {pl} : {num(pm)} = {d(k)}",
                 f"\\text{{Con más de {d(k)} minutos, mejor la plana: }} {res(f'{d(k)}\\ \\text{{min}}')}"]
        g = grafica([(0, pl, AZUL), (pm, 0, AMBAR)], xr=(0, 2 * int(k)), yr=(0, 2 * pl), w=2.6, h=2.0,
                    puntos=[(k, pl, "", ROJO, "")], nombres=(r"\text{min}", r"\text{€}"))
        return en, filas, g, f"${res(f'y = {pl}')}$, ${res(ecd(pm, 0))}$; ${res(f'{d(k)}\\ \\text{{min}}')}$", ""
    if t == "agua":
        a, s, meta = e["ini"], e["sube"], e["meta"]
        k = Fr(meta - a, s)
        assert k.denominator == 1
        en = (f"Ponemos a calentar agua que está a ${a}$~°C y su temperatura sube ${s}$~°C cada minuto. "
              f"Escribe la ecuación de la temperatura $y$ a los $x$ minutos. ¿Cuándo llega a ${meta}$~°C, y hierve?")
        filas = [f"n = {a},\\ m = {s}:\\enskip {res(ecd(s, a))}",
                 f"y = {meta}:\\enskip {s}x + {a} = {meta} \\Rightarrow {s}x = {meta - a} \\Rightarrow {res(f'x = {d(k)}\\ \\text{{min}}')}"]
        return en, filas, "", f"${res(ecd(s, a))}$; ${res(f'x = {d(k)}\\ \\text{{min}}')}$", ""
    if t == "alquiler":
        a, ma, mb = e["fijo"], e["dia_a"], e["dia_b"]
        k = Fr(a, mb - ma)
        assert k.denominator == 1
        en = (f"Para alquilar una furgoneta, la empresa A cobra ${a}$~€ fijos y ${ma}$~€ por día, y la empresa B, ${mb}$~€ por día. "
              "Escribe la ecuación de cada una. ¿Cuántos días hay que alquilarla para que cuesten lo mismo? ¿Cuál conviene para 5 días?")
        ca, cb = ma * 5 + a, mb * 5
        mejor = "A" if ca < cb else "B"
        filas = [f"{col(AZUL, r'\text{A: }')} {res(ecd(ma, a))}\\ \\text{{(lineal)}},\\quad {col(AMBAR, r'\text{B: }')} {res(ecd(mb, 0))}\\ \\text{{(proporcionalidad)}}",
                 f"{ma}x + {a} = {mb}x \\Rightarrow {a} = {mb - ma}x \\Rightarrow {res(f'x = {d(k)}\\ \\text{{días}}')}",
                 f"x = 5:\\enskip A = {ca}\\ \\text{{€}},\\ B = {cb}\\ \\text{{€}}:\\enskip \\text{{conviene la }}\\textbf{{{mejor}}}"]
        g = grafica([(ma, a, AZUL), (mb, 0, AMBAR)], xr=(0, 6), yr=(0, 120), w=2.6, h=2.0,
                    puntos=[(k, mb * k, "", ROJO, "")], nombres=(r"\text{días}", r"\text{€}"))
        return en, filas, g, (f"A: ${res(ecd(ma, a))}$, B: ${res(ecd(mb, 0))}$; ${res(f'x = {d(k)}\\ \\text{{días}}')}$; "
                              f"\\textbf{{{mejor}}}"), ""
    raise ValueError(t)


def solucion(e):
    en, filas, graf_sol, resumen, graf_en = resolver(e)
    if graf_en:
        en = (f"\\begin{{minipage}}[t]{{0.56\\linewidth}}\\raggedright {en}\\end{{minipage}}\\hfill"
              f"\\begin{{minipage}}[t]{{0.42\\linewidth}}\\centering {graf_en}\\end{{minipage}}")
    sol = arr(filas)
    if graf_sol.startswith("LADO"):
        return en, (f"\\begin{{minipage}}[t]{{0.6\\linewidth}}{sol}\\end{{minipage}}\\hfill"
                    f"\\begin{{minipage}}[t]{{0.38\\linewidth}}\\centering {graf_sol[4:]}\\end{{minipage}}"), resumen
    if graf_sol:
        sol += r"\par\nobreak\vspace{3pt}{\centering " + graf_sol + r"\par}"
    return en, sol, resumen


# ---------------------------------------------------------------------------
# Recetas para el generador de exámenes
# ---------------------------------------------------------------------------
MS = [1, 2, 3, -1, -2, -3, Fr(1, 2), Fr(-1, 2), Fr(1, 3), Fr(-1, 3), Fr(3, 2), Fr(-3, 2), 0]


def nivel1(r):
    m = r.choice(MS + [0, 2, -2])
    n = r.choice([v for v in range(-5, 6)])
    if m == 0 and n == 0:
        n = r.choice([-3, 2, 4])
    return E("mn", m=m, n=n, orden=r.choice(["mn", "mn", "nm"]))


def nivel2(r):
    t = r.choice(["graf", "graf", "tabla", "tabla", "datos"])
    if t == "graf":
        m = r.choice([1, 2, -1, -2, Fr(1, 2), Fr(-1, 2), Fr(2, 3), Fr(-2, 3), 0])
        px = m.denominator if Fr(m).denominator > 1 else r.choice([1, 2, 3])
        n = r.randint(-3, 3)
        if abs(m * px + n) > 5:
            n = 0
        return E("graf", m=m, n=n, px=px)
    if t == "tabla":
        m, n = r.choice([2, 3, 4, 5, -2, -3, -4]), r.randint(-6, 8)
        xs = (0, 1, 2, 3) if r.random() < 0.5 else tuple(range(k := r.randint(1, 3), k + 3))
        return E("tabla", m=m, n=n, xs=xs)
    m, n = r.choice([2, 3, 4, -2, -3, -1, 5]), r.choice([v for v in range(-6, 7) if v])
    a = r.randint(-3, 4)
    b = m * a + n + (0 if r.random() < 0.5 else r.choice([-2, -1, 1, 2]))
    return E("datos", m=m, n=n, q=(a, b))


def nivel3(r):
    t = r.choice(["clasifica", "gimnasio", "vela", "tarifa", "agua", "alquiler"])
    if t == "clasifica":
        fs = [(0, r.randint(2, 9)), (r.choice([2, 3, -2, 4]), 0), (r.choice([-1, -2, 3]), r.randint(1, 6)),
              (r.choice([Fr(1, 2), Fr(3, 2)]), -r.randint(1, 5))]
        r.shuffle(fs)
        return E(t, fs=tuple(fs))
    if t == "gimnasio":
        a, c = r.choice([10, 20, 25, 30, 40, 50]), r.choice([10, 15, 20, 25, 30])
        return E(t, fijo=a, cuota=c, meses=r.randint(2, 12), dinero=a + c * r.randint(3, 15))
    if t == "vela":
        g_ = r.choice([1, 2, 3, 4, 5])
        L = g_ * r.randint(5, 12)
        return E(t, alto=L, gasto=g_, horas=r.randint(1, L // g_ - 1))
    if t == "tarifa":
        pm = r.choice([Fr(1, 2), Fr(1, 5), Fr(1, 4), Fr(1, 10), 1])
        pl = int(pm * r.choice([20, 40, 60, 80, 100])) or 10
        if (Fr(pl) / pm).denominator != 1:
            pl = 10
        return E(t, plana=pl, minuto=pm)
    if t == "agua":
        s = r.choice([2, 4, 5, 10])
        a = 100 - s * r.randint(8, 20)
        return E(t, ini=a, sube=s, meta=100)
    ma = r.choice([5, 10, 15])
    mb = ma + r.choice([5, 10])
    a = (mb - ma) * r.randint(2, 5)
    return E(t, fijo=a, dia_a=ma, dia_b=mb)


RECETAS = [
    {"id": "lineal-m-n-grafica", "nivel": 1, "ejemplos": [1, 2, 3, 4, 5, 6],
     "descripcion": "y = mx + n: pendiente, ordenada en el origen, tipo y gráfica", "crear": nivel1},
    {"id": "lineal-a-ecuacion", "nivel": 2, "ejemplos": [7, 8, 9, 10, 11, 12],
     "descripcion": "De la gráfica, la tabla o los datos a la ecuación y = mx + n", "crear": nivel2},
    {"id": "lineal-problemas", "nivel": 3, "ejemplos": [13, 14, 15, 16, 17, 18],
     "descripcion": "Clasificar funciones y problemas con funciones lineales y constantes", "crear": nivel3},
]


def valido(receta, item, lineas=None, resultado=None):
    try:
        solucion(item)
    except (AssertionError, ValueError, KeyError, IndexError, ZeroDivisionError):
        return False
    return True


def ejercicio(receta, item):
    if not valido(receta, item):
        return None
    e, sol, res_ = solucion(item)
    return {"enunciado": e, "solucion": sol, "resumen": res_}


FICHA_APROBADA = EJERCICIOS
