"""Escribe la ficha ecuaciones-26 (Problemas de depósitos con fracciones, 1º ESO). Adaptación a 1º de la ficha Nº 19
(ecuaciones-06), con el modelo de las Nº 105 y 114: Datos, pasos de la Nº 113 y Respuesta. Solo fracciones del total.

Los ejercicios están elegidos a mano; las soluciones las calcula recetas/ecuaciones_26.py.
Son problemas: sin huecos.
Uso: python ficha_ecuaciones_26.py <tex_con_preambulo> <salida.tex>
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.stdout.reconfigure(encoding="utf-8")
from recetas.ecuaciones_26 import EJERCICIOS, solucion

PREAMBULO, SALIDA = sys.argv[1], sys.argv[2]

SOL = {i: solucion(*e) for i, e in EJERCICIOS.items()}
EJ_ENUN, EJ_SOL, _ = solucion("gasta_quedan", 1, 4, 36, "depósito")


def bloque(titulo, desc, ini, fin_, ncol=2):
    cuerpo = "".join(f"  \\item \\begin{{minipage}}[t]{{\\linewidth}}\\raggedright {SOL[i][1]}\\end{{minipage}}\n\\vspace{{4pt}}\n" for i in range(ini, fin_ + 1))
    return (f"\\needspace{{15\\baselineskip}}\n\\nivel{{{titulo}}}{{{desc}}}\n"
            f"\\begin{{multicols}}{{{ncol}}}\\raggedcolumns\\raggedright\\widowpenalty=10000 \\clubpenalty=10000\n"
            f"\\begin{{soluciones}}{{{ini}}}\n" + cuerpo + "\\end{soluciones}\n\\end{multicols}\n\n")


items = lambda a, b: "".join(f"  \\item {SOL[i][0]}\n" for i in range(a, b + 1))


def traduce(c, palabras, expr, ancho=1.6):
    return (f"\\fcolorbox{{{c}}}{{{c}!12}}{{\\makebox[2.9cm]{{{palabras}}}}} $\\to$ "
            f"\\fcolorbox{{{c}}}{{{c}!12}}{{\\makebox[{ancho}cm]{{\\color{{{c}}}${expr}$}}}} \\\\[2pt]")


VISTAZO = (r"{\footnotesize\textbf{De palabras a la $x$ (capacidad $= x$)}}\par\vspace{3pt}"
           "\n    {\\setlength{\\fboxsep}{1.5pt}\\scriptsize\\begin{tabular}{@{}l@{}}\n      "
           + "\n      ".join([traduce("mpnBlue", "los $\\frac{3}{4}$ del depósito", "\\tfrac{3x}{4}", 1.9),
                              traduce("mpnBlue", "la mitad", "\\tfrac{x}{2}", 1.9),
                              traduce("mpnRed", "gasto $\\frac{2}{5}$: queda", "x - \\tfrac{2x}{5}", 1.9),
                              traduce("mpnGreen", "le faltan 10 L", "\\tfrac{3x}{4} + 10 = x", 1.9)])
           + "\n    \\end{tabular}}\\par\\vspace{5pt}"
           "\n    {\\footnotesize\\textbf{Después, como con denominadores}}\\par\\vspace{2pt}"
           "\n    {\\scriptsize m.c.m., quitar denominadores, transponer, reducir y despejar}")

zona = r"""\begin{document}

% =====================================================================
%  ZONA EDITABLE: rellenar solo lo marcado con [ ... ]
% =====================================================================
% Organización interna (no se imprime): Ficha Nº 115 · ecuaciones-26

\datosficha
  {Ecuaciones y Sistemas}
  {1º ESO}
  {Problemas de depósitos con fracciones}
  {Plantea y resuelve problemas de depósitos con fracciones de su capacidad: lo que hay, lo que se gasta y lo que falta, con ecuaciones de primer grado, en 18 ejercicios con soluciones.}

\cabecera

% Colores: azul, lo que hay; rojo, lo que se gasta; verde, lo que falta
\newcommand{\cR}[1]{{\color{mpnRed}#1}}\newcommand{\cV}[1]{{\color{mpnGreen}#1}}\newcommand{\cA}[1]{{\color{mpnBlue}#1}}
\cuadrorepaso
  {%
    \item \textbf{Llama $x$ a la capacidad:} lo que cabe en el depósito lleno.
    \item \textbf{Una fracción del depósito lleva la $x$:} los $\frac{3}{4}$ del depósito son \cA{$\frac{3x}{4}$}; la mitad, \cA{$\frac{x}{2}$}.
    \item \textbf{Lo que hay, lo que se gasta y lo que falta:} si se gastan \cR{$\frac{2x}{5}$}, queda $x - \frac{2x}{5}$; lo que hay más lo que \cV{falta} es $x$.
    \item \textbf{Resuelve y responde:} como en las ecuaciones con denominadores: m.c.m., quitar denominadores y despejar. Responde a todo lo que pregunta.
  }
  {%
    """ + VISTAZO + r"""
  }
  {%
    """ + EJ_ENUN + r"""\par\vspace{3pt}
    """ + EJ_SOL + r"""
  }
  {%
    \textbf{1. Olvidar la $x$:} los $\frac{3}{4}$ del depósito no son $\frac{3}{4}$ litros, sino \cA{$\tfrac{3x}{4}$}.\par\vspace{2pt}
    Si le faltan $10$ L: $\frac{3x}{4} + 10 = x$, y no $\frac{3}{4} + 10 = x$.\par\vspace{6pt}
    \textbf{2. No multiplicar todo por el m.c.m.:} en $x - \frac{2x}{5} = 30$, por $5$:\par\vspace{2pt}
    $5x - 2x = 150$, y no $5x - 2x = 30$: el $30$ también se multiplica.\par\vspace{6pt}
    \textbf{Y al final:} si te preguntan cuánto falta o cuánto queda, calcúlalo además de la capacidad.
  }

% Disposición: \begin{ejercicios}{n} = 2 columnas; [1]{n} = 1 columna; [3]{n} = 3 columnas
\nivel{NIVEL 1 · BÁSICO}{Una fracción de la capacidad y un número de litros}
\begin{ejercicios}[1]{1}
""" + items(1, 6) + r"""\end{ejercicios}

\nivel{NIVEL 2 · INTERMEDIO}{Dos fracciones de la capacidad}
\begin{ejercicios}[1]{7}
""" + items(7, 12) + r"""\end{ejercicios}

\nivel{NIVEL 3 · AVANZADO}{Fracciones y litros a la vez, y dos depósitos}
\begin{ejercicios}[1]{13}
""" + items(13, 18) + r"""\end{ejercicios}

% Cuadro de soluciones finales, justo después del Nivel 3
% SOLO el resultado de cada ejercicio, sin desarrollo
\cuadroresumen[\footnotesize]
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
assert "leftmargin=17pt" in pre
open(SALIDA, "w", encoding="utf-8", newline="\n").write(pre + zona)
print("escrita", SALIDA)
