"""Escribe la ficha ecuaciones-27 (Problemas de fracciones del resto, 1º ESO). Adaptación a 1º de la ficha Nº 20
(ecuaciones-07), con el modelo de las Nº 105, 114 y 115: tabla «Se va · Queda», pasos de la Nº 113 y Respuesta.

Los ejercicios están elegidos a mano; las soluciones las calcula recetas/ecuaciones_27.py.
Son problemas: sin huecos.
Uso: python ficha_ecuaciones_27.py <tex_con_preambulo> <salida.tex>
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.stdout.reconfigure(encoding="utf-8")
from recetas.ecuaciones_27 import EJERCICIOS, solucion

PREAMBULO, SALIDA = sys.argv[1], sys.argv[2]

SOL = {i: solucion(*e) for i, e in EJERCICIOS.items()}
EJ_ENUN, EJ_SOL, _ = solucion("ahorros", 1, 4, 1, 2, 15)


def bloque(titulo, desc, ini, fin_, ncol=2):
    cuerpo = "".join(f"  \\item \\begin{{minipage}}[t]{{\\linewidth}}\\raggedright {SOL[i][1]}\\end{{minipage}}\n\\vspace{{4pt}}\n" for i in range(ini, fin_ + 1))
    return (f"\\needspace{{15\\baselineskip}}\n\\nivel{{{titulo}}}{{{desc}}}\n"
            f"\\begin{{multicols}}{{{ncol}}}\\raggedcolumns\\raggedright\\widowpenalty=10000 \\clubpenalty=10000\n"
            f"\\begin{{soluciones}}{{{ini}}}\n" + cuerpo + "\\end{soluciones}\n\\end{multicols}\n\n")


items = lambda a, b: "".join(f"  \\item {SOL[i][0]}\n" for i in range(a, b + 1))


def traduce(c, palabras, expr, ancho=1.6):
    return (f"\\fcolorbox{{{c}}}{{{c}!12}}{{\\makebox[3.1cm]{{{palabras}}}}} $\\to$ "
            f"\\fcolorbox{{{c}}}{{{c}!12}}{{\\makebox[{ancho}cm]{{\\color{{{c}}}${expr}$}}}} \\\\[2pt]")


VISTAZO = (r"{\footnotesize\textbf{Lo que queda, paso a paso}}\par\vspace{3pt}"
           "\n    {\\setlength{\\fboxsep}{1.5pt}\\scriptsize\\begin{tabular}{@{}l@{}}\n      "
           + "\n      ".join([traduce("mpnBlue", "al principio", "x", 2.4),
                              traduce("mpnRed", "se va $\\frac{1}{3}$ del total", "\\tfrac{x}{3}", 2.4),
                              traduce("mpnGreen", "queda", "\\tfrac{2x}{3}", 2.4),
                              traduce("mpnRed", "se va $\\frac{1}{2}$ de lo que queda", "\\tfrac{1}{2} \\cdot \\tfrac{2x}{3} = \\tfrac{x}{3}", 2.4),
                              traduce("mpnGreen", "queda", "\\tfrac{2x}{3} - \\tfrac{x}{3} = \\tfrac{x}{3}", 2.4)])
           + "\n    \\end{tabular}}")

zona = r"""\begin{document}

% =====================================================================
%  ZONA EDITABLE: rellenar solo lo marcado con [ ... ]
% =====================================================================
% Organización interna (no se imprime): Ficha Nº 116 · ecuaciones-27

\datosficha
  {Ecuaciones y Sistemas}
  {1º ESO}
  {Problemas de fracciones del resto}
  {Plantea y resuelve problemas en los que se gasta una fracción del total y después una fracción de lo que queda, con ecuaciones de primer grado, en 18 ejercicios con soluciones.}

\cabecera

% Colores: rojo, lo que se va; verde, lo que queda
\newcommand{\cR}[1]{{\color{mpnRed}#1}}\newcommand{\cV}[1]{{\color{mpnGreen}#1}}\newcommand{\cA}[1]{{\color{mpnBlue}#1}}
\cuadrorepaso
  {%
    \item \textbf{Llama $x$ a lo que había al principio:} el dinero, los litros, las páginas\ldots
    \item \textbf{Fracción del total o de lo que queda:} $\frac{1}{3}$ del total es \cR{$\frac{x}{3}$}; \cV{queda} $x - \frac{x}{3} = \frac{2x}{3}$.
    \item \textbf{De lo que queda, se multiplica:} $\frac{1}{2}$ de lo que queda es $\frac{1}{2} \cdot \frac{2x}{3} = \frac{x}{3}$. Apúntalo en una tabla.
    \item \textbf{Plantea, resuelve y responde:} iguala el dato a lo que dice el enunciado (casi siempre, lo que \cV{queda} al final).
  }
  {%
    """ + VISTAZO + r"""
  }
  {%
    """ + EJ_ENUN + r"""\par\vspace{3pt}
    """ + EJ_SOL + r"""
  }
  {%
    \textbf{1. Hacer la 2.ª fracción sobre el total:} «$\frac{1}{2}$ de lo que queda» después de gastar $\frac{1}{3}$ es\par\vspace{2pt}
    $\tfrac{1}{2} \cdot \tfrac{2x}{3} = \tfrac{x}{3}$, y no $\tfrac{x}{2}$: se calcula sobre lo que \cV{queda}.\par\vspace{6pt}
    \textbf{2. Igualar el dato a lo que no es:} si «le quedan $12$~€», el $12$ va con lo que \cV{queda} al final, no con lo que \cR{se gasta}.\par\vspace{6pt}
    \textbf{Y al final:} si preguntan también una parte (cuántos van andando, cuánto se comió), calcúlala.
  }

% Disposición: \begin{ejercicios}{n} = 2 columnas; [1]{n} = 1 columna; [3]{n} = 3 columnas
\nivel{NIVEL 1 · BÁSICO}{Una fracción del total y otra de lo que queda}
\begin{ejercicios}[1]{1}
""" + items(1, 6) + r"""\end{ejercicios}

\nivel{NIVEL 2 · INTERMEDIO}{Tres pasos, o preguntan también una parte}
\begin{ejercicios}[1]{7}
""" + items(7, 12) + r"""\end{ejercicios}

\nivel{NIVEL 3 · AVANZADO}{Con un número fijo, comparando partes o con un dato del medio}
\begin{ejercicios}[1]{13}
""" + items(13, 18) + r"""\end{ejercicios}

% Cuadro de soluciones finales, justo después del Nivel 3
% SOLO el resultado de cada ejercicio, sin desarrollo
\cuadroresumen[\footnotesize]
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
