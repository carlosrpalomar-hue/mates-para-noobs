"""Ejercicios de la ficha aritmetica-12 · Problemas de mcm y mcd (1º ESO).

Cada problema dice si es de mcm (volver a coincidir, el menor número que se puede repartir...) o de mcd
(cortar o repartir en partes iguales lo más grandes posible), lo calcula con factores primos como las fichas
aritmetica-10 y -11, y a veces da un paso más (cuántos trozos salen, a qué hora coinciden...).
Cada problema es un dict: enunciado, tipo, nums, plantea, extra (paso de después o ""), respuesta, corto.
"""
import re
from math import gcd, lcm

from recetas import aritmetica_10, aritmetica_11

MOTOR = None

FICHA = {
    "id": "aritmetica-12",
    "titulo": "Problemas de mcm y mcd",
    "curso": "1º ESO",
    "bloque": "Aritmética y Números",
    "instruccion": "Resuelve",
}

R = lambda x: f"$\\res{{{x}}}$"
COINCIDIR = "Volver a coincidir: es el mcm."
COINCIDIR3 = "Volver a coincidir los tres: es el mcm."
IGUALES = "Partes iguales, lo más grandes posible: es el mcd."


def P(enunciado, tipo, nums, plantea, respuesta, corto, extra=""):
    return {"enunciado": enunciado, "tipo": tipo, "nums": tuple(nums), "plantea": plantea,
            "extra": extra, "respuesta": respuesta, "corto": corto}


PROBLEMAS = {
    # ── Nivel 1 · mcm o mcd en parejas, con el contexto muy claro ──
    1: P("Dos autobuses salen juntos de la estación. Uno sale cada $12$ minutos y el otro cada $18$ minutos. ¿Cuántos minutos pasan hasta que vuelven a salir juntos?",
         "mcm", (12, 18), COINCIDIR, f"{R(36)} minutos", f"{R(36)} min"),
    2: P("Tenemos dos cintas de $20$ cm y $30$ cm. Queremos cortarlas en trozos iguales, lo más largos posible y sin que sobre nada. ¿Cuánto mide cada trozo?",
         "mcd", (20, 30), IGUALES, f"cada trozo mide {R(10)} cm", f"{R(10)} cm"),
    3: P("Un faro se enciende cada $8$ segundos y otro cada $10$ segundos. Acaban de encenderse a la vez. ¿Cuántos segundos tardan en volver a coincidir?",
         "mcm", (8, 10), COINCIDIR, f"{R(40)} segundos", f"{R(40)} s"),
    4: P("Hay $24$ caramelos de fresa y $36$ de limón. Queremos hacer bolsas con el mismo número de caramelos, sin mezclar sabores y con el mayor número posible en cada bolsa. ¿Cuántos caramelos van en cada bolsa?",
         "mcd", (24, 36), IGUALES, f"{R(12)} caramelos en cada bolsa", f"{R(12)} caramelos"),
    5: P("Lucía va a la piscina cada $4$ días y Pablo cada $6$ días. Hoy han coincidido. ¿Dentro de cuántos días volverán a coincidir?",
         "mcm", (4, 6), COINCIDIR, f"dentro de {R(12)} días", f"{R(12)} días"),
    6: P("En un campamento hay $18$ chicos y $24$ chicas. Se hacen equipos iguales, sin mezclar chicos y chicas, lo más grandes posible. ¿Cuántas personas tiene cada equipo?",
         "mcd", (18, 24), IGUALES, f"{R(6)} personas por equipo", f"{R(6)} personas"),
    # ── Nivel 2 · parejas más grandes: hay que decidir si es mcm o mcd ──
    7: P("Un reloj suena cada $15$ minutos y otro cada $20$ minutos. Si acaban de sonar juntos, ¿cuánto tiempo pasará hasta que vuelvan a sonar a la vez?",
         "mcm", (15, 20), COINCIDIR, f"{R(60)} minutos, es decir, $1$ hora", f"{R(60)} min"),
    8: P("Un carpintero tiene dos listones de $48$ cm y $60$ cm. Quiere cortarlos en tacos de la misma longitud, lo más largos posible, sin desperdiciar madera. ¿Cuánto medirá cada taco?",
         "mcd", (48, 60), IGUALES, f"cada taco mide {R(12)} cm", f"{R(12)} cm"),
    9: P("¿Cuál es el menor número de cromos que se puede repartir en montones de $8$ y también en montones de $12$ sin que sobre ninguno?",
         "mcm", (8, 12), "El menor múltiplo de $8$ y de $12$: es el mcm.", f"{R(24)} cromos", f"{R(24)} cromos"),
    10: P("Una papelería tiene $45$ bolígrafos azules y $60$ rojos. Quiere hacer paquetes iguales, sin mezclar colores y con el mayor número posible de bolígrafos. ¿Cuántos bolígrafos lleva cada paquete?",
          "mcd", (45, 60), IGUALES, f"{R(15)} bolígrafos por paquete", f"{R(15)} bolígrafos"),
    11: P("Marta riega los cactus cada $10$ días y los abona cada $14$ días. Hoy ha hecho las dos cosas. ¿Dentro de cuántos días volverá a hacer las dos el mismo día?",
          "mcm", (10, 14), COINCIDIR, f"dentro de {R(70)} días", f"{R(70)} días"),
    12: P("Un jardín rectangular mide $40$ m por $56$ m. Se plantan árboles en el borde, a la misma distancia unos de otros, la mayor posible, y uno en cada esquina. ¿Cada cuántos metros va un árbol?",
          "mcd", (40, 56), "Cabe justa en los dos lados y es la mayor: es el mcd.",
          f"cada {R(8)} m", f"{R(8)} m"),
    # ── Nivel 3 · tres números o una segunda pregunta ──
    13: P("Tres semáforos cambian de color cada $30$, $45$ y $60$ segundos. A las $9{:}00$ cambian los tres a la vez. ¿A qué hora volverán a cambiar juntos?",
          "mcm", (30, 45, 60), COINCIDIR3, f"a las {R('9{:}03')}", f"{R('9{:}03')}",
          "$180$ s son $3$ minutos: $9{:}00 + 3$ min $= 9{:}03$."),
    14: P("Tenemos tres cuerdas de $60$, $84$ y $108$ cm. Las cortamos en trozos iguales, lo más largos posible, sin que sobre nada. ¿Cuánto mide cada trozo? ¿Cuántos trozos salen?",
          "mcd", (60, 84, 108), IGUALES, f"trozos de {R(12)} cm; salen {R(21)} trozos", f"{R(12)} cm; {R(21)} trozos",
          "Trozos: $60 : 12 = 5$, $84 : 12 = 7$, $108 : 12 = 9$.\\par En total: $5 + 7 + 9 = 21$ trozos."),
    15: P("Ana, Hugo y Sara visitan a su abuela: Ana cada $6$ días, Hugo cada $8$ y Sara cada $12$. El $1$ de marzo coinciden los tres. ¿Qué día volverán a coincidir?",
          "mcm", (6, 8, 12), COINCIDIR3, f"el {R(25)} de marzo", f"{R(25)} de marzo",
          "$24$ días después del $1$ de marzo: $1 + 24 = 25$."),
    16: P("Queremos cubrir un suelo de $360$ cm por $480$ cm con baldosas cuadradas iguales, lo más grandes posible, sin cortar ninguna. ¿Cuánto mide el lado de cada baldosa? ¿Cuántas baldosas hacen falta?",
          "mcd", (360, 480), "Cabe justo en el largo y en el ancho y es el mayor: es el mcd.",
          f"lado de {R(120)} cm; {R(12)} baldosas", f"{R(120)} cm; {R(12)} baldosas",
          "A lo ancho caben $360 : 120 = 3$ y a lo largo $480 : 120 = 4$.\\par Baldosas: $3 \\cdot 4 = 12$."),
    17: P("Los alumnos de un colegio se pueden colocar en filas de $4$, de $5$ o de $6$ sin que sobre nadie. Son más de $100$ y menos de $150$. ¿Cuántos alumnos hay?",
          "mcm", (4, 5, 6), "Es un múltiplo de $4$, $5$ y $6$: un múltiplo del mcm.", f"{R(120)} alumnos", f"{R(120)} alumnos",
          "Múltiplos de $60$: $60$, $120$, $180$... Entre $100$ y $150$ solo está el $120$."),
    18: P("Una tienda tiene $48$ litros de aceite de girasol, $72$ de oliva y $120$ de maíz. Quiere envasarlos en garrafas iguales, lo más grandes posible, sin mezclar aceites. ¿De cuántos litros es cada garrafa? ¿Cuántas garrafas llena?",
          "mcd", (48, 72, 120), IGUALES, f"garrafas de {R(24)} litros; {R(10)} garrafas", f"{R(24)} L; {R(10)} garrafas",
          "Garrafas: $48 : 24 = 2$, $72 : 24 = 3$, $120 : 24 = 5$.\\par En total: $2 + 3 + 5 = 10$ garrafas."),
}
FICHA_APROBADA = PROBLEMAS


def plano(s):
    """Texto aproximado que se ve, para medir si una línea cabe."""
    s = re.sub(r"\\color\{[^}]*\}|\\(mathrm|res|par)\b|[{}$ ]", "", s)
    return s.replace("\\cdot", "·")


def calculo(tipo, nums, ancho=48):
    """(factorizaciones en una línea, línea del mcm/mcd) con factores primos, como en las fichas 90 y 91."""
    mod = aritmetica_10 if tipo == "mcm" else aritmetica_11
    s = mod.solucion(tipo, nums)[1]
    _, resto = s.split(r"\par\vspace{3pt}", 1)
    facts, final = resto.split(r"\par\vspace{2pt}", 1)
    if len(plano(final)) <= ancho:          # si cabe, el mcm/mcd entero en una línea
        final = final.replace(r"$\par $", " ")
    return facts.replace(r"\par ", r",\ "), final


def desarrollo(p):
    facts, final = calculo(p["tipo"], p["nums"])
    partes = [p["plantea"], facts, final] + ([p["extra"]] if p["extra"] else []) + [f"Solución: {p['respuesta']}."]
    return r"\par ".join(partes)


# ---------------------------------------------------------------------------
# Recetas para el generador de exámenes: plantillas con números al azar
# ---------------------------------------------------------------------------
NOMBRES = ["Lucía", "Pablo", "Ana", "Hugo", "Marta", "Leo", "Sara", "Iván"]


def pareja(r, lo, hi, paso=1, tope=None):
    while True:
        a, b = sorted(r.sample(range(lo, hi + 1, paso), 2))
        if gcd(a, b) > 1 and gcd(a, b) not in (a, b) and (tope is None or lcm(a, b) <= tope):
            return a, b


def coincidir(r, grande=False):
    a, b = pareja(r, 6 if grande else 3, 24 if grande else 12, tope=120)
    m = lcm(a, b)
    n1, n2 = r.sample(NOMBRES, 2)
    plantillas = [
        (f"Dos autobuses salen juntos de la estación. Uno sale cada ${a}$ minutos y el otro cada ${b}$ minutos. ¿Cuántos minutos pasan hasta que vuelven a salir juntos?", "minutos", "min"),
        (f"Un faro se enciende cada ${a}$ segundos y otro cada ${b}$ segundos. Acaban de encenderse a la vez. ¿Cuántos segundos tardan en volver a coincidir?", "segundos", "s"),
        (f"{n1} va a la piscina cada ${a}$ días y {n2} cada ${b}$ días. Hoy han coincidido. ¿Dentro de cuántos días volverán a coincidir?", "días", "días"),
    ]
    e, u, uc = r.choice(plantillas)
    return P(e, "mcm", (a, b), COINCIDIR, f"{R(m)} {u}", f"{R(m)} {uc}")


def repartir(r, grande=False):
    a, b = pareja(r, 24 if grande else 8, 120 if grande else 40, paso=2 if grande else 1)
    d = gcd(a, b)
    plantillas = [
        (f"Tenemos dos cintas de ${a}$ cm y ${b}$ cm. Queremos cortarlas en trozos iguales, lo más largos posible y sin que sobre nada. ¿Cuánto mide cada trozo?", f"cada trozo mide {R(d)} cm", f"{R(d)} cm"),
        (f"Hay ${a}$ caramelos de fresa y ${b}$ de limón. Queremos hacer bolsas con el mismo número de caramelos, sin mezclar sabores y con el mayor número posible en cada bolsa. ¿Cuántos caramelos van en cada bolsa?", f"{R(d)} caramelos en cada bolsa", f"{R(d)} caramelos"),
        (f"En un campamento hay ${a}$ chicos y ${b}$ chicas. Se hacen equipos iguales, sin mezclar chicos y chicas, lo más grandes posible. ¿Cuántas personas tiene cada equipo?", f"{R(d)} personas por equipo", f"{R(d)} personas"),
    ]
    e, resp, c = r.choice(plantillas)
    return P(e, "mcd", (a, b), IGUALES, resp, c)


def mcm_tres(r):
    while True:
        ns = tuple(sorted(r.sample([2, 3, 4, 5, 6, 8, 9, 10, 12, 15], 3)))
        m = lcm(*ns)
        if m not in ns and m <= 29:
            break
    a, b, c = ns
    n1, n2, n3 = r.sample(NOMBRES, 3)
    return P(f"{n1}, {n2} y {n3} visitan a su abuela: {n1} cada ${a}$ días, {n2} cada ${b}$ y {n3} cada ${c}$. El $1$ de marzo coinciden los tres. ¿Qué día volverán a coincidir?",
             "mcm", ns, COINCIDIR3, f"el {R(1 + m)} de marzo", f"{R(1 + m)} de marzo", f"${m}$ días después del $1$ de marzo: $1 + {m} = {1 + m}$.")


def mcd_tres(r):
    while True:
        d = r.choice([4, 6, 8, 10, 12, 15])
        ks = sorted(r.sample(range(2, 10), 3))
        if gcd(*ks) == 1:
            break
    ns = tuple(d * k for k in ks)
    tr = ", ".join(f"${n} : {d} = {k}$" for n, k in zip(ns, ks))
    return P(f"Tenemos tres cuerdas de ${ns[0]}$, ${ns[1]}$ y ${ns[2]}$ cm. Las cortamos en trozos iguales, lo más largos posible, sin que sobre nada. ¿Cuánto mide cada trozo? ¿Cuántos trozos salen?",
             "mcd", ns, IGUALES, f"trozos de {R(d)} cm; salen {R(sum(ks))} trozos", f"{R(d)} cm; {R(sum(ks))} trozos",
             f"Trozos: {tr}.\\par En total: ${' + '.join(map(str, ks))} = {sum(ks)}$ trozos.")


RECETAS = [
    {"id": "coincidir", "nivel": 1, "ejemplos": [1, 3, 5], "descripcion": "Volver a coincidir (mcm), parejas pequeñas",
     "crear": lambda r: coincidir(r)},
    {"id": "partes-iguales", "nivel": 1, "ejemplos": [2, 4, 6], "descripcion": "Partes iguales lo más grandes posible (mcd), parejas pequeñas",
     "crear": lambda r: repartir(r)},
    {"id": "coincidir-grandes", "nivel": 2, "ejemplos": [7, 9, 11], "descripcion": "Problemas de mcm con números más grandes",
     "crear": lambda r: coincidir(r, True)},
    {"id": "partes-iguales-grandes", "nivel": 2, "ejemplos": [8, 10, 12], "descripcion": "Problemas de mcd con números más grandes",
     "crear": lambda r: repartir(r, True)},
    {"id": "mcm-tres-y-segunda-pregunta", "nivel": 3, "ejemplos": [13, 15, 17], "descripcion": "mcm de tres números y un paso más",
     "crear": mcm_tres},
    {"id": "mcd-tres-y-segunda-pregunta", "nivel": 3, "ejemplos": [14, 16, 18], "descripcion": "mcd con una segunda pregunta (cuántos trozos...)",
     "crear": mcd_tres},
]


def valido(receta, p, lineas=None, resultado=None):
    ns = p["nums"]
    v = lcm(*ns) if p["tipo"] == "mcm" else gcd(*ns)
    return v not in ns and v > 1


def ejercicio(receta, p):
    if not valido(receta, p):
        return None
    return {"enunciado": p["enunciado"], "tipo": p["tipo"], "datos": list(p["nums"]),
            "solucion": desarrollo(p), "resumen": p["corto"]}
