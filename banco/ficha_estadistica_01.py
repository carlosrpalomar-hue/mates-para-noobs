"""Escribe la ficha estadistica-01 (Estadística: tablas de frecuencias y parámetros, 1º ESO).

Tema nuevo y primera ficha del bloque Estadística y Probabilidad, sin vídeo.
Los ejercicios están elegidos a mano; las soluciones las hace recetas/estadistica_01.py.
Uso: python ficha_estadistica_01.py <tex_con_preambulo> <salida.tex>
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.stdout.reconfigure(encoding="utf-8")
from recetas.estadistica_01 import EJERCICIOS, solucion, tabla_tex

PREAMBULO, SALIDA = sys.argv[1], sys.argv[2]

SOL = {i: solucion(e) for i, e in EJERCICIOS.items()}
EJ_ENUN, EJ_SOL, _ = solucion(("lista", (4, 8, 6, 4, 3)))


def bloque(titulo, desc, ini, fin_):
    cuerpo = "".join(f"  \\item \\begin{{minipage}}[t]{{\\linewidth}}\\raggedright {SOL[i][1]}\\end{{minipage}}\n\\vspace{{4pt}}\n"
                     for i in range(ini, fin_ + 1))
    return (f"\\needspace{{15\\baselineskip}}\n\\nivel{{{titulo}}}{{{desc}}}\n"
            f"\\begin{{multicols}}{{2}}\\raggedcolumns\\raggedright\\widowpenalty=10000 \\clubpenalty=10000\n"
            f"\\begin{{soluciones}}{{{ini}}}\n" + cuerpo + "\\end{soluciones}\n\\end{multicols}\n\n")


items = lambda a, b: "".join(f"  \\item {SOL[i][0]}\n" for i in range(a, b + 1))
# En una columna, \filbreak antes de cada ejercicio: si no, LaTeX prefiere saltar de página antes del título
# del nivel (penalización -100 de \needspace) y deja media página en blanco
items1 = lambda a, b: "".join(f"  {'' if i == a else chr(92) + 'filbreak '}\\item {SOL[i][0]}\n" for i in range(a, b + 1))

A = lambda t: rf"{{\color{{mpnBlue}}{t}}}"
VISTAZO = (r"{\footnotesize\textbf{Tabla de frecuencias}}\par\vspace{1pt}"
           r"{\scriptsize Datos: $1,\ 2,\ 2,\ 3,\ 2$ \quad ($N = 5$)}\par\vspace{2pt}"
           + tabla_tex(["x", "f", r"h = \tfrac{f}{N}", r"\%"],
                       [["1", "1", r"\tfrac{1}{5} = 0{,}2", "20"], ["2", "3", r"\tfrac{3}{5} = 0{,}6", "60"],
                        ["3", "1", r"\tfrac{1}{5} = 0{,}2", "20"]],
                       [r"\text{Total}", "5", "1", "100"], tam=r"\scriptsize")
           + r"\par\vspace{5pt}{\footnotesize\textbf{La mediana: ordena y busca el centro}}\par\vspace{2pt}"
           + r"{\footnotesize $3,\ 4,\ " + A("5") + r",\ 7,\ 9 \;\Rightarrow\; \text{Me} = 5$\par\vspace{2pt}"
           + r"$2,\ 3,\ " + A("5") + r",\ " + A("7") + r",\ 8,\ 9 \;\Rightarrow\; \text{Me} = \tfrac{5 + 7}{2} = 6$}")

zona = r"""\begin{document}

% =====================================================================
%  ZONA EDITABLE: rellenar solo lo marcado con [ ... ]
% =====================================================================
% Organización interna (no se imprime): Ficha Nº 112 · estadistica-01

\datosficha
  {Estadística y Probabilidad}
  {1º ESO}
  {Estadística: tablas de frecuencias y parámetros}
  {Haz tablas de frecuencias y calcula la media, la mediana, la moda y el rango, y razona con ellos, en 18 ejercicios con soluciones.}

\cabecera

\cuadrorepaso
  {%
    \item \textbf{Frecuencias:} la absoluta $f$ es las veces que sale un dato; la relativa, $h = \frac{f}{N}$ ($N$, el total); el porcentaje, $h \cdot 100$.
    \item \textbf{Media $\bar{x}$:} suma todos los datos y divide entre cuántos hay. En una tabla, suma los $x \cdot f$ y divide entre $N$.
    \item \textbf{Mediana Me:} ordena los datos de menor a mayor; es el del centro, o la media de los dos del centro si hay un número par.
    \item \textbf{Moda Mo y rango:} la moda es el dato que más se repite (puede haber dos); el rango es el mayor menos el menor.
  }
  {%
    """ + VISTAZO + r"""
  }
  {%
    Calcula la media, la mediana y la moda de $4,\ 8,\ 6,\ 4,\ 3$.\par\vspace{3pt}
    """ + EJ_SOL + r"""
  }
  {%
    \textbf{1. No ordenar para la mediana:} en $7,\ 2,\ 9$ la mediana no es $2$. Se ordena primero: $2,\ 7,\ 9$, y Me $= 7$.\par\vspace{6pt}
    \textbf{2. Media de una tabla sin las $f$:} con $x$: $1, 2, 3$ y $f$: $4, 3, 3$, la media no es $\tfrac{1 + 2 + 3}{3} = 2$.\par\vspace{2pt}
    Cada valor cuenta $f$ veces: $\tfrac{1 \cdot 4 + 2 \cdot 3 + 3 \cdot 3}{10} = \tfrac{19}{10} = 1{,}9$.
  }

% Disposición: \begin{ejercicios}{n} = 2 columnas; [1]{n} = 1 columna; [3]{n} = 3 columnas
\nivel{NIVEL 1 · BÁSICO}{Calcula la media, la mediana y la moda}
\begin{ejercicios}[3]{1}
""" + items(1, 6) + r"""\end{ejercicios}

\nivel{NIVEL 2 · INTERMEDIO}{Tablas de frecuencias: con datos sueltos, con una tabla o con un diagrama de barras}
\begin{ejercicios}[1]{7}
""" + items1(7, 12) + r"""\end{ejercicios}

\nivel{NIVEL 3 · AVANZADO}{Razona con la media, la mediana y el rango}
\begin{ejercicios}[1]{13}
""" + items1(13, 18) + r"""\end{ejercicios}

% Cuadro de soluciones finales, justo después del Nivel 3
% SOLO el resultado de cada ejercicio, sin desarrollo
\filbreak
\cuadroresumen[\footnotesize]
"""
for a, b in ((1, 6), (7, 12), (13, 18)):
    zona += "  {%\n" + "".join(f"    \\item {SOL[i][2]}\n" for i in range(a, b + 1)) + "  }\n"
zona += "\n% Sin saltos de página manuales: las soluciones paso a paso siguen justo después del cuadro resumen\n\\filbreak\n\\cabecerasoluciones\n\n"
zona += bloque("SOLUCIONES · NIVEL 1 · BÁSICO", "Ejercicios 1 al 6", 1, 6)
zona += bloque("SOLUCIONES · NIVEL 2 · INTERMEDIO", "Ejercicios 7 al 12", 7, 12)
zona += bloque("SOLUCIONES · NIVEL 3 · AVANZADO", "Ejercicios 13 al 18", 13, 18)
zona += "\\end{document}\n"

pre = open(PREAMBULO, encoding="utf-8").read()
pre = pre[:pre.index(r"\begin{document}")]
open(SALIDA, "w", encoding="utf-8", newline="\n").write(pre + zona)
print("escrita", SALIDA)
