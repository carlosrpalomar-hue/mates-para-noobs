"""Ejercicios de la ficha trigonometria-01 · Razones trigonométricas de un ángulo agudo (4º ESO). Ficha Nº 145, sin vídeo.

Primera de las cinco fichas de trigonometría de 4º (145 razones, 189 relaciones y notables, 190 de 0° a 360°,
191 triángulos rectángulos, 192 no rectángulos). Bloque nuevo «Trigonometría».
- N1: sen, cos y tg en un triángulo dibujado (con Pitágoras en el 3 y el 4; los dos ángulos en el 6).
- N2: calculadora (razones a 4 decimales y ángulos en grados y minutos), «solo depende del ángulo», razonar.
- N3: de la razón al triángulo (hallar lados), dibujar un ángulo dada su tangente y la diagonal de un rectángulo.
Colores fijos: cateto opuesto en rojo, contiguo en azul, hipotenusa en verde, Pitágoras en ámbar;
los mismos colores en el triángulo de la solución y en las fracciones de los pasos.
Todos los números se comprueban con math (assert) al generar la ficha.
"""
import math
from fractions import Fraction as Fr

MOTOR = None

FICHA = {
    "id": "trigonometria-01",
    "titulo": "Razones trigonométricas de un ángulo agudo",
    "curso": "4º ESO",
    "bloque": "Trigonometría",
    "instruccion": "Calcula las razones trigonométricas",
}

OPc, COc, HIc, PIc, NAV = "mpnRed", "mpnBlue", "mpnGreen", "mpnAmberText", "mpnNavy"


def col(c, t):
    return rf"{{\color{{{c}}}{t}}}"


OP, CO, HI, PI = (lambda t: col(OPc, t)), (lambda t: col(COc, t)), (lambda t: col(HIc, t)), (lambda t: col(PIc, t))
SEN, COS, TG = r"\operatorname{sen}", r"\cos", r"\operatorname{tg}"


def nota(*partes):
    """partes: (color o None, texto)."""
    return r"{\scriptstyle " + "".join(rf"\text{{\color{{{c}}}{t}}}" if c else rf"\text{{{t}}}" for c, t in partes) + "}"


NSEN = nota((OPc, "opuesto"), (None, " / "), (HIc, "hipotenusa"))
NCOS = nota((COc, "contiguo"), (None, " / "), (HIc, "hipotenusa"))
NTG = nota((OPc, "opuesto"), (None, " / "), (COc, "contiguo"))


def filas(rows):
    out = [f"{t} & {n}" for t, n in rows]
    s = out[0]
    for a, b in zip(out, out[1:]):
        s += (r" \\[7pt] " if ("frac" in a or "frac" in b) else r" \\[4pt] ") + b
    return r"{\renewcommand{\arraystretch}{1.1}$\begin{array}[t]{@{}l@{\enskip}l@{}}" + s + r"\end{array}$}"


def dec(x, n=4):
    return f"{x:.{n}f}".replace(".", "{,}")


def gm(grados):
    g = int(grados)
    m = round((grados - g) * 60)
    if m == 60:
        g, m = g + 1, 0
    return rf"{g}^\circ\,{m}'"


def fr(f):
    f = Fr(f)
    return rf"\tfrac{{{f.numerator}}}{{{f.denominator}}}" if f.denominator != 1 else str(f.numerator)


def pol(x, y, ang, r):
    return f"({x + r * math.cos(math.radians(ang)):.3f},{y + r * math.sin(math.radians(ang)):.3f})"


# ── triángulo rectángulo: ángulo recto en C=(0,0), α en B=(w,0), A=(0,h) ──
def tri(w, h, lw="", lh="", lhip="", sol=False, beta=False, maxw=2.3, maxh=1.5, alfa=True):
    if sol:
        maxw, maxh = min(maxw, 2.1), min(maxh, 1.15)
    k = min(maxw / w, maxh / h)
    W, H = w * k, h * k
    th = math.degrees(math.atan2(h, w))
    cO, cC, cH = (OPc, COc, HIc) if sol else (NAV, NAV, NAV)
    t = [r"\begin{tikzpicture}[baseline={([yshift=-1.6ex]current bounding box.north)}, line join=round]"]
    t.append(rf"\draw[{cC}, thick] (0,0) -- ({W:.3f},0);")
    t.append(rf"\draw[{cO}, thick] (0,0) -- (0,{H:.3f});")
    t.append(rf"\draw[{cH}, thick] (0,{H:.3f}) -- ({W:.3f},0);")
    t.append(r"\draw[mpnMuted] (0.16,0) -- (0.16,0.16) -- (0,0.16);")
    if alfa:
        t.append(rf"\draw[mpnAmberText] ({W:.3f},0) ++(180:0.32) arc (180:{180 - th:.2f}:0.32);")
        t.append(rf"\node[mpnAmberText, inner sep=0pt] at {pol(W, 0, 180 - th / 2, 0.52)} {{\scriptsize$\alpha$}};")
    if beta:
        t.append(rf"\draw[mpnAmberText] (0,{H:.3f}) ++(270:0.32) arc (270:{360 - th:.2f}:0.32);")
        t.append(rf"\node[mpnAmberText, inner sep=0pt] at {pol(0, H, 270 + (90 - th) / 2, 0.54)} {{\scriptsize$\beta$}};")
    if lw:
        t.append(rf"\node[below, inner sep=2pt, text={cC}] at ({W / 2:.3f},0) {{\scriptsize${lw}$}};")
    if lh:
        t.append(rf"\node[left, inner sep=2pt, text={cO}] at (0,{H / 2:.3f}) {{\scriptsize${lh}$}};")
    if lhip:
        t.append(rf"\node[above right, inner sep=1pt, text={cH}] at ({W / 2:.3f},{H / 2:.3f}) {{\scriptsize${lhip}$}};")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


def semejantes():
    """Triángulos 3-4-5 y 6-8-10 con el mismo ángulo α en B."""
    k = 0.27
    t = [r"\begin{tikzpicture}[baseline={([yshift=-1.6ex]current bounding box.north)}, line join=round]"]
    t.append(rf"\draw[{COc}, thick] (0,0) -- ({8 * k},0); \draw[{OPc}, thick] (0,0) -- (0,{6 * k}); \draw[{HIc}, thick] (0,{6 * k}) -- ({8 * k},0);")
    t.append(rf"\draw[{OPc}, thick, dashed] ({4 * k},0) -- ({4 * k},{3 * k});")
    t.append(r"\draw[mpnMuted] (0.16,0) -- (0.16,0.16) -- (0,0.16);")
    th = math.degrees(math.atan2(3, 4))
    t.append(rf"\draw[mpnAmberText] ({8 * k},0) ++(180:0.32) arc (180:{180 - th:.2f}:0.32);")
    t.append(rf"\node[mpnAmberText] at {pol(8 * k, 0, 180 - th / 2, 0.52)} {{\scriptsize$\alpha$}};")
    t.append(rf"\node[left, text={OPc}, inner sep=2pt] at (0,{3 * k}) {{\scriptsize$6$}};")
    t.append(rf"\node[right, text={OPc}, inner sep=1pt] at ({4 * k},{1.5 * k}) {{\scriptsize$3$}};")
    t.append(rf"\node[above right, text={HIc}, inner sep=1pt] at ({4 * k},{3 * k}) {{\scriptsize$10$}};")
    t.append(rf"\node[below, text={HIc}, inner sep=1pt] at ({6.6 * k},{1.2 * k}) {{\scriptsize$5$}};")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


def rectangulo(sol=False):
    k = 0.15
    c = HIc if sol else NAV
    th = math.degrees(math.atan2(8, 15))
    t = [r"\begin{tikzpicture}[baseline={([yshift=-1.6ex]current bounding box.north)}, line join=round]"]
    t.append(rf"\draw[{COc if sol else NAV}, thick] (0,0) -- ({15 * k},0);")
    t.append(rf"\draw[{NAV}, thick] ({15 * k},0) -- ({15 * k},{8 * k}) -- (0,{8 * k}) -- (0,0);")
    if sol:
        t.append(rf"\draw[{OPc}, thick] ({15 * k},0) -- ({15 * k},{8 * k});")
    t.append(rf"\draw[{c}, thick] (0,0) -- ({15 * k},{8 * k});")
    t.append(rf"\draw[mpnAmberText] (0.38,0) arc (0:{th:.2f}:0.38);")
    t.append(rf"\node[mpnAmberText] at ({th / 2:.2f}:0.6) {{\scriptsize$\alpha$}};")
    t.append(rf"\node[below, inner sep=2pt, text={COc if sol else NAV}] at ({7.5 * k},0) {{\scriptsize$15$}};")
    t.append(rf"\node[right, inner sep=2pt, text={OPc if sol else NAV}] at ({15 * k},{4 * k}) {{\scriptsize$8$}};")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


def al_lado(cuerpo, dibujo, ancho=None):
    """Pasos a todo el ancho; debajo, «Solución: …» a la izquierda y el dibujo a la derecha."""
    pasos_, _, sol_ = cuerpo.partition(r"\par\nobreak\vspace{3pt}")
    dib = dibujo.replace("baseline={([yshift=-1.6ex]current bounding box.north)}", "baseline=(current bounding box.center)")
    return (pasos_ + r"\par\nobreak\vspace{4pt}\begin{minipage}[c]{0.5\linewidth}\raggedright " + sol_ + r"\end{minipage}\hfill"
            r"\begin{minipage}[c]{0.48\linewidth}\centering " + dib + r"\end{minipage}")


def R(t):
    return rf"$\res{{{t}}}$"


def razones(op, co, hi, so, sc, st):
    """Tres filas sen/cos/tg con los lados en color y el resultado simplificado."""
    return [(rf"{SEN}\alpha = \dfrac{{{OP(op)}}}{{{HI(hi)}}}" + (f" = {so}" if so else ""), NSEN),
            (rf"{COS}\alpha = \dfrac{{{CO(co)}}}{{{HI(hi)}}}" + (f" = {sc}" if sc else ""), NCOS),
            (rf"{TG}\alpha = \dfrac{{{OP(op)}}}{{{CO(co)}}}" + (f" = {st}" if st else ""), NTG)]


def tres(a, b, c):
    return R(a) + ", " + R(b) + ", " + R(c)


def sol(i):
    """Devuelve (enunciado, solución, resumen)."""
    if i in (1, 2, 5):
        w, h, hp = {1: (4, 3, 5), 2: (5, 12, 13), 5: (15, 8, 17)}[i]
        assert w * w + h * h == hp * hp
        s, c, t = fr(Fr(h, hp)), fr(Fr(w, hp)), fr(Fr(h, w))
        rows = razones(str(h), str(w), str(hp), "", "", "")
        res = tres(s.replace("tfrac", "dfrac"), c.replace("tfrac", "dfrac"), t.replace("tfrac", "dfrac"))
        cuerpo = filas(rows) + r"\par\nobreak\vspace{3pt}Solución: " + res + "."
        return (tri(w, h, str(w), str(h), str(hp)), al_lado(cuerpo, tri(w, h, str(w), str(h), str(hp), sol=True)), res)
    if i == 3:
        assert 6 ** 2 + 8 ** 2 == 10 ** 2
        rows = [(PI(r"c = \sqrt{10^2 - 6^2} = \sqrt{64} = 8"), nota((PIc, "Pitágoras: el cateto que falta")))]
        rows += razones("8", "6", "10", r"\dfrac{4}{5}", r"\dfrac{3}{5}", r"\dfrac{4}{3}")
        res = tres(r"\dfrac{4}{5}", r"\dfrac{3}{5}", r"\dfrac{4}{3}")
        enun = r"\parbox[t]{\linewidth}{\raggedright Halla antes el otro cateto.\par\vspace{2pt}" + tri(6, 8, "6", "", "10") + "}"
        return enun, al_lado(filas(rows) + r"\par\nobreak\vspace{3pt}Solución: " + res + ".", tri(6, 8, "6", "8", "10", sol=True)), res
    if i == 4:
        rows = [(PI(r"h = \sqrt{1^2 + 2^2} = \sqrt{5}"), nota((PIc, "Pitágoras: la hipotenusa")))]
        rows += razones("1", "2", r"\sqrt{5}", r"\dfrac{\sqrt{5}}{5}", r"\dfrac{2\sqrt{5}}{5}", r"\dfrac{1}{2}")
        res = tres(r"\dfrac{\sqrt{5}}{5}", r"\dfrac{2\sqrt{5}}{5}", r"\dfrac{1}{2}")
        enun = r"\parbox[t]{\linewidth}{\raggedright Halla antes la hipotenusa.\par\vspace{2pt}" + tri(2, 1, "2", "1", "") + "}"
        cuerpo = filas(rows)
        cuerpo += r"\par\nobreak\vspace{3pt}Solución: " + res + "."
        return enun, al_lado(cuerpo, tri(2, 1, "2", "1", r"\sqrt{5}", sol=True)), res
    if i == 6:
        assert 7 ** 2 + 24 ** 2 == 25 ** 2
        rows = [(rf"{SEN}\alpha = \dfrac{{{OP('7')}}}{{{HI('25')}}} = {COS}\beta", nota((None, "el opuesto de $\\alpha$ es el contiguo de $\\beta$"))),
                (rf"{COS}\alpha = \dfrac{{{CO('24')}}}{{{HI('25')}}} = {SEN}\beta", nota((None, "y al revés"))),
                (rf"{TG}\alpha = \dfrac{{{OP('7')}}}{{{CO('24')}}},\quad {TG}\beta = \dfrac{{{CO('24')}}}{{{OP('7')}}}", nota((None, "una es la inversa de la otra")))]
        res = r"$\alpha$: " + tres(r"\dfrac{7}{25}", r"\dfrac{24}{25}", r"\dfrac{7}{24}") + r"\par $\beta$: " + tres(r"\dfrac{24}{25}", r"\dfrac{7}{25}", r"\dfrac{24}{7}")
        enun = r"\parbox[t]{\linewidth}{\raggedright Razones de $\alpha$ y de $\beta$.\par\vspace{2pt}" + tri(24, 7, "24", "7", "25", beta=True) + "}"
        return enun, al_lado(filas(rows) + r"\par\nobreak\vspace{3pt}Solución: " + res + ".", tri(24, 7, "24", "7", "25", sol=True, beta=True), 0.66), res
    if i == 7:
        v = [math.sin(math.radians(35)), math.cos(math.radians(62)), math.tan(math.radians(18))]
        assert [dec(x) for x in v] == ["0{,}5736", "0{,}4695", "0{,}3249"]
        rows = [(col(COc, rf"{SEN} 35^\circ \approx {dec(v[0])}"), nota((COc, "tecla sin, en modo DEG"))),
                (col(OPc, rf"{COS} 62^\circ \approx {dec(v[1])}"), nota((OPc, "tecla cos"))),
                (col(HIc, rf"{TG} 18^\circ \approx {dec(v[2])}"), nota((HIc, "tecla tan; redondeamos a 4 decimales")))]
        res = tres(dec(v[0]), dec(v[1]), dec(v[2]))
        return (rf"Con la calculadora, halla ${SEN} 35^\circ$, ${COS} 62^\circ$ y ${TG} 18^\circ$.",
                filas(rows) + r"\par\nobreak\vspace{3pt}Solución: " + res + ".", res)
    if i == 8:
        v = [math.degrees(math.asin(0.6)), math.degrees(math.acos(0.25)), math.degrees(math.atan(2.5))]
        rows = [(col(COc, rf"\alpha = {SEN}^{{-1}}\, 0{{,}}6 \approx {gm(v[0])}"), nota((COc, "tecla sin$^{-1}$ (SHIFT sin)"))),
                (col(OPc, rf"\alpha = {COS}^{{-1}}\, 0{{,}}25 \approx {gm(v[1])}"), nota((OPc, "tecla cos$^{-1}$"))),
                (col(HIc, rf"\alpha = {TG}^{{-1}}\, 2{{,}}5 \approx {gm(v[2])}"), nota((HIc, "tecla tan$^{-1}$; ° ′ ″ para pasar a minutos")))]
        res = tres(gm(v[0]), gm(v[1]), gm(v[2]))
        return (rf"Halla el ángulo agudo $\alpha$ si ${SEN}\alpha = 0{{,}}6$; si ${COS}\alpha = 0{{,}}25$; si ${TG}\alpha = 2{{,}}5$.",
                filas(rows) + r"\par\nobreak\vspace{3pt}Solución: " + res + ".", res)
    if i == 9:
        a = math.degrees(math.atan(6 / 8))
        rows = [(rf"{TG}\alpha = \dfrac{{{OP('6')}}}{{{CO('8')}}} = 0{{,}}75", NTG),
                (col(PIc, rf"\alpha = {TG}^{{-1}}\, 0{{,}}75 \approx {gm(a)}"), nota((PIc, "tecla tan$^{-1}$")))]
        res = R(gm(a))
        return ("Los catetos de un triángulo rectángulo miden $6$ y $8$ cm. Halla el ángulo opuesto al cateto de $6$ cm.",
                al_lado(filas(rows) + r"\par\nobreak\vspace{3pt}Solución: " + res + ".", tri(8, 6, "8", "6", "", sol=True)), res)
    if i == 10:
        assert Fr(3, 5) == Fr(6, 10)
        rows = [(rf"\text{{Pequeño: }} {SEN}\alpha = \dfrac{{{OP('3')}}}{{{HI('5')}}} = 0{{,}}6", NSEN),
                (rf"\text{{Grande: }} {SEN}\alpha = \dfrac{{{OP('6')}}}{{{HI('10')}}} = 0{{,}}6", NSEN),
                (col(PIc, r"\text{Mismo ángulo, mismo seno}"), nota((PIc, "los lados son proporcionales")))]
        res = R(SEN + r"\alpha = 0{,}6") + " en los dos"
        return ("Los triángulos de lados $3$-$4$-$5$ y $6$-$8$-$10$ son semejantes. Comprueba que el seno del ángulo $\\alpha$ (opuesto al $3$ y al $6$) es el mismo en los dos.",
                al_lado(filas(rows) + r"\par\nobreak\vspace{3pt}Solución: " + res + ".", semejantes()), res)
    if i == 11:
        rows = [(col(OPc, rf"{SEN}\alpha = \dfrac{{\text{{opuesto}}}}{{\text{{hipotenusa}}}} < 1"), nota((OPc, "la hipotenusa es el lado más largo"))),
                (col(HIc, rf"{TG}\alpha = \dfrac{{\text{{opuesto}}}}{{\text{{contiguo}}}}"), nota((HIc, "vale más de 1 si el opuesto es más largo"))),
                (col(COc, rf"{TG}\alpha = 1{{,}}2 \Rightarrow \alpha \approx {gm(math.degrees(math.atan(1.2)))}"), nota((COc, "existe, por ejemplo")))]
        res = r"sen: \textbf{no}; tg: \textbf{sí}"
        return (rf"¿Puede un ángulo agudo tener ${SEN}\alpha = 1{{,}}2$? ¿Y ${TG}\alpha = 1{{,}}2$? Razónalo.",
                filas(rows) + r"\par\nobreak\vspace{3pt}Solución: " + res + ".", res)
    if i == 12:
        a, b = math.degrees(math.atan(5 / 12)), math.degrees(math.atan(12 / 5))
        assert abs(a + b - 90) < 1e-9
        rows = [(rf"{TG}\alpha = \dfrac{{{OP('5')}}}{{{CO('12')}}} \Rightarrow \alpha \approx {gm(a)}", NTG),
                (col(PIc, rf"\beta = 90^\circ - \alpha \approx {gm(b)}"), nota((PIc, "los agudos suman $90^\\circ$"))),
                (col(PIc, rf"{TG}\beta = \tfrac{{12}}{{5}} \Rightarrow \beta \approx {gm(b)}"), nota((PIc, "comprobación")))]
        res = R(gm(a)) + " y " + R(gm(b))
        return ("Halla los dos ángulos agudos de un triángulo rectángulo de catetos $5$ y $12$ cm.",
                al_lado(filas(rows) + r"\par\nobreak\vspace{3pt}Solución: " + res + ".", tri(12, 5, "12", "5", "", sol=True, beta=True)), res)
    if i == 13:
        assert 12 ** 2 + 16 ** 2 == 20 ** 2
        rows = [(rf"{SEN}\alpha = \dfrac{{{OP('a')}}}{{{HI('20')}}} = \dfrac{{3}}{{5}} \Rightarrow {OP('a')} = \dfrac{{3 \cdot 20}}{{5}} = 12", NSEN),
                (PI(r"b = \sqrt{20^2 - 12^2} = \sqrt{256} = 16"), nota((PIc, "Pitágoras")))]
        res = R("12") + " y " + R("16") + " cm"
        return (rf"En un triángulo rectángulo, ${SEN}\alpha = \tfrac{{3}}{{5}}$ y la hipotenusa mide $20$ cm. Halla los catetos.",
                al_lado(filas(rows) + r"\par\nobreak\vspace{3pt}Solución: " + res + ".", tri(16, 12, "16", "12", "20", sol=True)), res)
    if i == 14:
        h = math.sqrt(117)
        assert dec(h, 2) == "10{,}82"
        rows = [(rf"{TG}\alpha = \dfrac{{{OP('a')}}}{{{CO('9')}}} = \dfrac{{2}}{{3}} \Rightarrow {OP('a')} = \dfrac{{2 \cdot 9}}{{3}} = 6", NTG),
                (PI(r"h = \sqrt{9^2 + 6^2} = \sqrt{117}"), nota((PIc, "Pitágoras"))),
                (PI(r"h = \sqrt{3^2 \cdot 13} = 3\sqrt{13} \approx 10{,}82"), nota((PIc, "extraemos factores")))]
        res = R("6") + " y " + R(r"3\sqrt{13} \approx 10{,}82") + " cm"
        return (rf"En un triángulo rectángulo, ${TG}\alpha = \tfrac{{2}}{{3}}$ y el cateto contiguo a $\alpha$ mide $9$ cm. Halla el otro cateto y la hipotenusa.",
                al_lado(filas(rows) + r"\par\nobreak\vspace{3pt}Solución: " + res + ".", tri(9, 6, "9", "6", r"3\sqrt{13}", sol=True)), res)
    if i == 15:
        rows = [(rf"{TG}\alpha = \dfrac{{{OP('3')}}}{{{CO('4')}}}", nota((None, "dibujamos catetos "), (OPc, "3"), (None, " y "), (COc, "4"))),
                (PI(r"h = \sqrt{3^2 + 4^2} = 5"), nota((PIc, "Pitágoras"))),
                (rf"{SEN}\alpha = \dfrac{{{OP('3')}}}{{{HI('5')}}},\quad {COS}\alpha = \dfrac{{{CO('4')}}}{{{HI('5')}}}", nota((None, "leemos en el dibujo")))]
        res = R(SEN + r"\alpha = \dfrac{3}{5}") + " y " + R(COS + r"\alpha = \dfrac{4}{5}")
        return (rf"Dibuja un ángulo agudo $\alpha$ con ${TG}\alpha = \tfrac{{3}}{{4}}$ y halla su seno y su coseno.",
                al_lado(filas(rows) + r"\par\nobreak\vspace{3pt}Solución: " + res + ".", tri(4, 3, "4", "3", "5", sol=True)), res)
    if i == 16:
        assert 10 ** 2 + 24 ** 2 == 26 ** 2
        rows = [(rf"{COS}\alpha = \dfrac{{{CO('b')}}}{{{HI('26')}}} = \dfrac{{5}}{{13}} \Rightarrow {CO('b')} = 10", NCOS),
                (PI(r"a = \sqrt{26^2 - 10^2} = \sqrt{576} = 24"), nota((PIc, "Pitágoras"))),
                (r"P = 10 + 24 + 26 = 60", nota((None, "perímetro: los tres lados")))]
        res = R(r"P = 60") + " cm"
        return (rf"En un triángulo rectángulo, ${COS}\alpha = \tfrac{{5}}{{13}}$ y la hipotenusa mide $26$ cm. Halla su perímetro.",
                al_lado(filas(rows) + r"\par\nobreak\vspace{3pt}Solución: " + res + ".", tri(10, 24, "10", "24", "26", sol=True)), res)
    if i == 17:
        b = math.sqrt(525)
        assert dec(b, 2) == "22{,}91"
        rows = [(rf"{SEN}\alpha = \dfrac{{{OP('10')}}}{{{HI('h')}}} = 0{{,}}4 \Rightarrow {HI('h')} = \dfrac{{10}}{{0{{,}}4}} = 25", NSEN),
                (PI(r"b = \sqrt{25^2 - 10^2} = \sqrt{525}"), nota((PIc, "Pitágoras"))),
                (PI(r"b = \sqrt{5^2 \cdot 21} = 5\sqrt{21} \approx 22{,}91"), nota((PIc, "extraemos factores")))]
        res = R("25") + " y " + R(r"5\sqrt{21} \approx 22{,}91") + " cm"
        return (rf"Un cateto mide $10$ cm y su ángulo opuesto $\alpha$ cumple ${SEN}\alpha = 0{{,}}4$. Halla la hipotenusa y el otro cateto.",
                al_lado(filas(rows) + r"\par\nobreak\vspace{3pt}Solución: " + res + ".", tri(b, 10, r"5\sqrt{21}", "10", "25", sol=True)), res)
    if i == 18:
        a = math.degrees(math.atan(8 / 15))
        rows = [(rf"{TG}\alpha = \dfrac{{{OP('8')}}}{{{CO('15')}}} \approx 0{{,}}5333", NTG),
                (col(PIc, rf"\alpha = {TG}^{{-1}} \tfrac{{8}}{{15}} \approx {gm(a)}"), nota((PIc, "tecla tan$^{-1}$")))]
        res = R(gm(a))
        enun = (r"\begin{minipage}[t]{0.6\linewidth}\raggedright Los lados de un rectángulo miden $8$ y $15$ cm. "
                r"Halla el ángulo $\alpha$ que forma la diagonal con el lado mayor.\end{minipage}\hfill"
                r"\begin{minipage}[t]{0.36\linewidth}\centering " + rectangulo() + r"\end{minipage}")
        return enun, al_lado(filas(rows) + r"\par\nobreak\vspace{3pt}Solución: " + res + ".", rectangulo(True)), res
    if i == 0:   # ejemplo: catetos 9 y 12, hipotenusa 15
        assert 9 ** 2 + 12 ** 2 == 15 ** 2
        return None, None, tres(r"\tfrac{3}{5}", r"\tfrac{4}{5}", r"\tfrac{3}{4}")
    raise KeyError(i)


def solucion(tipo, i):
    return sol(i)


EJERCICIOS = {i: ("fijo", i) for i in range(1, 19)}
EJEMPLO = ("fijo", 0)

RECETAS = [
    {"id": "razones-en-triangulo", "nivel": 1, "ejemplos": [1, 2, 3, 4, 5, 6],
     "descripcion": "Seno, coseno y tangente en un triángulo dibujado", "crear": lambda r: ("fijo", r.randint(1, 6))},
    {"id": "calculadora-y-razonar", "nivel": 2, "ejemplos": [7, 8, 9, 10, 11, 12],
     "descripcion": "Calculadora, ángulos y «solo depende del ángulo»", "crear": lambda r: ("fijo", r.randint(7, 12))},
    {"id": "de-la-razon-al-triangulo", "nivel": 3, "ejemplos": [13, 14, 15, 16, 17, 18],
     "descripcion": "Hallar lados y ángulos a partir de una razón", "crear": lambda r: ("fijo", r.randint(13, 18))},
]


def valido(receta, item, lineas=None, resultado=None):
    return item[0] == "fijo" and 1 <= item[1] <= 18


def ejercicio(receta, item):
    if not valido(receta, item):
        return None
    e, s, r = solucion(*item)
    return {"enunciado": e, "solucion": s, "resumen": r}


FICHA_APROBADA = EJERCICIOS
