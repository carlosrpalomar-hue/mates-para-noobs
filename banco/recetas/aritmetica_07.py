"""Ejercicios de la ficha aritmetica-07 · Múltiplos y divisores (1º ESO).

Cada ejercicio es (tipo, datos). solucion() escribe el enunciado, la solución paso a paso y el resultado
corto del cuadro resumen, y calcula todo (nada se escribe a mano).
"""

FICHA = {
    "id": "aritmetica-07",
    "titulo": "Múltiplos y divisores",
    "curso": "1º ESO",
    "bloque": "Aritmética y Números",
    "instruccion": "Responde",
}

EJERCICIOS = {
    # Nivel 1
    1: ("primeros", 7, 6),
    2: ("primeros", 12, 5),
    3: ("es_multiplo", 84, 7),
    4: ("es_divisor", 6, 75),
    5: ("es_multiplo", 98, 8),
    6: ("es_divisor", 9, 117),
    # Nivel 2
    7: ("divisores", 20),
    8: ("divisores", 36),
    9: ("divisores", 45),
    10: ("entre", 6, 40, 70),
    11: ("entre", 15, 100, 160),
    12: ("divisores", 50),
    # Nivel 3
    13: ("divisores", 42),
    14: ("divisores", 17),
    15: ("menor_mayor", 7, 100),
    16: ("mayor_menor", 9, 200),
    17: ("cuantos", 48),
    18: ("multiplo_y_divisor", 4, 40),
}

DIV = r"\mathbin{:}"
AZUL, VERDE, ROJO, AMBAR = r"\color{mpnBlue}", r"\color{mpnGreen}", r"\color{mpnRed}", r"\color{mpnAmberText}"
lista = lambda xs: ", ".join(str(x) for x in xs)
col = lambda c, x: "{" + c + f"{x}" + "}"


def divisores(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def parejas(n):
    """Divide entre 1, 2, 3, ... hasta que el cociente ya no es mayor que el divisor.
    Devuelve (parejas exactas, divisiones no exactas, número donde se para)."""
    pares, no = [], []
    d = 1
    while True:
        if n % d == 0:
            if n // d >= d:
                pares.append((d, n // d))
        elif n // d > d:
            no.append(d)
        if n // d <= d:
            return pares, no, d
        d += 1


def galera(n, d, ultima=False):
    """La división como en el cuaderno (macro \\galera del preámbulo): resto verde si es 0 y rojo si no;
    cociente azul si es exacta; en la última división, divisor y cociente en ámbar para compararlos."""
    q, r = divmod(n, d)
    resto = col(VERDE if r == 0 else ROJO, r)
    dd, qq = (col(AMBAR, d), col(AMBAR, q)) if ultima else (d, col(AZUL, q) if r == 0 else q)
    return f"$\\galera{{{n}}}{{{dd}}}{{{qq}}}{{{resto}}}$"


def pasos_divisores(n):
    pares, _, p = parejas(n)
    s = r"\quad ".join(galera(n, d, d == p) for d in range(1, p + 1)) + r"\par\vspace{2pt}"
    s += "Parejas: " + ", ".join(f"${a} \\cdot {col(AZUL, b)}$" for a, b in pares) + r".\par "
    s += f"Paramos: el cociente (${col(AMBAR, n // p)}$) ya no supera al divisor (${col(AMBAR, p)}$).\\par "
    return s


def conj(nombre, xs):
    return f"$\\mathrm{{{nombre}}} = \\res{{\\{{{lista(xs)}\\}}}}$"


def solucion(tipo, *a):
    if tipo == "primeros":
        n, k = a
        xs = [n * i for i in range(1, k + 1)]
        return (f"${k}$ primeros múltiplos de ${n}$.",
                f"Multiplicamos ${n}$ por $1, 2, 3, \\ldots, {k}$:\\par $\\res{{{lista(xs)}}}$",
                f"$\\res{{{lista(xs)}}}$")
    if tipo in ("es_multiplo", "es_divisor"):
        if tipo == "es_multiplo":
            m, d = a
            enun = f"¿Es ${m}$ múltiplo de ${d}$?"
            frase = f"${m}$ {{}}es múltiplo de ${d}$"
        else:
            d, m = a
            enun = f"¿Es ${d}$ divisor de ${m}$?"
            frase = f"${d}$ {{}}es divisor de ${m}$"
        q, r = divmod(m, d)
        if r == 0:
            sol = (galera(m, d) + f"\\quad Resto ${col(VERDE, 0)}$: es exacta.\\par\\vspace{{2pt}} "
                   f"\\textbf{{Sí}}, " + frase.format("") + f" (${d} \\cdot {q} = {m}$).")
            return enun, sol, r"\textbf{Sí}"
        sol = (galera(m, d) + f"\\quad Resto ${col(ROJO, r)}$: no es exacta.\\par\\vspace{{2pt}} "
               f"\\textbf{{No}}, " + frase.format("no ") + ".")
        return enun, sol, r"\textbf{No}"
    if tipo in ("divisores", "cuantos"):
        n, = a
        ds = divisores(n)
        if tipo == "divisores":
            sol = pasos_divisores(n) + conj(f"Div({n})", ds)
            if len(ds) == 2:
                sol += f"\\par Solo tiene dos divisores: el $1$ y él mismo."
            return f"$\\mathrm{{Div}}({n})$", sol, f"$\\res{{\\{{{lista(ds)}\\}}}}$"
        sol = (pasos_divisores(n) + f"$\\mathrm{{Div}}({n}) = \\{{{lista(ds)}\\}}$\\par "
               f"Tiene $\\res{{{len(ds)}}}$ divisores.")
        return f"¿Cuántos divisores tiene ${n}$? Escríbelos todos.", sol, f"$\\res{{{len(ds)}}}$"
    if tipo == "entre":
        n, lo, hi = a
        q, r = divmod(lo, n)
        xs = [x for x in range(n * (q + 1), hi, n)]
        sol = (galera(lo, n) + f"\\quad ${n} \\cdot {q} = {n * q}$ no llega a ${lo}$:\\par "
               f"el primero es ${n} \\cdot {q + 1} = {xs[0]}$.\\par\\vspace{{2pt}} "
               f"Sumamos ${n}$ cada vez sin pasar de ${hi}$:\\par $\\res{{{lista(xs)}}}$")
        return f"$\\dot{{{n}}}$ entre ${lo}$ y ${hi}$.", sol, f"$\\res{{{lista(xs)}}}$"
    if tipo == "menor_mayor":
        n, x = a
        q, r = divmod(x, n)
        sol = (galera(x, n) + f"\\quad ${n} \\cdot {q} = {n * q}$ no llega a ${x}$.\\par\\vspace{{2pt}} "
               f"El siguiente: ${n} \\cdot {q + 1} = \\res{{{n * (q + 1)}}}$")
        return f"¿Cuál es el menor múltiplo de ${n}$ mayor que ${x}$?", sol, f"$\\res{{{n * (q + 1)}}}$"
    if tipo == "mayor_menor":
        n, x = a
        q, r = divmod(x, n)
        sol = (galera(x, n) + f"\\quad ${n} \\cdot {q} = \\res{{{n * q}}}$\\par\\vspace{{2pt}} "
               f"El siguiente, ${n * (q + 1)}$, ya pasa de ${x}$.")
        return f"¿Cuál es el mayor múltiplo de ${n}$ menor que ${x}$?", sol, f"$\\res{{{n * q}}}$"
    if tipo == "multiplo_y_divisor":
        m, n = a
        ds = divisores(n)
        xs = [d for d in ds if d % m == 0]
        sol = (f"Primero, los divisores de ${n}$:\\par $\\mathrm{{Div}}({n}) = \\{{{lista(ds)}\\}}$\\par "
               f"De ellos, son múltiplos de ${m}$: $\\res{{{lista(xs)}}}$")
        return (f"Números que son a la vez múltiplos de ${m}$ y divisores de ${n}$.",
                sol, f"$\\res{{{lista(xs)}}}$")
    raise ValueError(tipo)


# ── Banco de exámenes ──
# Sin motor de operaciones: solucion() calcula y escribe cada ejercicio.
MOTOR = None
FICHA_APROBADA = EJERCICIOS
PRIMOS = [11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47]


def es_multiplo_o_divisor(r):
    d = r.randint(3, 12)
    m = d * r.randint(4, 15) + (0 if r.random() < 0.5 else r.randint(1, d - 1))
    return ("es_multiplo", m, d) if r.random() < 0.5 else ("es_divisor", d, m)


def entre(r):
    n = r.randint(4, 25)
    lo = r.randint(2, 12) * n + r.randint(1, n - 1)
    return ("entre", n, lo, lo + n * r.randint(4, 6) - r.randint(1, n - 1))


def divisores_y_contar(r):
    k = r.random()
    if k < 0.2:
        return ("divisores", r.choice(PRIMOS))
    return ("cuantos" if k < 0.6 else "divisores", r.randint(40, 80))


RECETAS = [
    {"id": "primeros-multiplos", "nivel": 1, "ejemplos": [1, 2], "descripcion": "Los primeros múltiplos de un número",
     "crear": lambda r: ("primeros", r.randint(3, 15), r.randint(4, 7))},
    {"id": "es-multiplo-o-divisor", "nivel": 1, "ejemplos": [3, 4, 5, 6],
     "descripcion": "¿Es múltiplo o divisor? Se comprueba con una división", "crear": es_multiplo_o_divisor},
    {"id": "todos-los-divisores", "nivel": 2, "ejemplos": [7, 8, 9, 12], "descripcion": "Todos los divisores de un número",
     "crear": lambda r: ("divisores", r.randint(12, 50))},
    {"id": "multiplos-entre", "nivel": 2, "ejemplos": [10, 11], "descripcion": "Múltiplos de un número entre dos valores",
     "crear": entre},
    {"id": "divisores-y-contar", "nivel": 3, "ejemplos": [13, 14, 17],
     "descripcion": "Divisores de números mayores, primos y contar divisores", "crear": divisores_y_contar},
    {"id": "multiplo-mas-cercano", "nivel": 3, "ejemplos": [15, 16],
     "descripcion": "El menor múltiplo mayor que un número o el mayor múltiplo menor que él",
     "crear": lambda r: (r.choice(["menor_mayor", "mayor_menor"]), r.randint(6, 19), r.randint(60, 300))},
    {"id": "multiplo-y-divisor", "nivel": 3, "ejemplos": [18],
     "descripcion": "Números que son a la vez múltiplos de uno y divisores de otro",
     "crear": lambda r: ("multiplo_y_divisor", r.randint(2, 6), r.randint(20, 72))},
]


def valido(receta, item, lineas=None, resultado=None):
    tipo, *a = item
    if tipo in ("divisores", "cuantos"):
        n = a[0]
        es_primo = len(divisores(n)) == 2
        if receta["id"] == "todos-los-divisores":
            return len(divisores(n)) >= 4
        return es_primo or len(divisores(n)) >= 6
    if tipo == "entre":
        n, lo, hi = a
        return lo % n and hi % n and 3 <= len(range(n * (lo // n + 1), hi, n)) <= 6
    if tipo in ("menor_mayor", "mayor_menor"):
        n, x = a
        return x % n != 0
    if tipo == "multiplo_y_divisor":
        m, n = a
        xs = [d for d in divisores(n) if d % m == 0]
        return n % m == 0 and 3 <= len(xs) < len(divisores(n)) - 1
    if tipo == "es_multiplo" and a[1] in (10,):          # el 10 es demasiado fácil
        return False
    return True


def ejercicio(receta, item):
    if not valido(receta, item):
        return None
    enunciado, sol, resumen = solucion(*item)
    return {"datos": list(item), "enunciado": enunciado, "solucion": sol, "resumen": resumen}
