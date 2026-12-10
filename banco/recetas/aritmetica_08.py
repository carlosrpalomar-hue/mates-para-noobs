"""Ejercicios de la ficha aritmetica-08 · Criterios de divisibilidad y números primos (1º ESO).

Cada ejercicio es (tipo, datos). solucion() escribe el enunciado, la solución paso a paso y el resultado
corto del cuadro resumen, y calcula todo (nada se escribe a mano).
"""
from recetas.aritmetica_07 import AMBAR, AZUL, VERDE, ROJO, col, galera

FICHA = {
    "id": "aritmetica-08",
    "titulo": "Criterios de divisibilidad y números primos",
    "curso": "1º ESO",
    "bloque": "Aritmética y Números",
    "instruccion": "Responde",
}

EJERCICIOS = {
    # Nivel 1: un criterio
    1: ("criterio", 4738, 2),
    2: ("criterio", 2385, 5),
    3: ("criterio", 1470, 10),
    4: ("criterio", 852, 3),
    5: ("criterio", 1375, 3),
    6: ("varios", 2090, (2, 5, 10)),
    # Nivel 2: varios criterios, el del 11 y primos o compuestos
    7: ("cuales", 330),
    8: ("criterio", 8172, 11),
    9: ("primo", 91),
    10: ("primo", 97),
    11: ("primo", 119),
    12: ("primo", 113),
    # Nivel 3: cifras que faltan, varios criterios, primos entre dos números y el menor divisible
    13: ("cifra", "4_2", (3,)),
    14: ("cifra", "7_5", (3, 5)),
    15: ("cifra", "5_3", (11,)),
    16: ("cuales", 7425),
    17: ("primos_entre", 50, 70),
    18: ("menor_desde", 99, (2, 3, 5)),
}

TODOS = (2, 3, 5, 10, 11)


def num(n):
    """Número con punto de millar, como se escribe en España: 4.738."""
    s = f"{n:,}".replace(",", "{.}")
    return s


def lista(xs):
    xs = [str(x) for x in xs]
    return xs[0] if len(xs) == 1 else ", ".join(xs[:-1]) + " y " + xs[-1]


def nums(xs, res=False):
    """Lista en texto con cada número en su propia fórmula, para que la «y» no salga en cursiva."""
    return lista((f"$\\res{{{x}}}$" if res else f"${x}$") for x in xs)


def es_primo(n):
    return n > 1 and all(n % p for p in range(2, int(n ** 0.5) + 1))


def criterio(n, d):
    """(¿lo es?, explicación corta en LaTeX) del criterio de divisibilidad entre d."""
    u = n % 10
    if d == 2:
        return u % 2 == 0, f"acaba en ${u}$" + (", que es par" if u % 2 == 0 else ", que es impar")
    if d == 5:
        return u in (0, 5), f"acaba en ${u}$"
    if d == 10:
        return u == 0, f"acaba en ${u}$"
    cifras = [int(c) for c in str(n)]
    if d == 3:
        s = sum(cifras)
        return s % 3 == 0, (f"${' + '.join(map(str, cifras))} = {s}$, "
                            + ("múltiplo de $3$" if s % 3 == 0 else "no es múltiplo de $3$"))
    if d == 11:
        inv = cifras[::-1]                       # lugar 1, 2, 3... empezando por la derecha
        imp, par = inv[0::2], inv[1::2]
        si, sp = sum(imp), sum(par)
        dif = abs(si - sp)
        ok = dif % 11 == 0
        return ok, (f"${' + '.join(col(AZUL, c) for c in imp[::-1])} = {si}$ y "
                    f"${' + '.join(col(VERDE, c) for c in par[::-1])} = {sp}$; "
                    f"${max(si, sp)} - {min(si, sp)} = {dif}$" + ("" if ok else ", que no es $0$ ni múltiplo de $11$"))
    raise ValueError(d)


def num11(n):
    """El número con las cifras de lugar impar (desde la derecha) en azul y las de lugar par en verde."""
    s, out = str(n), ""
    for k, c in enumerate(s):
        lugar = len(s) - 1 - k                      # 0 = unidades
        out += col(AZUL if lugar % 2 == 0 else VERDE, c) + ("{.}" if lugar == 3 else "")
    return out


def si_no(ok):
    return r"\textbf{Sí}" if ok else r"\textbf{No}"


def pasos_primo(n):
    """Criterios para 2, 3 y 5; después divisiones entre 7, 11, 13... hasta una exacta o hasta que el cociente
    ya no supera al divisor. Devuelve (texto, es_primo, divisor encontrado)."""
    motivos = []
    for d in (2, 3, 5):
        ok, txt = criterio(n, d)
        assert not ok, (n, d)
        motivos.append(f"entre ${d}$ ({txt.split(',')[0]})")
    s = "No es divisible " + motivos[0] + ", " + motivos[1] + " ni " + motivos[2] + r". Probamos con $7$:\par\vspace{2pt}"
    # el 11 tiene criterio: no se divide con caja
    p, galeras = 7, []
    while True:
        q, r = divmod(n, p)
        if p == 11:
            ok, txt = criterio(n, 11)
            s += r"\quad ".join(galeras) + (r"\par\vspace{2pt}" if galeras else "")
            s += f"Entre $11$, con su criterio: ${num11(n)}$: {txt}"
            if ok:
                return s + f". Sí lo es: ${num(n)} = 11 \\cdot {q}$. Es \\textbf{{compuesto}}.", False
            if q <= p:
                return s + (f".\\par Paramos: entre $11$ el cociente ya no supera al divisor "
                            f"(${col(AMBAR, '11')} \\cdot {col(AMBAR, '11')} = 121$, mayor que ${n}$). "
                            f"Es \\textbf{{primo}}."), True
            s, galeras = s + r".\par\vspace{2pt}", []
        else:
            para = r == 0 or q <= p
            galeras.append(galera(n, p, ultima=para and r != 0))
            if para:
                break
        p += 2
        while not es_primo(p):
            p += 2
    s += r"\quad ".join(galeras) + r"\par\vspace{2pt}"
    if r == 0:
        s += f"Resto ${col(VERDE, 0)}$: ${num(n)} = {p} \\cdot {q}$. Es \\textbf{{compuesto}}."
        return s, False
    s += (f"Paramos: el cociente (${col(AMBAR, q)}$) ya no supera al divisor (${col(AMBAR, p)}$). "
          f"Es \\textbf{{primo}}.")
    return s, True


def solucion(tipo, *a):
    if tipo == "criterio":
        n, d = a
        ok, txt = criterio(n, d)
        if d == 11:
            return (f"¿Es ${num(n)}$ divisible entre ${d}$?",
                    f"${num11(n)}$: {txt}." + r"\par " + f"{si_no(ok)}, " + ("" if ok else "no ") + f"es divisible entre $11$.",
                    si_no(ok))
        return (f"¿Es ${num(n)}$ divisible entre ${d}$?",
                f"{txt[0].upper() + txt[1:]}." + r"\par " + f"{si_no(ok)}, " + ("" if ok else "no ") + f"es divisible entre ${d}$.",
                si_no(ok))
    if tipo == "varios":
        n, ds = a
        partes = []
        for d in ds:
            ok, txt = criterio(n, d)
            partes.append(f"Entre ${d}$: {txt} $\\Rightarrow$ {si_no(ok)}.")
        return (f"¿Es ${num(n)}$ divisible entre " + lista(f"${d}$" for d in ds).replace(" y ", " y entre ").replace(", ", ", entre ") + "?",
                r"\par ".join(partes),
                ", ".join(si_no(criterio(n, d)[0]) for d in ds))
    if tipo == "cuales":
        n, = a
        partes, si = [], []
        for d in TODOS:
            ok, txt = criterio(n, d)
            if d == 11:
                txt = f"${num11(n)}$: " + txt
            partes.append(f"${d}$: {txt} $\\Rightarrow$ {si_no(ok)}.")
            if ok:
                si.append(d)
        return (f"¿Entre cuáles de $2$, $3$, $5$, $10$ y $11$ es divisible ${num(n)}$?",
                r"\par ".join(partes) + r"\par " + "Es divisible entre " + nums(si, True) + ".",
                nums(si, True))
    if tipo == "cifra":
        patron, ds = a
        buenos = [int(patron.replace("_", str(c))) for c in range(10)
                  if all(int(patron.replace("_", str(c))) % d == 0 for d in ds)]
        fijas = [int(c) for c in patron if c != "_"]
        s = ""
        if 5 in ds:
            s += f"Entre $5$: acaba en ${patron[-1]}$, así que vale cualquier cifra.\\par "
        if 3 in ds:
            base = sum(fijas)
            s += (f"Entre $3$: ${' + '.join(map(str, fijas))} = {base}$, y al sumarle la cifra que falta "
                  f"tiene que salir $3$, $6$, $9$, $12$, $15$, $18 \\ldots$\\par ")
            cs = [str(b)[patron.index("_")] for b in buenos]
            s += "La cifra puede ser " + nums(cs) + r":\par "
        if 11 in ds:
            hueco = len(patron) - 1 - patron.index("_")          # lugar del hueco (0 = unidades)
            mismo = [int(c) for k, c in enumerate(patron) if c != "_" and (len(patron) - 1 - k) % 2 == hueco % 2]
            otro = [int(c) for k, c in enumerate(patron) if c != "_" and (len(patron) - 1 - k) % 2 != hueco % 2]
            c_otro = AZUL if hueco % 2 else VERDE
            c_hueco = VERDE if hueco % 2 else AZUL
            dibujo = "".join(col(c_hueco if (len(patron) - 1 - k) % 2 == hueco % 2 else c_otro,
                                 r"\square" if c == "_" else c) for k, c in enumerate(patron))
            s += (f"Entre $11$: en ${dibujo}$ las cifras de un lugar suman "
                  f"${' + '.join(col(c_otro, x) for x in otro)} = {sum(otro)}$"
                  + (f" y en el otro lugar están el hueco y ${' + '.join(col(c_hueco, x) for x in mismo)}$" if mismo
                     else " y en el otro lugar solo está el hueco")
                  + ". La resta tiene que dar $0$ o un múltiplo de $11$, así que la cifra que falta es "
                  + nums(str(b)[patron.index("_")] for b in buenos) + r":\par ")
        s += nums(buenos, True)
        dd = lista(f"${d}$" for d in ds).replace(" y ", " y entre ")
        return (f"¿Qué cifra puede ir en el hueco de ${patron.replace('_', r'\square')}$ para que sea divisible entre {dd}? "
                "Escribe todos los números.", s, nums(buenos, True))
    if tipo == "primo":
        n, = a
        s, primo = pasos_primo(n)
        return (f"¿Es ${num(n)}$ primo o compuesto?", s, f"\\textbf{{{'primo' if primo else 'compuesto'}}}")
    if tipo == "primos_entre":
        lo, hi = a
        cand = [x for x in range(lo + 1, hi) if x % 2 and x % 5]
        de3 = [x for x in cand if x % 3 == 0]
        resto = [x for x in cand if x % 3]
        de7 = [x for x in resto if x % 7 == 0]
        primos = [x for x in resto if x % 7]
        assert primos == [x for x in range(lo + 1, hi) if es_primo(x)] and hi < 121
        s = (f"Quitamos los pares y los que acaban en $5$. Quedan: ${', '.join(map(str, cand))}$.\\par "
             f"Divisibles entre $3$ (suma de cifras): ${', '.join(col(ROJO, x) for x in de3)}$.\\par ")
        s += (f"Divisibles entre $7$: ${', '.join(col(ROJO, x) for x in de7)}$.\\par " if de7
              else "Ninguno de los que quedan es divisible entre $7$.\\par ")
        s += (f"No hace falta probar el $11$: el cociente ya sería menor que $11$.\\par "
              f"Primos: " + nums(primos, True))
        return (f"Escribe los números primos que hay entre ${lo}$ y ${hi}$.", s, nums(primos, True))
    if tipo == "menor_desde":
        x, ds = a
        assert set(ds) == {2, 3, 5}
        s = "Divisible entre $2$ y entre $5$: tiene que acabar en $0$.\\par Probamos con la suma de cifras para el $3$:\\par "
        m = (x // 10 + 1) * 10
        pruebas = []
        while True:
            sc = sum(int(c) for c in str(m))
            pruebas.append(f"${m}$: ${sc}$" + (r" \checkmark" if sc % 3 == 0 else ""))
            if sc % 3 == 0:
                break
            m += 10
        s += ", ".join(pruebas) + r"\par " + f"El menor es $\\res{{{m}}}$."
        que = "de tres cifras" if x == 99 else f"mayor que ${x}$"
        return (f"¿Cuál es el menor número {que} divisible entre $2$, $3$ y $5$?", s, f"$\\res{{{m}}}$")
    raise ValueError(tipo)


# ── Banco de exámenes ──
# Sin motor de operaciones: solucion() calcula y escribe cada ejercicio.
MOTOR = None
FICHA_APROBADA = EJERCICIOS


def un_criterio(r):
    d = r.choice((2, 3, 5, 10))
    return ("criterio", r.randint(100, 9999), d)


def cuales_o_11(r):
    if r.random() < 0.5:
        return ("cuales", r.randint(100, 999))
    n = r.randint(1000, 9999)
    if r.random() < 0.5:
        n = n - n % 11                       # la mitad, divisibles entre 11
    return ("criterio", n, 11)


def candidato_primo(r, lo=50, hi=250):
    while True:
        n = r.randint(lo, hi)
        if n % 2 and n % 3 and n % 5:
            return ("primo", n)


def cifra(r):
    ds = r.choice([(3,), (3, 5), (11,)])
    a = r.randint(1, 9)
    b = r.choice((0, 5)) if 5 in ds else r.randint(0, 9)
    return ("cifra", f"{a}_{b}", ds)


def primos_entre(r):
    lo = r.choice(range(10, 100, 10))
    return ("primos_entre", lo, lo + 20)


RECETAS = [
    {"id": "un-criterio", "nivel": 1, "ejemplos": [1, 2, 3, 4, 5], "descripcion": "Un criterio: 2, 3, 5 o 10",
     "crear": un_criterio},
    {"id": "varios-a-la-vez", "nivel": 1, "ejemplos": [6], "descripcion": "Divisible entre 2, entre 5 y entre 10",
     "crear": lambda r: ("varios", r.randint(100, 9999), (2, 5, 10))},
    {"id": "entre-cuales-y-el-11", "nivel": 2, "ejemplos": [7, 8],
     "descripcion": "Entre cuáles de 2, 3, 5, 10 y 11 es divisible, o el criterio del 11", "crear": cuales_o_11},
    {"id": "primo-o-compuesto", "nivel": 2, "ejemplos": [9, 10, 11, 12], "descripcion": "¿Primo o compuesto?",
     "crear": candidato_primo},
    {"id": "cifra-que-falta", "nivel": 3, "ejemplos": [13, 14, 15],
     "descripcion": "La cifra que falta para que sea divisible", "crear": cifra},
    {"id": "entre-cuales-cuatro-cifras", "nivel": 3, "ejemplos": [16],
     "descripcion": "Entre cuáles es divisible un número de cuatro cifras", "crear": lambda r: ("cuales", r.randint(1000, 9999))},
    {"id": "primos-entre", "nivel": 3, "ejemplos": [17], "descripcion": "Los primos entre dos números",
     "crear": primos_entre},
    {"id": "menor-divisible", "nivel": 3, "ejemplos": [18],
     "descripcion": "El menor número mayor que otro divisible entre 2, 3 y 5",
     "crear": lambda r: ("menor_desde", r.randint(99, 900), (2, 3, 5))},
]


def valido(receta, item, lineas=None, resultado=None):
    tipo, *a = item
    if tipo == "cuales":
        si = [d for d in TODOS if criterio(a[0], d)[0]]
        return 2 <= len(si) <= 4 if receta["id"] == "entre-cuales-cuatro-cifras" else len(si) >= 1
    if tipo == "cifra":
        patron, ds = a
        n = [c for c in range(10) if all(int(patron.replace("_", str(c))) % d == 0 for d in ds)]
        return len(n) >= 1
    if tipo == "primos_entre":
        lo, hi = a
        return sum(es_primo(x) for x in range(lo + 1, hi)) >= 2
    return True


def ejercicio(receta, item):
    if not valido(receta, item):
        return None
    enunciado, sol, resumen = solucion(*item)
    return {"datos": list(item), "enunciado": enunciado, "solucion": sol, "resumen": resumen}
