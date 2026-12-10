"""Escribe la ficha aritmetica-09 (Descomposición en factores primos, 1º ESO). Ficha 3 de las 6 de divisibilidad.

Los ejercicios están elegidos a mano; las soluciones las calcula y comprueba este script.
Uso: python ficha_aritmetica_09.py <tex_con_preambulo> <salida.tex>
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.stdout.reconfigure(encoding="utf-8")
from recetas.aritmetica_09 import EJERCICIOS, solucion

PREAMBULO, SALIDA = sys.argv[1], sys.argv[2]

# El preámbulo (de las fichas aritmetica-07 y -08) ya trae la macro \galera de las divisiones de cuaderno.

SOL = {i: solucion(*e) for i, e in EJERCICIOS.items()}


def bloque(titulo, desc, ini, fin_):
    cuerpo = "".join(f"  \\item \\begin{{minipage}}[t]{{\\linewidth}}\\raggedright {SOL[i][1]}\\end{{minipage}}\n\\vspace{{2pt}}\n" for i in range(ini, fin_ + 1))
    return (f"\\nivel{{{titulo}}}{{{desc}}}\n"
            f"\\begin{{multicols}}{{3}}\\raggedcolumns\\raggedright\\widowpenalty=10000 \\clubpenalty=10000\n"
            f"\\begin{{soluciones}}{{{ini}}}\n" + cuerpo + "\\end{soluciones}\n\\end{multicols}\n\n")


items = lambda a, b: "".join(f"  \\item {SOL[i][0]}\n" for i in range(a, b + 1))

zona = r"""\begin{document}

% =====================================================================
%  ZONA EDITABLE: rellenar solo lo marcado con [ ... ]
% =====================================================================
% Organización interna (no se imprime): Ficha Nº 89 · aritmetica-09

\datosficha
  {Aritmética y Números}
  {1º ESO}
  {Descomposición en factores primos}
  {Descompón números en factores primos con la división en columna, usando los criterios de divisibilidad, y escribe el resultado con potencias, en 18 ejercicios con soluciones.}

\cabecera

\cuadrorepaso
  {%
    \item \textbf{Factorizar:} escribir un número como producto de números primos. Cada número tiene una sola descomposición.
    \item \textbf{Dividir entre el menor primo:} se prueba con $2$, $3$, $5$, $7$\ldots{} usando los criterios, y se repite con el cociente.
    \item \textbf{En columna:} los cocientes van a la izquierda de la raya y los primos a la derecha. Se acaba al llegar a $1$.
    \item \textbf{Con potencias:} los primos repetidos se agrupan: $2 \cdot 2 \cdot 2 = 2^3$.
  }
  {%
    {\footnotesize\textbf{Factorizar 60}}\par\vspace{3pt}
    {\footnotesize $\begin{array}[t]{@{}r|l@{}}\multicolumn{1}{@{}r@{\hspace{4pt}}}{\scriptstyle\color{mpnMuted}\text{Cocientes}} & \multicolumn{1}{@{\hspace{4pt}}l@{}}{\scriptstyle\color{mpnMuted}\text{Factores primos}} \\[1pt] 60 & {\color{mpnBlue}2} \\ 30 & {\color{mpnBlue}2} \\ 15 & {\color{mpnGreen}3} \\ 5 & {\color{mpnAmberText}5} \\ 1 & \end{array}$}\par\vspace{4pt}
    {\scriptsize\color{mpnMuted} Descompuesto en factores primos:}\par
    {\footnotesize $60 = {\color{mpnBlue}2}^2 \cdot {\color{mpnGreen}3} \cdot {\color{mpnAmberText}5}$}
  }
  {%
    Descompón $84$:\par\vspace{2pt}
    \begin{minipage}[t]{0.42\linewidth}
    """ + __import__("recetas.aritmetica_09", fromlist=["columna"]).columna(84)[0] + r"""
    \end{minipage}%
    \begin{minipage}[t]{0.56\linewidth}
    \textbf{1.} $84$ es par: entre $2$. Y $42$ también.\par
    \textbf{2.} $21$: $2 + 1 = 3$, entre $3$.\par
    \textbf{3.} $7$ es primo: entre $7$ y llegamos a $1$.\par
    \textbf{4.} $84 = 2 \cdot 2 \cdot 3 \cdot 7 = \res{2^2 \cdot 3 \cdot 7}$.
    \end{minipage}
  }
  {%
    \textbf{1. Dividir entre números que no son primos:}\par
    entre $4$ o $6$ no: el $4$ se hace dividiendo dos veces entre $2$.\par\vspace{4pt}
    \textbf{2. Poner el 1 como factor:}\par
    el $1$ solo indica que hemos terminado: $84 = 2^2 \cdot 3 \cdot 7$, sin el $1$.
  }

% Disposición: \begin{ejercicios}{n} = 2 columnas; [1]{n} = 1 columna; [3]{n} = 3 columnas
\nivel{NIVEL 1 · BÁSICO}{Descompón en factores primos · números pequeños}
\begin{ejercicios}[3]{1}
""" + items(1, 6) + r"""\end{ejercicios}

\nivel{NIVEL 2 · INTERMEDIO}{Descompón en factores primos · números de dos y tres cifras}
\begin{ejercicios}[3]{7}
""" + items(7, 12) + r"""\end{ejercicios}

\nivel{NIVEL 3 · AVANZADO}{Descompón en factores primos · números más grandes, con los primos 7 y 11}
\begin{ejercicios}[3]{13}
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
# En 3 columnas el margen de 13pt dejaba los números de dos cifras (13., 14.) más a la izquierda que el resto
assert pre.count("leftmargin=13pt") == 1
pre = pre.replace("leftmargin=13pt", "leftmargin=17pt")
assert r"\newcommand{\galera}" in pre
open(SALIDA, "w", encoding="utf-8", newline="\n").write(pre + zona)
print("escrita", SALIDA)
