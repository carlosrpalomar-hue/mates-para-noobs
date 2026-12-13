"""Escribe la ficha funciones-12 (Funciones lineales y constantes, 2º ESO). Ficha Nº 125, vídeo Ql4FhQ9mlgg, tema nuevo, sin vídeo.

Los ejercicios están elegidos a mano; las soluciones, tablas y gráficas las hace recetas/funciones_12.py.
Uso: python ficha_funciones_10.py <tex_con_preambulo> <salida.tex>
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.stdout.reconfigure(encoding="utf-8")
from recetas.funciones_12 import EJERCICIOS, solucion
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
G = lambda x: f"{{\\color{{mpnGreen}}{x}}}"
VISTAZO = (r"{\footnotesize\textbf{Qué dice cada número}}\par\vspace{3pt}"
           r"{\footnotesize $y = \underbrace{" + F("2") + r"}_{m}x + \underbrace{" + G("1") + r"}_{n}$\par\vspace{1pt}$" + F("m") + r"$: pendiente, \ $" + G("n") + r"$: ordenada en el origen}\par\vspace{3pt}"
           r"{\footnotesize Corta al eje Y en $(0,\," + G("1") + r")$; desde ahí, avanza 1 y sube $" + F("2") + r"$}\par\vspace{5pt}"
           r"{\footnotesize\textbf{Tres tipos de recta}}\par\vspace{2pt}"
           r"{\footnotesize\renewcommand{\arraystretch}{1.3}$\begin{array}{@{}l@{\quad}l@{}}"
           r"y = 2x + 1 & \text{lineal: corta en } (0,\,1)\\ "
           r"y = 2x & \text{proporcionalidad: por } (0,\,0)\\ "
           r"y = 3 & \text{constante: horizontal, } m = 0"
           r"\end{array}$}")

zona = r"""\begin{document}

% =====================================================================
%  ZONA EDITABLE: rellenar solo lo marcado con [ ... ]
% =====================================================================
% Organización interna (no se imprime): Ficha Nº 125 · funciones-12

\datosficha
  {Funciones y Límites}
  {2º ESO}
  {Funciones lineales y constantes}
  {Halla la pendiente y la ordenada en el origen de $y = mx + n$, representa funciones lineales y constantes y escribe su ecuación a partir de la gráfica, una tabla o un problema, en 18 ejercicios con soluciones.}

\cabecera

\cuadrorepaso
  {%
    \item \textbf{Función lineal:} su ecuación es $y = mx + n$ y su gráfica, una recta. Si $n = 0$, es de proporcionalidad y pasa por el origen.
    \item \textbf{Pendiente $m$:} avanza 1 y sube $m$. Si $m > 0$ crece; si $m < 0$ decrece.
    \item \textbf{Ordenada en el origen $n$:} es donde la recta corta al eje Y, en el punto $(0,\,n)$. Se ve dando a $x$ el valor $0$.
    \item \textbf{Función constante:} $y = n$, con $m = 0$. Es una recta horizontal: todos sus puntos tienen la misma $y$.
  }
  {%
    """ + VISTAZO + r"""
  }
  {%
    Representa $y = -x + 2$.\par\vspace{2pt}
    \textbf{1.} $m = -1$ y $n = 2$: corta al eje Y en $(0,\,2)$.\par
    \textbf{2.} Desde $(0,\,2)$, avanza 1 y baja 1: llegamos a $(1,\,1)$.\par
    \textbf{3.} Unimos los dos puntos: recta \textbf{decreciente} que pasa por $(0,\,2)$ y $(1,\,1)$.
  }
  {%
    \textbf{1. Tomar como pendiente el primer número:} en $y = 5 - 2x$, la pendiente no es $5$.\par
    $m$ es el número que va con la $x$: $m = -2$ y $n = 5$.\par\vspace{4pt}
    \textbf{2. Creer que $y = 3$ no es una función:} no tiene $x$, pero a cada $x$ le toca $y = 3$.\par
    Es la recta horizontal que pasa por $(0,\,3)$.
  }

% Disposición: \begin{ejercicios}{n} = 2 columnas; [1]{n} = 1 columna; [3]{n} = 3 columnas
\nivel{NIVEL 1 · BÁSICO}{Di la pendiente, la ordenada en el origen y el tipo, y represéntala}
\begin{ejercicios}[3]{1}
""" + "".join(f"  \\item {SOL[i][0]}\n" for i in range(1, 7)) + r"""\end{ejercicios}

\nivel{NIVEL 2 · INTERMEDIO}{Resuelve · de la gráfica, la tabla o los datos a la ecuación $y = mx + n$}
\begin{ejercicios}{7}
""" + items(7, 12) + r"""\end{ejercicios}

\nivel{NIVEL 3 · AVANZADO}{Resuelve · tipos de función y problemas con una parte fija ($n$) y otra que cambia ($m$)}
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
