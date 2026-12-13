"""Ejercicios de la ficha ecuaciones-28 · Problemas de sistemas de ecuaciones (2º ESO). Ficha Nº 121.

Modelo de la Nº 105: Datos (qué es x y qué es y) → sistema con llave → resolución → Respuesta y comprobación.
Cada sistema se resuelve por el método más cómodo (como en las fichas Nº 23-25 de los métodos):
- reducción si una incógnita tiene el mismo coeficiente (se resta) o el opuesto (se suma) en las dos ecuaciones;
- sustitución si una incógnita ya está despejada o lleva un 1 delante;
- si no, reducción multiplicando las dos ecuaciones.
Una igualdad por línea. Las ecuaciones planteadas que no están en la forma ax + by = c se ordenan antes.
- Nivel 1: dos números, edades de hoy, gallinas y conejos, entradas, precios.
- Nivel 2: monedas, billetes, compras, test (aciertos y fallos), rectángulo.
- Nivel 3: edades con «dentro de» y «hace», mezclas, cifras, y un cálculo después de resolver el sistema.
"""
from fractions import Fraction as F
from math import gcd

from recetas.proporcionalidad_directa import d
from recetas.proporcionalidad_directa import nota as _nota

MOTOR = None

FICHA = {
    "id": "ecuaciones-28",
    "titulo": "Problemas de sistemas de ecuaciones",
    "curso": "2º ESO",
    "bloque": "Ecuaciones y Sistemas",
    "instruccion": "Plantea y resuelve",
}

AZUL, VERDE, ROJO, GRIS, AMBAR = "mpnBlue", "mpnGreen", "mpnRed", "mpnMuted", "mpnAmberText"
ORD = {0: "1.ª", 1: "2.ª"}


def nota(c, t):
    return _nota(c, t)


def col(c, s):
    return f"{{\\color{{{c}}}{s}}}"


# ── formato de expresiones ──
def mon(k, v, primero):
    """Un término k·v con su signo (v = '' para un número)."""
    k = F(k)
    if k == 0:
        return ""
    s = "-" if k < 0 else ("" if primero else "+")
    a = abs(k)
    cuerpo = (d(a) if (a != 1 or not v) else "") + v
    return (f"{s} {cuerpo}" if not primero else f"{s}{cuerpo}") if s else cuerpo


def lineal(ts):
    """ts = [(coef, var)] → «2x + 4y», «20 - y»."""
    out, primero = [], True
    for k, v in ts:
        t = mon(k, v, primero)
        if t:
            out.append(t)
            primero = False
    return " ".join(out) if out else "0"


def ec(a, b, c):
    return f"{lineal([(a, 'x'), (b, 'y')])} = {d(c)}"


def cases(e1, e2):
    return r"\begin{cases} " + e1 + r" \\ " + e2 + r" \end{cases}"


# ── resolución ──
def mcm(a, b):
    return a * b // gcd(a, b)


def resolver(std, desp=None, expr_dada=None):
    """std = [(a1, b1, c1), (a2, b2, c2)]; desp = (i, var) si la ecuación i ya viene despejada.
    Devuelve filas (expr & nota), x, y."""
    (a1, b1, c1), (a2, b2, c2) = std
    det = a1 * b2 - a2 * b1
    x, y = F(c1 * b2 - c2 * b1, det), F(a1 * c2 - a2 * c1, det)
    filas = []
    # 1) reducción directa: mismo coeficiente u opuesto
    pares = ((0, (a1, a2)), (1, (b1, b2)))
    for opuestos in (True, False):          # mejor sumar (opuestos) que restar (iguales)
        for vi, (p, q) in pares:
            if desp is None and p != 0 and (p == -q if opuestos else p == q):
                return reduccion(std, vi, 1, 1 if opuestos else -1), x, y
    # 2) sustitución
    if desp is not None:
        i, v = desp
        return sustitucion(std, i, v, ya=True, expr_dada=expr_dada), x, y
    for i in (0, 1):
        a, b, _ = std[i]
        for v, k in (("x", a), ("y", b)):
            if abs(k) == 1:
                return sustitucion(std, i, v), x, y
    # 3) reducción multiplicando
    vi = 0 if mcm(abs(a1), abs(a2)) <= mcm(abs(b1), abs(b2)) else 1
    p, q = (a1, a2) if vi == 0 else (b1, b2)
    m = mcm(abs(p), abs(q))
    k1 = m // abs(p)
    k2 = -(m // abs(q)) * (1 if p * q > 0 else -1)
    return reduccion(std, vi, k1, k2), x, y


def despeja_lineas(a, b, c, v_conocida, val, otra):
    """a·otra + b·v_conocida = c con v_conocida = val (o al revés) → filas hasta otra = valor."""
    filas = []
    k, kc = (a, b)  # coeficiente de la incógnita que falta y de la conocida
    conocido = (d(kc) + " \\cdot " if abs(kc) != 1 else ("-" if kc < 0 else "")) + paren_val(val)
    if otra == "y":     # se mantiene el orden x, y: «27 + y = 45»
        sub = f"{conocido} {'+' if k > 0 else '-'} {lineal([(abs(k), otra)])} = {d(c)}"
    else:
        sub = f"{lineal([(k, otra)])} {'+' if kc > 0 else '-'} {(d(abs(kc)) + ' \\cdot ') if abs(kc) != 1 else ''}{paren_val(val)} = {d(c)}"
    filas.append(sub)
    resto = F(c) - kc * val
    if k != 1:
        filas.append(f"{lineal([(k, otra)])} = {d(resto)}")
    filas.append(f"{otra} = {col(AZUL, d(resto / k))}")
    return filas


def sustitucion(std, i, v, ya=False, expr_dada=None):
    j = 1 - i
    a, b, c = std[i]
    o = "y" if v == "x" else "x"
    kv, ko = (a, b) if v == "x" else (b, a)
    # v = (c - ko·o)/kv con kv = ±1
    cte, co = F(c, kv), F(-ko, kv)
    expr = lineal([(cte, ""), (co, o)]) if cte != 0 else lineal([(co, o)])
    if expr_dada:
        expr = expr_dada
    filas = []
    if ya:
        filas.append(f"{v} = {expr} & {nota(AMBAR, f'sustitución: {v} despejada')}")
    else:
        filas.append(f"{v} = {expr} & {nota(AMBAR, f'sustitución: {v} de la {ORD[i]}')}")
    a2, b2, c2 = std[j]
    kv2, ko2 = (a2, b2) if v == "x" else (b2, a2)
    paren = f"({expr})" if (cte != 0 or kv2 != 1) else expr   # «3y - 2y», sin paréntesis si no hace falta
    pref = "" if kv2 == 1 else ("-" if kv2 == -1 else d(kv2))
    tv = pref + paren
    to = mon(ko2, o, False)
    lado = f"{tv} {to}" if v == "x" else f"{mon(ko2, o, True)} {'+' if kv2 > 0 else '-'} {('' if abs(kv2) == 1 else d(abs(kv2)))}{paren}"
    filas.append(f"{lado} = {d(c2)} & {nota(GRIS, f'sustituimos en la {ORD[j]}')}")
    # quitamos paréntesis
    ct, cot = kv2 * cte, kv2 * co          # constante y coeficiente de o que salen del paréntesis
    var_primero = not (expr.lstrip("-")[:1].isdigit())     # «y + 7» → 2y + 14; «30 - y» → 60 - 2y
    dentro = [(cot, o), (ct, "")] if var_primero else [(ct, ""), (cot, o)]
    terms = dentro + [(ko2, o)] if v == "x" else [(ko2, o)] + dentro
    if not (kv2 == 1 and v == "x"):
        filas.append(f"{lineal(terms)} = {d(c2)} & {nota(GRIS, 'paréntesis')}")
    # transponemos y reducimos
    coef = cot + ko2
    dcha = F(c2) - ct
    if ct != 0:
        filas.append(f"{lineal([(cot, o), (ko2, o)] if v == 'x' else [(ko2, o), (cot, o)])} = {d(c2)} {'-' if ct > 0 else '+'} {d(abs(ct))} & {nota(GRIS, 'transponemos')}")
    if coef != 1:
        filas.append(f"{lineal([(coef, o)])} = {d(dcha)} & {nota(GRIS, 'reducimos')}")
    valo = dcha / coef
    filas.append(f"{o} = {col(AZUL, d(valo))} & {nota(GRIS, 'despejamos' if coef != 1 else ('reducimos' if ct == 0 else ''))}")
    valv = cte + co * valo
    filas.append(f"{v} = {sustituye(expr, valo, valo)} = {col(AZUL, d(valv))} & {nota(GRIS, f'calculamos {v}')}")
    return filas


def sust_expr(cte, co, val):
    """«20 - y» con y = 13 → «20 - 13»; «11 - 4x» con x = 2 → «11 - 4 · 2»."""
    t = ("" if abs(co) == 1 else d(abs(co)) + " \\cdot ") + paren_val(val)
    if cte == 0:
        return ("-" if co < 0 else "") + t
    return f"{d(cte)} {'-' if co < 0 else '+'} {t}"


def paren_val(v):
    return d(v) if v >= 0 else f"({d(v)})"


def reduccion(std, vi, k1, k2):
    """Elimina la incógnita vi (0 = x, 1 = y) con (1.ª)·k1 + (2.ª)·k2."""
    v = "x" if vi == 0 else "y"
    o = "y" if v == "x" else "x"
    filas = []
    e = [tuple(F(t) * k1 for t in std[0]), tuple(F(t) * k2 for t in std[1])]
    if k1 == 1 and abs(k2) == 1:
        # mismo coeficiente: se restan; opuesto: se suman. Se deja positivo lo que queda.
        s = tuple(e[0][t] + e[1][t] for t in range(3))
        if (s[1] if v == "x" else s[0]) < 0:
            s = tuple(-t for t in s)
            txt = "2.ª menos 1.ª"
        else:
            txt = "sumamos" if k2 == 1 else "1.ª menos 2.ª"
        ko = s[1] if v == "x" else s[0]
        filas.append(f"{lineal([(ko, o)])} = {d(s[2])} & {nota(AMBAR, f'reducción: {txt}')}")
    else:
        if k1 != 1:
            filas.append(f"{ec(*e[0])} & {nota(AMBAR, f'reducción: la 1.ª por {d(k1)}')}")
        filas.append(f"{ec(*e[1])} & {nota(AMBAR, ('la 2.ª' if k1 != 1 else 'reducción: la 2.ª') + f' por {paren_val(k2)}')}")
        s = tuple(e[0][t] + e[1][t] for t in range(3))
        ko = s[1] if v == "x" else s[0]
        filas.append(f"{lineal([(ko, o)])} = {d(s[2])} & {nota(GRIS, f'sumamos: la {v} se va')}")
    valo = F(s[2]) / ko
    if ko != 1:
        filas.append(f"{o} = {col(AZUL, d(valo))} & {nota(GRIS, 'despejamos')}")
    # sustituimos en la ecuación más sencilla
    i = min((0, 1), key=lambda t: abs(std[t][0]) + abs(std[t][1]))
    a, b, c = std[i]
    kv, kc = (a, b) if v == "x" else (b, a)
    lin = despeja_lineas(kv, kc, c, o, valo, v)
    filas.append(f"{lin[0]} & {nota(GRIS, f'en la {ORD[i]}')}")
    filas += [f"{l} &" for l in lin[1:]]
    return filas


def arr(filas):
    out = filas[0]
    for a, b in zip(filas, filas[1:]):
        out += (r" \\[10pt] " if "cases" in a else r" \\[2pt] ") + b
    return r"{\renewcommand{\arraystretch}{1.25}$\begin{array}[t]{@{}l@{\enskip}l@{}}" + out + r"\end{array}$}"


# ---------------------------------------------------------------------------
# Plantillas: cada una recibe x, y (la solución) y los parámetros; devuelve
#   texto, datos (x = …, y = …), ecuaciones planteadas, forma ordenada, despejada, respuesta, comprobación
# ---------------------------------------------------------------------------
def P(texto, dx, dy, plant, std, desp, resp, extra=None):
    return dict(texto=texto, dx=dx, dy=dy, plant=plant, std=std, desp=desp, resp=resp, extra=extra)


def R(*partes):
    """Respuesta: alterna texto y números (los números van con \\res)."""
    return partes


def t_numeros(x, y):
    return P(f"Dos números suman {d(x + y)} y su diferencia es {d(x - y)}. ¿Cuáles son?",
             "el mayor", "el menor", [ec(1, 1, x + y), ec(1, -1, x - y)], [(1, 1, x + y), (1, -1, x - y)], None,
             R("los números son ", x, " y ", y))


def t_triple(x, y, k=3):
    v = {2: "el doble", 3: "el triple", 4: "el cuádruple"}[k]
    return P(f"Un número es {v} de otro y entre los dos suman {d(x + y)}. ¿Qué números son?",
             "el mayor", "el menor", [f"x = {k}y", ec(1, 1, x + y)], [(1, -k, 0), (1, 1, x + y)], (0, "x"),
             R("los números son ", x, " y ", y))


def t_hermanos(x, y, a="Luis", b="su hermana Eva"):
    return P(f"{a} tiene {d(x - y)} años más que {b} y entre los dos suman {d(x + y)} años. ¿Qué edad tiene cada uno?",
             f"edad de {a}", f"edad de {b.split()[-1]}", [f"x = y + {d(x - y)}", ec(1, 1, x + y)],
             [(1, -1, x - y), (1, 1, x + y)], (0, "x"), R(f"{a} tiene ", x, f" años y {b.split()[-1]}, ", y))


def t_granja(x, y):
    return P(f"En una granja hay gallinas y conejos. En total hay {d(x + y)} cabezas y {d(2 * x + 4 * y)} patas. ¿Cuántas gallinas y cuántos conejos hay?",
             "gallinas", "conejos", [ec(1, 1, x + y), ec(2, 4, 2 * x + 4 * y)], [(1, 1, x + y), (2, 4, 2 * x + 4 * y)], None,
             R("", x, " gallinas y ", y, " conejos"))


def t_entradas(x, y, pa=8, pn=5):
    return P(f"La entrada de un museo cuesta {d(pa)}~€ para adultos y {d(pn)}~€ para niños. Un grupo de {d(x + y)} personas ha pagado {d(pa * x + pn * y)}~€. ¿Cuántos adultos y cuántos niños había?",
             "adultos", "niños", [ec(1, 1, x + y), ec(pa, pn, pa * x + pn * y)], [(1, 1, x + y), (pa, pn, pa * x + pn * y)], None,
             R("", x, " adultos y ", y, " niños"))


def t_bocadillo(x, y):
    return P(f"Un bocadillo y un zumo cuestan {d(x + y)}~€. El bocadillo cuesta {d(x - y)}~€ más que el zumo. ¿Cuánto cuesta cada cosa?",
             "precio del bocadillo", "precio del zumo", [ec(1, 1, x + y), f"x = y + {d(x - y)}"], [(1, 1, x + y), (1, -1, x - y)], (1, "x"),
             R("el bocadillo cuesta ", x, " € y el zumo, ", y, " €"))


def t_monedas(x, y):
    return P(f"En una hucha hay {d(x + y)} monedas, unas de 1~€ y otras de 2~€. En total hay {d(x + 2 * y)}~€. ¿Cuántas monedas hay de cada clase?",
             "monedas de 1 €", "monedas de 2 €", [ec(1, 1, x + y), ec(1, 2, x + 2 * y)], [(1, 1, x + y), (1, 2, x + 2 * y)], None,
             R("", x, " monedas de 1 € y ", y, " de 2 €"))


def t_billetes(x, y):
    return P(f"Marta tiene {d(x + y)} billetes, unos de 10~€ y otros de 20~€, que suman {d(10 * x + 20 * y)}~€. ¿Cuántos billetes tiene de cada clase?",
             "billetes de 10 €", "billetes de 20 €", [ec(1, 1, x + y), ec(10, 20, 10 * x + 20 * y)], [(1, 1, x + y), (10, 20, 10 * x + 20 * y)], None,
             R("", x, " billetes de 10 € y ", y, " de 20 €"))


def t_fruta(x, y, m=(2, 3, 4, 1)):
    a1, b1, a2, b2 = m
    return P(f"Por {d(a1)}~kg de manzanas y {d(b1)}~kg de peras se pagan {d(a1 * x + b1 * y)}~€, y por {d(a2)}~kg de manzanas y {d(b2)}~kg de peras, {d(a2 * x + b2 * y)}~€. ¿Cuánto cuesta el kilo de cada fruta?",
             "€ el kg de manzanas", "€ el kg de peras", [ec(a1, b1, a1 * x + b1 * y), ec(a2, b2, a2 * x + b2 * y)],
             [(a1, b1, a1 * x + b1 * y), (a2, b2, a2 * x + b2 * y)], None, R("las manzanas, ", x, " €/kg y las peras, ", y, " €/kg"))


def t_test(x, y, a=3, f=1):
    return P(f"Un examen tipo test tiene {d(x + y)} preguntas y hay que contestarlas todas. Cada acierto suma {d(a)} puntos y cada fallo resta {d(f)}. Laura ha sacado {d(a * x - f * y)} puntos. ¿Cuántas ha acertado?",
             "aciertos", "fallos", [ec(1, 1, x + y), ec(a, -f, a * x - f * y)], [(1, 1, x + y), (a, -f, a * x - f * y)], None,
             R("", x, " aciertos y ", y, " fallos"))


def t_rectangulo(x, y):
    return P(f"El perímetro de un rectángulo mide {d(2 * x + 2 * y)}~cm y el largo mide {d(x - y)}~cm más que el ancho. ¿Cuánto miden los lados?",
             "largo (cm)", "ancho (cm)", [ec(2, 2, 2 * x + 2 * y), f"x = y + {d(x - y)}"], [(2, 2, 2 * x + 2 * y), (1, -1, x - y)], (1, "x"),
             R("el largo mide ", x, " cm y el ancho, ", y, " cm"))


def t_material(x, y, m=(3, 2, 2, 5)):
    a1, b1, a2, b2 = m
    return P(f"{ {2: 'Dos', 3: 'Tres', 4: 'Cuatro', 5: 'Cinco'}.get(a1, d(a1))} bolígrafos y {d(b1)} cuadernos cuestan {d(a1 * x + b1 * y)}~€; {d(a2)} bolígrafos y {d(b2)} cuadernos, {d(a2 * x + b2 * y)}~€. ¿Cuánto cuesta cada cosa?",
             "precio del bolígrafo", "precio del cuaderno", [ec(a1, b1, a1 * x + b1 * y), ec(a2, b2, a2 * x + b2 * y)],
             [(a1, b1, a1 * x + b1 * y), (a2, b2, a2 * x + b2 * y)], None, R("el bolígrafo cuesta ", x, " € y el cuaderno, ", y, " €"))


def t_dentro(x, y, k=3, n=10, m=2):
    """padre = k · hijo; dentro de n años, padre = m · hijo."""
    return P(f"Un padre tiene {['', '', 'el doble', 'el triple', 'el cuádruple'][k]} de edad que su hijo. Dentro de {d(n)} años tendrá {['', '', 'el doble', 'el triple'][m]}. ¿Qué edad tiene cada uno?",
             "edad del padre", "edad del hijo", [f"x = {k}y", f"x + {d(n)} = {m}(y + {d(n)})"], [(1, -k, 0), (1, -m, m * n - n)], (0, "x"),
             R("el padre tiene ", x, " años y el hijo, ", y), extra=("orden", 1))


def t_hace(x, y, n=5, m=2):
    return P(f"Ana y Pablo suman {d(x + y)} años. Hace {d(n)} años, la edad de Ana era {['', '', 'el doble', 'el triple'][m]} que la de Pablo. ¿Qué edad tiene cada uno?",
             "edad de Ana", "edad de Pablo", [ec(1, 1, x + y), f"x - {d(n)} = {m}(y - {d(n)})"], [(1, 1, x + y), (1, -m, n - m * n)], None,
             R("Ana tiene ", x, " años y Pablo, ", y), extra=("orden", 1))


def t_cafe(x, y, p1=8, p2=12, pm=9):
    return P(f"Se mezcla café de {d(p1)}~€/kg con café de {d(p2)}~€/kg para obtener {d(x + y)}~kg de mezcla a {d(pm)}~€/kg. ¿Cuántos kilos de cada café se usan?",
             f"kg de café de {d(p1)} €", f"kg de café de {d(p2)} €", [ec(1, 1, x + y), f"{d(p1)}x + {d(p2)}y = {d(x + y)} \\cdot {d(pm)}"],
             [(1, 1, x + y), (p1, p2, pm * (x + y))], None, R("", x, f" kg del de {d(p1)} € y ", y, f" kg del de {d(p2)} €"), extra=("orden", 1))


def t_cifras(x, y):
    return P(f"Las dos cifras de un número suman {d(x + y)} y la de las decenas es {d(x - y)} más que la de las unidades. ¿Qué número es?",
             "cifra de las decenas", "cifra de las unidades", [ec(1, 1, x + y), f"x = y + {d(x - y)}"], [(1, 1, x + y), (1, -1, x - y)], (1, "x"),
             R("el número es ", 10 * x + y), extra=("cifras",))


def t_concierto(x, y, pp=30, pg=20):
    return P(f"Para un concierto se venden entradas de pista a {d(pp)}~€ y de grada a {d(pg)}~€. Se venden {d(x + y)} entradas y se recaudan {d(pp * x + pg * y)}~€. ¿Cuántas entradas de cada tipo se venden? ¿Cuánto dinero se saca con las de pista?",
             "entradas de pista", "entradas de grada", [ec(1, 1, x + y), ec(pp, pg, pp * x + pg * y)], [(1, 1, x + y), (pp, pg, pp * x + pg * y)], None,
             R("", x, " de pista y ", y, " de grada; con las de pista, ", pp * x, " €"), extra=("despues", f"{d(pp)} \\cdot {d(x)} = {d(pp * x)}\\,\\text{{€}}", "con las de pista"))


def t_alquiler(x, y, m=(3, 2, 2, 3), q=(4, 1)):
    a1, b1, a2, b2 = m
    return P(f"Alquilar {d(a1)} bicis y {d(b1)} patinetes durante una hora cuesta {d(a1 * x + b1 * y)}~€, y {d(a2)} bicis y {d(b2)} patinetes, {d(a2 * x + b2 * y)}~€. ¿Cuánto cuesta alquilar cada cosa? ¿Cuánto costarían {d(q[0])} bicis y {d(q[1])} patinete{'s' if q[1] > 1 else ''}?",
             "€ por bici", "€ por patinete", [ec(a1, b1, a1 * x + b1 * y), ec(a2, b2, a2 * x + b2 * y)],
             [(a1, b1, a1 * x + b1 * y), (a2, b2, a2 * x + b2 * y)], None,
             R("bici ", x, " €, patinete ", y, f" €; {d(q[0])} bicis y {d(q[1])} patinete{'s' if q[1] > 1 else ''}, ", q[0] * x + q[1] * y, " €"),
             extra=("despues", f"{d(q[0])} \\cdot {d(x)} + {d(q[1])} \\cdot {d(y)} = {d(q[0] * x + q[1] * y)}\\,\\text{{€}}", "lo que se pregunta"))


PLANT = {"numeros": t_numeros, "triple": t_triple, "hermanos": t_hermanos, "granja": t_granja, "entradas": t_entradas,
         "bocadillo": t_bocadillo, "monedas": t_monedas, "billetes": t_billetes, "fruta": t_fruta, "test": t_test,
         "rectangulo": t_rectangulo, "material": t_material, "dentro": t_dentro, "hace": t_hace, "cafe": t_cafe,
         "cifras": t_cifras, "concierto": t_concierto, "alquiler": t_alquiler}


def sustituye(pl, x, y):
    """La ecuación tal como se planteó, con los números: «x + 10 = 2(y + 10)» → «30 + 10 = 2(10 + 10)»."""
    import re
    val = {"x": paren_val(x), "y": paren_val(y)}
    pl = re.sub(r"(\d)([xy])", lambda m: m.group(1) + r" \cdot " + val[m.group(2)], pl)
    return re.sub(r"\b([xy])\b", lambda m: val[m.group(1)], pl)


def respuesta_tex(resp, en_res=True):
    out = []
    for p in resp:
        if isinstance(p, str):
            out.append(p.replace("€", r"\,€") if not en_res else p)
        else:
            out.append(f"$\\res{{{d(p)}}}$")
    return "".join(out)


def solucion(clave, x, y, *args):
    p = PLANT[clave](x, y, *args)
    datos = f"Datos: $x$ = {p['dx']}, $y$ = {p['dy']}.\\par\\nobreak\\vspace{{2pt}}"
    filas = [cases(*p["plant"]) + f" & {nota(GRIS, 'el sistema')}"]
    std = p["std"]
    if p["extra"] and p["extra"][0] == "orden":
        i = p["extra"][1]
        filas.append(f"{ec(*std[i])} & {nota(GRIS, f'ordenamos la {ORD[i]}')}")
    dada = p["plant"][p["desp"][0]].split("=", 1)[1].strip() if p["desp"] else None
    sol, vx, vy = resolver(std, p["desp"], dada)
    assert (vx, vy) == (x, y), (clave, vx, vy, x, y)
    filas += sol
    if p["extra"] and p["extra"][0] == "despues":
        filas.append(f"{p['extra'][1]} & {nota(AMBAR, p['extra'][2])}")
    if p["extra"] and p["extra"][0] == "cifras":
        filas.append(f"10 \\cdot {d(x)} + {d(y)} = {d(10 * x + y)} & {nota(AMBAR, 'decenas y unidades')}")
    comp = r",\ \ ".join(f"{lineal([(a * x, ''), (b * y, '')])} = {d(c)}" if pl == ec(a, b, c) else sustituye(pl, x, y)
                         for pl, (a, b, c) in zip(p["plant"], std))
    if len(comp) > 60:   # largas: una igualdad por línea
        c1, c2 = comp.split(r",\\ \\ ")
        filas += [f"{c1}\\ \\checkmark & {nota(GRIS, 'comprobación')}", f"{c2}\\ \\checkmark &"]
    else:
        filas.append(f"{comp}\\ \\checkmark & {nota(GRIS, 'comprobación')}")
    sol_tex = datos + arr(filas) + r"\par\nobreak\vspace{2pt}" + "Respuesta: " + respuesta_tex(p["resp"]) + "."
    res = respuesta_tex(p["resp"])
    return p["texto"], sol_tex, res


EJERCICIOS = {
    # Nivel 1
    1: ("numeros", 27, 18),
    2: ("triple", 48, 16),
    3: ("hermanos", 20, 14),
    4: ("granja", 17, 13),
    5: ("entradas", 7, 5),
    6: ("bocadillo", 5, 2),
    # Nivel 2
    7: ("monedas", 8, 12),
    8: ("billetes", 7, 8),
    9: ("fruta", 2, 3),
    10: ("test", 15, 5),
    11: ("rectangulo", 17, 10),
    12: ("material", 2, 3),
    # Nivel 3
    13: ("dentro", 30, 10),
    14: ("hace", 25, 15),
    15: ("cafe", 15, 5),
    16: ("cifras", 7, 4),
    17: ("concierto", 200, 300),
    18: ("alquiler", 7, 5),
}


# ---------------------------------------------------------------------------
# Recetas para el generador de exámenes
# ---------------------------------------------------------------------------
def nuevo(r, clave):
    if clave in ("numeros",):
        y = r.randrange(5, 60); x = y + r.randrange(2, 40); return (clave, x, y)
    if clave == "triple":
        k = r.choice([2, 3, 4]); y = r.randrange(4, 30); return (clave, k * y, y, k)
    if clave in ("hermanos",):
        y = r.randrange(5, 30); return (clave, y + r.randrange(2, 12), y)
    if clave == "granja":
        return (clave, r.randrange(5, 40), r.randrange(5, 40))
    if clave == "entradas":
        pa, pn = r.choice([(8, 5), (10, 6), (12, 7), (9, 4), (15, 8)])
        return (clave, r.randrange(2, 15), r.randrange(2, 15), pa, pn)
    if clave == "bocadillo":
        y = r.randrange(1, 5); return (clave, y + r.randrange(1, 5), y)
    if clave in ("monedas", "billetes"):
        return (clave, r.randrange(3, 25), r.randrange(3, 25))
    if clave in ("fruta", "material"):
        x, y = r.randrange(1, 7), r.randrange(1, 7)
        m = r.choice([(2, 3, 4, 1), (3, 1, 2, 5), (3, 2, 2, 5), (5, 2, 3, 4), (4, 3, 3, 2)] if clave == "material" else [(2, 3, 4, 1), (1, 2, 3, 1), (3, 1, 2, 3), (2, 1, 1, 3)])
        return (clave, x, y, m)
    if clave == "test":
        n = r.choice([20, 25, 30]); x = r.randrange(n // 2 + 1, n); a, f = r.choice([(3, 1), (2, 1), (4, 1), (5, 2)])
        return (clave, x, n - x, a, f)
    if clave == "rectangulo":
        y = r.randrange(3, 30); return (clave, y + r.randrange(2, 15), y)
    if clave == "dentro":
        k, m = r.choice([(3, 2), (4, 3), (4, 2)]); y = r.randrange(4, 16); n = F(k * y - m * y, m - 1)
        return (clave, k * y, y, k, n, m)
    if clave == "hace":
        m = r.choice([2, 3]); n = r.randrange(2, 9); y = n + r.randrange(3, 20); x = m * (y - n) + n
        return (clave, x, y, n, m)
    if clave == "cafe":
        p1, p2 = r.choice([(8, 12), (6, 10), (5, 9), (10, 16)]); x, y = r.randrange(2, 30), r.randrange(2, 30)
        pm = F(p1 * x + p2 * y, x + y)
        return (clave, x, y, p1, p2, pm)
    if clave == "cifras":
        y = r.randrange(0, 8); x = y + r.randrange(1, 10 - y); return (clave, x, y)
    if clave == "concierto":
        pp, pg = r.choice([(30, 20), (40, 25), (50, 30), (25, 15)])
        return (clave, r.randrange(50, 501, 10), r.randrange(50, 501, 10), pp, pg)
    if clave == "alquiler":
        x, y = r.randrange(3, 12), r.randrange(2, 10)
        return (clave, x, y, r.choice([(3, 2, 2, 3), (2, 3, 3, 4), (4, 3, 3, 2), (5, 2, 2, 3)]), (r.randrange(1, 6), r.randrange(1, 4)))
    raise ValueError(clave)


NIVEL = {1: ["numeros", "triple", "hermanos", "granja", "entradas", "bocadillo"],
         2: ["monedas", "billetes", "fruta", "test", "rectangulo", "material"],
         3: ["dentro", "hace", "cafe", "cifras", "concierto", "alquiler"]}

RECETAS = [
    {"id": "sistemas-problemas-directos", "nivel": 1, "ejemplos": [1, 2, 3, 4, 5, 6],
     "descripcion": "Problemas de sistemas: números, edades de hoy, granja, entradas", "crear": lambda r: nuevo(r, r.choice(NIVEL[1]))},
    {"id": "sistemas-monedas-precios", "nivel": 2, "ejemplos": [7, 8, 9, 10, 11, 12],
     "descripcion": "Problemas de sistemas: monedas, billetes, compras, test y rectángulos", "crear": lambda r: nuevo(r, r.choice(NIVEL[2]))},
    {"id": "sistemas-un-paso-mas", "nivel": 3, "ejemplos": [13, 14, 15, 16, 17, 18],
     "descripcion": "Problemas de sistemas: edades con dentro de y hace, mezclas, cifras y un cálculo más", "crear": lambda r: nuevo(r, r.choice(NIVEL[3]))},
]


def valido(receta, item, lineas=None, resultado=None):
    clave, x, y = item[0], item[1], item[2]
    args = item[3:]
    if x <= 0 or y < 0 or x == y:
        return False
    if any(isinstance(a, F) and a.denominator != 1 for a in args):
        return False
    if clave == "dentro" and args and args[1] <= 0:
        return False
    if clave == "cafe" and args and not (args[0] < args[2] < args[1]):
        return False
    if clave == "test" and args and args[0] * x - args[1] * y <= 0:
        return False
    if clave in ("fruta", "material", "alquiler") and args:
        a1, b1, a2, b2 = args[0]
        if a1 * b2 == a2 * b1:
            return False
    try:
        solucion(*item)
    except (AssertionError, ValueError, ZeroDivisionError):
        return False
    return True


def ejercicio(receta, item):
    if not valido(receta, item):
        return None
    e, sol, res = solucion(*item)
    return {"enunciado": e, "solucion": sol, "resumen": res}


FICHA_APROBADA = EJERCICIOS
