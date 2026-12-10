"""Escribe la ficha aritmetica-07 (Múltiplos y divisores, 1º ESO). Ficha 1 de las 6 de divisibilidad.

Los ejercicios están elegidos a mano; las soluciones las calcula y comprueba este script.
Uso: python ficha_aritmetica_07.py <tex_con_preambulo> <salida.tex>
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.stdout.reconfigure(encoding="utf-8")
from recetas.aritmetica_07 import EJERCICIOS, solucion

PREAMBULO, SALIDA = sys.argv[1], sys.argv[2]

# División como en el cuaderno: dividendo | divisor arriba, resto debajo del dividendo y cociente debajo del divisor
GALERA = (r"\newcommand{\galera}[4]{{\setlength{\arraycolsep}{2.5pt}\renewcommand{\arraystretch}{1.05}"
          r"\begin{array}[t]{@{}r|l@{}}#1 & #2\\ \cline{2-2} #4 & #3\end{array}}}" "\n\n")

SOL = {i: solucion(*e) for i, e in EJERCICIOS.items()}


def bloque(titulo, desc, ini, fin_):
    cuerpo = "".join(f"  \\item \\begin{{minipage}}[t]{{\\linewidth}}{SOL[i][1]}\\end{{minipage}}\n\\vspace{{2pt}}\n" for i in range(ini, fin_ + 1))
    return (f"\\nivel{{{titulo}}}{{{desc}}}\n"
            f"\\begin{{multicols}}{{2}}\\raggedcolumns\\raggedright\\widowpenalty=10000 \\clubpenalty=10000\n"
            f"\\begin{{soluciones}}{{{ini}}}\n" + cuerpo + "\\end{soluciones}\n\\end{multicols}\n\n")


items = lambda a, b: "".join(f"  \\item {SOL[i][0]}\n" for i in range(a, b + 1))

zona = r"""\begin{document}

% =====================================================================
%  ZONA EDITABLE: rellenar solo lo marcado con [ ... ]
% =====================================================================
% Organización interna (no se imprime): Ficha Nº 87 · aritmetica-07

\datosficha
  {Aritmética y Números}
  {1º ESO}
  {Múltiplos y divisores}
  {Calcula múltiplos de un número, halla todos sus divisores con divisiones por parejas y comprueba si un número es múltiplo o divisor de otro, en 18 ejercicios con soluciones.}

\cabecera

\cuadrorepaso
  {%
    \item \textbf{Múltiplos:} se obtienen multiplicando el número por $1, 2, 3, \ldots$ Son su tabla de multiplicar, hay infinitos y se escriben con un punto encima: $\dot{5}$.
    \item \textbf{Divisores:} un número es divisor de otro si al dividir el segundo entre él la división es exacta (resto $0$). Hay un número limitado.
    \item \textbf{Las dos cosas a la vez:} si $42$ entre $7$ da resto $0$, entonces $42$ es múltiplo de $7$ y $7$ es divisor de $42$.
    \item \textbf{Todos los divisores, por parejas:} se divide entre $1, 2, 3, \ldots$ Cada división exacta da dos divisores. Se para cuando el cociente ya no es mayor que el divisor.
  }
  {%
    {\footnotesize\textbf{Múltiplo y divisor}}\par\vspace{3pt}
    {\footnotesize $\galera{42}{7}{6}{{\color{mpnGreen}0}}$}\par\vspace{3pt}
    {\footnotesize ${\color{mpnBlue}42}$ es múltiplo de ${\color{mpnGreen}7}$}\par
    {\footnotesize ${\color{mpnGreen}7}$ es divisor de ${\color{mpnBlue}42}$}\par\vspace{4pt}
    {\footnotesize $\dot{5} = \{5, 10, 15, \ldots\}$ \ infinitos}\par
    {\footnotesize $\mathrm{Div}(12) = \{1, 2, 3, 4, 6, 12\}$}
  }
  {%
    Todos los divisores de $18$:\par\vspace{2pt}
    \textbf{1.} Dividimos $18$ entre $1, 2, 3, \ldots$\par\vspace{2pt}
    {\centering $\galera{18}{1}{{\color{mpnBlue}18}}{{\color{mpnGreen}0}}\qquad\galera{18}{2}{{\color{mpnBlue}9}}{{\color{mpnGreen}0}}\qquad\galera{18}{3}{{\color{mpnBlue}6}}{{\color{mpnGreen}0}}\qquad\galera{18}{{\color{mpnAmberText}4}}{{\color{mpnAmberText}4}}{{\color{mpnRed}2}}$\par}\vspace{2pt}
    \textbf{2.} Cada resto ${\color{mpnGreen}0}$ da una pareja: $1 \cdot 18$, $2 \cdot 9$, $3 \cdot 6$.\par
    \textbf{3.} En la última, el cociente (${\color{mpnAmberText}4}$) ya no es mayor que el divisor (${\color{mpnAmberText}4}$): paramos.\par
    \textbf{4.} $\mathrm{Div}(18) = \res{\{1, 2, 3, 6, 9, 18\}}$.
  }
  {%
    \textbf{1. Olvidar el 1 y el propio número:}\par
    todo número es divisor de sí mismo y tiene al $1$ como divisor: $\mathrm{Div}(7) = \{1, 7\}$.\par\vspace{4pt}
    \textbf{2. Confundir múltiplo y divisor:}\par
    $12$ es múltiplo de $3$ y $3$ es divisor de $12$, no al revés: $3$ no es múltiplo de $12$.
  }

% Disposición: \begin{ejercicios}{n} = 2 columnas; [1]{n} = 1 columna; [3]{n} = 3 columnas
\nivel{NIVEL 1 · BÁSICO}{Escribe o responde · primeros múltiplos y comprobar con una división}
\begin{ejercicios}{1}
""" + items(1, 6) + r"""\end{ejercicios}

\nivel{NIVEL 2 · INTERMEDIO}{Escribe · todos los divisores, $\mathrm{Div}(n)$, y los múltiplos, $\dot{n}$, entre dos números}
\begin{ejercicios}{7}
""" + items(7, 12) + r"""\end{ejercicios}

\nivel{NIVEL 3 · AVANZADO}{Escribe o responde · divisores, múltiplos cercanos y números que cumplen las dos cosas}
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
zona += bloque("SOLUCIONES · NIVEL 3 · AVANZADO", "Ejercicios 13 al 18", 13, 18)
zona += "\\end{document}\n"

pre = open(PREAMBULO, encoding="utf-8").read()
pre = pre[:pre.index(r"\begin{document}")] + GALERA
open(SALIDA, "w", encoding="utf-8", newline="\n").write(pre + zona)
print("escrita", SALIDA)
