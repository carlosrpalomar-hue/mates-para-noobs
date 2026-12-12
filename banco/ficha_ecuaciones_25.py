"""Escribe la ficha ecuaciones-25 (Problemas de trasvases (tinajas), 1º ESO). Adaptación a 1º de la ficha Nº 18
(ecuaciones-05), con el modelo de la Nº 105 (edades): Datos en tabla, pasos de colores y Respuesta.

Los ejercicios están elegidos a mano; las soluciones las calcula recetas/ecuaciones_25.py.
Son problemas: sin huecos.
Uso: python ficha_ecuaciones_25.py <tex_con_preambulo> <salida.tex>
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.stdout.reconfigure(encoding="utf-8")
from recetas.ecuaciones_25 import EJERCICIOS, solucion

PREAMBULO, SALIDA = sys.argv[1], sys.argv[2]

SOL = {i: solucion(*e) for i, e in EJERCICIOS.items()}
EJ_ENUN, EJ_SOL, _ = solucion("iguales_veces", 12, 3, "tinajas")


def bloque(titulo, desc, ini, fin_, ncol=2):
    cuerpo = "".join(f"  \\item \\begin{{minipage}}[t]{{\\linewidth}}\\raggedright {SOL[i][1]}\\end{{minipage}}\n\\vspace{{4pt}}\n" for i in range(ini, fin_ + 1))
    return (f"\\needspace{{15\\baselineskip}}\n\\nivel{{{titulo}}}{{{desc}}}\n"
            f"\\begin{{multicols}}{{{ncol}}}\\raggedcolumns\\raggedright\\widowpenalty=10000 \\clubpenalty=10000\n"
            f"\\begin{{soluciones}}{{{ini}}}\n" + cuerpo + "\\end{soluciones}\n\\end{multicols}\n\n")


items = lambda a, b: "".join(f"  \\item {SOL[i][0]}\n" for i in range(a, b + 1))


def traduce(c, palabras, expr, ancho=1.6):
    return (f"\\fcolorbox{{{c}}}{{{c}!12}}{{\\makebox[2.9cm]{{{palabras}}}}} $\\to$ "
            f"\\fcolorbox{{{c}}}{{{c}!12}}{{\\makebox[{ancho}cm]{{\\color{{{c}}}${expr}$}}}} \\\\[2pt]")


VISTAZO = (r"{\footnotesize\textbf{Pasamos 10 L de A a B}}\par\vspace{3pt}"
           "\n    {\\setlength{\\fboxsep}{1.5pt}\\scriptsize\\begin{tabular}{@{}l@{}}\n      "
           + "\n      ".join([traduce("mpnRed", "A da: pierde", "x - 10"),
                              traduce("mpnGreen", "B recibe: gana", "x + 10")])
           + "\n    \\end{tabular}}\\par\\vspace{5pt}"
           "\n    {\\footnotesize\\textbf{Del enunciado a la ecuación}}\\par\\vspace{3pt}"
           "\n    {\\setlength{\\fboxsep}{1.5pt}\\scriptsize\\begin{tabular}{@{}l@{}}\n      "
           + "\n      ".join([traduce("mpnBlue", "A tiene el doble que B", "2x", 1.9),
                              traduce("mpnBlue", "suman 60 L", "x \\text{ y } 60 - x", 1.9),
                              traduce("mpnAmberText", "el triple de lo que queda", "3(x - 10)", 1.9),
                              traduce("mpnAmberText", "quedan iguales", "A = B", 1.9)])
           + "\n    \\end{tabular}}")

zona = r"""\begin{document}

% =====================================================================
%  ZONA EDITABLE: rellenar solo lo marcado con [ ... ]
% =====================================================================
% Organización interna (no se imprime): Ficha Nº 114 · ecuaciones-25

\datosficha
  {Ecuaciones y Sistemas}
  {1º ESO}
  {Problemas de trasvases (tinajas)}
  {Plantea y resuelve problemas de pasar líquido, dinero o cosas de un sitio a otro con ecuaciones de primer grado, también con tres recipientes y fracciones, en 18 ejercicios con soluciones.}

\cabecera

% Colores: rojo, lo que sale; verde, lo que entra
\newcommand{\cR}[1]{{\color{mpnRed}#1}}\newcommand{\cV}[1]{{\color{mpnGreen}#1}}
\cuadrorepaso
  {%
    \item \textbf{Llama $x$ a lo que no sabes:} lo que había \textbf{al principio}, mejor en el recipiente más pequeño.
    \item \textbf{Escribe a los demás con la $x$:} el doble es $2x$; $18$ L más, $x + 18$; si entre los dos hay $60$ L, el otro tiene $60 - x$.
    \item \textbf{El trasvase:} lo que \cR{sale} de uno \cV{entra} en el otro. Si pasamos $10$ L: el que da, \cR{$x - 10$}; el que recibe, \cV{$x + 10$}.
    \item \textbf{Plantea, resuelve y responde a todo:} «el triple de lo que queda» es $3(x - 10)$, con paréntesis. Al final, di lo que tenía cada uno.
  }
  {%
    """ + VISTAZO + r"""
  }
  {%
    """ + EJ_ENUN + r"""\par\vspace{3pt}
    """ + EJ_SOL + r"""
  }
  {%
    \textbf{1. Cambiar solo un recipiente:} si de la primera salen $10$ L, esos $10$ L \cV{entran} en la segunda.\par\vspace{2pt}
    Quedan \cR{$x - 10$} y \cV{$x + 10$}, y no $x - 10$ y $x$.\par\vspace{6pt}
    \textbf{2. Olvidar el paréntesis:} «la segunda tiene el triple de lo que queda en la primera» es\par\vspace{2pt}
    $x + 10 = 3(x - 10)$, que es $3x - 30$,\par
    y no $3x - 10$: el $3$ multiplica a todo lo que queda.\par\vspace{6pt}
    \textbf{Y al final:} responde lo que tenía \textbf{cada} recipiente \textbf{al principio}, no solo la $x$.
  }

% Disposición: \begin{ejercicios}{n} = 2 columnas; [1]{n} = 1 columna; [3]{n} = 3 columnas
\nivel{NIVEL 1 · BÁSICO}{Dos recipientes: empiezan iguales o uno es el doble o el triple}
\begin{ejercicios}[1]{1}
""" + items(1, 6) + r"""\end{ejercicios}

\nivel{NIVEL 2 · INTERMEDIO}{Cantidades distintas al principio: más, doble o suma conocida}
\begin{ejercicios}[1]{7}
""" + items(7, 12) + r"""\end{ejercicios}

\nivel{NIVEL 3 · AVANZADO}{Tres recipientes, dos pasos y fracciones}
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
