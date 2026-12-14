"""Ejercicios de la ficha estadistica-03 · Estadística: tablas de frecuencias y parámetros (3º ESO). Ficha Nº 141.

Tema nuevo, sin vídeo. Parte de lo de 1º y 2º (media, mediana, moda, frecuencia acumulada) y añade lo de 3º:
cuartiles, recorrido intercuartílico, percentiles, desviación típica y coeficiente de variación.
Nivel 1: cuartiles de una lista y desviación típica de una lista.
Nivel 2: cuartiles con F, σ con tabla, ¿quién es más regular?, interpretar los cuartiles, σ con datos agrupados y CV.
Nivel 3: transformar los datos, datos atípicos, datos a menos de σ de la media, percentiles, comparar dos grupos por sus
cuartiles y dos datos desconocidos (ecuación de segundo grado).
Regla de los puestos (como en la mediana): si el puesto sale decimal, el siguiente; si sale entero, la media de ese
dato y el siguiente.
Cada ejercicio es una tupla (forma, datos...); `solucion` da el enunciado, el desarrollo y el resumen.
"""
import math
from fractions import Fraction as F

from recetas.estadistica_01 import AMBAR, AZUL, ROJO, VERDE, R, c, corto, expandir, ordinal, tabla_tex
from recetas.estadistica_02 import acumuladas, d, htabla, intervalo

MOTOR = None

FICHA = {
    "id": "estadistica-03",
    "titulo": "Estadística: tablas de frecuencias y parámetros",
    "curso": "3º ESO",
    "bloque": "Estadística y Probabilidad",
    "instruccion": "Calcula",
}

P = r"\par\nobreak\vspace{2pt} "
COL_Q = {"Q_1": AZUL, "Me": ROJO, "Q_3": VERDE}


def raiz(v):
    """Raíz exacta de una fracción (σ limpia); ValueError si no lo es."""
    v = F(v)
    a, b = math.isqrt(v.numerator), math.isqrt(v.denominator)
    if a * a != v.numerator or b * b != v.denominator:
        raise ValueError("raíz no exacta")
    return F(a, b)


def media_f(xs, fs):
    return F(sum(x * f for x, f in zip(xs, fs)), sum(fs))


def varianza_f(xs, fs):
    m = media_f(xs, fs)
    return sum((x - m) ** 2 * f for x, f in zip(xs, fs)) / sum(fs)


def puesto(p, N):
    """Valor del parámetro que deja p (fracción) de los datos por debajo: (puesto, ¿entero?)."""
    t = p * N
    return (int(t), True) if t.denominator == 1 else (math.ceil(t), False)


def cuantil(s, p):
    k, entero = puesto(p, len(s))
    return F(s[k - 1] + s[k], 2) if entero else F(s[k - 1])


def frac_puesto(p, N):
    if (100 * p).denominator == 1 and p.denominator not in (2, 4):     # percentil
        return rf"\tfrac{{{100 * p} \cdot {N}}}{{100}}"
    if p == F(1, 2):
        return rf"\tfrac{{{N}}}{{2}}"
    if p.numerator == 1:
        return rf"\tfrac{{{N}}}{{{p.denominator}}}"
    if p.denominator == 4:
        return rf"\tfrac{{3 \cdot {N}}}{{4}}"
    return rf"\tfrac{{{p.numerator * (100 // p.denominator)} \cdot {N}}}{{100}}"


def linea_puesto(nombre, p, s, color, pos_txt=None):
    """«Q_1: N/4 = 1,75 → el 2.º ⇒ Q_1 = 5» (o la media de dos datos si el puesto es entero)."""
    N = len(s)
    k, entero = puesto(p, N)
    nom = nombre
    cab = rf"${nom}$: ${frac_puesto(p, N)} = {d(p * N)}$"
    if entero:
        a, b = s[k - 1], s[k]
        v = F(a + b, 2)
        if a == b:
            return (cab + rf" $\to$ el {ordinal(k)} y el {ordinal(k + 1)} valen ${d(a)}$ $\Rightarrow$ "
                    rf"${nom} = {c(color, R(d(v)))}$"), v
        return (cab + rf" $\to$ media del {ordinal(k)} y el {ordinal(k + 1)}: "
                rf"$\tfrac{{{d(a)} + {d(b)}}}{{2}} = {c(color, R(d(v)))}$"), v
    return cab + rf" $\to$ el {ordinal(k)} $\Rightarrow$ ${nom} = {c(color, R(d(s[k - 1])))}$", F(s[k - 1])


def lista(xs, sep=r",\ "):
    return sep.join(d(x) for x in xs)


def ordenada(s, marcas):
    """Lista ordenada con los datos de los puestos marcados en su color. marcas: {índice: color}."""
    return r",\ ".join(c(marcas[k], d(x)) if k in marcas else d(x) for k, x in enumerate(s))


def marcas_puestos(N, pares):
    """Índices (desde 0) de los datos que usa cada parámetro, con su color."""
    out = {}
    for p, col in pares:
        k, entero = puesto(p, N)
        out[k - 1] = col
        if entero:
            out[k] = col
    return out


# ── Nivel 1 ────────────────────────────────────────────────────────────────
def sol_cuartiles(xs):
    s, N = sorted(xs), len(xs)
    pares = [(F(1, 4), AZUL), (F(1, 2), ROJO), (F(3, 4), VERDE)]
    enun = ", ".join(f"${d(x)}$" for x in xs)       # cada número aparte: la lista puede partirse en dos líneas
    lin = [rf"Ordenamos ($N = {N}$):{P}${ordenada(s, marcas_puestos(N, pares))}$"]
    vals = []
    for (p, col), nom in zip(pares, ("Q_1", r"\mathrm{Me}", "Q_3")):
        t, v = linea_puesto(nom, p, s, col)
        lin.append(t)
        vals.append(v)
    q1, me, q3 = vals
    lin.append(rf"RI $= Q_3 - Q_1 = {d(q3)} - {d(q1)} = {R(d(q3 - q1))}$")
    resumen = rf"$Q_1 = {R(d(q1))}$, $\mathrm{{Me}} = {R(d(me))}$, $Q_3 = {R(d(q3))}$, RI $= {R(d(q3 - q1))}$"
    return enun, P.join(lin), resumen


def pasos_sigma(xs, unidad=""):
    """Media, desviaciones al cuadrado, varianza y σ de una lista."""
    N = len(xs)
    m = F(sum(xs), N)
    dev = [(x - m) ** 2 for x in xs]
    v = F(sum(dev), N)
    s = raiz(v)
    lin = [rf"$\bar{{x}} = \dfrac{{{d(sum(xs))}}}{{{N}}} = {c(AZUL, R(d(m)))}$",
           rf"$(x - {c(AZUL, d(m))})^2$: ${lista(dev)}$",
           rf"Suma $= {d(sum(dev))}$ $\Rightarrow$ varianza $= \tfrac{{{d(sum(dev))}}}{{{N}}} = {d(v)}$",
           rf"$\sigma = \sqrt{{{d(v)}}} = {R(d(s) + unidad)}$"]
    return lin, m, s


def sol_sigma(xs):
    lin, m, s = pasos_sigma(xs)
    enun = ", ".join(f"${d(x)}$" for x in xs)       # cada número aparte: la lista puede partirse en dos líneas
    return enun, P.join(lin), rf"$\bar{{x}} = {R(d(m))}$, $\sigma = {R(d(s))}$"


# ── Nivel 2 ────────────────────────────────────────────────────────────────
def lado(tabla, texto, w):
    return (rf"\begin{{minipage}}[t]{{{w}\linewidth}}\vspace{{0pt}}{tabla}\end{{minipage}}\hfill"
            rf"\begin{{minipage}}[t]{{{0.97 - w:.2f}\linewidth}}\vspace{{0pt}}\raggedright {texto}\end{{minipage}}")


def tabla_enun(cab, xs, fs):
    return htabla([[cab, *map(d, xs)], ["f", *map(str, fs)]])


def linea_puesto_F(nombre, p, xs, fs, color):
    """Parámetro buscando su puesto en la columna F."""
    N, Fs = sum(fs), acumuladas(fs)
    s = expandir(xs, fs)
    k, entero = puesto(p, N)
    cab = rf"${nombre}$: ${frac_puesto(p, N)} = {d(p * N)}$"
    if entero:
        a, b = s[k - 1], s[k]
        v = F(a + b, 2)
        if a == b:
            Fa = Fs[xs.index(a)]
            return (cab + rf" $\to$ el {ordinal(k)} y el {ordinal(k + 1)} están en $x = {d(a)}$ ($F = {Fa}$) "
                    rf"$\Rightarrow$ ${nombre} = {c(color, R(d(v)))}$"), v, {a}
        return (cab + rf" $\to$ el {ordinal(k)} es ${d(a)}$ y el {ordinal(k + 1)} es ${d(b)}$ $\Rightarrow$ "
                rf"${nombre} = \tfrac{{{d(a)} + {d(b)}}}{{2}} = {c(color, R(d(v)))}$"), v, {a, b}
    v = s[k - 1]
    Fv = Fs[xs.index(v)]
    return (cab + rf" $\to$ el {ordinal(k)}: la primera $F$ que llega a {k} es ${Fv}$ $\Rightarrow$ "
            rf"${nombre} = {c(color, R(d(v)))}$"), F(v), {v}


def sol_cuartiles_F(ctx, xs, fs):
    enun = rf"{ctx[0]}. Calcula los cuartiles y el recorrido intercuartílico.\par\nobreak\vspace{{3pt}}" + tabla_enun(ctx[1], xs, fs)
    Fs = acumuladas(fs)
    lin, vals, col_x = [], [], {}
    for p, nom, col in ((F(1, 4), "Q_1", AZUL), (F(1, 2), r"\mathrm{Me}", ROJO), (F(3, 4), "Q_3", VERDE)):
        t, v, usados = linea_puesto_F(nom, p, xs, fs, col)
        lin.append(t)
        vals.append(v)
        for u in usados:
            col_x.setdefault(u, col)
    q1, me, q3 = vals
    lin.append(rf"RI $= {d(q3)} - {d(q1)} = {R(d(q3 - q1))}$")
    filas = [[c(col_x[x], d(x)) if x in col_x else d(x), str(f), str(Fx)] for x, f, Fx in zip(xs, fs, Fs)]
    cuerpo = tabla_tex(["x", "f", "F"], filas, tam=r"\footnotesize") + P + P.join(lin)
    resumen = rf"$Q_1 = {R(d(q1))}$, $\mathrm{{Me}} = {R(d(me))}$, $Q_3 = {R(d(q3))}$, RI $= {R(d(q3 - q1))}$"
    return enun, cuerpo, resumen


def tabla_sigma(cab_x, xs, fs, etiquetas=None):
    """Tabla con x · f y (x − x̄)² · f; devuelve (tabla, media, varianza, σ, textos)."""
    N = sum(fs)
    m = media_f(xs, fs)
    S = sum(x * f for x, f in zip(xs, fs))
    D = sum((x - m) ** 2 * f for x, f in zip(xs, fs))
    v = D / N
    s = raiz(v)
    filas = []
    for k, (x, f) in enumerate(zip(xs, fs)):
        fila = [etiquetas[k]] if etiquetas else []
        fila += [d(x), str(f), d(x * f), d((x - m) ** 2), d((x - m) ** 2 * f)]
        filas.append(fila)
    cab = ([r"\text{Intervalo}"] if etiquetas else []) + [cab_x, "f", rf"{cab_x} \cdot f",
                                                           rf"({cab_x} - \bar{{x}})^2", rf"({cab_x} - \bar{{x}})^2 \cdot f"]
    tot = ([r"\text{Total}"] if etiquetas else []) + (["" if etiquetas else r"\text{Total}", c(VERDE, N), c(AZUL, d(S)), "", c(ROJO, d(D))])
    tabla = tabla_tex(cab, filas, tot, tam=r"\footnotesize")
    txt = [rf"$\bar{{x}} = \dfrac{{{c(AZUL, d(S))}}}{{{c(VERDE, N)}}} = {R(d(m))}$",
           rf"Varianza $= \dfrac{{{c(ROJO, d(D))}}}{{{c(VERDE, N)}}} = {d(v)}$ \enspace $\sigma = \sqrt{{{d(v)}}} = {R(d(s))}$"]
    return tabla, m, v, s, txt


def sol_sigma_tabla(ctx, xs, fs):
    enun = rf"{ctx[0]}. Calcula la media y la desviación típica.\par\nobreak\vspace{{3pt}}" + tabla_enun(ctx[1], xs, fs)
    tabla, m, v, s, txt = tabla_sigma("x", xs, fs)
    cuerpo = (tabla + P + rf"{{\footnotesize\color{{{AMBAR}}}Primero la media; con ella, la columna $(x - \bar{{x}})^2$}}"
              + P + P.join(txt))
    return enun, cuerpo, rf"$\bar{{x}} = {R(d(m))}$, $\sigma = {R(d(s))}$"


def cinco(xs):
    s = sorted(xs)
    return min(s), cuantil(s, F(1, 4)), cuantil(s, F(1, 2)), cuantil(s, F(3, 4)), max(s)


def sol_regularidad(ctx, nombres, A, B):
    """Dos listas con la misma media: es más regular la de menor σ."""
    enun = (rf"{ctx}. ¿Quién es más regular? Calcula la media y la desviación típica de cada uno.\par\nobreak\vspace{{3pt}}"
            + htabla([[rf"\text{{{nombres[0]}}}", *map(d, A)], [rf"\text{{{nombres[1]}}}", *map(d, B)]]))
    lin, sig = [], []
    for nom, xs, col in ((nombres[0], A, AZUL), (nombres[1], B, VERDE)):
        N = len(xs)
        m = F(sum(xs), N)
        dev = [(x - m) ** 2 for x in xs]
        v = F(sum(dev), N)
        s = raiz(v)
        sig.append(s)
        lin.append(rf"\textbf{{{nom}}}: $\bar{{x}} = \tfrac{{{d(sum(xs))}}}{{{N}}} = {d(m)}$; $(x - {d(m)})^2$: ${lista(dev)}$; "
                   rf"varianza $= \tfrac{{{d(sum(dev))}}}{{{N}}} = {d(v)}$ $\Rightarrow$ $\sigma = {c(col, R(d(s)))}$")
    mas = nombres[0] if sig[0] < sig[1] else nombres[1]
    lin.append(rf"La misma media; menor $\sigma$ $\Rightarrow$ más regular: \textbf{{{mas}}}")
    resumen = rf"$\sigma = {R(d(sig[0]))}$ y $\sigma = {R(d(sig[1]))}$; \textbf{{{mas}}}"
    return enun, P.join(lin), resumen


def sol_interpretar(ctx, N, q1, me, q3):
    """Qué parte de los datos queda en cada tramo entre cuartiles."""
    sujeto, verbo, u = ctx
    enun = (rf"{sujeto.format(N=N)} tienen $Q_1 = {d(q1)}$ {u}, $\mathrm{{Me}} = {d(me)}$ {u} y $Q_3 = {d(q3)}$ {u}. "
            rf"¿Cuántos, aproximadamente, {verbo} menos de ${d(q1)}$ {u}? ¿Y entre ${d(q1)}$ y ${d(q3)}$ {u}? "
            rf"¿Y menos de ${d(q3)}$ {u}? Halla el RI.")
    lin = [rf"{{\footnotesize\color{{{AMBAR}}}Los cuartiles parten los datos en 4 partes con el $25\%$ cada una}}",
           rf"Menos de $Q_1$: el $25\%$ $\Rightarrow$ $\tfrac{{{N}}}{{4}} = {R(str(N // 4))}$",
           rf"Entre $Q_1$ y $Q_3$: el $50\%$ $\Rightarrow$ $\tfrac{{{N}}}{{2}} = {R(str(N // 2))}$",
           rf"Menos de $Q_3$: el $75\%$ $\Rightarrow$ $\tfrac{{3 \cdot {N}}}{{4}} = {R(str(3 * N // 4))}$",
           rf"RI $= {d(q3)} - {d(q1)} = {R(d(q3 - q1) + '~' + r'\text{' + u + '}')}$"]
    resumen = (rf"${R(str(N // 4))}$; ${R(str(N // 2))}$; ${R(str(3 * N // 4))}$; "
               rf"RI $= {R(d(q3 - q1) + '~' + r'\text{' + u + '}')}$")
    return enun, P.join(lin), resumen


def sol_agrupados_sigma(ctx, lims, fs):
    enun = (rf"{ctx[0]}. Calcula la media y la desviación típica.\par\nobreak\vspace{{3pt}}"
            + htabla([[ctx[1], *[intervalo(a, b) for a, b in zip(lims, lims[1:])]], ["f", *map(str, fs)]]))
    marcas = [F(a + b, 2) for a, b in zip(lims, lims[1:])]
    etiq = [intervalo(a, b) for a, b in zip(lims, lims[1:])]
    tabla, m, v, s, txt = tabla_sigma("x_i", marcas, fs, etiq)
    cuerpo = (tabla + P + rf"{{\footnotesize\color{{{AMBAR}}}$x_i$ = marca de clase (el punto medio de cada intervalo)}}"
              + P + P.join(txt))
    return enun, cuerpo, rf"$\bar{{x}} = {R(d(m))}$, $\sigma = {R(d(s))}$"


def sol_cv(g1, g2, unidad):
    """Dos grupos con medias distintas: el coeficiente de variación dice cuál es más homogéneo."""
    (n1, m1, s1), (n2, m2, s2) = g1, g2
    cv1, cv2 = F(100) * s1 / m1, F(100) * s2 / m2
    enun = (rf"Los {n1} de un grupo tienen una media de ${d(m1)}$ {unidad} con $\sigma = {d(s1)}$ {unidad}, y los {n2}, "
            rf"una media de ${d(m2)}$ {unidad} con $\sigma = {d(s2)}$ {unidad}. Calcula el coeficiente de variación de "
            r"cada grupo. ¿Cuál es más homogéneo?")
    mas = n1 if cv1 < cv2 else n2
    lin = [r"$\mathrm{CV} = \dfrac{\sigma}{\bar{x}} \cdot 100$ \enspace{\footnotesize\color{" + AMBAR + r"}(compara la dispersión con la media)}",
           rf"{n1.capitalize()}: $\tfrac{{{d(s1)}}}{{{d(m1)}}} \cdot 100 = {R(d(cv1) + r'\%')}$",
           rf"{n2.capitalize()}: $\tfrac{{{d(s2)}}}{{{d(m2)}}} \cdot 100 = {R(d(cv2) + r'\%')}$",
           rf"Menor CV $\Rightarrow$ más homogéneos: \textbf{{los {mas}}}"]
    if (s1 < s2) != (cv1 < cv2):
        lin.append(rf"{{\footnotesize\color{{{AMBAR}}}Aunque su $\sigma$ sea mayor: su media también lo es.}}")
    resumen = rf"${R(d(cv1) + r'\%')}$ y ${R(d(cv2) + r'\%')}$; \textbf{{los {mas}}}"
    return enun, P.join(lin), resumen


# ── Nivel 3 ────────────────────────────────────────────────────────────────
def sol_transformar(m, s, k, b):
    enun = (rf"Las notas de un examen sobre 10 tienen media ${d(m)}$ y desviación típica ${d(s)}$. Se pasan a notas "
            rf"sobre 100 (se multiplican por {k}) y luego se suman {b} puntos a todos. ¿Cuánto valen ahora la media y $\sigma$?")
    lin = [rf"Multiplicar por {k}: la media y $\sigma$ se multiplican por {k} $\Rightarrow$ ${d(m * k)}$ y ${d(s * k)}$",
           rf"Sumar {b}: la media sube {b}; $\sigma$ no cambia {{\footnotesize\color{{{AMBAR}}}(todos se mueven lo mismo y siguen igual de separados)}}",
           rf"$\bar{{x}} = {d(m * k)} + {b} = {R(d(m * k + b))}$ \enspace $\sigma = {R(d(s * k))}$"]
    return enun, P.join(lin), rf"$\bar{{x}} = {R(d(m * k + b))}$, $\sigma = {R(d(s * k))}$"


def sol_atipicos(ctx, xs):
    s, N = sorted(xs), len(xs)
    enun = (rf"{ctx}: ${lista(xs)}$.\par Un dato es atípico si está más de $1{{,}}5 \cdot \mathrm{{RI}}$ por debajo de $Q_1$ "
            r"o por encima de $Q_3$. ¿Hay datos atípicos?")
    pares = [(F(1, 4), AZUL), (F(1, 2), ROJO), (F(3, 4), VERDE)]
    lin = [rf"Ordenamos ($N = {N}$):{P}${ordenada(s, marcas_puestos(N, pares))}$"]
    vals = []
    for (p, col), nom in zip(pares, ("Q_1", r"\mathrm{Me}", "Q_3")):
        t, v = linea_puesto(nom, p, s, col)
        lin.append(t.replace(r"\res", ""))
        vals.append(v)
    q1, me, q3 = vals
    ri = q3 - q1
    a, b = q1 - F(3, 2) * ri, q3 + F(3, 2) * ri
    atip = [x for x in s if x < a or x > b]
    lin += [rf"RI $= {d(q3)} - {d(q1)} = {d(ri)}$ \enspace $1{{,}}5 \cdot {d(ri)} = {d(F(3, 2) * ri)}$",
            rf"Límites: ${d(q1)} - {d(F(3, 2) * ri)} = {d(a)}$ y ${d(q3)} + {d(F(3, 2) * ri)} = {d(b)}$",
            "Atípicos (fuera de los límites): " + " y ".join(f"${R(d(x))}$" for x in atip)]
    return enun, P.join(lin), "Atípicos: " + " y ".join(f"${R(d(x))}$" for x in atip)


def sol_intervalo_sigma(ctx, xs):
    N = len(xs)
    enun = (rf"{ctx}: ${lista(xs)}$.\par Calcula $\bar{{x}}$ y $\sigma$. ¿Qué porcentaje de los datos está entre "
            r"$\bar{x} - \sigma$ y $\bar{x} + \sigma$?")
    lin, m, s = pasos_sigma(xs)
    dentro = [x for x in xs if m - s <= x <= m + s]
    pc = F(100 * len(dentro), N)
    lin += [rf"De ${d(m)} - {d(s)} = {d(m - s)}$ a ${d(m)} + {d(s)} = {d(m + s)}$: "
            rf"{len(dentro)} de los {N} datos",
            rf"$\tfrac{{{len(dentro)}}}{{{N}}} \cdot 100 = {R(d(pc) + r'\%')}$"]
    return enun, P.join(lin), rf"$\bar{{x}} = {R(d(m))}$, $\sigma = {R(d(s))}$; ${R(d(pc) + r'\%')}$"


def sol_percentiles(ctx, xs, fs, ks):
    N = sum(fs)
    enun = (rf"{ctx[0]}. El percentil $P_k$ deja por debajo el $k\%$ de los datos (su puesto es "
            rf"$\tfrac{{k \cdot N}}{{100}}$). Calcula " + " y ".join(f"$P_{{{k}}}$" for k in ks)
            + r".\par\nobreak\vspace{3pt}" + tabla_enun(ctx[1], xs, fs))
    Fs = acumuladas(fs)
    lin, res, col_x = [], [], {}
    for k, col in zip(ks, (AZUL, VERDE)):
        t, v, usados = linea_puesto_F(f"P_{{{k}}}", F(k, 100), xs, fs, col)
        lin.append(t)
        res.append(rf"$P_{{{k}}} = {R(d(v))}$")
        for u in usados:
            col_x.setdefault(u, col)
    filas = [[c(col_x[x], d(x)) if x in col_x else d(x), str(f), str(Fx)] for x, f, Fx in zip(xs, fs, Fs)]
    cuerpo = tabla_tex(["x", "f", "F"], filas, tam=r"\footnotesize") + P + P.join(lin)
    return enun, cuerpo, ", ".join(res)


def sol_comparar_cuartiles(ctx, A, B, nota):
    """A y B: (Q1, Me, Q3) de dos clases."""
    tabla = tabla_tex([r"\text{Clase}", "Q_1", r"\mathrm{Me}", "Q_3"],
                      [[r"\text{A}", *map(d, A)], [r"\text{B}", *map(d, B)]])
    enun = (r"\begin{minipage}[t]{0.6\linewidth}\raggedright "
            + rf"La tabla da los cuartiles de {ctx} de dos clases, A y B. ¿Cuál tiene mejor mediana? "
            + rf"¿Cuál es más homogénea? ¿En cuál aprobó (5 o más) al menos el $75\%$? ¿En cuál al menos un $25\%$ sacó {nota} o más?"
            + r"\end{minipage}\hfill\begin{minipage}[t]{0.36\linewidth}\vspace{0pt}\centering " + tabla + r"\end{minipage}")
    (aq1, ame, aq3), (bq1, bme, bq3) = A, B
    mejor = "A" if ame > bme else "B"
    homo = "A" if aq3 - aq1 < bq3 - bq1 else "B"
    apr = [n for n, q1 in (("A", aq1), ("B", bq1)) if q1 >= 5]
    alto = [n for n, q3 in (("A", aq3), ("B", bq3)) if q3 >= nota]
    lin = [rf"Medianas: A ${d(ame)}$, B ${d(bme)}$ $\Rightarrow$ mejor \textbf{{{mejor}}}",
           rf"RI: A ${d(aq3)} - {d(aq1)} = {d(aq3 - aq1)}$, B ${d(bq3)} - {d(bq1)} = {d(bq3 - bq1)}$ $\Rightarrow$ más homogénea \textbf{{{homo}}}",
           rf"Aprobó el $75\%$ si $Q_1 \ge 5$: A ${d(aq1)}$, B ${d(bq1)}$ $\Rightarrow$ \textbf{{{' y '.join(apr)}}}",
           rf"Un $25\%$ con {nota} o más si $Q_3 \ge {nota}$: A ${d(aq3)}$, B ${d(bq3)}$ $\Rightarrow$ \textbf{{{' y '.join(alto)}}}"]
    resumen = (rf"\textbf{{{mejor}}}; \textbf{{{homo}}}; \textbf{{{' y '.join(apr)}}}; \textbf{{{' y '.join(alto)}}}")
    return enun, P.join(lin), resumen


def sol_incognitas(conocidos, a, b, m, s):
    """Dos datos desconocidos a < b con la media y σ conocidas: sistema con una ecuación de segundo grado."""
    N = len(conocidos) + 2
    enun = (rf"Los datos ${lista(conocidos)},\ a,\ b$ (con $a < b$) tienen media ${d(m)}$ y desviación típica ${d(s)}$. "
            r"Halla $a$ y $b$.")
    K = N * m - sum(conocidos)
    D0 = sum((x - m) ** 2 for x in conocidos)
    T = N * s * s - D0
    # (a − m)² + (K − a − m)² = T → 2a² − 2(K)a + m² + (K − m)² − T = 0, con a = …
    A2, A1, A0 = 2, -2 * K, m * m + (K - m) ** 2 - T
    lin = [rf"Media: ${' + '.join(map(d, conocidos))} + a + b = {N} \cdot {d(m)}$ $\Rightarrow$ $a + b = {d(K)}$",
           rf"Varianza $= {d(s * s)}$: la suma de los $(x - {d(m)})^2$ es ${N} \cdot {d(s * s)} = {d(N * s * s)}$",
           rf"Los conocidos dan ${' + '.join(d((x - m) ** 2) for x in conocidos)} = {d(D0)}$ $\Rightarrow$ "
           rf"$(a - {d(m)})^2 + (b - {d(m)})^2 = {d(T)}$",
           rf"Sustituimos $b = {d(K)} - a$:",
           r"$\begin{array}{@{}l@{}}"
           + rf"(a - {d(m)})^2 + ({d(K - m)} - a)^2 = {d(T)} \\[3pt] "
           + rf"2a^2 - {d(-A1)}a + {d(A0 + T)} = {d(T)} \\[3pt] "
           + rf"a^2 - {d(-A1 / 2)}a + {d(A0 / 2)} = 0 \\[3pt] "
           + rf"a = \dfrac{{{d(-A1 / 2)} \pm \sqrt{{{d((A1 / 2) ** 2 - 4 * A0 / 2)}}}}}{{2}} = {d(b)} \text{{ o }} {d(a)}"
           + r"\end{array}$",
           rf"Como $a < b$: $a = {R(d(a))}$, $b = {d(K)} - {d(a)} = {R(d(b))}$",
           rf"{{\footnotesize\color{{{VERDE}}}Comprobación: media $\tfrac{{{d(sum(conocidos) + a + b)}}}{{{N}}} = {d(m)}$; "
           rf"$\tfrac{{{d(D0 + (a - m) ** 2 + (b - m) ** 2)}}}{{{N}}} = {d(s * s)} = {d(s)}^2$}}"]
    assert a + b == K and (a - m) ** 2 + (b - m) ** 2 == T
    return enun, P.join(lin), rf"$a = {R(d(a))}$, $b = {R(d(b))}$"


SOLVERS = {"cuartiles": sol_cuartiles, "sigma": sol_sigma, "cuartiles_F": sol_cuartiles_F, "sigma_tabla": sol_sigma_tabla,
           "regularidad": sol_regularidad, "interpretar": sol_interpretar, "agrupados_sigma": sol_agrupados_sigma, "cv": sol_cv,
           "transformar": sol_transformar, "atipicos": sol_atipicos, "intervalo_sigma": sol_intervalo_sigma,
           "percentiles": sol_percentiles, "comparar_cuartiles": sol_comparar_cuartiles, "incognitas": sol_incognitas}


def solucion(item):
    return SOLVERS[item[0]](*item[1:])


EJERCICIOS = {
    # Nivel 1: cuartiles y desviación típica de una lista
    1: ("cuartiles", (3, 8, 5, 12, 7, 10, 6)),
    2: ("cuartiles", (4, 9, 2, 7, 12, 5, 10, 6)),
    3: ("cuartiles", (22, 15, 27, 19, 30, 18, 24, 16, 21, 25, 20)),
    4: ("sigma", (7, 3, 9, 6, 5)),
    5: ("sigma", (8, 2, 13, 7, 2, 10)),
    6: ("sigma", (3, -1, 7, 0, -2, 6, 2, 1)),
    # Nivel 2: cuartiles con F, σ con tabla, regularidad, interpretar cuartiles, datos agrupados y CV
    7: ("cuartiles_F", ("Libros leídos en un año por 25 alumnos", r"\text{Libros}"), (0, 1, 2, 3, 4, 5), (3, 6, 7, 4, 3, 2)),
    8: ("sigma_tabla", ("Puntos de 16 lanzamientos a una diana", r"\text{Puntos}"), (1, 3, 5, 7, 9), (1, 1, 5, 7, 2)),
    9: ("regularidad", "Dos jugadoras de baloncesto han anotado estos puntos en 5 partidos", ("Ana", "Berta"), (12, 9, 15, 11, 13), (18, 6, 12, 14, 10)),
    10: ("interpretar", ("Las estaturas de {N} alumnos", "miden", "cm"), 40, 158, 165, 171),
    11: ("agrupados_sigma", ("Tiempo de espera, en minutos, de 20 clientes", r"\text{Minutos}"), (0, 10, 20, 30, 40, 50), (1, 5, 9, 3, 2)),
    12: ("cv", ("bebés", F(60), F(3)), ("adultos", F(170), F("6.8")), "cm"),
    # Nivel 3: razonar
    13: ("transformar", F("6.4"), F("1.5"), 10, 5),
    14: ("atipicos", "Segundos que tardan 11 corredores en una prueba", (15, 3, 18, 14, 20, 16, 35, 12, 19, 15, 17)),
    15: ("intervalo_sigma", "Goles de un equipo en 10 partidos", (4, 7, 3, 6, 10, 4, 8, 6, 5, 7)),
    16: ("percentiles", ("Horas que duermen 40 adolescentes", r"\text{Horas}"), (6, 7, 8, 9, 10), (4, 10, 14, 8, 4), (20, 90)),
    17: ("comparar_cuartiles", "las notas", (3, 5, 8), (5, 6, 7), 8),
    18: ("incognitas", (1, 4, 6, 9), F(3), F(13), F(6), F(4)),
}

EJEMPLO = ("sigma", (2, 4, 4, 10))


# ---------------------------------------------------------------------------
# Recetas para el generador de exámenes
# ---------------------------------------------------------------------------
def _fs(r, k, N):
    cortes = sorted(r.sample(range(1, N), k - 1))
    return [b - a for a, b in zip([0] + cortes, cortes + [N])]


def nivel1(r):
    return _con_reintentos(_nivel1, r, ["cuartiles", "sigma"])


def _nivel1(r, forma):
    if forma == "cuartiles":
        n = r.randint(7, 12)
        return ("cuartiles", tuple(r.randint(1, 30) for _ in range(n)))
    n = r.randint(4, 8)
    lo = r.choice([0, 1, -4])
    return ("sigma", tuple(r.randint(lo, lo + 12) for _ in range(n)))


CTX_TABLA = [("Libros leídos en un año por {N} alumnos", r"\text{Libros}"),
             ("Número de hermanos de {N} alumnos", r"\text{Hermanos}"),
             ("Goles por partido de un equipo en {N} partidos", r"\text{Goles}"),
             ("Puntos de {N} lanzamientos a una diana", r"\text{Puntos}")]
CTX_LISTA = ["Minutos que tardan {N} alumnos en hacer un ejercicio", "Edades de {N} socios de un club",
             "Puntos de un jugador en {N} partidos"]
CTX_AGR = [("Minutos de espera de {N} clientes", r"\text{Minutos}", (0, 10)),
           ("Edades de {N} personas de un pueblo", r"\text{Edad}", (0, 20)),
           ("Peso en kg de {N} alumnos", r"\text{Peso}", (40, 10))]
CTX_REG = [("Dos jugadoras de baloncesto han anotado estos puntos en 5 partidos", ("Ana", "Berta")),
           ("Notas de dos alumnos en 5 exámenes", ("Luis", "Marta")),
           ("Goles de dos equipos en 5 partidos", ("Equipo A", "Equipo B"))]
CTX_INT = [("Las estaturas de {N} alumnos", "miden", "cm", (150, 160)),
           ("Los pesos de {N} alumnos", "pesan", "kg", (45, 55)),
           ("Los tiempos de {N} corredores en una carrera", "tardan", "s", (40, 60))]
CV = [("bebés", "adultos", "cm"), ("gatos", "perros", "kg"), ("alumnos de 1º", "alumnos de 4º", "cm")]


def _con_reintentos(crear, r, formas, veces=5000):
    """Se elige la forma y se prueba hasta dar con datos limpios (las de σ exacta salen pocas veces al azar)."""
    forma = r.choice(formas)
    for _ in range(veces):
        item = crear(r, forma)
        if valido(None, item):
            return item
    return item


def nivel2(r):
    return _con_reintentos(_nivel2, r, ["cuartiles_F", "sigma_tabla", "regularidad", "interpretar", "agrupados_sigma", "cv"])


def nivel3(r):
    return _con_reintentos(_nivel3, r, ["transformar", "atipicos", "intervalo_sigma", "percentiles", "comparar_cuartiles", "incognitas"])


def _nivel2(r, forma):
    if forma in ("cuartiles_F", "sigma_tabla"):
        k = r.randint(5, 6)
        ini = r.randint(0, 3)
        paso = 1 if forma == "cuartiles_F" else r.choice([1, 2])
        xs = tuple(ini + paso * i for i in range(k))
        N = r.choice([16, 20, 25, 30, 40]) if forma == "sigma_tabla" else r.randint(15, 40)
        t = r.choice(CTX_TABLA)
        return (forma, (t[0].format(N=N), t[1]), xs, tuple(_fs(r, k, N)))
    if forma == "regularidad":
        m, n = r.randint(8, 20), 5
        listas = []
        for _ in range(2):
            xs = [m + r.randint(-7, 7) for _ in range(n - 1)]
            xs.append(n * m - sum(xs))
            listas.append(tuple(xs))
        ctx, nombres = r.choice(CTX_REG)
        return ("regularidad", ctx, nombres, *listas)
    if forma == "interpretar":
        ctx = r.choice(CTX_INT)
        q1 = r.randint(*ctx[3])
        me = q1 + r.randint(3, 8)
        q3 = me + r.randint(3, 8)
        return ("interpretar", ctx[:3], r.choice([20, 40, 60, 80, 100, 200]), q1, me, q3)
    if forma == "agrupados_sigma":
        ctx, cab, (a, w) = r.choice(CTX_AGR)
        N = r.choice([20, 25, 40, 50])
        lims = tuple(a + w * i for i in range(6))
        return ("agrupados_sigma", (ctx.format(N=N), cab), lims, tuple(_fs(r, 5, N)))
    # Al revés: CV enteros, el grupo de media mayor con más σ pero menos CV (σ = CV · media / 100)
    n1, n2, u = r.choice(CV)
    m1 = 10 * r.randint(2, 8)
    m2 = 10 * r.randint(m1 // 10 + 3, 25)
    cv2 = r.randint(2, 8)
    cv1 = r.randint(cv2 + 1, 15)
    return ("cv", (n1, F(m1), F(cv1 * m1, 100)), (n2, F(m2), F(cv2 * m2, 100)), u)


def _nivel3(r, forma):
    if forma == "transformar":
        return ("transformar", F(r.randint(45, 80), 10), F(r.randint(5, 25), 10), 10, r.randint(2, 10))
    if forma == "atipicos":
        n = r.choice([9, 11, 12])
        base = r.randint(10, 20)
        xs = [base + r.randint(-4, 4) for _ in range(n - 1)] + [base + r.choice([-1, 1]) * r.randint(12, 20)]
        r.shuffle(xs)
        return ("atipicos", r.choice(CTX_LISTA).format(N=n), tuple(xs))
    if forma == "intervalo_sigma":
        n = r.choice([8, 10])
        return ("intervalo_sigma", r.choice(CTX_LISTA).format(N=n), tuple(r.randint(2, 12) for _ in range(n)))
    if forma == "percentiles":
        k = 5
        ini = r.randint(4, 8)
        xs = tuple(range(ini, ini + k))
        N = r.choice([20, 40, 50])
        ks = tuple(sorted(r.sample([10, 20, 30, 40, 60, 70, 80, 90], 2)))
        t = r.choice(CTX_TABLA)
        return ("percentiles", (t[0].format(N=N), t[1]), xs, tuple(_fs(r, k, N)), ks)
    if forma == "comparar_cuartiles":
        A = tuple(sorted(r.sample(range(1, 10), 3)))
        B = tuple(sorted(r.sample(range(1, 10), 3)))
        return ("comparar_cuartiles", "las notas", A, B, r.choice([7, 8]))
    con = tuple(sorted(r.sample(range(0, 13), 4)))
    a, b = sorted(r.sample(range(0, 16), 2))
    xs = list(con) + [a, b]
    m = F(sum(xs), 6)
    v = sum((x - m) ** 2 for x in xs) / 6
    try:
        s = raiz(v)
    except ValueError:
        s = F(-1)
    return ("incognitas", con, F(a), F(b), m, s)


RECETAS = [
    {"id": "cuartiles-desviacion-lista", "nivel": 1, "ejemplos": [1, 2, 3, 4, 5, 6],
     "descripcion": "Cuartiles y RI, o media y desviación típica, de una lista de datos", "crear": nivel1},
    {"id": "cuartiles-desviacion-tabla", "nivel": 2, "ejemplos": [7, 8, 9, 10, 11, 12],
     "descripcion": "Cuartiles con F, σ con tabla y con datos agrupados, ¿quién es más regular?, interpretar cuartiles y coeficiente de variación",
     "crear": nivel2},
    {"id": "razonar-estadistica-3", "nivel": 3, "ejemplos": [13, 14, 15, 16, 17, 18],
     "descripcion": "Transformar datos, atípicos, x̄ ± σ, percentiles, comparar grupos por sus cuartiles y datos desconocidos", "crear": nivel3},
]


def valido(receta, item, lineas=None, resultado=None):
    forma = item[0]
    try:
        if forma == "cuartiles":
            xs = item[1]
            mn, q1, me, q3, mx = cinco(xs)
            return len(set(xs)) >= len(xs) - 1 and q1 < me < q3
        if forma in ("sigma", "intervalo_sigma"):
            xs = item[-1]
            m = F(sum(xs), len(xs))
            s = raiz(sum((x - m) ** 2 for x in xs) / len(xs))
            ok = m.denominator == 1 and corto(s, 1) and s > 0 and len(set(xs)) >= (len(xs) - 2 if forma == "sigma" else len(xs) // 2 + 1)
            if forma == "intervalo_sigma":
                k = sum(1 for x in xs if m - s <= x <= m + s)
                ok = ok and 0 < k < len(xs) and corto(F(100 * k, len(xs)), 0)
            return ok
        if forma == "cuartiles_F":
            xs, fs = item[2], item[3]
            s = expandir(xs, fs)
            q = [cuantil(s, F(k, 4)) for k in (1, 2, 3)]
            return min(fs) >= 1 and q[0] < q[2]
        if forma == "sigma_tabla":
            xs, fs = item[2], item[3]
            m = media_f(xs, fs)
            s = raiz(varianza_f(xs, fs))
            return m.denominator == 1 and corto(s, 1) and min(fs) >= 1
        if forma == "regularidad":
            A, B = item[3], item[4]
            sig = []
            for xs in (A, B):
                m = F(sum(xs), len(xs))
                sig.append(raiz(sum((x - m) ** 2 for x in xs) / len(xs)))
                if not (m.denominator == 1 and min(xs) >= 0 and len(set(xs)) >= len(xs) - 1):
                    return False
            return sum(A) == sum(B) and all(corto(s, 1) and s > 0 for s in sig) and sig[0] != sig[1] and A != B
        if forma == "interpretar":
            N, q1, me, q3 = item[2:]
            return N % 4 == 0 and q1 < me < q3
        if forma == "agrupados_sigma":
            lims, fs = item[2], item[3]
            marcas = [F(a + b, 2) for a, b in zip(lims, lims[1:])]
            m = media_f(marcas, fs)
            s = raiz(varianza_f(marcas, fs))
            return m.denominator == 1 and corto(s, 1) and min(fs) >= 1
        if forma == "cv":
            (_, m1, s1), (_, m2, s2), _ = item[1:]
            cv1, cv2 = 100 * s1 / m1, 100 * s2 / m2
            return corto(cv1, 1) and corto(cv2, 1) and cv1 != cv2 and (s1 < s2) != (cv1 < cv2) and 1 <= cv1 <= 40 and 1 <= cv2 <= 40
        if forma == "transformar":
            m, s, k, b = item[1:]
            return m * k + b <= 100
        if forma == "atipicos":
            xs = item[2]
            s = sorted(xs)
            q1, q3 = cuantil(s, F(1, 4)), cuantil(s, F(3, 4))
            ri = q3 - q1
            a, b = q1 - F(3, 2) * ri, q3 + F(3, 2) * ri
            atip = [x for x in s if x < a or x > b]
            return 1 <= len(atip) <= 2 and ri > 0 and corto(a, 1) and len(set(atip)) == len(atip)
        if forma == "percentiles":
            return min(item[3]) >= 1
        if forma == "comparar_cuartiles":
            A, B, nota = item[2], item[3], item[4]
            apr = [q[0] >= 5 for q in (A, B)]
            alto = [q[2] >= nota for q in (A, B)]
            return (A[1] != B[1] and A[2] - A[0] != B[2] - B[0] and any(apr) and any(alto)
                    and len(set(A)) == 3 and len(set(B)) == 3)
        if forma == "incognitas":
            con, a, b, m, s = item[1:]
            return (m.denominator == 1 and s > 0 and corto(s, 1) and a < b and a not in con and b not in con
                    and a != b)
    except (ValueError, KeyError, TypeError, ZeroDivisionError, IndexError, StopIteration, AssertionError):
        return False
    return False


def ejercicio(receta, item):
    if not valido(receta, item):
        return None
    try:
        e, sol, res = solucion(item)
    except (ValueError, StopIteration, AssertionError):
        return None
    return {"enunciado": e, "solucion": sol, "resumen": res}


FICHA_APROBADA = EJERCICIOS
