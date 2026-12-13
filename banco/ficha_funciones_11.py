"""Escribe la ficha funciones-11 (Proporcionalidad directa y pendiente, 2º ESO). Ficha Nº 124, tema nuevo, sin vídeo.

Los ejercicios están elegidos a mano; las soluciones, tablas y gráficas las hace recetas/funciones_11.py.
Uso: python ficha_funciones_10.py <tex_con_preambulo> <salida.tex>
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.stdout.reconfigure(encoding="utf-8")
from recetas.funciones_11 import EJERCICIOS, solucion
from recetas.funciones_10 import tabla

PREAMBULO, SALIDA = sys.argv[1], sys.argv[2]

SOL = {i: solucion(e) for i, e in EJERCICIOS.items()}


def bloque(titulo, desc, ini, fin_):
    cuerpo = "".join(f"  \\item \\begin{{minipage}}[t]{{\\linewidth}}\\raggedright {SOL[i][1]}\\end{{minipage}}\n\\vspace{{4pt}}\n"
                     for i in range(ini, fin_ + 1))
    return (f"\\nivel{{{titulo}}}{{{desc}}}\n"
            f"\\begin{{multicols}}{{2}}\\raggedcolumns\\raggedright\\widowpenalty=10000 \\clubpenalty=10000\n"
            f"\\begin{{soluciones}}{{{ini}}}\n" + cuerpo + "\\end{soluciones}\n\\end{multicols}\n\n")


def items(a, b):
    return "".join(f"  \\item \\parbox[t]{{\\linewidth}}{{\\raggedright {SOL[i][0]}}}\n" for i in range(a, b + 1))


F = lambda x: f"{{\\color{{mpnAmberText}}{x}}}"
B = lambda x: f"{{\\color{{mpnBlue}}{x}}}"
VISTAZO = (r"{\footnotesize\textbf{Avanza 1, sube $m$}}\par\vspace{3pt}"
           r"{\footnotesize $y = " + F("3") + r"x$\quad" + tabla((0, 1, 2), (0, B("3"), B("6")))
           + r"\par\vspace{2pt}$x\colon +1 \;\Rightarrow\; y\colon " + F("+3") + r"$, \ pendiente $m = " + F("3") + r"$}\par\vspace{5pt}"
           r"{\footnotesize\textbf{Con fracción: avanza el de abajo}}\par\vspace{2pt}"
           r"{\footnotesize $y = \tfrac{" + F("1") + r"}{2}x$: avanza $2$, sube $" + F("1") + r"$}\par\vspace{5pt}"
           r"{\footnotesize\textbf{El signo de $m$}}\par\vspace{2pt}"
           r"{\footnotesize $y = 2x$ \ $\nearrow$ {\color{mpnGreen}creciente}\qquad $y = -2x$ \ $\searrow$ {\color{mpnRed}decreciente}}")

zona = r"""\begin{document}

% =====================================================================
%  ZONA EDITABLE: rellenar solo lo marcado con [ ... ]
% =====================================================================
% Organización interna (no se imprime): Ficha Nº 124 · funciones-11

\datosficha
  {Funciones y Límites}
  {2º ESO}
  {Proporcionalidad directa y pendiente}
  {Reconoce la función de proporcionalidad directa $y = mx$, calcula su pendiente, represéntala y úsala en problemas, en 18 ejercicios con soluciones.}

\cabecera

\cuadrorepaso
  {%
    \item \textbf{Proporcionalidad directa:} su ecuación es $y = mx$. Al dividir cada $y$ entre su $x$, siempre sale lo mismo: $m$.
    \item \textbf{Gráfica:} es una recta que pasa por el origen, el punto $(0,\,0)$.
    \item \textbf{Pendiente $m$:} es lo que sube (o baja) la $y$ cuando la $x$ avanza 1. Con un punto $(x,\,y)$ de la recta, $m = y : x$.
    \item \textbf{Signo e inclinación:} si $m > 0$, crece; si $m < 0$, decrece. Cuanto más grande es $m$ sin su signo, más inclinada.
  }
  {%
    """ + VISTAZO + r"""
  }
  {%
    Escribe la ecuación de la función de esta tabla y di si crece o decrece.\par\vspace{2pt}
    """ + tabla((2, 3, 5), (8, 12, 20)) + r"""\par\vspace{2pt}
    \textbf{1.} Dividimos: $8 : 2 = 4$, \ $12 : 3 = 4$, \ $20 : 5 = 4$.\par
    \textbf{2.} Siempre sale $m = 4$: $\res{y = 4x}$.\par
    \textbf{3.} $m = 4 > 0$: es \textbf{creciente}.
  }
  {%
    \textbf{1. Dividir al revés:} la pendiente es $y : x$, no $x : y$.\par
    Si la recta pasa por $(2,\,6)$, $m = 6 : 2 = 3$, no $2 : 6$.\par\vspace{4pt}
    \textbf{2. Olvidar el signo… o mirarlo de más:} $y = -5x$ decrece, pero es más inclinada que $y = 2x$.\par
    Para la inclinación se compara $5$ con $2$, sin el signo.
  }

% Disposición: \begin{ejercicios}{n} = 2 columnas; [1]{n} = 1 columna; [3]{n} = 3 columnas
\nivel{NIVEL 1 · BÁSICO}{Di la pendiente, si crece o decrece, y represéntala}
\begin{ejercicios}[3]{1}
""" + "".join(f"  \\item {SOL[i][0]}\n" for i in range(1, 7)) + r"""\end{ejercicios}

\nivel{NIVEL 2 · INTERMEDIO}{Resuelve · de la tabla, la gráfica o un punto a la ecuación $y = mx$}
\begin{ejercicios}{7}
""" + items(7, 12) + r"""\end{ejercicios}

\nivel{NIVEL 3 · AVANZADO}{Resuelve · inclinación, problemas en los que la pendiente es un precio o una velocidad, y un parámetro}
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
open(SALIDA, "w", encoding="utf-8", newline="\n").write(pre + zona)
print("escrita", SALIDA)
