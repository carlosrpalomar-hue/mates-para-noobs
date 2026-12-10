"""Escribe la ficha aritmetica-08 (Criterios de divisibilidad y números primos, 1º ESO). Ficha 2 de las 6 de divisibilidad.

Los ejercicios están elegidos a mano; las soluciones las calcula y comprueba este script.
Uso: python ficha_aritmetica_08.py <tex_con_preambulo> <salida.tex>
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.stdout.reconfigure(encoding="utf-8")
from recetas.aritmetica_08 import EJERCICIOS, solucion

PREAMBULO, SALIDA = sys.argv[1], sys.argv[2]

# El preámbulo (de la ficha aritmetica-07) ya trae la macro \galera de las divisiones de cuaderno.

SOL = {i: solucion(*e) for i, e in EJERCICIOS.items()}


def bloque(titulo, desc, ini, fin_):
    cuerpo = "".join(f"  \\item \\begin{{minipage}}[t]{{\\linewidth}}\\raggedright {SOL[i][1]}\\end{{minipage}}\n\\vspace{{2pt}}\n" for i in range(ini, fin_ + 1))
    return (f"\\nivel{{{titulo}}}{{{desc}}}\n"
            f"\\begin{{multicols}}{{2}}\\raggedcolumns\\raggedright\\widowpenalty=10000 \\clubpenalty=10000\n"
            f"\\begin{{soluciones}}{{{ini}}}\n" + cuerpo + "\\end{soluciones}\n\\end{multicols}\n\n")


items = lambda a, b: "".join(f"  \\item {SOL[i][0]}\n" for i in range(a, b + 1))

zona = r"""\begin{document}

% =====================================================================
%  ZONA EDITABLE: rellenar solo lo marcado con [ ... ]
% =====================================================================
% Organización interna (no se imprime): Ficha Nº 88 · aritmetica-08

\datosficha
  {Aritmética y Números}
  {1º ESO}
  {Criterios de divisibilidad y números primos}
  {Usa los criterios de divisibilidad del 2, 3, 5, 10 y 11 sin hacer la división y averigua si un número es primo o compuesto, en 18 ejercicios con soluciones.}

\cabecera

\cuadrorepaso
  {%
    \item \textbf{Entre 2, 5 y 10:} se mira la última cifra. Entre $2$ si acaba en $0, 2, 4, 6$ u $8$; entre $5$ si acaba en $0$ o $5$; entre $10$ si acaba en $0$.
    \item \textbf{Entre 3:} si la suma de sus cifras es múltiplo de $3$.
    \item \textbf{Entre 11:} se suman por separado las cifras de lugar impar y las de lugar par (contando desde la derecha). Si la resta da $0$ o un múltiplo de $11$, es divisible.
    \item \textbf{Primo y compuesto:} un número es primo si solo tiene dos divisores, el $1$ y él mismo. Si tiene más, es compuesto. El $1$ no es ni primo ni compuesto.
  }
  {%
    {\footnotesize\textbf{Primos menores que 100}}\par\vspace{3pt}
    {\footnotesize $2, 3, 5, 7, 11, 13, 17, 19, 23,$}\par
    {\footnotesize $29, 31, 37, 41, 43, 47, 53, 59,$}\par
    {\footnotesize $61, 67, 71, 73, 79, 83, 89, 97$}\par\vspace{4pt}
    {\footnotesize Se obtienen con la \textbf{criba de Eratóstenes}:}\par
    {\footnotesize se tachan los múltiplos de $2, 3, 5$ y $7$.}
  }
  {%
    ¿Es $143$ primo?\par\vspace{2pt}
    \textbf{1.} No es divisible entre $2$ (acaba en $3$), ni entre $3$ ($1 + 4 + 3 = 8$), ni entre $5$.\par
    \textbf{2.} El $7$ no tiene criterio fácil, así que dividimos: \ $\galera{143}{7}{20}{{\color{mpnRed}3}}$ \ resto ${\color{mpnRed}3}$, no.\par\vspace{2pt}
    \textbf{3.} Entre $11$, con su criterio: ${\color{mpnBlue}1}{\color{mpnGreen}4}{\color{mpnBlue}3}$: ${\color{mpnBlue}1} + {\color{mpnBlue}3} = 4$ y ${\color{mpnGreen}4}$; $4 - 4 = 0$. Sí lo es: $143 = 11 \cdot 13$. Es \textbf{compuesto}.\par
    Si ningún primo lo divide y llegamos a uno cuyo cociente ya no supera al divisor, el número es primo.
  }
  {%
    \textbf{1. Creer que el 1 es primo:}\par
    el $1$ tiene un solo divisor, así que no es primo. El primer primo es el $2$, el único par.\par\vspace{4pt}
    \textbf{2. Mirar la última cifra para el 3:}\par
    $13$ acaba en $3$ pero no es múltiplo de $3$: hay que sumar las cifras, $1 + 3 = 4$.
  }

% Disposición: \begin{ejercicios}{n} = 2 columnas; [1]{n} = 1 columna; [3]{n} = 3 columnas
\nivel{NIVEL 1 · BÁSICO}{Responde sin dividir · usa el criterio del 2, 3, 5 o 10}
\begin{ejercicios}{1}
""" + items(1, 6) + r"""\end{ejercicios}

\nivel{NIVEL 2 · INTERMEDIO}{Responde · varios criterios a la vez, el del 11 y primos o compuestos}
\begin{ejercicios}{7}
""" + items(7, 12) + r"""\end{ejercicios}

\nivel{NIVEL 3 · AVANZADO}{Responde · cifras que faltan, primos entre dos números y el menor divisible}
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
assert r"\newcommand{\galera}" in pre
open(SALIDA, "w", encoding="utf-8", newline="\n").write(pre + zona)
print("escrita", SALIDA)
