"""Escribe la ficha ecuaciones-22 (Ecuaciones de primer grado con paréntesis, 1º ESO). 2.ª ficha de práctica.
Adaptación a 1º de la ficha Nº 15 (ecuaciones-02): con paréntesis, todavía sin denominadores. Los 4 pasos:
quitar paréntesis, transponer, reducir términos semejantes y despejar.

Los ejercicios están elegidos a mano; las soluciones las calcula recetas/ecuaciones_22.py (motor de ecuaciones_21).
Uso: python ficha_ecuaciones_22.py <tex_con_preambulo> <salida.tex>
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.stdout.reconfigure(encoding="utf-8")
from recetas.ecuaciones_21 import N, P, X
from recetas.ecuaciones_22 import EJERCICIOS, solucion

PREAMBULO, SALIDA = sys.argv[1], sys.argv[2]

SOL = {i: solucion(*e) for i, e in EJERCICIOS.items()}
EJ_ENUN, EJ_SOL, _ = solucion((N(4), P(-2, X(1), N(-5))), (X(3), N(-1)))


def bloque(titulo, desc, ini, fin_, ncol=2):
    cuerpo = "".join(f"  \\item \\begin{{minipage}}[t]{{\\linewidth}}\\raggedright {SOL[i][1]}\\end{{minipage}}\n\\vspace{{4pt}}\n" for i in range(ini, fin_ + 1))
    if ncol == 1:   # multicols no admite 1 columna: sin envoltorio
        return (f"\\nivel{{{titulo}}}{{{desc}}}\n{{\\raggedright\n\\begin{{soluciones}}{{{ini}}}\n" + cuerpo
                + "\\end{soluciones}\n}\n\n")
    return (f"\\nivel{{{titulo}}}{{{desc}}}\n"
            f"\\begin{{multicols}}{{{ncol}}}\\raggedcolumns\\raggedright\\widowpenalty=10000 \\clubpenalty=10000\n"
            f"\\begin{{soluciones}}{{{ini}}}\n" + cuerpo + "\\end{soluciones}\n\\end{multicols}\n\n")


items = lambda a, b: "".join(f"  \\item {SOL[i][0]}\n" for i in range(a, b + 1))


def chip(c, s, ancho=1.3):
    return f"\\fcolorbox{{{c}}}{{{c}!12}}{{\\makebox[{ancho}cm]{{${s}$}}}}"


def quita(c, a, b, txt):
    return f"{chip(c, a)} $\\to$ {chip(c, b)} & {{\\scriptsize {txt}}} \\\\[2pt]"


def paso(n, nombre, ecu):
    return f"\\fcolorbox{{mpnNavy}}{{mpnIce}}{{\\makebox[1.9cm][l]{{\\textbf{{{n}.}} {nombre}}}}} & ${ecu}$ \\\\[3pt]"


VISTAZO = (r"{\footnotesize\textbf{Quitar el paréntesis}}\par\vspace{3pt}"
           "\n    {\\setlength{\\fboxsep}{1.5pt}\\footnotesize\\begin{tabular}{@{}c@{\\enspace}l@{}}\n      "
           + "\n      ".join([quita("mpnBlue", r"\cA{3}(x + 2)", r"\cA{3}x + \cA{6}", "a todo"),
                              quita("mpnRed", r"\cR{-}(x - 4)", r"\cR{-x + 4}", "cambian los signos"),
                              quita("mpnRed", r"\cR{-2}(x - 3)", r"\cR{-2x + 6}", "por $-2$")])
           + "\n    \\end{tabular}}\\par\\vspace{5pt}"
           "\n    {\\footnotesize\\textbf{Los 4 pasos}}\\par\\vspace{1pt}"
           "\n    {\\footnotesize $3(x - 2) = x + 4$}\\par\\vspace{2pt}"
           "\n    {\\setlength{\\fboxsep}{1.5pt}\\scriptsize\\begin{tabular}{@{}l@{\\enspace}l@{}}\n      "
           + "\n      ".join([paso(1, "Paréntesis", r"3x - 6 = x + 4"),
                              paso(2, "Transponer", r"3x \cR{{}-x} = 4 \cR{{}+6}"),
                              paso(3, "Reducir", r"2x = 10"),
                              paso(4, "Despejar", r"x = \frac{10}{\cA{2}} = 5")])
           + "\n    \\end{tabular}}")

zona = r"""\begin{document}

% =====================================================================
%  ZONA EDITABLE: rellenar solo lo marcado con [ ... ]
% =====================================================================
% Organización interna (no se imprime): Ficha Nº 104 · ecuaciones-22

\datosficha
  {Ecuaciones y Sistemas}
  {1º ESO}
  {Ecuaciones de primer grado con paréntesis}
  {Quita paréntesis cuidando los signos y resuelve ecuaciones de primer grado más completas, también con soluciones negativas, en 18 ejercicios con soluciones.}

\cabecera

% Colores: rojo, los signos que cambian; azul, lo que multiplica (y pasa dividiendo)
\newcommand{\cR}[1]{{\color{mpnRed}#1}}\newcommand{\cA}[1]{{\color{mpnBlue}#1}}
\cuadrorepaso
  {%
    \item \textbf{1.º Quitar paréntesis:} el número de fuera \cA{multiplica a todo} lo de dentro. Con un \cR{menos} delante, \cR{cambian todos los signos}.\par
    $3(x - 2) = x + 4 \to 3x - 6 = x + 4$
    \item \textbf{2.º Transponer:} las $x$ a un lado y los números al otro. Lo que \cR{cambia de lado, cambia de signo}.\par
    $3x \cR{{}-x} = 4 \cR{{}+6}$
    \item \textbf{3.º Reducir términos semejantes:} se suman las $x$ entre sí y los números entre sí.\par
    $2x = 10$
    \item \textbf{4.º Despejar:} el número que \cA{multiplica} a la $x$ pasa \cA{dividiendo}, con su signo.\par
    $x = \dfrac{10}{\cA{2}} = 5$
  }
  {%
    """ + VISTAZO + r"""
  }
  {%
    Resuelve $""" + EJ_ENUN.strip("$") + r"""$:\par\vspace{3pt}
    """ + EJ_SOL + r"""
  }
  {%
    \textbf{1. Multiplicar solo el primer término:}\par
    $3(x + 2)$ es $3x + 6$, no $3x + 2$.\par\vspace{4pt}
    \textbf{2. No cambiar todos los signos con el menos:}\par
    $-(x - 4)$ es $-x + 4$, no $-x - 4$.
  }

% Disposición: \begin{ejercicios}{n} = 2 columnas; [1]{n} = 1 columna; [3]{n} = 3 columnas
\nivel{NIVEL 1 · BÁSICO}{Resuelve · un paréntesis sencillo}
\begin{ejercicios}[3]{1}
""" + items(1, 6) + r"""\end{ejercicios}

\nivel{NIVEL 2 · INTERMEDIO}{Resuelve · un menos delante o dos paréntesis}
\begin{ejercicios}{7}
""" + items(7, 12) + r"""\end{ejercicios}

\nivel{NIVEL 3 · AVANZADO}{Resuelve · paréntesis en los dos lados y negativos}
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
pre = pre[:pre.index(r"\begin{document}")]
assert "leftmargin=17pt" in pre
open(SALIDA, "w", encoding="utf-8", newline="\n").write(pre + zona)
print("escrita", SALIDA)
