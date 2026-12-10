"""Escribe la ficha aritmetica-12 (Problemas de mcm y mcd, 1º ESO). Ficha 6 de las 6 de divisibilidad.

Los problemas están elegidos a mano (viven en recetas/aritmetica_12.py); las soluciones las calcula
y comprueba este script con factores primos.
Uso: python ficha_aritmetica_12.py <tex_con_preambulo> <salida.tex>
"""
import os
import sys
from math import gcd, lcm

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.stdout.reconfigure(encoding="utf-8")
from recetas.aritmetica_12 import PROBLEMAS, calculo, desarrollo

PREAMBULO, SALIDA = sys.argv[1], sys.argv[2]

for i, p in PROBLEMAS.items():   # cada respuesta tiene que llevar el mcm o mcd calculado
    v = lcm(*p["nums"]) if p["tipo"] == "mcm" else gcd(*p["nums"])
    assert f"\\res{{{v}}}" in p["respuesta"] or p["extra"], (i, v, p["respuesta"])

EJ_F, EJ_M = calculo("mcm", (6, 8))


def bloque(titulo, desc, ini, fin_):
    cuerpo = "".join(f"  \\item \\begin{{minipage}}[t]{{\\linewidth}}\\raggedright {desarrollo(PROBLEMAS[i])}\\end{{minipage}}\n\\vspace{{3pt}}\n"
                     for i in range(ini, fin_ + 1))
    return (f"\\nivel{{{titulo}}}{{{desc}}}\n"
            f"\\begin{{multicols}}{{2}}\\raggedcolumns\\raggedright\\widowpenalty=10000 \\clubpenalty=10000\n"
            f"\\begin{{soluciones}}{{{ini}}}\n" + cuerpo + "\\end{soluciones}\n\\end{multicols}\n\n")


items = lambda a, b: "".join(f"  \\item {PROBLEMAS[i]['enunciado']}\n" for i in range(a, b + 1))

zona = r"""\begin{document}

% =====================================================================
%  ZONA EDITABLE: rellenar solo lo marcado con [ ... ]
% =====================================================================
% Organización interna (no se imprime): Ficha Nº 92 · aritmetica-12

\datosficha
  {Aritmética y Números}
  {1º ESO}
  {Problemas de mcm y mcd}
  {Decide si cada problema es de mínimo común múltiplo o de máximo común divisor y resuélvelo con la descomposición en factores primos, en 18 ejercicios con soluciones.}

\cabecera

\cuadrorepaso
  {%
    \item \textbf{Es de mcm} si algo se repite y se pregunta cuándo \textbf{vuelve a coincidir}, o el \textbf{menor} número que se puede repartir de varias formas.
    \item \textbf{Es de mcd} si hay que \textbf{cortar o repartir} en partes \textbf{iguales}, lo más \textbf{grandes} posible y sin que sobre nada.
    \item \textbf{Comprueba el tamaño:} el mcm es mayor o igual que los datos; el mcd, menor o igual.
    \item \textbf{Lee bien la pregunta:} a veces, después del mcm o el mcd, falta un paso (cuántos trozos, a qué hora...).
  }
  {%
    {\footnotesize\textbf{¿mcm o mcd?}}\par\vspace{3pt}
    {\footnotesize$\begin{array}{l@{\quad}l}
      {\color{mpnBlue}\text{coincidir, a la vez, juntos}} & {\color{mpnBlue}\mathrm{mcm}} \\
      {\color{mpnBlue}\text{el menor número que...}} & {\color{mpnBlue}\mathrm{mcm}} \\
      {\color{mpnGreen}\text{cortar, repartir, iguales}} & {\color{mpnGreen}\mathrm{mcd}} \\
      {\color{mpnGreen}\text{lo más grande posible}} & {\color{mpnGreen}\mathrm{mcd}}
    \end{array}$}
  }
  {%
    Un tren pasa cada $6$ minutos y otro cada $8$. Acaban de pasar juntos. ¿Cuándo vuelven a coincidir?\par\vspace{2pt}
    \textbf{1.} Volver a coincidir: es el mcm.\par
    \textbf{2.} """ + EJ_F + r"""\par
    \textbf{3.} """ + EJ_M + r""": dentro de $\res{24}$ minutos.
  }
  {%
    \textbf{1. Confundir mcm y mcd:}\par
    si el resultado es mayor que los datos en un reparto, o menor en un «volver a coincidir», está mal elegido.\par\vspace{4pt}
    \textbf{2. Quedarse en el mcm o el mcd:}\par
    si preguntan cuántos trozos salen, aún hay que dividir.
  }

% Disposición: \begin{ejercicios}{n} = 2 columnas; [1]{n} = 1 columna; [3]{n} = 3 columnas
\nivel{NIVEL 1 · BÁSICO}{Resuelve · parejas de números pequeños}
\begin{ejercicios}[1]{1}
""" + items(1, 6) + r"""\end{ejercicios}

\nivel{NIVEL 2 · INTERMEDIO}{Resuelve · decide si es mcm o mcd, con números más grandes}
\begin{ejercicios}[1]{7}
""" + items(7, 12) + r"""\end{ejercicios}

\nivel{NIVEL 3 · AVANZADO}{Resuelve · tres números o una segunda pregunta}
\begin{ejercicios}[1]{13}
""" + items(13, 18) + r"""\end{ejercicios}

% Cuadro de soluciones finales, justo después del Nivel 3
% SOLO el resultado de cada ejercicio, sin desarrollo
\cuadroresumen
"""
for a, b in ((1, 6), (7, 12), (13, 18)):
    zona += "  {%\n" + "".join(f"    \\item {PROBLEMAS[i]['corto']}\n" for i in range(a, b + 1)) + "  }\n"
zona += "\n% Sin saltos de página manuales: las soluciones paso a paso siguen justo después del cuadro resumen\n\\cabecerasoluciones\n\n"
zona += bloque("SOLUCIONES · NIVEL 1 · BÁSICO", "Ejercicios 1 al 6", 1, 6)
zona += bloque("SOLUCIONES · NIVEL 2 · INTERMEDIO", "Ejercicios 7 al 12", 7, 12)
zona += bloque("SOLUCIONES · NIVEL 3 · AVANZADO", "Ejercicios 13 al 18", 13, 18)
zona += "\\end{document}\n"

pre = open(PREAMBULO, encoding="utf-8").read()
pre = pre[:pre.index(r"\begin{document}")]
assert "leftmargin=17pt" in pre and r"\newcommand{\galera}" in pre
open(SALIDA, "w", encoding="utf-8", newline="\n").write(pre + zona)
print("escrita", SALIDA)
