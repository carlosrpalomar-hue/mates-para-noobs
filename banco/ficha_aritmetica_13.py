"""Escribe la ficha aritmetica-13 (Potencias de base natural, 1º ESO). Ficha 1 de las 4 de potencias.

Los ejercicios están elegidos a mano; las soluciones las calcula y comprueba este script.
Uso: python ficha_aritmetica_13.py <tex_con_preambulo> <salida.tex>
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.stdout.reconfigure(encoding="utf-8")
from recetas.aritmetica_13 import EJERCICIOS, solucion

PREAMBULO, SALIDA = sys.argv[1], sys.argv[2]

SOL = {i: solucion(*e) for i, e in EJERCICIOS.items()}
EJ = solucion("calcula", (3, 4))[1]   # ejemplo resuelto


def bloque(titulo, desc, ini, fin_, ncol=3):
    cuerpo = "".join(f"  \\item \\begin{{minipage}}[t]{{\\linewidth}}\\raggedright {SOL[i][1]}\\end{{minipage}}\n\\vspace{{2pt}}\n" for i in range(ini, fin_ + 1))
    return (f"\\nivel{{{titulo}}}{{{desc}}}\n"
            f"\\begin{{multicols}}{{{ncol}}}\\raggedcolumns\\raggedright\\widowpenalty=10000 \\clubpenalty=10000\n"
            f"\\begin{{soluciones}}{{{ini}}}\n" + cuerpo + "\\end{soluciones}\n\\end{multicols}\n\n")


def hueco(cm):
    """Puntos para escribir la respuesta en la ficha."""
    return f"\\makebox[{cm}cm]{{\\dotfill}}"


# En esta ficha se calcula directamente: cada ejercicio lleva «=» y puntos para la respuesta.
# Nivel 1: potencia y resultado; nivel 2: resultado; nivel 3: la descomposición o el número (hueco largo).
HUECOS = {**{i: f" $=$ {hueco(0.9)} $=$ {hueco(1.1)}" for i in range(1, 7)},
          **{i: f" $=$ {hueco(2.6)}" for i in range(7, 13)},
          **{i: f" $=$ {hueco(4.2)}" for i in range(13, 19)}}

items = lambda a, b: "".join(f"  \\item {SOL[i][0]}{HUECOS[i]}\n" for i in range(a, b + 1))

zona = r"""\begin{document}

% =====================================================================
%  ZONA EDITABLE: rellenar solo lo marcado con [ ... ]
% =====================================================================
% Organización interna (no se imprime): Ficha Nº 93 · aritmetica-13

\datosficha
  {Aritmética y Números}
  {1º ESO}
  {Potencias de base natural}
  {Escribe productos como potencias, calcula potencias multiplicando paso a paso y descompón números con potencias de 10, en 18 ejercicios con soluciones.}

\cabecera

\cuadrorepaso
  {%
    \item \textbf{Potencia:} una multiplicación de factores iguales. $2^5 = 2 \cdot 2 \cdot 2 \cdot 2 \cdot 2$.
    \item \textbf{Base y exponente:} la \textbf{base} es el número que se multiplica; el \textbf{exponente}, las veces que aparece.
    \item \textbf{Cuadrado y cubo:} $5^2$ se lee «cinco al cuadrado» y $5^3$, «cinco al cubo». $1^n = 1$ siempre.
    \item \textbf{Potencias de 10:} un $1$ seguido de tantos ceros como dice el exponente: $10^4 = 10{.}000$.
  }
  {%
    {\footnotesize\textbf{Partes de una potencia}}\par\vspace{3pt}
    {\Large ${\color{mpnBlue}2}^{\color{mpnGreen}5}$}\par\vspace{2pt}
    {\scriptsize {\color{mpnBlue}base}: el número que se multiplica}\par
    {\scriptsize {\color{mpnGreen}exponente}: las veces que aparece}\par\vspace{3pt}
    {\footnotesize $2^5 = 2 \cdot 2 \cdot 2 \cdot 2 \cdot 2 = 32$}
  }
  {%
    Calcula $3^4$:\par\vspace{2pt}
    \textbf{1.} Se escribe como producto: la base $3$, $4$ veces.\par
    \textbf{2.} Se multiplica de izquierda a derecha, un paso en cada línea:\par\vspace{2pt}
    """ + EJ + r"""
  }
  {%
    \textbf{1. Multiplicar base por exponente:}\par
    $2^3$ no es $2 \cdot 3 = 6$, sino $2 \cdot 2 \cdot 2 = 8$.\par\vspace{4pt}
    \textbf{2. Confundir base y exponente:}\par
    $3^2 = 3 \cdot 3 = 9$, pero $2^3 = 2 \cdot 2 \cdot 2 = 8$.
  }

% Disposición: \begin{ejercicios}{n} = 2 columnas; [1]{n} = 1 columna; [3]{n} = 3 columnas
\nivel{NIVEL 1 · BÁSICO}{Escribe como potencia y calcula}
\begin{ejercicios}[3]{1}
""" + items(1, 6) + r"""\end{ejercicios}

\nivel{NIVEL 2 · INTERMEDIO}{Calcula la potencia}
\begin{ejercicios}[3]{7}
""" + items(7, 12) + r"""\end{ejercicios}

\nivel{NIVEL 3 · AVANZADO}{Descompón con potencias de 10 · o escribe el número}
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
zona += bloque("SOLUCIONES · NIVEL 3 · AVANZADO", "Ejercicios 13 al 18", 13, 18, ncol=2)
zona += "\\end{document}\n"

pre = open(PREAMBULO, encoding="utf-8").read()
pre = pre[:pre.index(r"\begin{document}")]
assert "leftmargin=17pt" in pre
open(SALIDA, "w", encoding="utf-8", newline="\n").write(pre + zona)
print("escrita", SALIDA)
