"""Escribe la ficha aritmetica-16 (Potencias de base negativa y propiedades, 1º ESO). Ficha 4 de las 4 de potencias.

Los ejercicios están elegidos a mano; las soluciones las calculan recetas/aritmetica_16.py y el motor de aritmetica_14.
Uso: python ficha_aritmetica_16.py <tex_con_preambulo> <salida.tex>
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.stdout.reconfigure(encoding="utf-8")
from recetas.aritmetica_14 import M, P
from recetas.aritmetica_16 import EJERCICIOS, solucion

PREAMBULO, SALIDA = sys.argv[1], sys.argv[2]

SOL = {i: solucion(*e) for i, e in EJERCICIOS.items()}
EJ = solucion("calcula", (-3, 4))[1]   # ejemplo resuelto


def bloque(titulo, desc, ini, fin_, ncol=2):
    cuerpo = "".join(f"  \\item \\begin{{minipage}}[t]{{\\linewidth}}\\raggedright {SOL[i][1]}\\end{{minipage}}\n\\vspace{{2pt}}\n" for i in range(ini, fin_ + 1))
    return (f"\\nivel{{{titulo}}}{{{desc}}}\n"
            f"\\begin{{multicols}}{{{ncol}}}\\raggedcolumns\\raggedright\\widowpenalty=10000 \\clubpenalty=10000\n"
            f"\\begin{{soluciones}}{{{ini}}}\n" + cuerpo + "\\end{soluciones}\n\\end{multicols}\n\n")


def hueco(cm):
    """Puntos para escribir la respuesta en la ficha."""
    return f"\\makebox[{cm}cm]{{\\dotfill}}"


HUECOS = {**{i: f" $=$ {hueco(1.6)}" for i in range(1, 13)}, **{i: f" $=$ {hueco(2.2)}" for i in range(13, 19)}}
items = lambda a, b: "".join(f"  \\item {SOL[i][0]}{HUECOS[i]}\n" for i in range(a, b + 1))

zona = r"""\begin{document}

% =====================================================================
%  ZONA EDITABLE: rellenar solo lo marcado con [ ... ]
% =====================================================================
% Organización interna (no se imprime): Ficha Nº 96 · aritmetica-16

\datosficha
  {Aritmética y Números}
  {1º ESO}
  {Potencias de base negativa y propiedades}
  {Calcula potencias de base negativa con la regla de los signos, distingue $(-2)^4$ de $-2^4$ y aplica las propiedades con paréntesis y corchetes, en 18 ejercicios con soluciones.}

\cabecera

\cuadrorepaso
  {%
    \item \textbf{Base negativa:} va entre paréntesis y se multiplica con la regla de los signos: $(-2)^3 = (-2) \cdot (-2) \cdot (-2)$.
    \item \textbf{El signo del resultado:} exponente \textbf{par}, positivo; exponente \textbf{impar}, negativo.
    \item \textbf{Sin paréntesis:} en $-2^4$ el signo no está elevado: $-2^4 = -(2 \cdot 2 \cdot 2 \cdot 2) = -16$.
    \item \textbf{Propiedades:} las mismas que con base positiva. Al final se calcula el valor con su signo.
  }
  {%
    {\footnotesize\textbf{¿Qué signo sale?}}\par\vspace{3pt}
    {\footnotesize$\begin{array}{l@{\quad}l}
      (-a)^{\text{par}} & {\color{mpnGreen}+} \\
      (-a)^{\text{impar}} & {\color{mpnRed}-} \\
      -a^{n} & {\color{mpnRed}-} \text{ siempre}
    \end{array}$}\par\vspace{3pt}
    {\footnotesize $(-2)^4 = 16$, \ $-2^4 = -16$}
  }
  {%
    Calcula $(-3)^4$, multiplicando de izquierda a derecha con la regla de los signos:\par\vspace{3pt}
    """ + EJ + r"""
  }
  {%
    \textbf{1. Confundir $(-2)^4$ con $-2^4$:}\par
    $(-2)^4 = 16$, pero $-2^4 = -16$: sin paréntesis solo se eleva el $2$.\par\vspace{4pt}
    \textbf{2. Poner siempre signo menos:}\par
    $(-3)^2 = 9$ es positivo: menos por menos, más.
  }

% Disposición: \begin{ejercicios}{n} = 2 columnas; [1]{n} = 1 columna; [3]{n} = 3 columnas
\nivel{NIVEL 1 · BÁSICO}{Calcula · potencias de base negativa}
\begin{ejercicios}[3]{1}
""" + items(1, 6) + r"""\end{ejercicios}

\nivel{NIVEL 2 · INTERMEDIO}{Calcula · signo fuera del paréntesis o una propiedad}
\begin{ejercicios}[3]{7}
""" + items(7, 12) + r"""\end{ejercicios}

\nivel{NIVEL 3 · AVANZADO}{Calcula · paréntesis y corchetes con base negativa}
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
zona += bloque("SOLUCIONES · NIVEL 2 · INTERMEDIO", "Ejercicios 7 al 12", 7, 12, ncol=3)
zona += bloque("SOLUCIONES · NIVEL 3 · AVANZADO", "Ejercicios 13 al 18", 13, 18)
zona += "\\end{document}\n"

pre = open(PREAMBULO, encoding="utf-8").read()
pre = pre[:pre.index(r"\begin{document}")]
assert "leftmargin=17pt" in pre
open(SALIDA, "w", encoding="utf-8", newline="\n").write(pre + zona)
print("escrita", SALIDA)
