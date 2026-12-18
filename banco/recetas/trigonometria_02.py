"""Ejercicios de la ficha trigonometria-02 · Relaciones fundamentales y ángulos notables (4º ESO). Ficha Nº 189, sin vídeo.

Segunda de las cinco de trigonometría de 4º (145, 189, 190, 191, 192).
- N1: razones exactas de 30°, 45° y 60° (de medio triángulo equilátero y del cuadrado) y operaciones con ellas.
- N2: dada una razón de un ángulo agudo, hallar las otras dos (sen² + cos² = 1, tg = sen/cos, 1 + tg² = 1/cos²).
- N3: razonar con las relaciones: ¿existe?, simplificar, demostrar, catetos sin calculadora y tg α = 2 sen α.
Pasos: sustituir/relación en ámbar, operar en azul, resultado en verde, lo que no se cumple en rojo.
Los lados de los triángulos con los colores de la Nº 145 (opuesto rojo, contiguo azul, hipotenusa verde).
Todos los valores se comprueban con SymPy al generar la ficha.
"""
from sympy import Rational as Q, S, cos, pi, radsimp, simplify, sin, sqrt, symbols, tan

from recetas.trigonometria_01 import (CO, COc, HI, HIc, OP, OPc, PIc, R, SEN, COS, TG, al_lado, col, filas, nota, tres, tri)

MOTOR = None

FICHA = {
    "id": "trigonometria-02",
    "titulo": "Relaciones fundamentales y ángulos notables",
    "curso": "4º ESO",
    "bloque": "Trigonometría",
    "instruccion": "Calcula y simplifica",
}

AM, AZ, VE, RO = PIc, "mpnBlue", "mpnGreen", "mpnRed"
g = lambda x: pi * x / 180
a = symbols("a")


def F(c, t, n):
    """Fila de un paso: expresión y nota del mismo color."""
    return (col(c, t), nota((c, n)))


def iguales(x, y):
    assert simplify(radsimp(S(x) - S(y))) == 0, (x, y)


def resto(sv=None, cv=None, tv=None):
    if sv is not None:
        cv = sqrt(1 - S(sv) ** 2); tv = S(sv) / cv
    elif cv is not None:
        sv = sqrt(1 - S(cv) ** 2); tv = sv / S(cv)
    else:
        cv = 1 / sqrt(1 + S(tv) ** 2); sv = S(tv) * cv
    return [radsimp(S(x)) for x in (sv, cv, tv)]


def sol_txt(rows, res, enun=None):
    if enun:
        rows = [(enun, "")] + rows
    return filas(rows) + r"\par\nobreak\vspace{3pt}Solución: " + res + "."


def notable(ang, op, co, hi, so, sc, st):
    return [(rf"{SEN} {ang}^\circ = \dfrac{{{OP(op)}}}{{{HI(hi)}}}" + (f" = {so}" if so else ""), nota((OPc, "opuesto"), (None, " / "), (HIc, "hipotenusa"))),
            (rf"{COS} {ang}^\circ = \dfrac{{{CO(co)}}}{{{HI(hi)}}}" + (f" = {sc}" if sc else ""), nota((COc, "contiguo"), (None, " / "), (HIc, "hipotenusa"))),
            (rf"{TG} {ang}^\circ = \dfrac{{{OP(op)}}}{{{CO(co)}}}" + (f" = {st}" if st else ""), nota((OPc, "opuesto"), (None, " / "), (COc, "contiguo")))]


def sol(i):
    if i == 1:
        iguales(sin(g(30)), Q(1, 2)); iguales(cos(g(30)), sqrt(3) / 2); iguales(tan(g(30)), sqrt(3) / 3)
        rows = [F(AM, r"h = \sqrt{2^2 - 1^2} = \sqrt{3}", "medio equilátero de lado 2: Pitágoras")]
        rows += notable(30, "1", r"\sqrt{3}", "2", None, None, r"\dfrac{\sqrt{3}}{3}")
        res = tres(r"\dfrac{1}{2}", r"\dfrac{\sqrt{3}}{2}", r"\dfrac{\sqrt{3}}{3}")
        return (rf"${SEN} 30^\circ$, ${COS} 30^\circ$ y ${TG} 30^\circ$",
                al_lado(sol_txt(rows, res), tri(3 ** 0.5, 1, r"\sqrt{3}", "1", "2", sol=True, alfa=True)), res)
    if i == 2:
        iguales(sin(g(45)), sqrt(2) / 2); iguales(tan(g(45)), 1)
        rows = [F(AM, r"d = \sqrt{1^2 + 1^2} = \sqrt{2}", "diagonal del cuadrado de lado 1")]
        rows += notable(45, "1", "1", r"\sqrt{2}", r"\dfrac{\sqrt{2}}{2}", r"\dfrac{\sqrt{2}}{2}", "1")
        res = tres(r"\dfrac{\sqrt{2}}{2}", r"\dfrac{\sqrt{2}}{2}", "1")
        return (rf"${SEN} 45^\circ$, ${COS} 45^\circ$ y ${TG} 45^\circ$",
                al_lado(sol_txt(rows, res), tri(1, 1, "1", "1", r"\sqrt{2}", sol=True)), res)
    if i == 3:
        iguales(sin(g(60)) * cos(g(30)), Q(3, 4))
        rows = [F(AM, r"= \dfrac{\sqrt{3}}{2} \cdot \dfrac{\sqrt{3}}{2}", "valores de la tabla"),
                F(VE, r"= \dfrac{3}{4}", "raíz de 3 por raíz de 3 = 3")]
        e = rf"{SEN} 60^\circ \cdot {COS} 30^\circ"
        return f"${e}$", sol_txt(rows, R(r"\dfrac{3}{4}"), e), R(r"\dfrac{3}{4}")
    if i == 4:
        iguales(sin(g(45)) ** 2 + cos(g(60)) ** 2, Q(3, 4))
        rows = [F(AM, r"= \left(\dfrac{\sqrt{2}}{2}\right)^2 + \left(\dfrac{1}{2}\right)^2", "valores de la tabla"),
                F(AZ, r"= \dfrac{2}{4} + \dfrac{1}{4}", "elevamos arriba y abajo"),
                F(VE, r"= \dfrac{3}{4}", "sumamos")]
        e = rf"{SEN}^2 45^\circ + {COS}^2 60^\circ"
        return f"${e}$", sol_txt(rows, R(r"\dfrac{3}{4}"), e), R(r"\dfrac{3}{4}")
    if i == 5:
        iguales(sin(g(30)) ** 2 + cos(g(30)) ** 2, 1)
        rows = [F(AM, r"= \left(\dfrac{1}{2}\right)^2 + \left(\dfrac{\sqrt{3}}{2}\right)^2", "valores de la tabla"),
                F(AZ, r"= \dfrac{1}{4} + \dfrac{3}{4}", "elevamos"),
                F(VE, r"= 1", "se cumple")]
        e = rf"{SEN}^2 30^\circ + {COS}^2 30^\circ"
        return f"Comprueba que ${e} = 1$", sol_txt(rows, R("1"), e), R("1")
    if i == 6:
        iguales(tan(g(60)) - 2 * sin(g(60)), 0)
        rows = [F(AM, r"= \sqrt{3} - 2 \cdot \dfrac{\sqrt{3}}{2}", "valores de la tabla"),
                F(AZ, r"= \sqrt{3} - \sqrt{3}", "el 2 se simplifica"),
                F(VE, r"= 0", "se anulan")]
        e = rf"{TG} 60^\circ - 2\,{SEN} 60^\circ"
        return f"${e}$", sol_txt(rows, R("0"), e), R("0")
    # ── N2: dada una razón ──
    datos = {
        7: (dict(sv=Q(5, 13)), rf"{SEN}\alpha = \dfrac{{5}}{{13}}",
            [F(AM, rf"{COS}^2\alpha = 1 - \left(\dfrac{{5}}{{13}}\right)^2 = \dfrac{{144}}{{169}}", "sen² + cos² = 1"),
             F(AZ, rf"{COS}\alpha = \dfrac{{12}}{{13}}", "raíz positiva: α es agudo"),
             F(VE, rf"{TG}\alpha = \dfrac{{5/13}}{{12/13}} = \dfrac{{5}}{{12}}", "tg = sen / cos")],
            (r"\dfrac{12}{13}", r"\dfrac{5}{12}"), ("cos", "tg")),
        8: (dict(cv=Q(4, 5)), rf"{COS}\alpha = 0{{,}}8",
            [F(AM, rf"{SEN}^2\alpha = 1 - 0{{,}}8^2 = 1 - 0{{,}}64 = 0{{,}}36", "sen² + cos² = 1"),
             F(AZ, rf"{SEN}\alpha = \sqrt{{0{{,}}36}} = 0{{,}}6", "raíz positiva"),
             F(VE, rf"{TG}\alpha = \dfrac{{0{{,}}6}}{{0{{,}}8}} = 0{{,}}75", "tg = sen / cos")],
            ("0{,}6", "0{,}75"), ("sen", "tg")),
        9: (dict(sv=Q(1, 3)), rf"{SEN}\alpha = \dfrac{{1}}{{3}}",
            [F(AM, rf"{COS}^2\alpha = 1 - \dfrac{{1}}{{9}} = \dfrac{{8}}{{9}}", "sen² + cos² = 1"),
             F(AZ, rf"{COS}\alpha = \dfrac{{\sqrt{{8}}}}{{3}} = \dfrac{{2\sqrt{{2}}}}{{3}}", "raíz positiva; extraemos el 2"),
             F(VE, rf"{TG}\alpha = \dfrac{{1/3}}{{2\sqrt{{2}}/3}} = \dfrac{{1}}{{2\sqrt{{2}}}} = \dfrac{{\sqrt{{2}}}}{{4}}", "tg = sen / cos y racionalizamos")],
            (r"\dfrac{2\sqrt{2}}{3}", r"\dfrac{\sqrt{2}}{4}"), ("cos", "tg")),
        10: (dict(cv=sqrt(5) / 3), rf"{COS}\alpha = \dfrac{{\sqrt{{5}}}}{{3}}",
             [F(AM, rf"{SEN}^2\alpha = 1 - \dfrac{{5}}{{9}} = \dfrac{{4}}{{9}}", "sen² + cos² = 1"),
              F(AZ, rf"{SEN}\alpha = \dfrac{{2}}{{3}}", "raíz positiva"),
              F(VE, rf"{TG}\alpha = \dfrac{{2/3}}{{\sqrt{{5}}/3}} = \dfrac{{2}}{{\sqrt{{5}}}} = \dfrac{{2\sqrt{{5}}}}{{5}}", "tg = sen / cos y racionalizamos")],
             (r"\dfrac{2}{3}", r"\dfrac{2\sqrt{5}}{5}"), ("sen", "tg")),
        11: (dict(tv=2), rf"{TG}\alpha = 2",
             [F(AM, rf"1 + 2^2 = \dfrac{{1}}{{{COS}^2\alpha}} \Rightarrow {COS}^2\alpha = \dfrac{{1}}{{5}}", "1 + tg² = 1 / cos²"),
              F(AZ, rf"{COS}\alpha = \dfrac{{1}}{{\sqrt{{5}}}} = \dfrac{{\sqrt{{5}}}}{{5}}", "raíz positiva y racionalizamos"),
              F(VE, rf"{SEN}\alpha = {TG}\alpha \cdot {COS}\alpha = \dfrac{{2\sqrt{{5}}}}{{5}}", "de tg = sen / cos")],
             (r"\dfrac{\sqrt{5}}{5}", r"\dfrac{2\sqrt{5}}{5}"), ("cos", "sen")),
    }
    if i in datos:
        kw, enun, rows, (r1, r2), (n1, n2) = datos[i]
        v = resto(**kw)
        idx = {"sen": 0, "cos": 1, "tg": 2}
        esperados = {7: (Q(12, 13), Q(5, 12)), 8: (Q(3, 5), Q(3, 4)), 9: (2 * sqrt(2) / 3, sqrt(2) / 4),
                     10: (Q(2, 3), 2 * sqrt(5) / 5), 11: (sqrt(5) / 5, 2 * sqrt(5) / 5)}[i]
        iguales(v[idx[n1]], esperados[0]); iguales(v[idx[n2]], esperados[1])
        nom = {"sen": SEN, "cos": COS, "tg": TG}
        res = R(rf"{nom[n1]}\alpha = {r1}") + " y " + R(rf"{nom[n2]}\alpha = {r2}")
        return f"${enun}$", sol_txt(rows, res), res
    if i == 12:
        v = resto(sv=sqrt(3) / 2)
        iguales(v[1], Q(1, 2)); iguales(v[2], sqrt(3))
        rows = [F(AM, rf"{COS}^2\alpha = 1 - \dfrac{{3}}{{4}} = \dfrac{{1}}{{4}} \Rightarrow {COS}\alpha = \dfrac{{1}}{{2}}", "sen² + cos² = 1"),
                F(AZ, rf"{TG}\alpha = \dfrac{{\sqrt{{3}}/2}}{{1/2}} = \sqrt{{3}}", "tg = sen / cos"),
                F(VE, r"\alpha = 60^\circ", "son las razones de 60° de la tabla")]
        res = tres(r"\dfrac{1}{2}", r"\sqrt{3}", r"60^\circ")
        return (rf"${SEN}\alpha = \dfrac{{\sqrt{{3}}}}{{2}}$: halla ${COS}\alpha$ y ${TG}\alpha$, y di qué ángulo es",
                sol_txt(rows, res), res)
    # ── N3 ──
    if i == 13:
        assert Q(36, 100) + Q(49, 100) != 1
        rows = [F(AM, r"0{,}6^2 + 0{,}7^2 = 0{,}36 + 0{,}49 = 0{,}85", "calculamos sen² + cos²"),
                F(RO, r"0{,}85 \neq 1", "tendría que dar 1")]
        res = r"\textbf{No existe}"
        return (rf"¿Existe un ángulo $\alpha$ con ${SEN}\alpha = 0{{,}}6$ y ${COS}\alpha = 0{{,}}7$? Razónalo.", sol_txt(rows, res), res)
    if i == 14:
        iguales(simplify((1 - cos(a) ** 2) / sin(a)), sin(a))
        e = rf"\dfrac{{1 - {COS}^2\alpha}}{{{SEN}\alpha}}"
        rows = [F(AM, rf"= \dfrac{{{SEN}^2\alpha}}{{{SEN}\alpha}}", "1 - cos² = sen²"),
                F(VE, rf"= {SEN}\alpha", "simplificamos un seno")]
        res = R(rf"{SEN}\alpha")
        return f"Simplifica ${e}$", sol_txt(rows, res, e), res
    if i == 15:
        iguales(simplify(sin(a) * tan(a) + cos(a) - 1 / cos(a)), 0)
        e = rf"{SEN}\alpha \cdot {TG}\alpha + {COS}\alpha"
        rows = [F(AM, rf"= {SEN}\alpha \cdot \dfrac{{{SEN}\alpha}}{{{COS}\alpha}} + {COS}\alpha", "tg = sen / cos"),
                F(AZ, rf"= \dfrac{{{SEN}^2\alpha + {COS}^2\alpha}}{{{COS}\alpha}}", "común denominador"),
                F(VE, rf"= \dfrac{{1}}{{{COS}\alpha}}", "sen² + cos² = 1")]
        res = R(rf"\dfrac{{1}}{{{COS}\alpha}}")
        return f"Simplifica ${e}$", sol_txt(rows, res, e), res
    if i == 16:
        iguales(simplify((sin(a) + cos(a)) ** 2 - 1 - 2 * sin(a) * cos(a)), 0)
        e = rf"({SEN}\alpha + {COS}\alpha)^2"
        rows = [F(RO, rf"= {SEN}^2\alpha + 2\,{SEN}\alpha\,{COS}\alpha + {COS}^2\alpha", "cuadrado de una suma"),
                F(AZ, rf"= ({SEN}^2\alpha + {COS}^2\alpha) + 2\,{SEN}\alpha\,{COS}\alpha", "agrupamos"),
                F(VE, rf"= 1 + 2\,{SEN}\alpha\,{COS}\alpha", "sen² + cos² = 1")]
        res = r"\textbf{se cumple}"
        return (rf"Demuestra que $({SEN}\alpha + {COS}\alpha)^2 = 1 + 2\,{SEN}\alpha\,{COS}\alpha$", sol_txt(rows, res, e), res)
    if i == 17:
        iguales(10 * sin(g(30)), 5); iguales(10 * cos(g(30)), 5 * sqrt(3))
        rows = [(rf"{SEN} 30^\circ = \dfrac{{{OP('a')}}}{{{HI('10')}}} \Rightarrow {OP('a')} = 10 \cdot \dfrac{{1}}{{2}} = 5",
                 nota((OPc, "opuesto"), (None, " / "), (HIc, "hipotenusa"))),
                (rf"{COS} 30^\circ = \dfrac{{{CO('b')}}}{{{HI('10')}}} \Rightarrow {CO('b')} = 10 \cdot \dfrac{{\sqrt{{3}}}}{{2}} = 5\sqrt{{3}}",
                 nota((COc, "contiguo"), (None, " / "), (HIc, "hipotenusa")))]
        res = R("5") + " y " + R(r"5\sqrt{3}")
        return ("Sin calculadora: un triángulo rectángulo tiene un ángulo de $30^\\circ$ y la hipotenusa mide $10$. Halla los catetos.",
                al_lado(sol_txt(rows, res), tri(5 * 3 ** 0.5, 5, r"5\sqrt{3}", "5", "10", sol=True)), res)
    if i == 18:
        rows = [F(AM, rf"\dfrac{{{SEN}\alpha}}{{{COS}\alpha}} = 2\,{SEN}\alpha", "tg = sen / cos"),
                F(AZ, rf"\dfrac{{1}}{{{COS}\alpha}} = 2", "dividimos entre sen α (no es 0)"),
                F(VE, rf"{COS}\alpha = \dfrac{{1}}{{2}} \Rightarrow \alpha = 60^\circ", "está en la tabla")]
        iguales(tan(g(60)), 2 * sin(g(60)))
        res = R(r"\alpha = 60^\circ")
        return (rf"Halla el ángulo agudo $\alpha$ que cumple ${TG}\alpha = 2\,{SEN}\alpha$", sol_txt(rows, res), res)
    if i == 0:
        v = resto(sv=Q(4, 5))
        iguales(v[1], Q(3, 5)); iguales(v[2], Q(4, 3))
        return None, None, R(rf"{COS}\alpha = \tfrac{{3}}{{5}}") + " y " + R(rf"{TG}\alpha = \tfrac{{4}}{{3}}")
    raise KeyError(i)


def solucion(tipo, i):
    return sol(i)


EJERCICIOS = {i: ("fijo", i) for i in range(1, 19)}
EJEMPLO = ("fijo", 0)

RECETAS = [
    {"id": "angulos-notables", "nivel": 1, "ejemplos": [1, 2, 3, 4, 5, 6],
     "descripcion": "Razones de 30°, 45° y 60° y operaciones", "crear": lambda r: ("fijo", r.randint(1, 6))},
    {"id": "dada-una-razon", "nivel": 2, "ejemplos": [7, 8, 9, 10, 11, 12],
     "descripcion": "Dada una razón, hallar las otras dos", "crear": lambda r: ("fijo", r.randint(7, 12))},
    {"id": "razonar-relaciones", "nivel": 3, "ejemplos": [13, 14, 15, 16, 17, 18],
     "descripcion": "Razonar, simplificar y demostrar con las relaciones", "crear": lambda r: ("fijo", r.randint(13, 18))},
]


def valido(receta, item, lineas=None, resultado=None):
    return item[0] == "fijo" and 1 <= item[1] <= 18


def ejercicio(receta, item):
    if not valido(receta, item):
        return None
    e, s, r = solucion(*item)
    return {"enunciado": e, "solucion": s, "resumen": r}


FICHA_APROBADA = EJERCICIOS
