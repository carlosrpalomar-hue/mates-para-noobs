"""Ejercicios de la ficha aritmetica-17 · Razón, proporción y magnitudes proporcionales (1º y 2º ESO).

Nueva Nº 97 (13-12-2026), introducción al bloque de proporcionalidad:
- razon: escribir la razón entre dos cantidades, simplificarla y decir qué significa.
- forman / termino / serie / ordena: proporciones (productos en cruz), término desconocido y constante.
- magnitudes: ¿directa, inversa o ninguna? Solo con las magnitudes, sin números.
Las tablas y la reducción a la unidad de la primera versión están en recetas/proporcionalidad_directa.py,
que también guarda las funciones comunes; se reexportan aquí para las recetas que las importan de este módulo.
"""
from fractions import Fraction as F
from math import gcd

from recetas.proporcionalidad_directa import (AMBAR, AZUL, GRIS, ROJO, VERDE, arr, col, d, hueco,  # noqa: F401
                                              nota, tabla)

MOTOR = None

FICHA = {
    "id": "aritmetica-17",
    "titulo": "Razón, proporción y magnitudes proporcionales",
    "curso": "1º/2º ESO",
    "bloque": "Aritmética y Números",
    "instruccion": "Resuelve",
}


def fr(a, b, dd=r"\dfrac"):
    return f"{dd}{{{d(a)}}}{{{d(b)}}}"


def frac_o_entero(x, dd=r"\dfrac"):
    x = F(x)
    return d(x) if x.denominator == 1 else fr(x.numerator, x.denominator, dd)


# ── Nivel 1: razón entre dos cantidades ──
# clave: (enunciado, qué va arriba, qué va abajo, (a, b) → (arriba, abajo), significado con {p} {q}, significado si q = 1)
RAZONES = {
    "clase": ("En una clase hay {a} chicos y {b} chicas. Escribe la razón entre chicos y chicas y simplifícala.",
              "chicos", "chicas", lambda a, b: (a, b), "por cada {p} chicos hay {q} chicas", "hay {p} chicos por cada chica"),
    "receta": ("Una receta lleva {a} tazas de harina y {b} de leche. ¿Cuál es la razón entre la harina y la leche?",
               "harina", "leche", lambda a, b: (a, b), "por cada {p} tazas de harina, {q} de leche", "{p} tazas de harina por cada una de leche"),
    "coche": ("Un coche recorre {a}~km con {b} litros de gasolina. Halla la razón entre los kilómetros y los litros. ¿Qué significa?",
              "km", "litros", lambda a, b: (a, b), "{p}~km por cada {q} litros", "recorre {p}~km con cada litro"),
    "tiros": ("Un jugador encesta {a} de los {b} tiros que lanza. Escribe la razón entre canastas y tiros.",
              "canastas", "tiros", lambda a, b: (a, b), "encesta {p} de cada {q} tiros", "encesta todos"),
    "sombra": ("A la misma hora, un árbol mide {a}~m y su sombra, {b}~m. Halla la razón entre la altura y la sombra.",
               "altura", "sombra", lambda a, b: (a, b), "por cada {p}~m de altura, {q}~m de sombra", "el árbol mide {p} veces su sombra"),
    "caramelos": ("En una bolsa hay {a} caramelos de fresa y {b} de limón. ¿Cuál es la razón entre los de limón y el total?",
                  "limón", "total", lambda a, b: (b, a + b), "{p} de cada {q} caramelos son de limón", "todos son de limón"),
}


def sol_razon(clave, a, b):
    t, arriba, abajo, f, sig, sig1 = RAZONES[clave]
    x, y = f(a, b)
    m = gcd(x, y)
    p, q = x // m, y // m
    r = F(x, y)
    enun = t.format(a=d(a), b=d(b))
    filas = [rf"\dfrac{{\text{{{arriba}}}}}{{\text{{{abajo}}}}} = {fr(x, y)}"
             + (rf" = \res{{{frac_o_entero(r)}}} & {nota(AZUL, f'simplificamos entre {m}')}" if m > 1 else
                rf" = \res{{{frac_o_entero(r)}}} & {nota(GRIS, 'ya no se puede simplificar')}")]
    significado = (sig1 if q == 1 else sig).format(p=d(p), q=d(q))
    cuerpo = arr(filas) + r"\par\nobreak\vspace{3pt}{\small Significa: " + significado + ".}"
    return enun, cuerpo, f"$\\res{{{frac_o_entero(r)}}}$"


# ── Nivel 2: proporciones ──
def sol_forman(a, b, c, e):
    enun = f"¿Forman proporción ${fr(a, b)}$ y ${fr(c, e)}$?"
    p1, p2 = a * e, b * c
    igual = p1 == p2
    filas = [rf"{d(a)} \cdot {d(e)} = {col(VERDE if igual else ROJO, d(p1))} \qquad {d(b)} \cdot {d(c)} = {col(VERDE if igual else ROJO, d(p2))} & {nota(GRIS, 'productos en cruz')}"]
    if igual:
        filas.append(rf"\textbf{{Sí}}: {fr(a, b)} = {fr(c, e)}, \ k = \res{{{frac_o_entero(F(a, b))}}} & {nota(VERDE, 'son iguales')}")
        res = rf"\textbf{{Sí}}, $k = \res{{{frac_o_entero(F(a, b))}}}$"
    else:
        filas.append(rf"\textbf{{No}} & {nota(ROJO, 'no son iguales')}")
        res = r"\textbf{No}"
    return enun, arr(filas), res


def sol_termino(a, b, c, e):
    """Uno de los cuatro es None (la x)."""
    t = [a, b, c, e]
    i = t.index(None)
    s = [("x" if v is None else d(v)) for v in t]
    enun = rf"$\dfrac{{{s[0]}}}{{{s[1]}}} = \dfrac{{{s[2]}}}{{{s[3]}}}$"
    # productos en cruz: t0·t3 = t1·t2
    pares = [(0, 3), (1, 2)]
    con_x = next(p for p in pares if i in p)
    sin_x = next(p for p in pares if i not in p)
    otro = con_x[1] if con_x[0] == i else con_x[0]
    prod = t[sin_x[0]] * t[sin_x[1]]
    x = F(prod, t[otro])
    filas = [rf"{col(AZUL, d(t[otro]))} \cdot x = {d(t[sin_x[0]])} \cdot {d(t[sin_x[1]])} & {nota(GRIS, 'productos en cruz')}",
             rf"x = \dfrac{{{d(prod)}}}{{{col(AZUL, d(t[otro]))}}} = \res{{{frac_o_entero(x)}}} & {nota(AZUL, f'el {d(t[otro])} pasa dividiendo')}"]
    return enun, arr(filas), f"$x = \\res{{{frac_o_entero(x)}}}$"


def sol_serie(*pares):
    enun = "¿Forman una serie de razones iguales? Si es así, da la constante: $" + r",\ ".join(fr(a, b) for a, b in pares) + "$"
    qs = [F(a, b) for a, b in pares]
    k = qs[0]
    partes = [rf"{fr(a, b, chr(92) + 'tfrac')} = {col(VERDE if q == k else ROJO, frac_o_entero(q, chr(92) + 'tfrac'))}" for (a, b), q in zip(pares, qs)]
    filas = [r",\ \ ".join(partes) + rf" & {nota(GRIS, 'simplificamos cada una')}"]
    if all(q == k for q in qs):
        filas.append(rf"\textbf{{Sí}},\ k = \res{{{frac_o_entero(k)}}} & {nota(VERDE, 'todas valen lo mismo')}")
        return enun, arr(filas), rf"\textbf{{Sí}}, $k = \res{{{frac_o_entero(k)}}}$"
    filas.append(rf"\textbf{{No}} & {nota(ROJO, 'no valen todas lo mismo')}")
    return enun, arr(filas), r"\textbf{No}"


def sol_ordena(a, b, c, e):
    """Con a/b = c/e; el enunciado da los cuatro números desordenados (de menor a mayor)."""
    nums = sorted([a, b, c, e])
    enun = "Escribe una proporción con los números $" + r",\ ".join(d(x) for x in nums[:-1]) + f"$ y ${d(nums[-1])}$."
    filas = [rf"{d(a)} \cdot {d(e)} = {col(VERDE, d(a * e))} = {d(b)} \cdot {d(c)} & {nota(GRIS, 'buscamos dos productos iguales')}",
             rf"\res{{{fr(a, b)} = {fr(c, e)}}} & {nota(VERDE, 'en cruz, los de cada producto')}"]
    return enun, arr(filas) + r"\par\nobreak{\small También valen otras, como $" + fr(a, c, r"\tfrac") + " = " + fr(b, e, r"\tfrac") + "$.}", \
        rf"por ejemplo $\res{{{fr(a, b)} = {fr(c, e)}}}$"


# ── Nivel 3: ¿directa, inversa o ninguna? ──
# (magnitud 1, magnitud 2, tipo, razonamiento)
MAGNITUDES = {
    "manzanas": ("Los kilos de manzanas que compras", "lo que pagas", "directa",
                 "el doble de kilos cuesta el doble; el triple, el triple"),
    "gasolina": ("Los litros de gasolina que gasta un coche a velocidad constante", "los kilómetros que recorre", "directa",
                 "con el doble de litros recorre el doble de kilómetros"),
    "entradas": ("El número de entradas de cine que compras", "lo que cuestan", "directa",
                 "el doble de entradas cuesta el doble"),
    "camarero": ("Las horas que trabaja un camarero que cobra lo mismo cada hora", "lo que cobra", "directa",
                 "el doble de horas, el doble de dinero"),
    "perimetro": ("El lado de un cuadrado", "su perímetro", "directa",
                  "con el doble de lado, el perímetro es el doble ($4 \\cdot$ lado)"),
    "tela": ("Los metros de una misma tela", "su precio", "directa", "el doble de metros cuesta el doble"),
    "impresora": ("Las páginas que imprime una impresora", "el tiempo que tarda", "directa",
                  "el doble de páginas, el doble de tiempo"),
    "velocidad": ("La velocidad de un coche", "el tiempo que tarda en hacer un mismo viaje", "inversa",
                  "al doble de velocidad tarda la mitad"),
    "grifos": ("El número de grifos iguales que llenan una piscina", "el tiempo que tardan en llenarla", "inversa",
               "con el doble de grifos se tarda la mitad"),
    "pizza": ("El número de personas que se reparten una pizza", "la parte que come cada una", "inversa",
              "entre el doble de personas, cada una come la mitad"),
    "obreros": ("El número de obreros que hacen un muro", "los días que tardan", "inversa",
                "el doble de obreros tarda la mitad de días"),
    "regalo": ("El número de amigos que pagan un regalo a partes iguales", "lo que paga cada uno", "inversa",
               "entre el doble de amigos, cada uno paga la mitad"),
    "vacas": ("El número de vacas que comen de un mismo montón de pienso", "los días que dura el pienso", "inversa",
              "con el doble de vacas, el pienso dura la mitad"),
    "altura": ("La edad de una persona", "su altura", "ninguna",
               "crecen a la vez, pero con el doble de edad no se mide el doble"),
    "area": ("El lado de un cuadrado", "su área", "ninguna",
             "con el doble de lado el área es cuatro veces mayor, no el doble"),
    "peso": ("La edad de una persona", "su peso", "ninguna", "con el doble de años no se pesa el doble"),
    "tarifa": ("Los minutos que hablas por teléfono con tarifa plana", "lo que pagas al mes", "ninguna",
               "pagas lo mismo hables lo que hables"),
    "portal": ("El número de un portal", "las personas que viven en él", "ninguna",
               "una cosa no depende de la otra"),
    "nota": ("Las horas que duermes la noche antes de un examen", "la nota que sacas", "ninguna",
             "no hay una relación fija entre las dos"),
}
COLOR_TIPO = {"directa": VERDE, "inversa": AZUL, "ninguna": ROJO}


def sol_magnitudes(clave):
    m1, m2, tipo, razon = MAGNITUDES[clave]
    enun = f"{m1} y {m2}."
    cuerpo = (rf"{{\small {razon[0].upper() + razon[1:]}.}}\par\nobreak "
              rf"{{\color{{{COLOR_TIPO[tipo]}}}\textbf{{{tipo}}}}}")
    return enun, cuerpo, rf"\textbf{{{tipo}}}"


SOLVERS = {"razon": sol_razon, "forman": sol_forman, "termino": sol_termino, "serie": sol_serie,
           "ordena": sol_ordena, "magnitudes": sol_magnitudes}


def solucion(tipo, *dato):
    return SOLVERS[tipo](*dato)


EJERCICIOS = {
    # Nivel 1: razón
    1: ("razon", "clase", 12, 18),
    2: ("razon", "receta", 6, 4),
    3: ("razon", "tiros", 20, 25),
    4: ("razon", "coche", 240, 16),
    5: ("razon", "sombra", 9, 3),
    6: ("razon", "caramelos", 15, 10),
    # Nivel 2: proporciones
    7: ("forman", 3, 4, 9, 12),
    8: ("forman", 2, 5, 6, 14),
    9: ("termino", 4, 6, 10, None),
    10: ("termino", 3, None, 12, 20),
    11: ("serie", (2, 3), (6, 9), (10, 15)),
    12: ("ordena", 3, 5, 6, 10),
    # Nivel 3: ¿directa, inversa o ninguna?
    13: ("magnitudes", "manzanas"),
    14: ("magnitudes", "velocidad"),
    15: ("magnitudes", "altura"),
    16: ("magnitudes", "grifos"),
    17: ("magnitudes", "perimetro"),
    18: ("magnitudes", "area"),
}


# ---------------------------------------------------------------------------
# Recetas para el generador de exámenes
# ---------------------------------------------------------------------------
def nivel1(r):
    clave = r.choice(list(RAZONES))
    if clave == "coche":
        litros = r.randint(5, 40)
        return ("razon", clave, litros * r.randint(10, 20), litros)
    a, b = r.randint(2, 30), r.randint(2, 30)
    if clave == "tiros":
        a, b = min(a, b), max(a, b) + 1
    return ("razon", clave, a, b)


def nivel2(r):
    forma = r.choice(["forman", "termino", "serie", "ordena"])
    a, b = r.randint(1, 9), r.randint(2, 10)
    m = r.randint(2, 5)
    c, e = a * m, b * m
    if forma == "forman":
        if r.random() < 0.4:
            e += r.choice([-1, 1])
        return ("forman", a, b, c, e)
    if forma == "termino":
        t = [a, b, c, e]
        t[r.randrange(4)] = None
        return ("termino", *t)
    if forma == "serie":
        m2 = r.randint(2, 6)
        pares = [(a, b), (c, e), (a * m2, b * m2 + (1 if r.random() < 0.3 else 0))]
        return ("serie", *pares)
    return ("ordena", a, b, c, e)


def nivel3(r):
    return ("magnitudes", r.choice(list(MAGNITUDES)))


RECETAS = [
    {"id": "razon", "nivel": 1, "ejemplos": [1, 2, 3, 4, 5, 6],
     "descripcion": "Razón entre dos cantidades: escribirla, simplificarla y decir qué significa", "crear": nivel1},
    {"id": "proporciones", "nivel": 2, "ejemplos": [7, 8, 9, 10, 11, 12],
     "descripcion": "Proporciones: ¿forman proporción?, término desconocido y constante", "crear": nivel2},
    {"id": "directa-inversa-ninguna", "nivel": 3, "ejemplos": [13, 14, 15, 16, 17, 18],
     "descripcion": "¿Directa, inversa o ninguna? Solo con las magnitudes", "crear": nivel3},
]


def valido(receta, item, lineas=None, resultado=None):
    tipo = item[0]
    try:
        if tipo == "razon":
            _, clave, a, b = item
            x, y = RAZONES[clave][3](a, b)
            return a != b and gcd(x, y) > 1 and F(x, y) != 1
        if tipo == "forman":
            _, a, b, c, e = item
            return F(a, b) != 1 and len({a, b, c, e}) == 4 and e > 0
        if tipo == "termino":
            t = [v for v in item[1:] if v is not None]
            return len(set(t)) == 3 and "frac" not in sol_termino(*item[1:])[2]   # x entera
        if tipo == "serie":
            return len({F(a, b) for a, b in item[1:]}) <= 2 and len(set(item[1:])) == 3
        if tipo == "ordena":
            _, a, b, c, e = item
            return len({a, b, c, e}) == 4 and F(a, b) != 1
        return item[1] in MAGNITUDES
    except (ValueError, ZeroDivisionError, KeyError):
        return False


def ejercicio(receta, item):
    if not valido(receta, item):
        return None
    try:
        enunciado, sol, resumen = solucion(*item)
    except ValueError:
        return None
    return {"enunciado": enunciado, "solucion": sol, "resumen": resumen}


FICHA_APROBADA = EJERCICIOS
