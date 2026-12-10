"""Recetas de la ficha aritmetica-06 · Problemas con números enteros (1º ESO).

PROBLEMAS son los 18 problemas de la ficha aprobada (los usa ficha_aritmetica_06.py).
Cada receta es un TIPO de problema: una plantilla de enunciado que se rellena con datos al azar y
calcula su respuesta. El motor (motor_combinadas.py) resuelve la operación paso a paso y se comprueba
que da lo mismo que la respuesta de la plantilla.
Cada problema: (enunciado, operación, planteamiento, resultado, respuesta).
"""
import re

MOTOR = "motor_combinadas"

FICHA = {
    "id": "aritmetica-06",
    "titulo": "Problemas con números enteros",
    "curso": "1º ESO",
    "bloque": "Aritmética y Números",
    "instruccion": "Resuelve",
}

G = r"$^{\circ}$C"          # grados
EUR = r"\euro{}"      # con {} para que no se coma el espacio de detrás

# (enunciado, operación, planteamiento, resultado esperado, respuesta)
PROBLEMAS = {
    # ── Nivel 1 · una suma o una resta ──
    1: (f"A las 7 de la mañana el termómetro marca $-4$ {G}. A mediodía la temperatura ha subido $9$ {G}. ¿Qué temperatura marca a mediodía?",
        "-4 + 9", f"Partimos de $-4$ y subir $9$ {G} es sumar $+9$:", 5, f"$\\res{{5}}$ {G}"),
    2: ("Un submarino está a $120$ m bajo el nivel del mar y sube $45$ m. ¿A qué profundidad está ahora?",
        "-120 + 45", "Bajo el nivel del mar es negativo: $-120$. Subir es sumar:", -75, "$\\res{-75}$ m, es decir, $75$ m bajo el nivel del mar"),
    3: (f"Lucía tiene $35$ {EUR} en su cuenta y paga una compra de $50$ {EUR} con la tarjeta. ¿Qué saldo le queda?",
        "35 - 50", "Pagar es restar:", -15, f"$\\res{{-15}}$ {EUR}: debe $15$ {EUR} al banco"),
    4: ("Un ascensor está en la 3.ª planta y baja $5$ plantas. ¿En qué planta se para?",
        "3 - 5", "Bajar es restar. Las plantas bajo la planta baja son negativas:", -2, "planta $\\res{-2}$, el segundo sótano"),
    5: ("Arquímedes nació en el año $287$ a.\\,C. y murió en el año $212$ a.\\,C. ¿Cuántos años vivió?",
        "-212 - (-287)", "Los años antes de Cristo son negativos. Los años vividos son el año final menos el inicial:", 75, "$\\res{75}$ años"),
    6: (f"Un día de invierno, en Burgos hay $-6$ {G} y en Sevilla $14$ {G}. ¿Cuántos grados de diferencia hay entre las dos ciudades?",
        "14 - (-6)", "La diferencia es la temperatura mayor menos la menor:", 20, f"$\\res{{20}}$ {G} de diferencia"),
    # ── Nivel 2 · varias operaciones o una multiplicación o división ──
    7: (f"A las 8 de la tarde hay $8$ {G} y la temperatura baja $3$ {G} cada hora. ¿Qué temperatura habrá $5$ horas después?",
        "8 + 5 · (-3)", "Bajar $3$ grados cada hora durante $5$ horas es sumar $5 \\cdot (-3)$:", -7, f"$\\res{{-7}}$ {G}"),
    8: (f"Durante una noche, la temperatura bajó $18$ {G} en $6$ horas, siempre al mismo ritmo. ¿Cuánto cambió la temperatura cada hora?",
        "(-18) : 6", "El cambio total es $-18$ y se reparte entre $6$ horas:", -3, f"$\\res{{-3}}$ {G}: bajó $3$ {G} cada hora"),
    9: ("Un ascensor sale de la 2.ª planta, sube $6$ plantas, baja $9$ y vuelve a subir $4$. ¿En qué planta termina?",
        "2 + 6 - 9 + 4", "Subir es sumar y bajar es restar:", 3, "planta $\\res{3}$"),
    10: (f"Pablo tiene $80$ {EUR} en su cuenta. Le cobran $3$ recibos de $35$ {EUR} cada uno y después recibe $50$ {EUR}. ¿Cuánto dinero tiene al final?",
         "80 - 3 · 35 + 50", "Los recibos se restan y lo que recibe se suma:", 25, f"$\\res{{25}}$ {EUR}"),
    11: ("Un submarino está a $40$ m de profundidad. Baja $25$ m, sube $60$ m y vuelve a bajar $15$ m. ¿A qué profundidad termina?",
         "-40 - 25 + 60 - 15", "La profundidad es negativa: $-40$. Bajar es restar y subir es sumar:", -20, "$\\res{-20}$ m, a $20$ m de profundidad"),
    12: ("En un concurso, cada acierto suma $3$ puntos y cada fallo resta $2$. Ana acierta $4$ preguntas y falla $7$. ¿Cuántos puntos tiene?",
         "4 · 3 + 7 · (-2)", "Los aciertos valen $+3$ y los fallos $-2$:", -2, "$\\res{-2}$ puntos"),
    # ── Nivel 3 · problemas de varios pasos ──
    13: (f"Las temperaturas mínimas de una semana de lunes a viernes fueron $-3$, $-5$, $2$, $-6$ y $-3$ {G}. ¿Cuál fue la temperatura mínima media?",
         "(-3 - 5 + 2 - 6 - 3) : 5", "La media es la suma de las temperaturas dividida entre los $5$ días:", -3, f"$\\res{{-3}}$ {G}"),
    14: (f"Se mete un zumo a $20$ {G} en el congelador y su temperatura baja $4$ {G} cada $10$ minutos. ¿Qué temperatura tendrá después de $1$ hora?",
         "20 + 6 · (-4)", "En $1$ hora hay $6$ veces $10$ minutos, así que baja $6$ veces $4$ grados:", -4, f"$\\res{{-4}}$ {G}"),
    15: (f"Luis tiene $150$ {EUR}. Compra $3$ camisetas de $18$ {EUR} y $2$ pantalones de $45$ {EUR}, y le devuelven $20$ {EUR} de una devolución. ¿Cuánto dinero le queda?",
         "150 - 3 · 18 - 2 · 45 + 20", "Las compras se restan y la devolución se suma:", 26, f"$\\res{{26}}$ {EUR}"),
    16: ("Un buzo está a $12$ m de profundidad. Baja $3$ tramos de $6$ m y después sube $4$ tramos de $5$ m. ¿A qué profundidad está?",
         "-12 + 3 · (-6) + 4 · 5", "Cada tramo de bajada vale $-6$ y cada tramo de subida $+5$:", -10, "$\\res{-10}$ m, a $10$ m de profundidad"),
    17: ("Para aprobar un test hacen falta $30$ puntos. Cada acierto suma $5$ puntos y cada fallo resta $3$. Marta acierta $9$ preguntas y falla $7$. ¿Cuántos puntos le faltan para aprobar?",
         "30 - (9 · 5 + 7 · (-3))", "Calculamos sus puntos entre paréntesis y los restamos de $30$:", 6, "le faltan $\\res{6}$ puntos"),
    18: (f"Un avión vuela a $9$ km de altura y fuera hay $-48$ {G}. Al bajar, la temperatura sube $6$ {G} por cada kilómetro. ¿Qué temperatura habrá fuera a $3$ km de altura?",
         "-48 + (9 - 3) · 6", "Baja $9 - 3$ km y por cada uno la temperatura sube $6$ grados:", -12, f"$\\res{{-12}}$ {G}"),
}


def _p(enunciado, expr, plantea, resultado, respuesta):
    return {"enunciado": enunciado, "expr": expr, "plantea": plantea, "resultado": resultado, "respuesta": respuesta}


FICHA_APROBADA = {i: _p(*v) for i, v in PROBLEMAS.items()}

R = lambda x: f"$\\res{{{x}}}$"          # resultado en negrita
NOMBRES = ["Lucía", "Pablo", "Ana", "Hugo", "Marta", "Leo", "Sara", "Iván"]


# ── Nivel 1 ──
def subir_bajar(r):
    k = r.randrange(3)
    if k == 0:
        t, d = -r.randint(1, 12), r.randint(2, 15)
        v = t + d
        return _p(f"A las {r.randint(6, 9)} de la mañana el termómetro marca ${t}$ {G}. A mediodía la temperatura ha subido ${d}$ {G}. ¿Qué temperatura marca a mediodía?",
                  f"{t} + {d}", f"Partimos de ${t}$ y subir ${d}$ {G} es sumar $+{d}$:", v, f"{R(v)} {G}")
    if k == 1:
        p = r.randint(20, 150)
        s = r.randint(5, p - 5)
        v = -p + s
        return _p(f"Un submarino está a ${p}$ m bajo el nivel del mar y sube ${s}$ m. ¿A qué profundidad está ahora?",
                  f"-{p} + {s}", f"Bajo el nivel del mar es negativo: $-{p}$. Subir es sumar:", v,
                  f"{R(v)} m, es decir, ${-v}$ m bajo el nivel del mar")
    a = r.randint(1, 6)
    b = r.randint(a + 1, a + 4)
    v = a - b
    return _p(f"Un ascensor está en la {a}.ª planta y baja ${b}$ plantas. ¿En qué planta se para?",
              f"{a} - {b}", "Bajar es restar. Las plantas bajo la planta baja son negativas:", v, f"planta {R(v)}")


def saldo_diferencia(r):
    k = r.randrange(3)
    if k == 0:
        a = r.randint(10, 60)
        b = r.randint(a + 5, a + 60)
        v = a - b
        return _p(f"{r.choice(NOMBRES)} tiene ${a}$ {EUR} en su cuenta y paga una compra de ${b}$ {EUR} con la tarjeta. ¿Qué saldo le queda?",
                  f"{a} - {b}", "Pagar es restar:", v, f"{R(v)} {EUR}: debe ${-v}$ {EUR} al banco")
    if k == 1:
        n, e = r.randint(300, 600), r.randint(40, 90)
        m = n - e
        return _p(f"Un sabio de la Antigüedad nació en el año ${n}$ a.\\,C. y murió en el año ${m}$ a.\\,C. ¿Cuántos años vivió?",
                  f"-{m} - (-{n})", "Los años antes de Cristo son negativos. Los años vividos son el año final menos el inicial:",
                  e, f"{R(e)} años")
    a, b = r.randint(5, 20), -r.randint(1, 12)
    return _p(f"Un día de invierno, en una ciudad hay ${b}$ {G} y en otra ${a}$ {G}. ¿Cuántos grados de diferencia hay entre las dos ciudades?",
              f"{a} - ({b})", "La diferencia es la temperatura mayor menos la menor:", a - b, f"{R(a - b)} {G} de diferencia")


# ── Nivel 2 ──
def ritmo(r):
    d, n = r.randint(2, 5), r.randint(3, 6)
    if r.random() < 0.5:
        t0 = r.randint(2, 12)
        v = t0 - n * d
        return _p(f"A las 8 de la tarde hay ${t0}$ {G} y la temperatura baja ${d}$ {G} cada hora. ¿Qué temperatura habrá ${n}$ horas después?",
                  f"{t0} + {n} · (-{d})", f"Bajar ${d}$ grados cada hora durante ${n}$ horas es sumar ${n} \\cdot (-{d})$:", v, f"{R(v)} {G}")
    return _p(f"Durante una noche, la temperatura bajó ${d * n}$ {G} en ${n}$ horas, siempre al mismo ritmo. ¿Cuánto cambió la temperatura cada hora?",
              f"(-{d * n}) : {n}", f"El cambio total es $-{d * n}$ y se reparte entre ${n}$ horas:", -d,
              f"{R(-d)} {G}: bajó ${d}$ {G} cada hora")


def movimientos(r):
    k = r.randrange(4)
    if k == 0:
        a, s1, b1, s2 = r.randint(0, 5), r.randint(2, 7), r.randint(4, 10), r.randint(1, 5)
        v = a + s1 - b1 + s2
        return _p(f"Un ascensor sale de la planta ${a}$, sube ${s1}$ plantas, baja ${b1}$ y vuelve a subir ${s2}$. ¿En qué planta termina?",
                  f"{a} + {s1} - {b1} + {s2}" if a else f"{s1} - {b1} + {s2}", "Subir es sumar y bajar es restar:", v, f"planta {R(v)}")
    if k == 1:
        s, n, c, w = r.randint(40, 120), r.randint(2, 4), r.randint(15, 40), r.randint(10, 60)
        v = s - n * c + w
        resp = f"{R(v)} {EUR}" + (f": debe ${-v}$ {EUR}" if v < 0 else "")
        return _p(f"{r.choice(NOMBRES)} tiene ${s}$ {EUR} en su cuenta. Le cobran ${n}$ recibos de ${c}$ {EUR} cada uno y después recibe ${w}$ {EUR}. ¿Cuánto dinero tiene al final?",
                  f"{s} - {n} · {c} + {w}", "Los recibos se restan y lo que recibe se suma:", v, resp)
    if k == 2:
        p, b1, s1, b2 = r.randint(10, 50), r.randint(5, 30), r.randint(10, 60), r.randint(5, 30)
        v = -p - b1 + s1 - b2
        return _p(f"Un submarino está a ${p}$ m de profundidad. Baja ${b1}$ m, sube ${s1}$ m y vuelve a bajar ${b2}$ m. ¿A qué profundidad termina?",
                  f"-{p} - {b1} + {s1} - {b2}", f"La profundidad es negativa: $-{p}$. Bajar es restar y subir es sumar:", v,
                  f"{R(v)} m, a ${-v}$ m de profundidad")
    a, f, x, y = r.randint(2, 5), r.randint(1, 3), r.randint(2, 8), r.randint(2, 8)
    v = x * a - y * f
    return _p(f"En un concurso, cada acierto suma ${a}$ puntos y cada fallo resta ${f}$. {r.choice(NOMBRES)} acierta ${x}$ preguntas y falla ${y}$. ¿Cuántos puntos tiene?",
              f"{x} · {a} + {y} · (-{f})", f"Los aciertos valen $+{a}$ y los fallos $-{f}$:", v, f"{R(v)} puntos")


# ── Nivel 3 ──
def media(r):
    while True:
        ts = [r.randint(-9, 5) for _ in range(5)]
        if sum(ts) % 5 == 0 and sum(ts) != 0 and 0 not in ts and sum(1 for t in ts if t < 0) >= 3:
            break
    expr = str(ts[0]) + "".join(f" - {-t}" if t < 0 else f" + {t}" for t in ts[1:])
    lista = ", ".join(f"${t}$" for t in ts[:-1]) + f" y ${ts[-1]}$"
    v = sum(ts) // 5
    return _p(f"Las temperaturas mínimas de una semana de lunes a viernes fueron {lista} {G}. ¿Cuál fue la temperatura mínima media?",
              f"({expr}) : 5", "La media es la suma de las temperaturas dividida entre los $5$ días:", v, f"{R(v)} {G}")


def varios_pasos(r):
    k = r.randrange(5)
    if k == 0:
        t0, d, m = r.randint(10, 25), r.randint(2, 5), r.choice([10, 15, 20, 30])
        n = 60 // m
        v = t0 - n * d
        return _p(f"Se mete un zumo a ${t0}$ {G} en el congelador y su temperatura baja ${d}$ {G} cada ${m}$ minutos. ¿Qué temperatura tendrá después de $1$ hora?",
                  f"{t0} + {n} · (-{d})", f"En $1$ hora hay ${n}$ veces ${m}$ minutos, así que baja ${n}$ veces ${d}$ grados:", v, f"{R(v)} {G}")
    if k == 1:
        dinero, k1, p1, k2, p2, w = r.randint(80, 200), r.randint(2, 4), r.randint(8, 25), r.randint(2, 3), r.randint(20, 50), r.randint(5, 30)
        v = dinero - k1 * p1 - k2 * p2 + w
        resp = f"{R(v)} {EUR}" + (f": debe ${-v}$ {EUR}" if v < 0 else "")
        return _p(f"{r.choice(NOMBRES)} tiene ${dinero}$ {EUR}. Compra ${k1}$ camisetas de ${p1}$ {EUR} y ${k2}$ pantalones de ${p2}$ {EUR}, y le devuelven ${w}$ {EUR} de una devolución. ¿Cuánto dinero le queda?",
                  f"{dinero} - {k1} · {p1} - {k2} · {p2} + {w}", "Las compras se restan y la devolución se suma:", v, resp)
    if k == 2:
        p, k1, a, k2, b = r.randint(5, 20), r.randint(2, 4), r.randint(3, 8), r.randint(2, 5), r.randint(2, 6)
        v = -p - k1 * a + k2 * b
        return _p(f"Un buzo está a ${p}$ m de profundidad. Baja ${k1}$ tramos de ${a}$ m y después sube ${k2}$ tramos de ${b}$ m. ¿A qué profundidad está?",
                  f"-{p} + {k1} · (-{a}) + {k2} · {b}", f"Cada tramo de bajada vale $-{a}$ y cada tramo de subida $+{b}$:", v,
                  f"{R(v)} m, a ${-v}$ m de profundidad" if v < 0 else f"{R(v)} m")
    if k == 3:
        a, f, x, y = r.randint(3, 6), r.randint(1, 3), r.randint(5, 10), r.randint(2, 8)
        puntos = x * a - y * f
        meta = puntos + r.randint(2, 15)
        v = meta - puntos
        return _p(f"Para aprobar un test hacen falta ${meta}$ puntos. Cada acierto suma ${a}$ puntos y cada fallo resta ${f}$. {r.choice(NOMBRES)} acierta ${x}$ preguntas y falla ${y}$. ¿Cuántos puntos le faltan para aprobar?",
                  f"{meta} - ({x} · {a} + {y} · (-{f}))", f"Calculamos sus puntos entre paréntesis y los restamos de ${meta}$:", v,
                  f"le faltan {R(v)} puntos")
    h1, h2, d = r.randint(8, 11), r.randint(1, 5), r.randint(5, 7)
    t = -r.randint(40, 60)
    v = t + (h1 - h2) * d
    return _p(f"Un avión vuela a ${h1}$ km de altura y fuera hay ${t}$ {G}. Al bajar, la temperatura sube ${d}$ {G} por cada kilómetro. ¿Qué temperatura habrá fuera a ${h2}$ km de altura?",
              f"{t} + ({h1} - {h2}) · {d}", f"Baja ${h1} - {h2}$ km y por cada uno la temperatura sube ${d}$ grados:", v, f"{R(v)} {G}")


RECETAS = [
    {"id": "subir-bajar", "nivel": 1, "ejemplos": [1, 2, 4], "descripcion": "Una subida o bajada: temperatura, altura o planta", "crear": subir_bajar},
    {"id": "saldo-o-diferencia", "nivel": 1, "ejemplos": [3, 5, 6], "descripcion": "Saldos, años antes de Cristo y diferencias", "crear": saldo_diferencia},
    {"id": "al-mismo-ritmo", "nivel": 2, "ejemplos": [7, 8], "descripcion": "Cambios al mismo ritmo: multiplicar o dividir", "crear": ritmo},
    {"id": "varios-movimientos", "nivel": 2, "ejemplos": [9, 10, 11, 12], "descripcion": "Varias subidas, bajadas, cobros o puntos seguidos", "crear": movimientos},
    {"id": "media", "nivel": 3, "ejemplos": [13], "descripcion": "Temperatura media", "crear": media},
    {"id": "varios-pasos", "nivel": 3, "ejemplos": [14, 15, 16, 17, 18], "descripcion": "Problemas de varios pasos con operaciones combinadas", "crear": varios_pasos},
]


def valido(receta, problema, lineas, resultado):
    if resultado == 0 or resultado != problema["resultado"]:
        return False
    return max(int(x) for t, _ in lineas for x in re.findall(r"\d+", t)) <= 500
