"""Escribe la ficha aritmetica-31 (Porcentajes: aumentos, descuentos y encadenados, 2º ESO). Ficha Nº 120.

Los problemas están elegidos a mano; las soluciones las calcula recetas/aritmetica_31.py.
Los problemas se resuelven en el cuaderno: sin huecos.
Uso: python ficha_aritmetica_31.py <tex_con_preambulo> <salida.tex>
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.stdout.reconfigure(encoding="utf-8")
from recetas.aritmetica_31 import EJERCICIOS, solucion

PREAMBULO, SALIDA = sys.argv[1], sys.argv[2]

SOL = {i: solucion(*e) for i, e in EJERCICIOS.items()}
EJ_ENUN, EJ_SOL, _ = solucion("res", "abrigo", 80, 15)


def bloque(titulo, desc, ini, fin_, ncol=2):
    cuerpo = "".join(f"  \\item \\begin{{minipage}}[t]{{\\linewidth}}\\raggedright {SOL[i][1]}\\end{{minipage}}\n\\vspace{{3pt}}\n"
                     for i in range(ini, fin_ + 1))
    return (f"\\nivel{{{titulo}}}{{{desc}}}\n"
            f"\\begin{{multicols}}{{{ncol}}}\\raggedcolumns\\raggedright\\widowpenalty=10000 \\clubpenalty=10000\n"
            f"\\begin{{soluciones}}{{{ini}}}\n" + cuerpo + "\\end{soluciones}\n\\end{multicols}\n\n")


items = lambda a, b: "".join(f"  \\item {SOL[i][0]}\n" for i in range(a, b + 1))

VISTAZO = (r"{\footnotesize\textbf{Sube un 15~\%}}\par\vspace{2pt}"
           r"{\footnotesize$100\% + 15\% = {\color{mpnBlue}115\%}$}\par\vspace{5pt}"
           r"{\footnotesize\textbf{Baja un 20~\%}}\par\vspace{2pt}"
           r"{\footnotesize$100\% - 20\% = {\color{mpnBlue}80\%}$}\par\vspace{5pt}"
           r"{\footnotesize\textbf{Encadenados: +10~\% y $-$10~\%}}\par\vspace{2pt}"
           r"{\footnotesize$200 \xrightarrow{+10\%} 220 \xrightarrow{-10\%} {\color{mpnRed}198} \neq 200$}")

zona = r"""\begin{document}

% =====================================================================
%  ZONA EDITABLE: rellenar solo lo marcado con [ ... ]
% =====================================================================
% Organización interna (no se imprime): Ficha Nº 120 · aritmetica-31

\datosficha
  {Aritmética y Números}
  {2º ESO}
  {Porcentajes: aumentos, descuentos y encadenados}
  {Calcula aumentos y descuentos con una regla de tres directa, halla el precio de antes o el porcentaje que ha cambiado y encadena varios porcentajes, en 18 ejercicios con soluciones.}

\cabecera

\cuadrorepaso
  {%
    \item \textbf{Sube o baja:} si sube un 15~\%, ahora es el $100\% + 15\% = 115\%$; si baja un 20~\%, es el $100\% - 20\% = 80\%$.
    \item \textbf{Regla de tres directa:} la fila de la $x$ va arriba. Los dos números en cruz se multiplican y se divide entre el otro.
    \item \textbf{¿Qué falta?} El resultado ($x$ junto al 115~\%), el precio de antes ($x$ junto al 100~\%) o el porcentaje ($x$ en la columna del \%).
    \item \textbf{Encadenados:} cada porcentaje se aplica sobre el valor que ya ha cambiado: una regla de tres detrás de otra.
  }
  {%
    """ + VISTAZO + r"""
  }
  {%
    """ + EJ_ENUN + r"""\par\vspace{3pt}
    """ + EJ_SOL + r"""
  }
  {%
    \textbf{1. Volver atrás sumando el porcentaje:} si con un 20~\% de descuento pagas 36\,€, antes no costaba $36 + 20\%$. Los 36\,€ son el 80~\%: costaba 45\,€.\par\vspace{5pt}
    \textbf{2. Sumar los porcentajes encadenados:} subir un 10~\% y bajar un 10~\% no deja el precio igual: $200 \to 220 \to 198$\,€.
  }

% Disposición: \begin{ejercicios}{n} = 2 columnas; [1]{n} = 1 columna; [3]{n} = 3 columnas
\nivel{NIVEL 1 · BÁSICO}{Resuelve · aumentos y descuentos: falta el resultado}
\begin{ejercicios}[1]{1}
""" + items(1, 6) + r"""\end{ejercicios}

\nivel{NIVEL 2 · INTERMEDIO}{Resuelve · falta el precio de antes o el porcentaje}
\begin{ejercicios}[1]{7}
""" + items(7, 12) + r"""\end{ejercicios}

\nivel{NIVEL 3 · AVANZADO}{Resuelve · porcentajes encadenados}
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
