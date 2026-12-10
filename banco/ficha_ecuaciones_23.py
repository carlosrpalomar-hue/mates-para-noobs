"""Escribe la ficha ecuaciones-23 (Problemas de edades, 1º ESO). Adaptación a 1º de la ficha Nº 17 (ecuaciones-04):
sin fracciones; las ecuaciones, como las de las fichas Nº 103 y 104.

Los ejercicios están elegidos a mano; las soluciones las calcula recetas/ecuaciones_23.py.
Son problemas: sin huecos.
Uso: python ficha_ecuaciones_23.py <tex_con_preambulo> <salida.tex>
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.stdout.reconfigure(encoding="utf-8")
from recetas.ecuaciones_23 import EJERCICIOS, solucion

PREAMBULO, SALIDA = sys.argv[1], sys.argv[2]

SOL = {i: solucion(*e) for i, e in EJERCICIOS.items()}
EJ_ENUN, EJ_SOL, _ = solucion("tres_amigas", "Lola", "Nora", "Vera", 2, 3, 33)


def bloque(titulo, desc, ini, fin_, ncol=2):
    cuerpo = "".join(f"  \\item \\begin{{minipage}}[t]{{\\linewidth}}\\raggedright {SOL[i][1]}\\end{{minipage}}\n\\vspace{{4pt}}\n" for i in range(ini, fin_ + 1))
    return (f"\\nivel{{{titulo}}}{{{desc}}}\n"
            f"\\begin{{multicols}}{{{ncol}}}\\raggedcolumns\\raggedright\\widowpenalty=10000 \\clubpenalty=10000\n"
            f"\\begin{{soluciones}}{{{ini}}}\n" + cuerpo + "\\end{soluciones}\n\\end{multicols}\n\n")


items = lambda a, b: "".join(f"  \\item {SOL[i][0]}\n" for i in range(a, b + 1))


def traduce(c, palabras, expr):
    return (f"\\fcolorbox{{{c}}}{{{c}!12}}{{\\makebox[2.3cm]{{{palabras}}}}} $\\to$ "
            f"\\fcolorbox{{{c}}}{{{c}!12}}{{\\makebox[1.4cm]{{\\color{{{c}}}${expr}$}}}} \\\\[2pt]")


VISTAZO = (r"{\footnotesize\textbf{Del enunciado a la $x$}}\par\vspace{3pt}"
           "\n    {\\setlength{\\fboxsep}{1.5pt}\\scriptsize\\begin{tabular}{@{}l@{}}\n      "
           + "\n      ".join([traduce("mpnBlue", "el doble", "2x"),
                              traduce("mpnBlue", "el triple", "3x"),
                              traduce("mpnGreen", "5 años más", "x + 5"),
                              traduce("mpnGreen", "4 años menos", "x - 4"),
                              traduce("mpnRed", "dentro de 3 años", "+3 \\text{ a todos}"),
                              traduce("mpnRed", "hace 2 años", "-2 \\text{ a todos}")])
           + "\n    \\end{tabular}}")

zona = r"""\begin{document}

% =====================================================================
%  ZONA EDITABLE: rellenar solo lo marcado con [ ... ]
% =====================================================================
% Organización interna (no se imprime): Ficha Nº 105 · ecuaciones-23

\datosficha
  {Ecuaciones y Sistemas}
  {1º ESO}
  {Problemas de edades}
  {Plantea y resuelve problemas de edades con ecuaciones de primer grado: edades de hoy, tres personas y saltos al pasado y al futuro, en 18 ejercicios con soluciones.}

\cabecera

\cuadrorepaso
  {%
    \item \textbf{Llama $x$ a lo que no sabes:} mejor, a la persona más joven. Ana tiene el triple que Luis: Luis $= x$.
    \item \textbf{Escribe a los demás con la $x$:} el triple de Luis es $3x$; cinco años más que Luis, $x + 5$.
    \item \textbf{Plantea la ecuación:} «entre los dos suman $24$ años» es $x + 3x = 24$.
    \item \textbf{Resuelve y responde a todo:} $4x = 24 \to x = 6$. Luis tiene $6$ años y Ana, $3 \cdot 6 = 18$.
  }
  {%
    """ + VISTAZO + r"""
  }
  {%
    """ + EJ_ENUN + r"""\par\vspace{3pt}
    """ + EJ_SOL + r"""
  }
  {%
    \textbf{1. Sumar los años solo a uno:}\par
    dentro de $5$ años, $x$ y $3x$ pasan a ser $x + 5$ y $3x + 5$: el tiempo pasa para todos.\par\vspace{4pt}
    \textbf{2. Responder solo la $x$:}\par
    si $x = 6$ es la edad de Lola, falta decir la edad de las demás.
  }

% Disposición: \begin{ejercicios}{n} = 2 columnas; [1]{n} = 1 columna; [3]{n} = 3 columnas
\nivel{NIVEL 1 · BÁSICO}{Edades de hoy entre dos personas}
\begin{ejercicios}[1]{1}
""" + items(1, 6) + r"""\end{ejercicios}

\nivel{NIVEL 2 · INTERMEDIO}{Tres personas o un salto en el tiempo}
\begin{ejercicios}[1]{7}
""" + items(7, 12) + r"""\end{ejercicios}

\nivel{NIVEL 3 · AVANZADO}{Pasado y futuro: ecuaciones con paréntesis}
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
