"""Escribe la ficha funciones-10 (Concepto de función, 2º ESO). Ficha Nº 123, tema nuevo, sin vídeo.

Los ejercicios están elegidos a mano; las soluciones, tablas y gráficas las hace recetas/funciones_10.py.
Uso: python ficha_funciones_10.py <tex_con_preambulo> <salida.tex>
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.stdout.reconfigure(encoding="utf-8")
from recetas.funciones_10 import EJERCICIOS, solucion, tabla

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
VISTAZO = (r"{\footnotesize\textbf{Ecuación} $\to$ \textbf{tabla} $\to$ \textbf{puntos}}\par\vspace{3pt}"
           r"{\footnotesize $y = " + F("2x + 1") + r"$\quad"
           + tabla((0, 1, 2), [B("1"), B("3"), B("5")])
           + r"\par\vspace{2pt}$\Rightarrow\ (0,\,1),\ (1,\,3),\ (2,\,5)$}\par\vspace{5pt}"
           r"{\footnotesize\textbf{¿Es función?}}\par\vspace{2pt}"
           r"{\footnotesize $x = 2 \to y = 5$ \ {\color{mpnGreen}\checkmark}\qquad $x = 2 \to y = 5 \text{ y } y = 7$ \ {\color{mpnRed}$\times$}}"
           r"\par\vspace{5pt}"
           r"{\footnotesize\textbf{Crecimiento} (de izquierda a derecha)}\par\vspace{2pt}"
           r"{\footnotesize $\nearrow$ {\color{mpnGreen}creciente}\quad $\searrow$ {\color{mpnRed}decreciente}\quad $\rightarrow$ constante}")

zona = r"""\begin{document}

% =====================================================================
%  ZONA EDITABLE: rellenar solo lo marcado con [ ... ]
% =====================================================================
% Organización interna (no se imprime): Ficha Nº 123 · funciones-10

\datosficha
  {Funciones y Límites}
  {2º ESO}
  {Concepto de función}
  {Pasa de la ecuación a la tabla y a la gráfica, decide si una relación es una función y estudia dónde crece y dónde decrece, en 18 ejercicios con soluciones.}

\cabecera

\cuadrorepaso
  {%
    \item \textbf{Función:} relaciona dos magnitudes, $x$ e $y$, de forma que a cada valor de $x$ le corresponde un único valor de $y$.
    \item \textbf{Cuatro formas de darla:} con un enunciado, una tabla de valores, una ecuación como $y = 2x + 1$ o una gráfica.
    \item \textbf{Tabla y gráfica:} sustituye cada $x$ en la ecuación para sacar su $y$. Cada pareja $(x,\,y)$ es un punto de la gráfica.
    \item \textbf{Crecimiento:} lee la gráfica de izquierda a derecha. Si sube, crece; si baja, decrece; si va plana, es constante.
  }
  {%
    """ + VISTAZO + r"""
  }
  {%
    Haz la tabla de $y = 3x - 2$ para $x = 0,\ 1,\ 2$. ¿Está el punto $(2,\,4)$ en su gráfica?\par\vspace{2pt}
    \textbf{1.} $x = 0$: $y = 3 \cdot 0 - 2 = -2$.\par
    \textbf{2.} $x = 1$: $y = 3 \cdot 1 - 2 = 1$; \ $x = 2$: $y = 3 \cdot 2 - 2 = 4$.\par
    \textbf{3.} Tabla: $y = -2,\ 1,\ 4$. Con $x = 2$ sale $y = 4$: $(2,\,4)$ \textbf{sí está}.
  }
  {%
    \textbf{1. Creer que no puede repetirse la $y$:} si $x = 1$ y $x = 3$ dan los dos $y = 4$, sigue siendo función.\par
    Lo que no puede pasar es que una misma $x$ tenga dos valores de $y$.\par\vspace{4pt}
    \textbf{2. Mirar si está arriba o abajo:} crecer no es estar por encima del eje.\par
    Una gráfica crece si sube al avanzar hacia la derecha, aunque vaya por debajo del eje $X$.
  }

% Disposición: \begin{ejercicios}{n} = 2 columnas; [1]{n} = 1 columna; [3]{n} = 3 columnas
\nivel{NIVEL 1 · BÁSICO}{Completa la tabla de valores · funciones dadas por su ecuación o por un enunciado}
\begin{ejercicios}{1}
""" + items(1, 6) + r"""\end{ejercicios}

\nivel{NIVEL 2 · INTERMEDIO}{Resuelve · ¿es función?, gráficas y puntos de la gráfica}
\begin{ejercicios}{7}
""" + items(7, 12) + r"""\end{ejercicios}

\nivel{NIVEL 3 · AVANZADO}{Resuelve · crecimiento, máximos y mínimos, y problemas con funciones}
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
