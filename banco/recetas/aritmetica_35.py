"""Ejercicios de la ficha aritmetica-35 · Magnitudes: ¿directa, inversa o ninguna? (1º/2º ESO). Ficha Nº 183.

Ficha entera del tipo del nivel 3 de la Nº 97 (aritmetica-17), sin repetir sus situaciones ni las del nivel 1 de la
Nº 100 (aritmetica-20).
- Niveles 1 y 2: solo las magnitudes; la solución da la razón en una frase y la palabra en su color.
- Nivel 3: además, un ejemplo con números que lo demuestra. Los pares del ejemplo se comprueban con código:
  directa → el cociente es siempre el mismo; inversa → el producto es siempre el mismo; ninguna → ni lo uno ni lo otro.
"""
import re
from fractions import Fraction as F

from recetas.proporcionalidad_directa import AZUL, ROJO, VERDE, d, hueco  # noqa: F401

MOTOR = None

FICHA = {
    "id": "aritmetica-35",
    "titulo": "Magnitudes: ¿directa, inversa o ninguna?",
    "curso": "1º/2º ESO",
    "bloque": "Aritmética y Números",
    "instruccion": "Decide",
}

COLOR_TIPO = {"directa": VERDE, "inversa": AZUL, "ninguna": ROJO}

# clave: (magnitud 1, magnitud 2, tipo, razonamiento)
SITUACIONES = {
    # nivel 1: casos claros
    "cine": ("Las entradas de cine que compras", "lo que pagas", "directa",
             "el doble de entradas cuesta el doble; el triple, el triple"),
    "gasolina": ("Los litros de gasolina que echas", "lo que pagas", "directa",
                 "el doble de litros cuesta el doble"),
    "pizza": ("Las personas que se reparten una pizza", "el trozo que le toca a cada una", "inversa",
              "entre el doble de personas, a cada una le toca la mitad"),
    "horas": ("Las horas que trabajas, cobrando lo mismo cada hora", "lo que ganas", "directa",
              "el doble de horas, el doble de dinero"),
    "pintores": ("Los pintores, todos iguales, que pintan una casa", "los días que tardan", "inversa",
                 "el doble de pintores tarda la mitad de días"),
    "pista": ("Las vueltas que das a una pista", "los metros que recorres", "directa",
              "el doble de vueltas son el doble de metros"),
    "fotocopias": ("Las fotocopias que haces", "lo que pagas", "directa", "el doble de copias cuesta el doble"),
    "regalo": ("Los amigos que pagan un regalo a partes iguales", "lo que paga cada uno", "inversa",
               "entre el doble de amigos, cada uno paga la mitad"),
    # nivel 2: aparece «ninguna» y alguna trampa
    "cuaderno": ("Las hojas de un cuaderno", "su peso", "directa", "el doble de hojas pesa el doble"),
    "estudio": ("Las horas que estudias", "la nota del examen", "ninguna",
                "estudiar el doble no asegura el doble de nota; no hay una relación fija"),
    "cromos": ("El precio de cada cromo", "los cromos que puedes comprar con 10 €", "inversa",
               "si cada cromo cuesta el doble, compras la mitad"),
    "taxi": ("Kilómetros en un taxi que cobra 3 € al subir y 1 € por kilómetro", "lo que pagas", "ninguna",
             "por los 3 € fijos, el doble de kilómetros no cuesta el doble ($2$ km: $5$ €; $4$ km: $7$ €)"),
    "excursion": ("Los alumnos de una excursión, con un autobús de precio fijo", "lo que paga cada uno", "inversa",
                  "el autobús cuesta lo mismo: entre el doble de alumnos, cada uno paga la mitad"),
    "helados": ("La temperatura del día", "los helados que vende una heladería", "ninguna",
                "con más calor se venden más, pero el doble de grados no da el doble de helados"),
    "movil": ("La batería que gasta un móvil viendo vídeos", "el tiempo que los ves", "directa",
              "el doble de tiempo gasta el doble de batería"),
    "zapato": ("Tu número de zapato", "tu nota de matemáticas", "ninguna", "una cosa no depende de la otra"),
}

# Nivel 3: situación con su ejemplo con números. pares = (magnitud 1, magnitud 2)
RAZONA = {
    "vela": ("La altura de una vela encendida, que baja 2 cm cada hora y empieza con 20 cm", "el tiempo que lleva ardiendo",
             "ninguna", ("horas", "cm"), [(1, 18), (2, 16)],
             "la altura baja, pero con el doble de tiempo no queda la mitad"),
    "poligono": ("Los lados de un polígono regular de 2 cm de lado", "su perímetro", "directa", ("lados", "cm"),
                 [(3, 6), (6, 12), (9, 18)], "perímetro $= 2 \\cdot$ lados: el doble de lados, el doble de perímetro"),
    "radio": ("El radio de una circunferencia", "su longitud ($L = 2 \\cdot 3{,}14 \\cdot r$)", "directa", ("cm", "cm"),
              [(1, F("6.28")), (2, F("12.56")), (3, F("18.84"))], "el doble de radio, el doble de longitud"),
    "rectangulo": ("En los rectángulos de 24 cm² de área, la base", "la altura", "inversa", ("base", "altura"),
                   [(2, 12), (3, 8), (4, 6)], "base $\\cdot$ altura $= 24$: el doble de base, la mitad de altura"),
    "libro": ("Las páginas que lees cada día", "los días que tardas en leer un libro de 200 páginas", "inversa",
              ("páginas al día", "días"), [(10, 20), (20, 10), (25, 8)],
              "leyendo el doble cada día, tardas la mitad"),
    "faltan": ("Libro de 200 páginas: las páginas que has leído", "las que te faltan", "ninguna",
               ("leídas", "faltan"), [(50, 150), (100, 100)],
               "siempre suman 200: con el doble de leídas, las que faltan no son el doble ni la mitad"),
    "coche": ("Los kilómetros que recorre un coche que gasta 6 litros cada 100 km", "los litros que gasta", "directa",
              ("km", "litros"), [(100, 6), (200, 12), (300, 18)], "el doble de kilómetros gasta el doble"),
    "cola": ("Las cajas abiertas en un supermercado, todas igual de rápidas", "el tiempo que tarda en atenderse una cola de 60 clientes",
             "inversa", ("cajas", "minutos"), [(2, 30), (3, 20), (4, 15)], "el doble de cajas tarda la mitad"),
    "cubo": ("El lado de un cubo", "su volumen", "ninguna", ("cm", "cm³"), [(1, 1), (2, 8)],
                 "con el doble de lado el volumen es 8 veces mayor, no el doble"),
}


def tipo_de(pares):
    """Comprueba con los números qué relación hay."""
    cocientes = {F(b) / F(a) for a, b in pares}
    productos = {F(a) * F(b) for a, b in pares}
    if len(cocientes) == 1:
        return "directa", cocientes.pop()
    if len(productos) == 1:
        return "inversa", productos.pop()
    return "ninguna", None


def enunciado(m1, m2):
    """Sin artículo delante («Entradas de cine…»): así ningún nivel abre dos ejercicios con la misma palabra."""
    m1 = re.sub(r"^(Las|Los|La|El|Un|Una) ", "", m1)
    m1 = m1[0].upper() + m1[1:]
    return f"{m1} y {m2}." if m2 else f"{m1}."


def palabra(tipo):
    return rf"{{\color{{{COLOR_TIPO[tipo]}}}\textbf{{{tipo}}}}}"


def sol_situacion(clave):
    m1, m2, tipo, razon = SITUACIONES[clave]
    cuerpo = rf"{{\small {razon[0].upper() + razon[1:]}.}}\par\nobreak " + palabra(tipo)
    return enunciado(m1, m2), cuerpo, rf"\textbf{{{tipo}}}"


def sol_razona(clave):
    m1, m2, tipo, (u1, u2), pares, razon = RAZONA[clave]
    calc, k = tipo_de(pares)
    assert calc == tipo, (clave, calc, tipo)
    c = COLOR_TIPO[tipo]
    lista = r",\ \ ".join(f"{d(a)} \\to {d(b)}" for a, b in pares)
    if tipo == "directa":
        cuenta = " = ".join(rf"\tfrac{{{d(b)}}}{{{d(a)}}}" for a, b in pares) + f" = {{\\color{{{c}}}{d(k)}}}"
        texto = rf"el cociente es siempre el mismo: ${cuenta}$"
    elif tipo == "inversa":
        cuenta = " = ".join(f"{d(a)} \\cdot {d(b)}" for a, b in pares) + f" = {{\\color{{{c}}}{d(k)}}}"
        texto = rf"el producto es siempre el mismo: ${cuenta}$"
    else:
        (a1, b1), (a2, b2) = pares[:2]
        texto = (rf"de ${d(a1)}$ a ${d(a2)}$ es el doble, pero ${d(b2)}$ no es el doble (${d(2 * b1)}$) "
                 rf"ni la mitad (${d(F(b1, 2))}$) de ${d(b1)}$")
    cuerpo = (rf"{{\small {razon[0].upper() + razon[1:]}.}}\par\nobreak "
              rf"{{\small Ejemplo ({u1} $\to$ {u2}): ${lista}$; {texto}.}}\par\nobreak " + palabra(tipo))
    return enunciado(m1, m2), cuerpo, rf"\textbf{{{tipo}}}"


def solucion(tipo, clave):
    return (sol_situacion if tipo == "situacion" else sol_razona)(clave)


EJERCICIOS = {
    1: ("situacion", "cine"), 2: ("situacion", "gasolina"), 3: ("situacion", "pizza"),
    4: ("situacion", "horas"), 5: ("situacion", "pintores"), 6: ("situacion", "pista"),
    7: ("situacion", "cuaderno"), 8: ("situacion", "estudio"), 9: ("situacion", "cromos"),
    10: ("situacion", "taxi"), 11: ("situacion", "excursion"), 12: ("situacion", "helados"),
    13: ("razona", "vela"), 14: ("razona", "poligono"), 15: ("razona", "radio"),
    16: ("razona", "rectangulo"), 17: ("razona", "libro"), 18: ("razona", "faltan"),
}


# ---------------------------------------------------------------------------
# Recetas para el generador de exámenes
# ---------------------------------------------------------------------------
N1 = ["cine", "gasolina", "pizza", "horas", "pintores", "pista", "fotocopias", "regalo"]
N2 = ["cuaderno", "estudio", "cromos", "taxi", "excursion", "helados", "movil", "zapato"]

RECETAS = [
    {"id": "magnitudes-casos-claros", "nivel": 1, "ejemplos": [1, 2, 3, 4, 5, 6],
     "descripcion": "¿Directa o inversa? Situaciones claras de la vida diaria", "crear": lambda r: ("situacion", r.choice(N1))},
    {"id": "magnitudes-con-trampa", "nivel": 2, "ejemplos": [7, 8, 9, 10, 11, 12],
     "descripcion": "¿Directa, inversa o ninguna? Con casos que no son proporcionales", "crear": lambda r: ("situacion", r.choice(N2))},
    {"id": "magnitudes-razona-con-numeros", "nivel": 3, "ejemplos": [13, 14, 15, 16, 17, 18],
     "descripcion": "¿Directa, inversa o ninguna? Razonado con un ejemplo con números",
     "crear": lambda r: ("razona", r.choice(list(RAZONA)))},
]


def valido(receta, item, lineas=None, resultado=None):
    tipo, clave = item
    if tipo == "situacion":
        return clave in SITUACIONES
    try:
        sol_razona(clave)
    except (AssertionError, KeyError):
        return False
    return True


def ejercicio(receta, item):
    if not valido(receta, item):
        return None
    e, sol, res = solucion(*item)
    return {"enunciado": e, "solucion": sol, "resumen": res}


FICHA_APROBADA = EJERCICIOS
