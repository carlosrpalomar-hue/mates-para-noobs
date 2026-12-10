"""Escribe la ficha aritmetica-04 (Multiplicaciones y divisiones de enteros, 1º ESO).

Los 18 ejercicios están elegidos a mano (FICHA); el motor escribe y comprueba los pasos.
Uso: python ficha_aritmetica_04.py <tex_con_preambulo> <salida.tex>
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.stdout.reconfigure(encoding="utf-8")
from motor_enteros_md import COLORES, a_latex, enunciado_latex, leer, nota_latex, pasos_con_color, resolver

PREAMBULO, SALIDA = sys.argv[1], sys.argv[2]

FICHA = {
    # Nivel 1 · dos números: multiplicaciones (1-3) y divisiones (4-6)
    1: "(-3) · (+4)", 2: "(-6) · (-5)", 3: "7 · (-2)",
    4: "(+18) : (-3)", 5: "(-35) : (-7)", 6: "(-24) : 6",
    # Nivel 2 · multiplicaciones seguidas (7-9) y divisiones seguidas (10-12)
    7: "(-2) · (+3) · (-4)", 8: "(-1) · (-5) · (-2) · 3", 9: "(-4) · (+2) · (-1) · (-2)",
    10: "(-60) : (+5) : (-4)", 11: "(+72) : (-6) : (-3)", 12: "(-90) : (-3) : (+5) : (-2)",
    # Nivel 3 · mezcla en orden (13-15) y con corchetes (16-18)
    13: "(-24) : (+6) · (-3)", 14: "(+5) · (-8) : (-4)", 15: "(-48) : (-4) : (+3) · (-5)",
    16: "(-7) · [(+20) : (-5)]", 17: "(+9) · (-4) : [(-12) : (+2)]", 18: "[(-8) · (-3)] : [(+6) : (-2)]",
}

PASOS = {i: resolver(leer(e)) for i, e in FICHA.items()}
res = lambda i: str(PASOS[i][1])


def pasos_tex(i):
    lineas_motor = PASOS[i][0]
    colores = pasos_con_color(lineas_motor)
    lineas = []
    for k, (t, nt) in enumerate(lineas_motor):
        p = colores[k]
        s = ("" if k == 0 else "= ") + a_latex(t, p)
        if len(lineas_motor) == 1:
            s += r" = \res{" + res(i) + "}"
        nota = r"{\scriptstyle\color{" + COLORES[p % len(COLORES)] + "}" + nota_latex(nt, p) + "}"
        # una sola línea o dos cosas a la vez (nota larga): menos hueco antes de la nota
        s += (r"\quad" if len(lineas_motor) == 1 or "\x05" in t else r"\qquad") + " " + nota
        lineas.append(s)
    if len(lineas_motor) > 1:
        lineas.append(r"= \res{" + res(i) + "}")
    return ("      {\\renewcommand{\\arraystretch}{1.3}$\\begin{array}[t]{@{}l@{}}\n        "
            + (r" \\[2pt]" + "\n        ").join(lineas) + "\n      \\end{array}$}\n")


def bloque(titulo, desc, ini, fin_, cols=2):
    return (f"\\nivel{{{titulo}}}{{{desc}}}\n"
            f"\\begin{{multicols}}{{{cols}}}\\raggedcolumns\\raggedright\\widowpenalty=10000 \\clubpenalty=10000\n"
            f"\\begin{{soluciones}}{{{ini}}}\n"
            + "".join(f"  \\item\n{pasos_tex(i)}\\vspace{{2pt}}\n" for i in range(ini, fin_ + 1))
            + "\\end{soluciones}\n\\end{multicols}\n\n")


items = lambda a, b: "".join(f"  \\item ${enunciado_latex(FICHA[i])} =$\n" for i in range(a, b + 1))

zona = r"""\begin{document}

% =====================================================================
%  ZONA EDITABLE: rellenar solo lo marcado con [ ... ]
% =====================================================================
% Organización interna (no se imprime): Ficha Nº 84 · aritmetica-04

\datosficha
  {Aritmética y Números}
  {1º ESO}
  {Multiplicaciones y divisiones de números enteros}
  {Practica multiplicaciones y divisiones de números enteros con la regla de los signos, solas, seguidas y mezcladas en orden, en 18 ejercicios con soluciones.}

\cabecera

\cuadrorepaso
  {%
    \item \textbf{Regla de los signos:} signos iguales dan $+$ y signos distintos dan $-$. Vale igual para multiplicar y para dividir.
    \item \textbf{Primero el signo, después el número:} se multiplican o dividen los números sin signo y se pone el signo de la regla: $(-6) \cdot (+3) = -18$.
    \item \textbf{Varias seguidas:} se hacen de izquierda a derecha, en el orden en que aparecen. La multiplicación no va antes que la división.
    \item \textbf{Corchetes:} lo de dentro va primero. Si sale negativo y aún hay que operar, se deja entre paréntesis: $(-6) \cdot (-4)$.
  }
  {%
    {\footnotesize\textbf{Regla de los signos}}\par\vspace{2pt}
    {\footnotesize$\begin{array}{l@{\qquad}l} {\color{mpnGreen}(+) \cdot (+) \ =\ (+)} & {\color{mpnGreen}(+) \mathbin{:} (+) \ =\ (+)} \\ {\color{mpnGreen}(-) \cdot (-) \ =\ (+)} & {\color{mpnGreen}(-) \mathbin{:} (-) \ =\ (+)} \\ {\color{mpnRed}(+) \cdot (-) \ =\ (-)} & {\color{mpnRed}(+) \mathbin{:} (-) \ =\ (-)} \\ {\color{mpnRed}(-) \cdot (+) \ =\ (-)} & {\color{mpnRed}(-) \mathbin{:} (+) \ =\ (-)} \end{array}$}\par\vspace{4pt}
    {\footnotesize {\color{mpnGreen}Iguales: $+$} \qquad {\color{mpnRed}Distintos: $-$}}
  }
  {%
    $(-30) \mathbin{:} (+5) \cdot (-2) =$\par\vspace{2pt}
    \textbf{1.} De izquierda a derecha, primero la división: $(-30) \mathbin{:} (+5) = -6$, porque $(-) \mathbin{:} (+) \ =\ (-)$.\par
    \textbf{2.} Queda $(-6) \cdot (-2) = \res{12}$, porque $(-) \cdot (-) \ =\ (+)$.
  }
  {%
    \textbf{1. Mezclar la regla de la suma con la del producto:}\par
    $-3 - 5 = -8$, pero $(-3) \cdot (-5) = +15$: al multiplicar, dos signos menos dan más.\par\vspace{4pt}
    \textbf{2. Hacer la multiplicación antes que la división:}\par
    en $(-24) \mathbin{:} (+6) \cdot (-3)$ se divide primero: $(-4) \cdot (-3) = 12$, no $(-24) \mathbin{:} (-18)$.
  }

% Disposición: \begin{ejercicios}{n} = 2 columnas; [1]{n} = 1 columna; [3]{n} = 3 columnas
\nivel{NIVEL 1 · BÁSICO}{Calcula · multiplicaciones y divisiones de dos números enteros}
\begin{ejercicios}[3]{1}
""" + items(1, 6) + r"""\end{ejercicios}

\nivel{NIVEL 2 · INTERMEDIO}{Calcula · multiplicaciones seguidas y divisiones seguidas, de izquierda a derecha}
\begin{ejercicios}[3]{7}
""" + items(7, 12) + r"""\end{ejercicios}

\nivel{NIVEL 3 · AVANZADO}{Calcula · multiplicaciones y divisiones mezcladas, en orden y con corchetes}
\begin{ejercicios}{13}
""" + items(13, 18) + r"""\end{ejercicios}

% Cuadro de soluciones finales, justo después del Nivel 3
% SOLO el resultado de cada ejercicio, sin desarrollo
\cuadroresumen
"""
for a, b in ((1, 6), (7, 12), (13, 18)):
    zona += "  {%\n" + "".join(f"    \\item $\\res{{{res(i)}}}$\n" for i in range(a, b + 1)) + "  }\n"
zona += "\n% Sin saltos de página manuales: las soluciones paso a paso siguen justo después del cuadro resumen\n\\cabecerasoluciones\n\n"
zona += bloque("SOLUCIONES · NIVEL 1 · BÁSICO", "Ejercicios 1 al 6", 1, 6, cols=3)
zona += bloque("SOLUCIONES · NIVEL 2 · INTERMEDIO", "Ejercicios 7 al 12", 7, 12)
zona += bloque("SOLUCIONES · NIVEL 3 · AVANZADO", "Ejercicios 13 al 18", 13, 18)
zona += "\\end{document}\n"

pre = open(PREAMBULO, encoding="utf-8").read()
pre = pre[:pre.index(r"\begin{document}")]
open(SALIDA, "w", encoding="utf-8", newline="\n").write(pre + zona)
print("escrita", SALIDA)
