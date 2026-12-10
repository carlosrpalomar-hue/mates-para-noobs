"""Escribe la ficha aritmetica-21 (Calcular porcentajes, 1º ESO). Ficha 1 de las 2 de porcentajes.

Los ejercicios están elegidos a mano; las soluciones las calcula recetas/aritmetica_21.py.
Se responde en la ficha: con huecos.
Uso: python ficha_aritmetica_21.py <tex_con_preambulo> <salida.tex>
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.stdout.reconfigure(encoding="utf-8")
from recetas.aritmetica_17 import hueco
from recetas.aritmetica_21 import EJERCICIOS, solucion

PREAMBULO, SALIDA = sys.argv[1], sys.argv[2]

SOL = {i: solucion(*e) for i, e in EJERCICIOS.items()}
EJ = solucion("cantidad", 30, 70)[1]
EJ2 = solucion("cabeza", 20, 70)[1]


def bloque(titulo, desc, ini, fin_, ncol=2):
    cuerpo = "".join(f"  \\item \\begin{{minipage}}[t]{{\\linewidth}}\\raggedright {SOL[i][1]}\\end{{minipage}}\n\\vspace{{2pt}}\n" for i in range(ini, fin_ + 1))
    return (f"\\nivel{{{titulo}}}{{{desc}}}\n"
            f"\\begin{{multicols}}{{{ncol}}}\\raggedcolumns\\raggedright\\widowpenalty=10000 \\clubpenalty=10000\n"
            f"\\begin{{soluciones}}{{{ini}}}\n" + cuerpo + "\\end{soluciones}\n\\end{multicols}\n\n")


HUECOS = {i: f" $=$ {hueco(1.3)}" for i in range(1, 7)}


def enun(i):
    e = SOL[i][0]
    if i <= 6:
        return e + HUECOS[i]
    return e.replace(r"\ldots\ldots", f"$ {hueco(1.3)} $").replace("$$ ", "")


items = lambda a, b: "".join(f"  \\item {enun(i)}\n" for i in range(a, b + 1))

zona = r"""\begin{document}

% =====================================================================
%  ZONA EDITABLE: rellenar solo lo marcado con [ ... ]
% =====================================================================
% Organización interna (no se imprime): Ficha Nº 101 · aritmetica-21

\datosficha
  {Aritmética y Números}
  {1º ESO}
  {Calcular porcentajes}
  {Calcula el porcentaje de una cantidad y, al revés, la cantidad o el porcentaje que faltan, en 18 ejercicios con soluciones.}

\cabecera

% Colores del repaso: porcentaje azul, cantidad verde, resultado rojo
\newcommand{\cP}[1]{{\color{mpnBlue}#1}}\newcommand{\cC}[1]{{\color{mpnGreen}#1}}\newcommand{\cR}[1]{{\color{mpnRed}#1}}
\cuadrorepaso
  {%
    \item \textbf{Qué es un porcentaje:} el $25\%$ es $25$ \textbf{de cada 100}: $25\% = \dfrac{25}{100} = 0{,}25$.
    \item \textbf{El porcentaje de una cantidad:}\par
    $\cR{\text{resultado}} = \dfrac{\cP{\text{porcentaje}} \cdot \cC{\text{cantidad}}}{100}$\par
    $\cP{30\%}$ de $\cC{70} = \dfrac{\cP{30} \cdot \cC{70}}{100} = \cR{21}$
    \item \textbf{Si falta la cantidad:}\par
    $\cC{\text{cantidad}} = \dfrac{\cR{\text{resultado}} \cdot 100}{\cP{\text{porcentaje}}}$\par
    $\cP{30\%}$ de $\ldots = \cR{21} \to \dfrac{\cR{21} \cdot 100}{\cP{30}} = \cC{70}$
    \item \textbf{Si falta el porcentaje:}\par
    $\cP{\text{porcentaje}} = \dfrac{\cR{\text{resultado}} \cdot 100}{\cC{\text{cantidad}}}$\par
    $\ldots\%$ de $\cC{70} = \cR{21} \to \dfrac{\cR{21} \cdot 100}{\cC{70}} = \cP{30\%}$
  }
  {%
    {\footnotesize\textbf{Porcentajes fáciles}}\par\vspace{3pt}
    {\footnotesize$\begin{array}{@{}l@{\quad}l@{}}
      100\% & \text{todo} \\
      50\% & \text{la mitad } ({:}\,2) \\
      25\% & \text{la cuarta parte } ({:}\,4) \\
      75\% & \text{tres cuartos} \\
      10\% & {:}\,10 \\
      1\% & {:}\,100
    \end{array}$}
  }
  {%
    Calcula el $30\%$ de $70$:\par\vspace{3pt}
    """ + EJ + r"""\par\vspace{3pt}
    De cabeza también sale: el $10\%$ de $70$ es $7$, y el $30\%$ es $7 \cdot 3 = 21$.
  }
  {%
    \textbf{1. Dividir entre lo que no toca:}\par
    {\raggedright si $\ldots\%$ de $40 = 10$, se divide entre la cantidad: $\dfrac{10 \cdot 100}{40} = 25\%$.\par}\par\vspace{4pt}
    \textbf{2. Dividir entre el porcentaje:}\par
    el $20\%$ de $60$ no es $60 : 20 = 3$; es $\dfrac{20 \cdot 60}{100} = 12$.
  }

% Disposición: \begin{ejercicios}{n} = 2 columnas; [1]{n} = 1 columna; [3]{n} = 3 columnas
\nivel{NIVEL 1 · BÁSICO}{Calcula el porcentaje de cada cantidad}
\begin{ejercicios}[3]{1}
""" + items(1, 6) + r"""\end{ejercicios}

\nivel{NIVEL 2 · INTERMEDIO}{Calcula la cantidad que falta}
\begin{ejercicios}[3]{7}
""" + items(7, 12) + r"""\end{ejercicios}

\nivel{NIVEL 3 · AVANZADO}{Calcula el porcentaje que falta}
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
assert "leftmargin=17pt" in pre
open(SALIDA, "w", encoding="utf-8", newline="\n").write(pre + zona)
print("escrita", SALIDA)
