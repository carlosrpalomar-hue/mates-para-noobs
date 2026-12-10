"""Ejercicios de la ficha aritmetica-22 · Problemas de porcentajes (1º ESO).

Los mismos tres casos que la ficha aritmetica-21, con enunciado:
- cantidad: el p % de N (descuentos, IVA, alumnos...). Con "resta" o "suma" se contesta lo que se paga.
- total: el p % de .... es v; falta la cantidad. Con "resta", lo que falta (N - v).
- que: v de N; falta el porcentaje. Con "resta", antes se calcula la parte que se pregunta (N - dada).
Colores como en el repaso: porcentaje azul, cantidad verde, resultado rojo.
"""
from collections import namedtuple
from fractions import Fraction as F

from recetas.aritmetica_17 import arr, col, d
from recetas.aritmetica_17 import nota as _nota

MOTOR = None

FICHA = {
    "id": "aritmetica-22",
    "titulo": "Problemas de porcentajes",
    "curso": "1º ESO",
    "bloque": "Aritmética y Números",
    "instruccion": "Resuelve",
}

AZUL, VERDE, ROJO, GRIS = "mpnBlue", "mpnGreen", "mpnRed", "mpnMuted"
PC = r"\%"


def nota(c, t):
    return _nota(c, t.replace("%", r"\%"))


def ud(u):
    return f"\\,\\text{{{u}}}" if u else ""


# tipo; texto con {p} {n} {v} {dada}; unidad; nota del cálculo; extra (resta/suma); nota del extra; valores de N
T = namedtuple("T", "tipo texto u nota extra nota_extra ns")

PLANTILLAS = {
    # ── el porcentaje de una cantidad ──
    "gafas": T("cantidad", "En una clase de {n} alumnos, el {p}~\\% lleva gafas. ¿Cuántos alumnos llevan gafas?", "",
               "llevan gafas", None, None, range(20, 33)),
    "ninos": T("cantidad", "Mi pueblo tiene {n} habitantes y el {p}~\\% son niños. ¿Cuántos niños hay?", "",
               "niños", None, None, range(500, 3001, 100)),
    "ahorro": T("cantidad", "Lucía ha ahorrado {n}~€ y se gasta el {p}~\\% en un libro. ¿Cuánto cuesta el libro?", "€",
                "el libro", None, None, range(20, 201, 10)),
    "comics": T("cantidad", "De los {n} libros de la biblioteca, el {p}~\\% son cómics. ¿Cuántos cómics hay?", "",
                "cómics", None, None, range(100, 1001, 20)),
    "camiseta": T("cantidad", "Una camiseta cuesta {n}~€ y tiene un {p}~\\% de descuento. ¿Cuánto pagas?", "€",
                  "el descuento", "resta", "lo que pagas", range(10, 61, 2)),
    "pantalon": T("cantidad", "Un pantalón de {n}~€ está rebajado un {p}~\\%. ¿Cuánto cuesta ahora?", "€",
                  "la rebaja", "resta", "lo que cuesta ahora", range(20, 81, 5)),
    "iva": T("cantidad", "El ordenador que quiere Ana cuesta {n}~€ sin IVA. Si el IVA es el {p}~\\%, ¿cuánto cuesta con IVA?", "€",
             "el IVA", "suma", "el precio con IVA", range(100, 1001, 100)),
    # ── falta la cantidad ──
    "bici": T("total", "En una clase, {v} alumnos van en bici al instituto, que son el {p}~\\% de la clase. ¿Cuántos alumnos hay en la clase?", "",
              "alumnos de la clase", None, None, range(20, 33)),
    "paginas": T("total", "Pablo ha leído {v} páginas, que son el {p}~\\% del libro. ¿Cuántas páginas tiene el libro?", "",
                 "páginas del libro", None, None, range(80, 401, 20)),
    "senal": T("total", "Hemos pagado {v}~€ de señal, que es el {p}~\\% del precio de una bici. ¿Cuánto cuesta la bici?", "€",
               "el precio de la bici", None, None, range(50, 501, 10)),
    "club": T("total", "El {p}~\\% de los socios de un club son menores de edad: son {v} socios. ¿Cuántos socios tiene el club?", "",
              "socios del club", None, None, range(100, 801, 20)),
    "viaje": T("total", "Ya llevamos {v}~km, que son el {p}~\\% del viaje. ¿Cuántos kilómetros nos faltan?", "km",
               "km del viaje", "resta", "los que faltan", range(100, 601, 20)),
    "abrigo": T("total", "Con un descuento del {p}~\\%, nos ahorramos {v}~€ en un abrigo. ¿Cuánto costaba el abrigo?", "€",
                "el precio del abrigo", None, None, range(40, 201, 10)),
    # ── falta el porcentaje ──
    "examen": T("que", "En un examen de {n} alumnos aprueban {dada}. ¿Qué porcentaje de alumnos suspende?", "",
                "suspenden", "resta", None, range(20, 33)),
    "partidos": T("que", "Un equipo ha jugado {n} partidos y ha ganado {dada}. ¿Qué porcentaje de partidos ha ganado?", "",
                  None, None, None, [20, 25, 40, 50]),
    "zapatillas": T("que", "Unas zapatillas costaban {n}~€ y ahora cuestan {dada}~€. ¿Qué porcentaje de descuento tienen?", "€",
                    "el descuento", "resta", None, range(20, 101, 10)),
    "andando": T("que", "De los {n} alumnos del instituto, {dada} van andando. ¿Qué porcentaje va andando?", "",
                 None, None, None, range(100, 801, 100)),
    "cromos": T("que", "Carlos tenía {n} cromos y ha regalado {dada}. ¿Qué porcentaje de sus cromos ha regalado?", "",
                None, None, None, [20, 40, 50, 60, 80, 120, 200]),
    "gastos": T("que", "Lola tenía {n}~€ y se ha gastado {dada}~€. ¿Qué porcentaje del dinero le queda?", "€",
                "le queda", "resta", None, range(20, 101, 4)),
}


def txt(x):
    return d(F(x))


def sol_cantidad(t, p, n):
    v = F(p) * n / 100
    u = ud(t.u)
    fila = (f"\\dfrac{{{col(AZUL, d(p))} \\cdot {col(VERDE, d(n))}}}{{100}} = \\dfrac{{{d(F(p) * n)}}}{{100}} = ")
    if not t.extra:
        return [fila + f"\\res{{{d(v)}}}{u} & {nota(GRIS, t.nota)}"], f"\\res{{{d(v)}}}{u}"
    w = n - v if t.extra == "resta" else n + v
    op = "-" if t.extra == "resta" else "+"
    return ([fila + f"{col(ROJO, d(v))}{u} & {nota(GRIS, t.nota)}",
             f"{col(VERDE, d(n))} {op} {col(ROJO, d(v))} = \\res{{{d(w)}}}{u} & {nota(GRIS, t.nota_extra)}"],
            f"\\res{{{d(w)}}}{u}")


def sol_total(t, p, v):
    n = F(v) * 100 / p
    u = ud(t.u)
    fila = f"\\dfrac{{{col(ROJO, d(v))} \\cdot 100}}{{{col(AZUL, d(p))}}} = \\dfrac{{{d(F(v) * 100)}}}{{{d(p)}}} = "
    if not t.extra:
        return [fila + f"\\res{{{d(n)}}}{u} & {nota(GRIS, t.nota)}"], f"\\res{{{d(n)}}}{u}"
    return ([fila + f"{col(VERDE, d(n))}{u} & {nota(GRIS, t.nota)}",
             f"{col(VERDE, d(n))} - {col(ROJO, d(v))} = \\res{{{d(n - v)}}}{u} & {nota(GRIS, t.nota_extra)}"],
            f"\\res{{{d(n - v)}}}{u}")


def sol_que(t, dada, n):
    u = ud(t.u)
    filas = []
    parte = F(dada)
    if t.extra == "resta":
        parte = n - parte
        filas.append(f"{col(VERDE, d(n))} - {d(dada)} = {col(ROJO, d(parte))}{u} & {nota(GRIS, t.nota)}")
    p = parte * 100 / n
    filas.append(f"\\dfrac{{{col(ROJO, d(parte))} \\cdot 100}}{{{col(VERDE, d(n))}}} = \\dfrac{{{d(parte * 100)}}}{{{d(n)}}} = \\res{{{d(p)}}}{PC} & "
                 f"{nota(GRIS, 'el resultado por 100, entre la cantidad')}")
    return filas, f"\\res{{{d(p)}}}{PC}"


def solucion(tipo, clave, a, b):
    t = PLANTILLAS[clave]
    assert t.tipo == tipo
    if tipo == "cantidad":
        enun = t.texto.format(p=txt(a), n=txt(b))
        filas, res = sol_cantidad(t, a, b)
    elif tipo == "total":
        enun = t.texto.format(p=txt(a), v=txt(b))
        filas, res = sol_total(t, a, b)
    else:
        enun = t.texto.format(dada=txt(a), n=txt(b))
        filas, res = sol_que(t, a, b)
    return enun, arr(filas), f"${res}$"


EJERCICIOS = {
    # Nivel 1: el porcentaje de una cantidad
    1: ("cantidad", "gafas", 40, 25),
    2: ("cantidad", "ninos", 15, 1200),
    3: ("cantidad", "ahorro", 35, 80),
    4: ("cantidad", "comics", 5, 360),
    5: ("cantidad", "camiseta", 15, 20),
    6: ("cantidad", "iva", 21, 600),
    # Nivel 2: falta la cantidad
    7: ("total", "bici", 30, 9),
    8: ("total", "paginas", 25, 45),
    9: ("total", "senal", 20, 12),
    10: ("total", "club", 15, 36),
    11: ("total", "viaje", 60, 84),
    12: ("total", "abrigo", 25, 15),
    # Nivel 3: falta el porcentaje
    13: ("que", "examen", 20, 25),
    14: ("que", "partidos", 26, 40),
    15: ("que", "zapatillas", 40, 50),
    16: ("que", "andando", 75, 300),
    17: ("que", "cromos", 42, 120),
    18: ("que", "gastos", 36, 48),
}


# ---------------------------------------------------------------------------
# Recetas para el generador de exámenes
# ---------------------------------------------------------------------------
PS = [5, 10, 15, 20, 25, 30, 35, 40, 45, 50, 60, 65, 70, 75, 80, 90]


def _p_n(r, t, ps=PS):
    for _ in range(200):
        p, n = r.choice(ps), r.choice(list(t.ns))
        if p * n % 100 == 0:
            return p, n
    return 50, 2 * (min(t.ns) // 2 + 1)


def _claves(tipo):
    return [k for k, t in PLANTILLAS.items() if t.tipo == tipo]


def nivel1(r):
    k = r.choice(_claves("cantidad"))
    t = PLANTILLAS[k]
    ps = [21] if k == "iva" else PS
    p, n = _p_n(r, t, ps)
    return ("cantidad", k, p, n)


def nivel2(r):
    k = r.choice(_claves("total"))
    p, n = _p_n(r, PLANTILLAS[k])
    return ("total", k, p, p * n // 100)


def nivel3(r):
    k = r.choice(_claves("que"))
    t = PLANTILLAS[k]
    p, n = _p_n(r, t)
    parte = p * n // 100
    return ("que", k, n - parte if t.extra == "resta" else parte, n)


RECETAS = [
    {"id": "problemas-porcentaje-de-una-cantidad", "nivel": 1, "ejemplos": [1, 2, 3, 4, 5, 6],
     "descripcion": "Problemas: el porcentaje de una cantidad (descuentos, IVA...)", "crear": nivel1},
    {"id": "problemas-falta-la-cantidad", "nivel": 2, "ejemplos": [7, 8, 9, 10, 11, 12],
     "descripcion": "Problemas: calcular el total conociendo el porcentaje y la parte", "crear": nivel2},
    {"id": "problemas-falta-el-porcentaje", "nivel": 3, "ejemplos": [13, 14, 15, 16, 17, 18],
     "descripcion": "Problemas: qué porcentaje es una parte del total", "crear": nivel3},
]


def valido(receta, item, lineas=None, resultado=None):
    tipo, clave, a, b = item
    if tipo == "que" and not 0 < a < b:
        return False
    if tipo == "total" and a >= 100:
        return False
    try:
        solucion(*item)
    except ValueError:
        return False
    return True


def ejercicio(receta, item):
    if not valido(receta, item):
        return None
    e, sol, res = solucion(*item)
    return {"enunciado": e, "solucion": sol, "resumen": res}


FICHA_APROBADA = EJERCICIOS
