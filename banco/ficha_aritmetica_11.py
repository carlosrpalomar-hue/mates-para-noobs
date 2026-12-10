"""Escribe la ficha aritmetica-11 (Máximo común divisor, 1º ESO). Ficha 5 de las 6 de divisibilidad.

Los ejercicios están elegidos a mano; las soluciones las calcula y comprueba este script.
Uso: python ficha_aritmetica_11.py <tex_con_preambulo> <salida.tex>
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.stdout.reconfigure(encoding="utf-8")
from recetas.aritmetica_11 import EJERCICIOS, partes, solucion
SOL_EJ = partes((24, 36))   # ejemplo resuelto del repaso

PREAMBULO, SALIDA = sys.argv[1], sys.argv[2]

# El preámbulo (de las fichas aritmetica-07 y -08) ya trae la macro \galera de las divisiones de cuaderno.

SOL = {i: solucion(*e) for i, e in EJERCICIOS.items()}


def bloque(titulo, desc, ini, fin_, ncol=3):
    cuerpo = "".join(f"  \\item \\begin{{minipage}}[t]{{\\linewidth}}\\raggedright {SOL[i][1]}\\end{{minipage}}\n\\vspace{{2pt}}\n" for i in range(ini, fin_ + 1))
    return (f"\\nivel{{{titulo}}}{{{desc}}}\n"
            f"\\begin{{multicols}}{{{ncol}}}\\raggedcolumns\\raggedright\\widowpenalty=10000 \\clubpenalty=10000\n"
            f"\\begin{{soluciones}}{{{ini}}}\n" + cuerpo + "\\end{soluciones}\n\\end{multicols}\n\n")


items = lambda a, b: "".join(f"  \\item {SOL[i][0]}\n" for i in range(a, b + 1))

zona = r"""\begin{document}

% =====================================================================
%  ZONA EDITABLE: rellenar solo lo marcado con [ ... ]
% =====================================================================
% Organización interna (no se imprime): Ficha Nº 91 · aritmetica-11

\datosficha
  {Aritmética y Números}
  {1º ESO}
  {Máximo común divisor}
  {Calcula el máximo común divisor de dos, tres, cuatro y cinco números con la descomposición en factores primos, en 18 ejercicios con soluciones.}

\cabecera

\cuadrorepaso
  {%
    \item \textbf{Máximo común divisor (mcd):} el mayor número que divide a todos ellos.
    \item \textbf{Paso 1:} se descompone cada número en factores primos, en columna.
    \item \textbf{Paso 2:} se toman \textbf{solo} los primos \textbf{comunes}, cada uno con su \textbf{menor} exponente, y se multiplican.
    \item \textbf{Sin primos comunes:} el mcd es $1$ (son \textbf{primos entre sí}). El mcd siempre es divisor del menor de los números.
  }
  {%
    {\footnotesize\textbf{mcd(12, 18)}}\par\vspace{3pt}
    {\footnotesize $12 = {\color{mpnMuted}2^2} \cdot {\color{mpnGreen}3}$}\par
    {\footnotesize $18 = {\color{mpnBlue}2} \cdot {\color{mpnMuted}3^2}$}\par\vspace{3pt}
    {\scriptsize\color{mpnMuted} solo los comunes, con su menor exponente}\par
    {\footnotesize $\mathrm{mcd} = {\color{mpnBlue}2} \cdot {\color{mpnGreen}3} = 6$}
  }
  {%
    """ + "\n    ".join([r"$\mathrm{mcd}(24, 36)$:\par\vspace{2pt}", r"\textbf{1.} Descomponemos:\quad " + SOL_EJ[0], r"\par\vspace{2pt}",
                         r"\textbf{2.} " + SOL_EJ[1] + r"\par",
                         r"\textbf{3.} Solo los primos comunes, cada uno con su menor exponente:\par " + SOL_EJ[2].replace(r"$\par $", " ") + "."]) + r"""
  }
  {%
    \textbf{1. Tomar el mayor exponente:}\par
    eso es para el mínimo común múltiplo. En el mcd siempre el \textbf{menor}.\par\vspace{4pt}
    \textbf{2. Meter primos no comunes:}\par
    en $\mathrm{mcd}(20, 30)$ el $3$ solo está en el $30$, así que \textbf{no} entra.
  }

% Disposición: \begin{ejercicios}{n} = 2 columnas; [1]{n} = 1 columna; [3]{n} = 3 columnas
\nivel{NIVEL 1 · BÁSICO}{Calcula con factores primos · parejas de números pequeños}
\begin{ejercicios}[3]{1}
""" + items(1, 6) + r"""\end{ejercicios}

\nivel{NIVEL 2 · INTERMEDIO}{Calcula con factores primos · parejas de números más grandes}
\begin{ejercicios}[3]{7}
""" + items(7, 12) + r"""\end{ejercicios}

\nivel{NIVEL 3 · AVANZADO}{Calcula con factores primos · tres, cuatro y cinco números}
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
zona += bloque("SOLUCIONES · NIVEL 3 · AVANZADO", "Ejercicios 13 al 18", 13, 18, ncol=2)
zona += "\\end{document}\n"

pre = open(PREAMBULO, encoding="utf-8").read()
pre = pre[:pre.index(r"\begin{document}")]
# En 3 columnas el margen de 13pt dejaba los números de dos cifras (13., 14.) más a la izquierda que el resto
assert "leftmargin=17pt" in pre or pre.count("leftmargin=13pt") == 1
pre = pre.replace("leftmargin=13pt", "leftmargin=17pt")
assert r"\newcommand{\galera}" in pre
open(SALIDA, "w", encoding="utf-8", newline="\n").write(pre + zona)
print("escrita", SALIDA)
