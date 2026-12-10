"""Escribe la ficha aritmetica-14 (Propiedades de las potencias, 1º ESO). Ficha 2 de las 4 de potencias.

Los ejercicios están elegidos a mano; las soluciones las calcula y comprueba el motor de recetas/aritmetica_14.py.
Uso: python ficha_aritmetica_14.py <tex_con_preambulo> <salida.tex>
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.stdout.reconfigure(encoding="utf-8")
from recetas.aritmetica_14 import EJERCICIOS, G, M, P, solucion

PREAMBULO, SALIDA = sys.argv[1], sys.argv[2]

SOL = {i: solucion(*e) for i, e in EJERCICIOS.items()}
EJ = solucion("ejemplo", M(G(P(2, 3), 2), "·", P(2, 5), ":", P(2, 4)))[1]   # ejemplo resuelto


def bloque(titulo, desc, ini, fin_, ncol=3):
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
% Organización interna (no se imprime): Ficha Nº 94 · aritmetica-14

\datosficha
  {Aritmética y Números}
  {1º ESO}
  {Propiedades de las potencias}
  {Expresa como una sola potencia productos, cocientes y potencias de potencias, con paréntesis y corchetes, indicando la propiedad de cada paso, en 18 ejercicios con soluciones.}

\cabecera

\cuadrorepaso
  {%
    \item \textbf{Misma base:} al multiplicar se \textbf{suman} los exponentes y al dividir se \textbf{restan}: $2^3 \cdot 2^4 = 2^7$, $\ 5^6 : 5^2 = 5^4$.
    \item \textbf{Potencia de una potencia:} se \textbf{multiplican} los exponentes: $\left(3^2\right)^4 = 3^8$.
    \item \textbf{Mismo exponente:} se multiplican (o dividen) las bases: $2^3 \cdot 5^3 = 10^3$.
    \item \textbf{Orden:} primero lo de dentro (paréntesis, después corchetes) y luego de izquierda a derecha. $a^1 = a$ y $a^0 = 1$.
  }
  {%
    {\footnotesize\textbf{Las reglas}}\par\vspace{3pt}
    {\footnotesize$\begin{array}{l@{\quad}l}
      a^m \cdot a^n = a^{\color{mpnBlue}m+n} & {\color{mpnBlue}\text{se suman}} \\
      a^m : a^n = a^{\color{mpnGreen}m-n} & {\color{mpnGreen}\text{se restan}} \\
      \left(a^m\right)^n = a^{\color{mpnAmberText}m \cdot n} & {\color{mpnAmberText}\text{se multiplican}} \\
      a^n \cdot b^n = \left({\color{mpnRed}a \cdot b}\right)^n & {\color{mpnRed}\text{mismo exponente}} \\
      a^n : b^n = \left({\color{mpnRed}a : b}\right)^n & {\color{mpnRed}\text{mismo exponente}}
    \end{array}$}
  }
  {%
    $\left(2^3\right)^2 \cdot 2^5 : 2^4$: primero el paréntesis y luego de izquierda a derecha.\par\vspace{3pt}
    """ + EJ + r"""
  }
  {%
    \textbf{1. Multiplicar los exponentes en un producto:}\par
    $2^3 \cdot 2^4 = 2^7$, no $2^{12}$. Se multiplican solo en $\left(2^3\right)^4$.\par\vspace{4pt}
    \textbf{2. Multiplicar las bases con distinto exponente:}\par
    $2^3 \cdot 5^2$ no es $10^5$: no se puede juntar en una potencia.
  }

% Disposición: \begin{ejercicios}{n} = 2 columnas; [1]{n} = 1 columna; [3]{n} = 3 columnas
\nivel{NIVEL 1 · BÁSICO}{Expresa como una sola potencia · una propiedad}
\begin{ejercicios}[3]{1}
""" + items(1, 6) + r"""\end{ejercicios}

\nivel{NIVEL 2 · INTERMEDIO}{Expresa como una sola potencia · tres potencias o un paréntesis}
\begin{ejercicios}[3]{7}
""" + items(7, 12) + r"""\end{ejercicios}

\nivel{NIVEL 3 · AVANZADO}{Expresa como una sola potencia · paréntesis y corchetes}
\begin{ejercicios}{13}
""" + items(13, 18) + r"""\end{ejercicios}

% Cuadro de soluciones finales, justo después del Nivel 3
% SOLO el resultado de cada ejercicio, sin desarrollo
\cuadroresumen
"""
for a, b in ((1, 6), (7, 12), (13, 18)):
    zona += "  {%\n" + "".join(f"    \\item {SOL[i][2]}\n" for i in range(a, b + 1)) + "  }\n"
zona += "\n% Sin saltos de página manuales: las soluciones paso a paso siguen justo después del cuadro resumen\n\\cabecerasoluciones\n\n"
zona += bloque("SOLUCIONES · NIVEL 1 · BÁSICO", "Ejercicios 1 al 6", 1, 6, ncol=2)
zona += bloque("SOLUCIONES · NIVEL 2 · INTERMEDIO", "Ejercicios 7 al 12", 7, 12, ncol=2)
zona += bloque("SOLUCIONES · NIVEL 3 · AVANZADO", "Ejercicios 13 al 18", 13, 18, ncol=2)
zona += "\\end{document}\n"

pre = open(PREAMBULO, encoding="utf-8").read()
pre = pre[:pre.index(r"\begin{document}")]
assert "leftmargin=17pt" in pre
open(SALIDA, "w", encoding="utf-8", newline="\n").write(pre + zona)
print("escrita", SALIDA)
