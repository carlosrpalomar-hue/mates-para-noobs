"""Escribe la ficha aritmetica-29 (Regla de tres compuesta, 2º ESO). Ficha Nº 118.

Los problemas están elegidos a mano; las soluciones las calcula recetas/aritmetica_29.py.
Los problemas se resuelven en el cuaderno: sin huecos.
Uso: python ficha_aritmetica_29.py <tex_con_preambulo> <salida.tex>
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.stdout.reconfigure(encoding="utf-8")
from recetas.aritmetica_29 import EJERCICIOS, solucion

PREAMBULO, SALIDA = sys.argv[1], sys.argv[2]

SOL = {i: solucion(*e) for i, e in EJERCICIOS.items()}
EJ_ENUN, EJ_SOL, _ = solucion("muro", (6, 90, 10), (4, 120, None))


def bloque(titulo, desc, ini, fin_, ncol=2):
    cuerpo = "".join(f"  \\item \\begin{{minipage}}[t]{{\\linewidth}}\\raggedright {SOL[i][1]}\\end{{minipage}}\n\\vspace{{3pt}}\n"
                     for i in range(ini, fin_ + 1))
    return (f"\\nivel{{{titulo}}}{{{desc}}}\n"
            f"\\begin{{multicols}}{{{ncol}}}\\raggedcolumns\\raggedright\\widowpenalty=10000 \\clubpenalty=10000\n"
            f"\\begin{{soluciones}}{{{ini}}}\n" + cuerpo + "\\end{soluciones}\n\\end{multicols}\n\n")


items = lambda a, b: "".join(f"  \\item {SOL[i][0]}\n" for i in range(a, b + 1))

VISTAZO = (r"{\footnotesize\textbf{La fila de la $x$, arriba}}\par\vspace{3pt}"
           r"{\footnotesize$\renewcommand{\arraystretch}{1.1}\begin{array}{ccc}\text{obreros} & \text{metros} & \text{días}\\ \hline "
           r"{\color{mpnBlue}4} & {\color{mpnGreen}120} & x \\ {\color{mpnBlue}6} & {\color{mpnGreen}90} & 10 \\ "
           r"{\color{mpnBlue}\text{\scriptsize inversa}} & {\color{mpnGreen}\text{\scriptsize directa}} & \end{array}$}\par\vspace{5pt}"
           r"{\footnotesize\textbf{A la inversa se le da la vuelta}}\par\vspace{3pt}"
           r"{\footnotesize$\dfrac{x}{10} = {\color{mpnBlue}\dfrac{6}{4}} \cdot {\color{mpnGreen}\dfrac{120}{90}}$}")

zona = r"""\begin{document}

% =====================================================================
%  ZONA EDITABLE: rellenar solo lo marcado con [ ... ]
% =====================================================================
% Organización interna (no se imprime): Ficha Nº 118 · aritmetica-29

\datosficha
  {Aritmética y Números}
  {2º ESO}
  {Regla de tres compuesta}
  {Plantea el esquema con tres o más magnitudes, decide si cada una es directa o inversa y resuelve problemas de regla de tres compuesta, en 18 ejercicios con soluciones.}

\cabecera

\cuadrorepaso
  {%
    \item \textbf{Cuándo se usa:} cuando hay \textbf{tres o más} magnitudes relacionadas (obreros, días y metros).
    \item \textbf{El esquema:} cada magnitud en su columna. Arriba, la fila de la $x$ (lo que se pregunta); abajo, la de los datos.
    \item \textbf{Directa o inversa:} compara cada magnitud \textbf{solo con la de la $x$}, como si las demás no cambiaran.
    \item \textbf{El cálculo:} $x$ entre su dato es igual al producto de las otras fracciones, de arriba a abajo; a las \textbf{inversas se les da la vuelta}. Después se despeja $x$.
  }
  {%
    """ + VISTAZO + r"""
  }
  {%
    """ + EJ_ENUN + r"""\par\vspace{3pt}
    """ + EJ_SOL + r"""
  }
  {%
    \textbf{1. Mirar las tres magnitudes a la vez:} compara cada una solo con la de la $x$. Más obreros hacen el muro en menos días: inversa, aunque haya más metros.\par\vspace{5pt}
    \textbf{2. Olvidar darle la vuelta a la inversa:} de arriba a abajo sería $\frac{4}{6}$, pero los obreros son inversa: va $\frac{6}{4}$, porque con menos obreros se tarda más.
  }

% Disposición: \begin{ejercicios}{n} = 2 columnas; [1]{n} = 1 columna; [3]{n} = 3 columnas
\nivel{NIVEL 1 · BÁSICO}{Resuelve con una regla de tres compuesta · las dos magnitudes son directas}
\begin{ejercicios}[1]{1}
""" + items(1, 6) + r"""\end{ejercicios}

\nivel{NIVEL 2 · INTERMEDIO}{Resuelve · una magnitud directa y otra inversa}
\begin{ejercicios}[1]{7}
""" + items(7, 12) + r"""\end{ejercicios}

\nivel{NIVEL 3 · AVANZADO}{Resuelve · dos inversas, cuatro magnitudes, la x en medio y un paso más}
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
