"""Escribe la ficha ecuaciones-24 (Ecuaciones de primer grado con denominadores, 1º ESO). 3.ª ficha de práctica.
Adaptación a 1º de la ficha Nº 15 (ecuaciones-02), después de la 103 y la 104. El usuario decidió el 12-12-2026
que en 1º sí entran los denominadores. Pasos: común denominador, quitar denominadores y los de la 104.

Los ejercicios están elegidos a mano; las soluciones las calcula recetas/ecuaciones_24.py (motor de ecuaciones_21).
Uso: python ficha_ecuaciones_24.py <tex_con_preambulo> <salida.tex>
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.stdout.reconfigure(encoding="utf-8")
from recetas.ecuaciones_21 import N, X
from recetas.ecuaciones_24 import EJERCICIOS, Q, solucion

PREAMBULO, SALIDA = sys.argv[1], sys.argv[2]

SOL = {i: solucion(*e) for i, e in EJERCICIOS.items()}
EJ_ENUN, EJ_SOL, _ = solucion((Q(1, 2, X(1), N(1)), Q(1, 3, X(1))), (N(3),))


def bloque(titulo, desc, ini, fin_, ncol=2):
    cuerpo = "".join(f"  \\item \\begin{{minipage}}[t]{{\\linewidth}}\\raggedright {SOL[i][1]}\\end{{minipage}}\n\\vspace{{4pt}}\n" for i in range(ini, fin_ + 1))
    return (f"\\nivel{{{titulo}}}{{{desc}}}\n"
            f"\\begin{{multicols}}{{{ncol}}}\\raggedcolumns\\raggedright\\widowpenalty=10000 \\clubpenalty=10000\n"
            f"\\begin{{soluciones}}{{{ini}}}\n" + cuerpo + "\\end{soluciones}\n\\end{multicols}\n\n")


items = lambda a, b: "".join(f"  \\item {SOL[i][0]}\n" for i in range(a, b + 1))


def chip(c, s, ancho=1.3):
    return f"\\fcolorbox{{{c}}}{{{c}!12}}{{\\makebox[{ancho}cm]{{${s}$}}}}"


def quita(c, a, b, txt, ancho=1.3):
    return f"{chip(c, a, ancho)} $\\to$ {chip(c, b, ancho)} & {{\\scriptsize {txt}}} \\\\[2pt]"


def paso(n, nombre, ecu):
    return f"\\fcolorbox{{mpnNavy}}{{mpnIce}}{{\\makebox[2.2cm][l]{{\\textbf{{{n}.}} {nombre}}}}} & ${ecu}$ \\\\[3pt]"


VISTAZO = (r"{\footnotesize\textbf{Sobre el m.c.m. (= 6)}}\par\vspace{3pt}"
           "\n    {\\setlength{\\fboxsep}{1.5pt}\\footnotesize\\begin{tabular}{@{}c@{\\enspace}l@{}}\n      "
           + "\n      ".join([quita("mpnGreen", r"\tfrac{x}{2}", r"\tfrac{\cV{3}x}{6}", "$6 : 2 = 3$"),
                              quita("mpnGreen", r"4", r"\tfrac{\cV{6} \cdot 4}{6}", "el $4$ también"),
                              quita("mpnRed", r"-\tfrac{x - 2}{3}", r"-\tfrac{\cV{2}(x - 2)}{6}", "con paréntesis", 1.7)])
           + "\n    \\end{tabular}}\\par\\vspace{5pt}"
           "\n    {\\footnotesize\\textbf{Los pasos}}\\par\\vspace{1pt}"
           "\n    {\\footnotesize $\\dfrac{x}{2} + \\dfrac{x}{3} = 5$}\\par\\vspace{2pt}"
           "\n    {\\setlength{\\fboxsep}{1.5pt}\\scriptsize\\begin{tabular}{@{}l@{\\enspace}l@{}}\n      "
           + "\n      ".join([paso(1, "Común denom.", r"\tfrac{\cV{3}x}{6} + \tfrac{\cV{2}x}{6} = \tfrac{\cV{6} \cdot 5}{6}"),
                              paso(2, "Sin denom.", r"3x + 2x = 30"),
                              paso(3, "Reducir", r"5x = 30"),
                              paso(4, "Despejar", r"x = \frac{30}{\cA{5}} = 6")])
           + "\n    \\end{tabular}}")

zona = r"""\begin{document}

% =====================================================================
%  ZONA EDITABLE: rellenar solo lo marcado con [ ... ]
% =====================================================================
% Organización interna (no se imprime): Ficha Nº 113 · ecuaciones-24

\datosficha
  {Ecuaciones y Sistemas}
  {1º ESO}
  {Ecuaciones de primer grado con denominadores}
  {Pasa a común denominador, quita los denominadores y resuelve ecuaciones de primer grado con fracciones, también con un menos delante, en 18 ejercicios con soluciones.}

\cabecera

% Colores: verde, por lo que se multiplica al pasar al m.c.m.; rojo, los signos que cambian; azul, lo que pasa dividiendo
\newcommand{\cR}[1]{{\color{mpnRed}#1}}\newcommand{\cA}[1]{{\color{mpnBlue}#1}}\newcommand{\cV}[1]{{\color{mpnGreen}#1}}
\cuadrorepaso
  {%
    \item \textbf{1.º Común denominador:} el m.c.m. de los denominadores. Cada término se escribe sobre él, multiplicando por \cV{m.c.m. : denominador}, \cV{también los números sin fracción}.
    \item \textbf{2.º Quitar denominadores:} si todos tienen el mismo, se quitan: $\tfrac{\cV{3}x}{6} + \tfrac{\cV{2}x}{6} = \tfrac{30}{6} \to 3x + 2x = 30$.
    \item \textbf{3.º Paréntesis:} un numerador con varios términos va entre paréntesis. Con un \cR{menos} delante de la fracción, \cR{cambian todos los signos}.
    \item \textbf{4.º Como siempre:} transponer, reducir términos semejantes y despejar: $5x = 30 \to x = \dfrac{30}{\cA{5}} = 6$.
  }
  {%
    """ + VISTAZO + r"""
  }
  {%
    Resuelve $""" + EJ_ENUN.strip("$") + r"""$:\par\vspace{3pt}
    """ + EJ_SOL + r"""
  }
  {%
    \textbf{1. Olvidar los números sin fracción:} al multiplicar por el m.c.m., \cR{también} se multiplican los números sueltos.\par\vspace{3pt}
    $\dfrac{x}{2} + 3 = 7 \;\to\; x + \cR{6} = \cR{14}$\par\vspace{2pt}
    y no $x + 3 = 14$, que da una solución equivocada.\par\vspace{8pt}
    \textbf{2. El menos solo al primer término:} el menos de delante de la fracción afecta a \cR{todo} el numerador.\par\vspace{3pt}
    $-\dfrac{x - 2}{3} = -\dfrac{2(x - 2)}{6} \;\to\; -2x \cR{{}+ 4}$\par\vspace{2pt}
    y no $-2x - 4$: el $-2$ multiplica también al $-2$.
  }

% Disposición: \begin{ejercicios}{n} = 2 columnas; [1]{n} = 1 columna; [3]{n} = 3 columnas
\nivel{NIVEL 1 · BÁSICO}{Resuelve · una fracción}
\begin{ejercicios}[3]{1}
""" + items(1, 6) + r"""\end{ejercicios}

\nivel{NIVEL 2 · INTERMEDIO}{Resuelve · dos o tres fracciones y la $x$ en los dos lados}
\begin{ejercicios}[3]{7}
""" + items(7, 12) + r"""\end{ejercicios}

\nivel{NIVEL 3 · AVANZADO}{Resuelve · un menos delante de la fracción y paréntesis en el numerador}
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
zona += bloque("SOLUCIONES · NIVEL 3 · AVANZADO", "Ejercicios 13 al 18", 13, 18)
zona += "\\end{document}\n"

pre = open(PREAMBULO, encoding="utf-8").read()
pre = pre[:pre.index(r"\begin{document}")]
open(SALIDA, "w", encoding="utf-8", newline="\n").write(pre + zona)
print("escrita", SALIDA)
