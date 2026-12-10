"""Escribe la ficha aritmetica-18 (Regla de tres directa, 1º ESO). Ficha 2 de las 3 de proporcionalidad.

Los problemas están elegidos a mano; las soluciones las calcula recetas/aritmetica_18.py.
Los problemas se resuelven en el cuaderno: sin huecos.
Uso: python ficha_aritmetica_18.py <tex_con_preambulo> <salida.tex>
"""
import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.stdout.reconfigure(encoding="utf-8")
from recetas.aritmetica_18 import EJERCICIOS, solucion

PREAMBULO, SALIDA = sys.argv[1], sys.argv[2]

SOL = {i: solucion(*e) for i, e in EJERCICIOS.items()}
EJ_ENUN, EJ_SOL, _ = solucion("cuadernos", 4, 10, 7)


def bloque(titulo, desc, ini, fin_, ncol=2):
    cuerpo = "".join(f"  \\item \\begin{{minipage}}[t]{{\\linewidth}}\\raggedright {SOL[i][1]}\\end{{minipage}}\n\\vspace{{3pt}}\n" for i in range(ini, fin_ + 1))
    return (f"\\nivel{{{titulo}}}{{{desc}}}\n"
            f"\\begin{{multicols}}{{{ncol}}}\\raggedcolumns\\raggedright\\widowpenalty=10000 \\clubpenalty=10000\n"
            f"\\begin{{soluciones}}{{{ini}}}\n" + cuerpo + "\\end{soluciones}\n\\end{multicols}\n\n")


items = lambda a, b: "".join(f"  \\item {SOL[i][0]}\n" for i in range(a, b + 1))

zona = r"""\begin{document}

% =====================================================================
%  ZONA EDITABLE: rellenar solo lo marcado con [ ... ]
% =====================================================================
% Organización interna (no se imprime): Ficha Nº 98 · aritmetica-18

\datosficha
  {Aritmética y Números}
  {1º ESO}
  {Regla de tres directa}
  {Plantea con el esquema de la regla de tres problemas de proporcionalidad directa (compras, recetas, velocidad, grifos, escalas) y resuélvelos, en 18 ejercicios con soluciones.}

\cabecera

\cuadrorepaso
  {%
    \item \textbf{Cuándo se usa:} con magnitudes directamente proporcionales: \textbf{más} de una, \textbf{más} de la otra (y menos, menos).
    \item \textbf{El esquema:} cada magnitud en su columna, con la misma unidad; la $x$ va donde está lo que se pregunta.
    \item \textbf{El cálculo:} se multiplican los dos números en \textbf{diagonal} (en cruz) y se divide entre el que queda.
    \item \textbf{Comprueba:} ¿tiene sentido? Si compras más, pagas más; si recorres más, tardas más.
  }
  {%
    {\footnotesize\textbf{El esquema}}\par\vspace{3pt}
    {\footnotesize$\begin{array}{@{}r@{\ \ \longrightarrow\ \ }l@{}}
      {\color{mpnGreen}a} & {\color{mpnBlue}b} \\
      {\color{mpnBlue}c} & x
    \end{array}$}\par\vspace{4pt}
    {\footnotesize$x = \dfrac{{\color{mpnBlue}c} \cdot {\color{mpnBlue}b}}{{\color{mpnGreen}a}}$}\par\vspace{2pt}
    {\scriptsize en cruz y se divide}
  }
  {%
    """ + EJ_ENUN + r"""\par\vspace{3pt}
    """ + EJ_SOL + r"""
  }
  {%
    \textbf{1. Multiplicar los que no están en cruz:}\par
    $x = 4 \cdot 10 : 7$ está mal; es $x = 7 \cdot 10 : 4$.\par\vspace{4pt}
    \textbf{2. Mezclar unidades:}\par
    horas con minutos o cm con m: antes de empezar, pásalo todo a la misma unidad.
  }

% Disposición: \begin{ejercicios}{n} = 2 columnas; [1]{n} = 1 columna; [3]{n} = 3 columnas
\nivel{NIVEL 1 · BÁSICO}{Resuelve con una regla de tres · compras y recetas}
\begin{ejercicios}[1]{1}
""" + items(1, 6) + r"""\end{ejercicios}

\nivel{NIVEL 2 · INTERMEDIO}{Resuelve con una regla de tres · velocidad, gasolina, fotocopias y grifos}
\begin{ejercicios}[1]{7}
""" + items(7, 12) + r"""\end{ejercicios}

\nivel{NIVEL 3 · AVANZADO}{Resuelve · escalas, cambio de unidades y un paso más}
\begin{ejercicios}[1]{13}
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
assert "leftmargin=17pt" in pre
open(SALIDA, "w", encoding="utf-8", newline="\n").write(pre + zona)
print("escrita", SALIDA)
