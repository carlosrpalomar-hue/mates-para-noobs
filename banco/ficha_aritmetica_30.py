"""Escribe la ficha aritmetica-29 (Repartos proporcionales, 2º ESO). Ficha Nº 119.

Los problemas están elegidos a mano; las soluciones las calcula recetas/aritmetica_30.py.
Los problemas se resuelven en el cuaderno: sin huecos.
Uso: python ficha_aritmetica_30.py <tex_con_preambulo> <salida.tex>
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.stdout.reconfigure(encoding="utf-8")
from recetas.aritmetica_30 import EJERCICIOS, solucion

PREAMBULO, SALIDA = sys.argv[1], sys.argv[2]

SOL = {i: solucion(*e) for i, e in EJERCICIOS.items()}
EJ_ENUN, EJ_SOL, _ = solucion("reparto", "numero", 120, (3, 5))


def bloque(titulo, desc, ini, fin_, ncol=2):
    cuerpo = "".join(f"  \\item \\begin{{minipage}}[t]{{\\linewidth}}\\raggedright {SOL[i][1]}\\end{{minipage}}\n\\vspace{{3pt}}\n"
                     for i in range(ini, fin_ + 1))
    return (f"\\nivel{{{titulo}}}{{{desc}}}\n"
            f"\\begin{{multicols}}{{{ncol}}}\\raggedcolumns\\raggedright\\widowpenalty=10000 \\clubpenalty=10000\n"
            f"\\begin{{soluciones}}{{{ini}}}\n" + cuerpo + "\\end{soluciones}\n\\end{multicols}\n\n")


items = lambda a, b: "".join(f"  \\item {SOL[i][0]}\n" for i in range(a, b + 1))

VISTAZO = (r"{\footnotesize\textbf{Directo: entre la suma de partes}}\par\vspace{3pt}"
           r"{\footnotesize$k = \dfrac{\text{total}}{\text{suma de partes}} = \dfrac{120}{3 + 5} = \dfrac{120}{\color{mpnBlue}8} = {\color{mpnGreen}15}$}\par\vspace{6pt}"
           r"{\footnotesize\textbf{Inverso: se suman las inversas}}\par\vspace{3pt}"
           r"{\footnotesize$k = \dfrac{60}{\frac{1}{2} + \frac{1}{3}} = 60 : \dfrac{5}{6} = {\color{mpnGreen}72}$}")

zona = r"""\begin{document}

% =====================================================================
%  ZONA EDITABLE: rellenar solo lo marcado con [ ... ]
% =====================================================================
% Organización interna (no se imprime): Ficha Nº 119 · aritmetica-30

\datosficha
  {Aritmética y Números}
  {2º ESO}
  {Repartos proporcionales}
  {Reparte cantidades de forma directa e inversamente proporcional, decide qué tipo de reparto es y resuelve problemas en los que se conoce una parte, en 18 ejercicios con soluciones.}

\cabecera

\cuadrorepaso
  {%
    \item \textbf{Reparto directo:} a quien tiene \textbf{más} partes le toca \textbf{más} (más años, más dinero puesto, más horas).
    \item \textbf{Constante $k$:} $k = \dfrac{\text{total}}{\text{suma de partes}}$. A cada uno le tocan sus partes por $k$.
    \item \textbf{Reparto inverso:} a quien tiene \textbf{más} le toca \textbf{menos} (más faltas, más lejos). $k = \dfrac{\text{total}}{\text{suma de las inversas}}$ y a cada uno le toca $k$ por su inversa ($\frac{1}{2}$, $\frac{1}{3}$…).
    \item \textbf{Comprueba:} lo que le toca a cada uno tiene que sumar el total.
  }
  {%
    """ + VISTAZO + r"""
  }
  {%
    """ + EJ_ENUN + r"""\par\vspace{3pt}
    """ + EJ_SOL + r"""
  }
  {%
    \textbf{1. Dividir entre el número de personas:} 120 a 3 y 5 no es 60 y 60. Se divide entre las partes: $3 + 5 = 8$.\par\vspace{5pt}
    \textbf{2. Repartir al revés en el inverso:} con 2 y 6 faltas, al de 2 faltas le toca \textbf{más}. Se multiplica $k$ por $\frac{1}{2}$ y $\frac{1}{6}$, no por 2 y 6.
  }

% Disposición: \begin{ejercicios}{n} = 2 columnas; [1]{n} = 1 columna; [3]{n} = 3 columnas
\nivel{NIVEL 1 · BÁSICO}{Resuelve · repartos directamente proporcionales}
\begin{ejercicios}[1]{1}
""" + items(1, 6) + r"""\end{ejercicios}

\nivel{NIVEL 2 · INTERMEDIO}{Resuelve · repartos inversamente proporcionales}
\begin{ejercicios}[1]{7}
""" + items(7, 12) + r"""\end{ejercicios}

\nivel{NIVEL 3 · AVANZADO}{Resuelve · decide si es directo o inverso, una parte conocida y la diferencia}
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
