"""Ejercicios de la ficha aritmetica-31 · Porcentajes: aumentos, descuentos y encadenados (2º ESO). Ficha Nº 120.

Método del usuario (13-12-2026): todo se calcula con una regla de tres directa, según lo que falte:
- el resultado (lo que se paga al final): arriba «115 % → x», abajo «100 % → 80 €»;
- el total (el precio de antes, que es el 100 %): arriba «100 % → x», abajo «115 % → 92 €»;
- el porcentaje: arriba «x → 92 €», abajo «100 % → 80 €», y después se compara con 100.
La fila de la x va siempre arriba (como en la Nº 118). Los dos números en diagonal se multiplican (azul) y el otro
divide (verde). Si sube, al 100 % se le suma el porcentaje; si baja, se le resta.
- Nivel 1 · res: aumentos y descuentos, falta el resultado.
- Nivel 2 · tot / pct: falta el precio de antes o el porcentaje.
- Nivel 3 · enc*: porcentajes encadenados, una regla de tres detrás de otra (cada una sobre el valor que ya ha cambiado).
"""
from fractions import Fraction as F

from recetas.proporcionalidad_directa import col, d
from recetas.proporcionalidad_directa import nota as _nota

MOTOR = None

FICHA = {
    "id": "aritmetica-31",
    "titulo": "Porcentajes: aumentos, descuentos y encadenados",
    "curso": "2º ESO",
    "bloque": "Aritmética y Números",
    "instruccion": "Resuelve",
}

AZUL, VERDE, ROJO, GRIS, AMBAR = "mpnBlue", "mpnGreen", "mpnRed", "mpnMuted", "mpnAmberText"


def nota(c, t):
    return _nota(c, t.replace("%", r"\%"))


def arr(filas):
    out = filas[0]
    for a, b in zip(filas, filas[1:]):
        # el esquema es un array de dos filas: su segunda fila no cuenta en la altura, se deja su sitio a mano
        sep = r" \\[17pt] " if "longrightarrow" in a else (r" \\[7pt] " if "dfrac" in a + b or "longrightarrow" in b else r" \\ ")
        out += sep + b
    return r"{\renewcommand{\arraystretch}{1.3}$\begin{array}[t]{@{}l@{\quad}l@{}}" + out + r"\end{array}$}"


def pc(v):
    return f"{d(v)}\\%"


# Plantillas: unidad («€» o la palabra), si es dinero, y los textos de cada tipo.
# {N} valor de antes, {V} valor final, {P} porcentaje (sin signo), {P1} {P2} los dos encadenados
PL = {
    "camiseta": ("€", {"res": "Una camiseta cuesta {N}~€ y tiene un {P}~\\% de descuento. ¿Cuánto se paga por ella?"}),
    "abrigo": ("€", {"res": "Un abrigo costaba {N}~€ y ha subido un {P}~\\%. ¿Cuánto cuesta ahora?"}),
    "bici": ("€", {"res": "En las rebajas, una bici de {N}~€ se vende un {P}~\\% más barata. ¿Cuál es su nuevo precio?"}),
    "luz": ("€", {"res": "La factura de la luz de un mes es de {N}~€ sin IVA. ¿Cuánto hay que pagar con el {P}~\\% de IVA?",
                  "tot": "Con el {P}~\\% de IVA incluido, una factura es de {V}~€. ¿Cuánto era sin IVA?"}),
    "pueblo": ("habitantes", {"res": "Un pueblo tenía {N} habitantes y en un año su población ha aumentado un {P}~\\%. ¿Cuántos habitantes tiene ahora?",
                              "tot": "La población de una ciudad ha crecido un {P}~\\% y ahora tiene {V} habitantes. ¿Cuántos tenía antes?",
                              "enc": "Un pueblo de {N} habitantes crece un {P1}~\\% un año y otro {P2}~\\% el año siguiente. ¿Cuántos habitantes tiene al final?"}),
    "sueldo": ("€", {"res": "A Marta le suben el sueldo un {P}~\\%. Si cobraba {N}~€ al mes, ¿cuánto cobra ahora?"}),
    "zapatillas": ("€", {"tot": "Después de un descuento del {P}~\\%, unas zapatillas cuestan {V}~€. ¿Cuánto costaban antes?",
                         "pct": "Unas zapatillas costaban {N}~€ y ahora cuestan {V}~€. ¿Qué porcentaje de descuento tienen?"}),
    "alquiler": ("€", {"pct": "El alquiler de un piso pasa de {N}~€ a {V}~€ al mes. ¿Qué porcentaje ha subido?"}),
    "pantalon": ("€", {"pct": "Un pantalón de {N}~€ está rebajado a {V}~€. ¿Qué porcentaje le han rebajado?"}),
    "sube-baja": ("€", {"enc": "Un móvil cuesta {N}~€. Primero sube un {P1}~\\% y después baja un {P2}~\\%. ¿Cuánto cuesta al final? ¿Vuelve a costar lo mismo?"}),
    "ordenador": ("€", {"enc": "Un ordenador cuesta {N}~€ sin IVA. Tiene un descuento del {P1}~\\% y, al precio rebajado, se le suma el {P2}~\\% de IVA. ¿Cuánto se paga?"}),
    "abrigo2": ("€", {"enc-tot": "Un abrigo se rebaja un {P1}~\\% y, sobre ese precio, otro {P2}~\\%. Al final cuesta {V}~€. ¿Cuánto costaba al principio?"}),
    "rebajas": ("€", {"enc-pct": "Una tienda rebaja una chaqueta de {N}~€ un {P1}~\\% y después otro {P2}~\\%. ¿Qué porcentaje se ha rebajado en total? ¿Es lo mismo que un {S}~\\%?"}),
    "patinete": ("€", {"enc-seg": "Un patinete de {N}~€ se rebaja un {P1}~\\%. Después vuelven a rebajarlo y queda en {V}~€. ¿Qué porcentaje es la segunda rebaja?"}),
}


def u_tex(u, v=None):
    return r"\,\text{€}" if u == "€" else f"\\ \\text{{{u}}}"


def val(v, u):
    return d(v, u == "€")


def nuevo_pc(p):
    """Fila «100 % + 15 % = 115 %» y el porcentaje nuevo (p con signo)."""
    q = 100 + p
    op = "+" if p > 0 else "-"
    txt = "sube: se suma" if p > 0 else "baja: se resta"
    return f"100\\% {op} {pc(abs(p))} = {col(AZUL, pc(q))} & {nota(AMBAR, txt)}", q


def esquema(arriba, abajo):
    """Dos filas «% → valor», la de la x arriba."""
    return (r"\begin{array}[t]{@{}r@{\ \ \longrightarrow\ \ }l@{}}" + f"{arriba[0]} & {arriba[1]} \\\\ {abajo[0]} & {abajo[1]}"
            + r"\end{array}")


def regla(falta, u, a, b, final=True, sufijo=""):
    """Regla de tres directa con la x arriba.
    falta = "res": arriba (a %, x), abajo (100 %, b) → x = b·a/100
    falta = "tot": arriba (100 %, x), abajo (a %, b) → x = b·100/a
    falta = "pct": arriba (x, b), abajo (100 %, a)    → x = 100·b/a  (a, b valores)
    Devuelve filas y x."""
    U = u_tex(u)
    if falta == "res":
        x = F(b) * a / 100
        esq = esquema((col(AZUL, pc(a)), "x"), (col(VERDE, "100\\%"), col(AZUL, val(b, u)) + U))
        frac = f"\\dfrac{{{col(AZUL, val(b, u))} \\cdot {col(AZUL, d(a))}}}{{{col(VERDE, '100')}}}"
    elif falta == "tot":
        x = F(b) * 100 / a
        esq = esquema(("100\\%", "x"), (col(VERDE, pc(a)), col(AZUL, val(b, u)) + U))
        esq = esq.replace("100\\% &", col(AZUL, "100\\%") + " &", 1)
        frac = f"\\dfrac{{{col(AZUL, val(b, u))} \\cdot {col(AZUL, '100')}}}{{{col(VERDE, d(a))}}}"
    else:
        x = F(b) * 100 / a
        esq = esquema(("x", col(AZUL, val(b, u)) + U), (col(AZUL, "100\\%"), col(VERDE, val(a, u)) + U))
        frac = f"\\dfrac{{{col(AZUL, '100')} \\cdot {col(AZUL, val(b, u))}}}{{{col(VERDE, val(a, u))}}}"
    xs = pc(x) if falta == "pct" else val(x, u) + U
    if falta != "pct" and final:
        xs = f"\\res{{{val(x, u)}}}" + U
    filas = [esq + f" & {nota(GRIS, sufijo or 'regla de tres directa')}",
             f"x = {frac} = {xs} & {nota(GRIS, 'en cruz y se divide')}"]
    return filas, x


def variacion(q, quien="precio"):
    """Compara el porcentaje con 100: 115 % → sube un 15 %."""
    if q > 100:
        return f"{pc(q)} - 100\\% = \\res{{{pc(q - 100)}}} & {nota(AMBAR, 'sube')}", f"$\\res{{{pc(q - 100)}}}$ de subida"
    return f"100\\% - {pc(q)} = \\res{{{pc(100 - q)}}} & {nota(AMBAR, 'baja')}", f"$\\res{{{pc(100 - q)}}}$ de descuento"


def solucion(tipo, clave, *v):
    u, textos = PL[clave]
    U = u_tex(u)
    filas = []
    if tipo == "res":
        n, p = v
        enun = textos["res"].format(N=val(n, u), P=d(abs(p)))
        f0, q = nuevo_pc(p)
        f1, x = regla("res", u, q, n)
        filas = [f0] + f1
        res = f"$\\res{{{val(x, u)}}}{U}$"
    elif tipo == "tot":
        vv, p = v
        enun = textos["tot"].format(V=val(vv, u), P=d(abs(p)))
        f0, q = nuevo_pc(p)
        f1, x = regla("tot", u, q, vv)
        filas = [f0] + f1
        res = f"$\\res{{{val(x, u)}}}{U}$"
    elif tipo == "pct":
        n, vv = v
        enun = textos["pct"].format(N=val(n, u), V=val(vv, u))
        f1, q = regla("pct", u, n, vv)
        fv, res = variacion(q)
        filas = f1 + [fv]
    elif tipo == "enc":
        n, p1, p2 = v
        enun = textos["enc"].format(N=val(n, u), P1=d(abs(p1)), P2=d(abs(p2)))
        f0, q1 = nuevo_pc(p1)
        f1, x1 = regla("res", u, q1, n, final=False, sufijo="1.ª regla de tres")
        g0, q2 = nuevo_pc(p2)
        g1, x2 = regla("res", u, q2, x1, sufijo="2.ª: sobre el nuevo")
        filas = [f0] + f1 + [g0] + g1
        res = f"$\\res{{{val(x2, u)}}}{U}$"
        if clave == "sube-baja":
            filas.append(f"{val(x2, u)}{U} \\neq {val(n, u)}{U} & {nota(AMBAR, 'no vuelve al precio de antes')}")
    elif tipo == "enc-tot":
        vv, p1, p2 = v
        enun = textos["enc-tot"].format(V=val(vv, u), P1=d(abs(p1)), P2=d(abs(p2)))
        g0, q2 = nuevo_pc(p2)
        g1, x1 = regla("tot", u, q2, vv, final=False, sufijo="antes de la 2.ª rebaja")
        f0, q1 = nuevo_pc(p1)
        f1, x0 = regla("tot", u, q1, x1, sufijo="antes de la 1.ª rebaja")
        filas = [g0] + g1 + [f0] + f1
        res = f"$\\res{{{val(x0, u)}}}{U}$"
    elif tipo == "enc-pct":
        n, p1, p2 = v
        enun = textos["enc-pct"].format(N=val(n, u), P1=d(abs(p1)), P2=d(abs(p2)), S=d(abs(p1) + abs(p2)))
        f0, q1 = nuevo_pc(p1)
        f1, x1 = regla("res", u, q1, n, final=False, sufijo="1.ª regla de tres")
        g0, q2 = nuevo_pc(p2)
        g1, x2 = regla("res", u, q2, x1, final=False, sufijo="2.ª: sobre el nuevo")
        h1, q = regla("pct", u, n, x2, sufijo="se compara con el inicial")
        fv, res = variacion(q)
        filas = [f0] + f1 + [g0] + g1 + h1 + [fv, f"{pc(100 - q)} \\neq {pc(abs(p1) + abs(p2))} & {nota(AMBAR, 'no se suman')}"]
    elif tipo == "enc-seg":
        n, p1, vv = v
        enun = textos["enc-seg"].format(N=val(n, u), P1=d(abs(p1)), V=val(vv, u))
        f0, q1 = nuevo_pc(p1)
        f1, x1 = regla("res", u, q1, n, final=False, sufijo="1.ª regla de tres")
        h1, q = regla("pct", u, x1, vv, sufijo="sobre el rebajado")
        fv, res = variacion(q)
        filas = [f0] + f1 + h1 + [fv]
    else:
        raise ValueError(tipo)
    return enun, arr(filas), res


EJERCICIOS = {
    # Nivel 1: aumentos y descuentos, falta el resultado
    1: ("res", "camiseta", 40, -25),
    2: ("res", "abrigo", 120, 15),
    3: ("res", "bici", 250, -30),
    4: ("res", "luz", 80, 21),
    5: ("res", "pueblo", 2500, 8),
    6: ("res", "sueldo", 1500, 4),
    # Nivel 2: falta el precio de antes o el porcentaje
    7: ("tot", "zapatillas", 36, -20),
    8: ("tot", "luz", 242, 21),
    9: ("tot", "pueblo", 4200, 5),
    10: ("pct", "zapatillas", 80, 60),
    11: ("pct", "alquiler", 600, 630),
    12: ("pct", "pantalon", 50, 42),
    # Nivel 3: encadenados
    13: ("enc", "sube-baja", 200, 10, -10),
    14: ("enc", "ordenador", 500, -20, 21),
    15: ("enc", "pueblo", 10000, 10, 10),
    16: ("enc-tot", "abrigo2", 72, -20, -10),
    17: ("enc-pct", "rebajas", 150, -30, -20),
    18: ("enc-seg", "patinete", 80, -25, 48),
}


# ---------------------------------------------------------------------------
# Recetas para el generador de exámenes
# ---------------------------------------------------------------------------
PCS_BAJA = [-5, -10, -15, -20, -25, -30, -40, -50]
PCS_SUBE = [4, 5, 8, 10, 12, 15, 20, 21, 25]
SIGNO = {"camiseta": -1, "abrigo": 1, "bici": -1, "luz": 1, "pueblo": 1, "sueldo": 1, "zapatillas": -1,
         "alquiler": 1, "pantalon": -1}


def p_de(r, clave):
    return r.choice(PCS_BAJA if SIGNO[clave] < 0 else PCS_SUBE)


def cantidad(r, clave):
    if clave == "pueblo":
        return r.randrange(1000, 20001, 500)
    if clave == "sueldo":
        return r.randrange(900, 2501, 100)
    return r.randrange(20, 601, 10)


def nivel1(r):
    clave = r.choice(["camiseta", "abrigo", "bici", "luz", "pueblo", "sueldo"])
    return ("res", clave, cantidad(r, clave), 21 if clave == "luz" else p_de(r, clave))


def nivel2(r):
    if r.random() < 0.5:
        clave = r.choice(["zapatillas", "luz", "pueblo"])
        p = 21 if clave == "luz" else p_de(r, clave)
        return ("tot", clave, F(cantidad(r, clave)) * (100 + p) / 100, p)
    clave = r.choice(["zapatillas", "alquiler", "pantalon"])
    n = cantidad(r, clave)
    return ("pct", clave, n, F(n) * (100 + p_de(r, clave)) / 100)


def nivel3(r):
    forma = r.choice(["sube-baja", "ordenador", "pueblo", "abrigo2", "rebajas", "patinete"])
    if forma == "sube-baja":
        p = r.choice([10, 20, 25, 50])
        return ("enc", forma, r.randrange(100, 801, 100), p, -p)
    if forma == "ordenador":
        return ("enc", forma, r.randrange(200, 1201, 100), r.choice(PCS_BAJA), 21)
    if forma == "pueblo":
        return ("enc", forma, r.randrange(2000, 40001, 2000), r.choice([5, 10, 20]), r.choice([5, 10, 20]))
    if forma == "abrigo2":
        p1, p2 = r.choice(PCS_BAJA), r.choice(PCS_BAJA)
        return ("enc-tot", forma, F(r.randrange(50, 401, 10)) * (100 + p1) * (100 + p2) / 10000, p1, p2)
    if forma == "rebajas":
        return ("enc-pct", forma, r.randrange(50, 401, 10), r.choice(PCS_BAJA), r.choice(PCS_BAJA))
    n, p1 = r.randrange(50, 401, 10), r.choice(PCS_BAJA)
    return ("enc-seg", forma, n, p1, F(n) * (100 + p1) * (100 + r.choice(PCS_BAJA)) / 10000)


RECETAS = [
    {"id": "aumentos-descuentos", "nivel": 1, "ejemplos": [1, 2, 3, 4, 5, 6],
     "descripcion": "Aumentos y descuentos: falta el resultado (regla de tres directa)", "crear": nivel1},
    {"id": "falta-total-o-porcentaje", "nivel": 2, "ejemplos": [7, 8, 9, 10, 11, 12],
     "descripcion": "Aumentos y descuentos: falta el precio de antes o el porcentaje", "crear": nivel2},
    {"id": "porcentajes-encadenados", "nivel": 3, "ejemplos": [13, 14, 15, 16, 17, 18],
     "descripcion": "Porcentajes encadenados: una regla de tres detrás de otra", "crear": nivel3},
]


def limpio(x, u):
    x = F(x)
    return x > 0 and (x * 100).denominator == 1 if u == "€" else x.denominator == 1


def valido(receta, item, lineas=None, resultado=None):
    tipo, clave = item[0], item[1]
    u = PL[clave][0]
    try:
        v = item[2:]
        if tipo == "res":
            return limpio(F(v[0]) * (100 + v[1]) / 100, u)
        if tipo == "tot":
            return limpio(v[0], u) and limpio(F(v[0]) * 100 / (100 + v[1]), u)
        if tipo == "pct":
            q = F(v[1]) * 100 / v[0]
            return limpio(v[1], u) and q.denominator == 1 and q != 100
        if tipo == "enc":
            x1 = F(v[0]) * (100 + v[1]) / 100
            return limpio(x1, u) and limpio(x1 * (100 + v[2]) / 100, u)
        if tipo == "enc-tot":
            x1 = F(v[0]) * 100 / (100 + v[2])
            return limpio(v[0], u) and limpio(x1, u) and limpio(x1 * 100 / (100 + v[1]), u)
        if tipo == "enc-pct":
            x1 = F(v[0]) * (100 + v[1]) / 100
            x2 = x1 * (100 + v[2]) / 100
            return limpio(x1, u) and limpio(x2, u) and (x2 * 100 / v[0]).denominator == 1
        if tipo == "enc-seg":
            x1 = F(v[0]) * (100 + v[1]) / 100
            q = F(v[2]) * 100 / x1
            return limpio(x1, u) and limpio(v[2], u) and q.denominator == 1 and 0 < q < 100
    except (ValueError, ZeroDivisionError):
        return False
    return False


def ejercicio(receta, item):
    if not valido(receta, item):
        return None
    try:
        e, sol, res = solucion(*item)
    except ValueError:
        return None
    return {"enunciado": e, "solucion": sol, "resumen": res}


FICHA_APROBADA = EJERCICIOS
