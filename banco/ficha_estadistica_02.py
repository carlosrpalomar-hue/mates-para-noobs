"""Escribe la ficha estadistica-02 (Estadística: tablas de frecuencias y parámetros, 2º ESO).

Tema nuevo, sin vídeo. Parte de la de 1º (estadistica-01) y añade la frecuencia acumulada, los datos agrupados,
el histograma y el diagrama de sectores. Las soluciones las hace recetas/estadistica_02.py.
Uso: python ficha_estadistica_02.py <tex_con_preambulo> <salida.tex>
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.stdout.reconfigure(encoding="utf-8")
from recetas.estadistica_02 import EJERCICIOS, solucion, tabla_tex

PREAMBULO, SALIDA = sys.argv[1], sys.argv[2]

SOL = {i: solucion(e) for i, e in EJERCICIOS.items()}
EJ_ENUN, EJ_SOL, _ = solucion(("mediana_F", ("Número de mascotas de 15 familias", r"\text{Mascotas}"),
                               (0, 1, 2, 3), (4, 5, 4, 2)))


def bloque(titulo, desc, ini, fin_, cols=2):
    cuerpo = "".join(f"  \\item \\begin{{minipage}}[t]{{\\linewidth}}\\raggedright {SOL[i][1]}\\end{{minipage}}\n\\vspace{{4pt}}\n"
                     for i in range(ini, fin_ + 1))
    return (f"\\needspace{{15\\baselineskip}}\n\\nivel{{{titulo}}}{{{desc}}}\n"
            f"\\begin{{multicols}}{{{cols}}}\\raggedcolumns\\raggedright\\widowpenalty=10000 \\clubpenalty=10000\n"
            f"\\begin{{soluciones}}{{{ini}}}\n" + cuerpo + "\\end{soluciones}\n\\end{multicols}\n\n")


items = lambda a, b: "".join(f"  \\item {SOL[i][0]}\n" for i in range(a, b + 1))
# En una columna, \filbreak antes de cada ejercicio (si no, LaTeX salta de página antes del título del nivel)
items1 = lambda a, b: "".join(f"  {'' if i == a else chr(92) + 'filbreak '}\\item {SOL[i][0]}\n" for i in range(a, b + 1))

A = lambda t: rf"{{\color{{mpnBlue}}{t}}}"
VISTAZO = (r"{\footnotesize\textbf{Frecuencia acumulada $F$}}\par\vspace{2pt}"
           + tabla_tex(["x", "f", "F"],
                       [["1", "3", "3"], ["2", "4", r"3 + 4 = 7"], [A("3"), "5", A(r"7 + 5 = 12")], ["4", "2", "14"]],
                       tam=r"\scriptsize")
           + r"\par\vspace{1pt}{\scriptsize $N = 14$: los del centro son el 7.\textsuperscript{o} y el 8.\textsuperscript{o}"
             r"\par el 7.\textsuperscript{o} es 2 y el 8.\textsuperscript{o} ya es 3 $\Rightarrow$ Me $= 2{,}5$}"
           + r"\par\vspace{5pt}{\footnotesize\textbf{Datos agrupados}}\par\vspace{2pt}"
           + r"{\footnotesize $[40,\,50) \;\to\; x_i = \tfrac{40 + 50}{2} = " + A("45") + r"$\par\vspace{1pt}"
             r"\scriptsize la marca de clase hace de dato en $x_i \cdot f$}")

zona = r"""\begin{document}

% =====================================================================
%  ZONA EDITABLE: rellenar solo lo marcado con [ ... ]
% =====================================================================
% Organización interna (no se imprime): Ficha Nº 131 · estadistica-02

\datosficha
  {Estadística y Probabilidad}
  {2º ESO}
  {Estadística: tablas de frecuencias y parámetros}
  {Usa la frecuencia acumulada, los datos agrupados, el histograma y el diagrama de sectores para calcular la media, la mediana y la moda, en 18 ejercicios con soluciones.}

\cabecera

\cuadrorepaso
  {%
    \item \textbf{Parámetros:} media $\bar{x}$ (suma entre $N$), mediana Me (el del centro, ordenados), moda Mo (el más repetido) y rango (mayor menos menor).
    \item \textbf{Frecuencia acumulada $F$:} cuántos datos hay hasta ese valor. Se suma la $f$ de la fila a la $F$ de la fila de arriba; la última es $N$.
    \item \textbf{Mediana con $F$:} busca qué puesto es el del centro y baja por la columna $F$ hasta la primera que llegue a ese puesto.
    \item \textbf{Datos agrupados:} cada intervalo se representa por su marca de clase $x_i$, el punto medio. Se dibujan en un histograma (barras pegadas).
  }
  {%
    """ + VISTAZO + r"""
  }
  {%
    """ + EJ_ENUN + r"""\par\vspace{3pt}
    """ + EJ_SOL + r"""
  }
  {%
    \textbf{1. Dar la $F$ como mediana:} la mediana es un dato, el valor $x$ de esa fila, no la $F$ que lo localiza.\par\vspace{6pt}
    \textbf{2. Usar un extremo del intervalo:} en $[40,\,50)$ el dato que se usa para la media no es $40$ ni $50$, sino la marca de clase $45$.
  }

% Disposición: \begin{ejercicios}{n} = 2 columnas; [1]{n} = 1 columna; [3]{n} = 3 columnas
\nivel{NIVEL 1 · BÁSICO}{Calcula la media, la mediana, la moda y el rango}
\begin{ejercicios}[3]{1}
""" + items(1, 6) + r"""\end{ejercicios}

\nivel{NIVEL 2 · INTERMEDIO}{Frecuencia acumulada, diagrama de barras, datos agrupados e histograma}
\begin{ejercicios}[1]{7}
""" + items1(7, 12) + r"""\end{ejercicios}

\nivel{NIVEL 3 · AVANZADO}{Razona con los sectores, la media y las frecuencias desconocidas}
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
zona += bloque("SOLUCIONES · NIVEL 1 · BÁSICO", "Ejercicios 1 al 6", 1, 6, 3)
zona += bloque("SOLUCIONES · NIVEL 2 · INTERMEDIO", "Ejercicios 7 al 12", 7, 12)
zona += bloque("SOLUCIONES · NIVEL 3 · AVANZADO", "Ejercicios 13 al 18", 13, 18)
zona += "\\end{document}\n"

pre = open(PREAMBULO, encoding="utf-8").read()
pre = pre[:pre.index(r"\begin{document}")]
open(SALIDA, "w", encoding="utf-8", newline="\n").write(pre + zona)
print("escrita", SALIDA)
