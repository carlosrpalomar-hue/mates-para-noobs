"""Escribe la ficha aritmetica-23 (Significado de las fracciones y fracciones equivalentes, 1º ESO).
1.ª de las 5 fichas de fracciones de 1º. Tema nuevo (sin ficha antigua ni vídeo).

Los ejercicios están elegidos a mano; las soluciones las calcula recetas/aritmetica_23.py.
Los dibujos de los ejercicios son TikZ; el «En un vistazo», solo cajas de color.
Uso: python ficha_aritmetica_23.py <tex_con_preambulo> <salida.tex>
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.stdout.reconfigure(encoding="utf-8")
from recetas.aritmetica_23 import EJERCICIOS, figura, fr, solucion, tabla, nota, PASO

PREAMBULO, SALIDA = sys.argv[1], sys.argv[2]

SOL = {i: solucion(*e) for i, e in EJERCICIOS.items()}


def hueco(cm):
    return f"\\makebox[{cm}cm]{{\\dotfill}}"


def fracd(a, b):
    return f"$\\dfrac{{{a}}}{{{b}}}$"


# Lo que se ve en cada ejercicio (el enunciado general va en la cabecera del nivel)
def ver(i):
    tipo, dato = EJERCICIOS[i]
    if tipo == "lee":
        return f"{SOL[i][3]} \\ $=$ {hueco(1.2)}"
    if tipo == "colorea":
        forma, n, k = dato
        return f"{fracd(k, n)} \\ {SOL[i][3]}"
    if tipo == "decimal":
        return f"${dato.replace(',', '{,}')} =$ {hueco(2.4)}"
    if tipo == "amplifica":
        a, b = dato
        return f"{fracd(a, b)} $=$ {hueco(1.1)} $=$ {hueco(1.1)} $=$ {hueco(1.1)}"
    if tipo == "simplifica":
        a, b = dato
        return f"{fracd(a, b)} $=$ {hueco(2.8)}"
    if tipo == "equivalentes":
        (a, b), (c, d) = dato
        return f"¿Son equivalentes {fracd(a, b)} y {fracd(c, d)}? \\ {hueco(1.6)}"
    if tipo == "completa_num":
        (a, b), d = dato
        return f"$\\dfrac{{{a}}}{{{b}}} = \\dfrac{{\\makebox[0.8cm]{{\\dotfill}}}}{{{d}}}$"
    if tipo == "completa_den":
        (a, b), c = dato
        return f"$\\dfrac{{{c}}}{{\\makebox[0.8cm]{{\\dotfill}}}} = \\dfrac{{{a}}}{{{b}}}$"
    if tipo == "lee_simplifica":
        return f"{SOL[i][3]} \\ $=$ {hueco(1.6)}"
    raise ValueError(tipo)


def sol_tex(i):
    tipo = EJERCICIOS[i][0]
    if tipo in ("lee", "lee_simplifica"):   # el dibujo pequeño al lado de la solución
        return (f"\\begin{{tabular}}[t]{{@{{}}c@{{\\ \\ }}l@{{}}}}\\raisebox{{-0.8\\height}}{{\\scalebox{{0.62}}{{{SOL[i][3]}}}}} & "
                f"{SOL[i][1]}\\end{{tabular}}")
    return SOL[i][1]


def bloque(titulo, desc, ini, fin_, ncol=2):
    cuerpo = "".join(f"  \\item \\begin{{minipage}}[t]{{\\linewidth}}\\raggedright {sol_tex(i)}\\end{{minipage}}\n\\vspace{{4pt}}\n"
                     for i in range(ini, fin_ + 1))
    return (f"\\nivel{{{titulo}}}{{{desc}}}\n"
            f"\\begin{{multicols}}{{{ncol}}}\\raggedcolumns\\raggedright\\widowpenalty=10000 \\clubpenalty=10000\n"
            f"\\begin{{soluciones}}{{{ini}}}\n" + cuerpo + "\\end{soluciones}\n\\end{multicols}\n\n")


items = lambda a, b: "".join(f"  \\item {ver(i)}\n" for i in range(a, b + 1))


# ── «En un vistazo»: barras de cajas de color (sin TikZ) ──
def barra(n, k, ancho=3.0):
    w = ancho / n
    cajas = "".join(f"\\fcolorbox{{mpnSlate}}{{{'mpnBlue!35' if j < k else 'white'}}}{{\\makebox[{w - 0.03:.3f}cm]{{\\rule{{0pt}}{{7pt}}}}}}"
                    for j in range(n))
    return f"{{\\setlength{{\\fboxsep}}{{0pt}}\\setlength{{\\fboxrule}}{{0.4pt}}{cajas}}}"


VISTAZO = (r"{\footnotesize\textbf{Qué dice una fracción}}\par\vspace{2pt}"
           "\n    {\\scriptsize " + barra(4, 3)
           + r" \ $\dfrac{\color{mpnRed}3}{\color{mpnBlue}4}$\par\vspace{1pt}"
           r"{\color{mpnRed}3 coloreadas} de {\color{mpnBlue}4 partes iguales}}\par\vspace{5pt}"
           "\n    {\\footnotesize\\textbf{Equivalentes: ocupan lo mismo}}\\par\\vspace{2pt}"
           "\n    {\\scriptsize\\begin{tabular}{@{}l@{\\ \\ }c@{}}\n      "
           + barra(2, 1) + r" & $\dfrac{1}{2}$ \\[4pt]" + "\n      "
           + barra(4, 2) + r" & $\dfrac{2}{4}$ \\[4pt]" + "\n      "
           + barra(8, 4) + r" & $\dfrac{4}{8}$" + "\n    \\end{tabular}}\\par\\vspace{4pt}"
           "\n    {\\setlength{\\fboxsep}{1.5pt}\\scriptsize"
           r"\fcolorbox{mpnGreen}{mpnGreen!12}{\color{mpnGreen}amplificar: $\cdot 2$ arriba y abajo $\to$}\par\vspace{2pt}"
           r"\fcolorbox{mpnAmberText}{mpnAmberBg}{\color{mpnAmberText}$\leftarrow$ simplificar: $: 2$ arriba y abajo}}")

# ── Ejemplo resuelto: ¿son equivalentes 0,6 y 9/15? ──
EJEMPLO = (r"¿Son equivalentes $0{,}6$ y $\dfrac{9}{15}$? Escribe las dos como fracción irreducible.\par\vspace{3pt}"
           + tabla([r"0{,}6 = \dfrac{6}{{\color{mpnBlue}10}} & " + nota("mpnBlue", "1 decimal: un 1 y un cero"),
                    r"= \dfrac{3}{5} & " + nota("mpnGreen", "dividimos entre 2"),
                    r"\dfrac{9}{15} = \dfrac{3}{5} & " + nota("mpnAmberText", "dividimos entre 3")])
           + r"\par\nobreak Las dos son $\dfrac{3}{5}$: \textbf{sí son equivalentes}.")

zona = r"""\begin{document}

% =====================================================================
%  ZONA EDITABLE: rellenar solo lo marcado con [ ... ]
% =====================================================================
% Organización interna (no se imprime): Ficha Nº 106 · aritmetica-23

\datosficha
  {Aritmética y Números}
  {1º ESO}
  {Significado de las fracciones y fracciones equivalentes}
  {Pasa del dibujo a la fracción y al revés, escribe decimales exactos como fracción y obtén fracciones equivalentes amplificando y simplificando, en 18 ejercicios con soluciones.}

\cabecera

\newcommand{\cN}[1]{{\color{mpnRed}#1}}\newcommand{\cD}[1]{{\color{mpnBlue}#1}}
\cuadrorepaso
  {%
    \item \textbf{Qué es:} en $\frac{\cN{3}}{\cD{4}}$, el \cD{denominador} dice en cuántas partes iguales se divide la unidad, y el \cN{numerador}, cuántas tomamos.
    \item \textbf{Decimal exacto:} arriba, el número sin coma; abajo, un 1 con tantos ceros como decimales: $0{,}75 = \frac{75}{100} = \frac{3}{4}$.
    \item \textbf{Equivalentes:} multiplica (amplificar) o divide (simplificar) arriba y abajo por el mismo número: $\frac{2}{3} = \frac{4}{6}$. Si ya no se puede dividir, es irreducible.
    \item \textbf{¿Son equivalentes?} Multiplica en cruz: en $\frac{2}{3}$ y $\frac{6}{9}$, $2 \cdot 9 = 18$ y $3 \cdot 6 = 18$. Dan lo mismo: sí.
  }
  {%
    """ + VISTAZO + r"""
  }
  {%
    """ + EJEMPLO + r"""
  }
  {%
    \textbf{1. Contar partes que no son iguales:}\par
    una pizza cortada en $4$ trozos de distinto tamaño no son cuartos: las partes tienen que ser iguales.\par\vspace{4pt}
    \textbf{2. Sumar en vez de multiplicar:}\par
    $\frac{2}{3}$ y $\frac{3}{4}$ (sumando $1$) no son equivalentes: hay que multiplicar o dividir los dos por el mismo número.
  }

% Disposición: \begin{ejercicios}{n} = 2 columnas; [1]{n} = 1 columna; [3]{n} = 3 columnas
\nivel{NIVEL 1 · BÁSICO}{Escribe la fracción coloreada (1 al 4) · colorea la fracción en la figura (5 y 6)}
\begin{ejercicios}[3]{1}
""" + items(1, 6) + r"""\end{ejercicios}

\nivel{NIVEL 2 · INTERMEDIO}{Decimal a fracción (7 al 9) · amplifica (10) · simplifica (11 y 12)}
\begin{ejercicios}{7}
""" + items(7, 12) + r"""\end{ejercicios}

\nivel{NIVEL 3 · AVANZADO}{¿Equivalentes? (13 y 14) · completa el hueco (15 y 16) · fracción irreducible (17 y 18)}
\begin{ejercicios}{13}
""" + items(13, 18) + r"""\end{ejercicios}

% Cuadro de soluciones finales, justo después del Nivel 3
% SOLO el resultado de cada ejercicio, sin desarrollo
\cuadroresumen
"""
for a, b in ((1, 6), (7, 12), (13, 18)):
    zona += "  {%\n" + "".join(f"    \\item {SOL[i][2]}\n" for i in range(a, b + 1)) + "  }\n"
zona += "\n% Sin saltos de página manuales: las soluciones paso a paso siguen justo después del cuadro resumen\n\\cabecerasoluciones\n\n"
zona += bloque("SOLUCIONES · NIVEL 1 · BÁSICO", "Ejercicios 1 al 6", 1, 6)
zona += bloque("SOLUCIONES · NIVEL 2 · INTERMEDIO", "Ejercicios 7 al 12", 7, 12)
zona += bloque("SOLUCIONES · NIVEL 3 · AVANZADO", "Ejercicios 13 al 18", 13, 18)
zona += "\\end{document}\n"

pre = open(PREAMBULO, encoding="utf-8").read()
pre = pre[:pre.index(r"\begin{document}")]
open(SALIDA, "w", encoding="utf-8", newline="\n").write(pre + zona)
print("escrita", SALIDA)
