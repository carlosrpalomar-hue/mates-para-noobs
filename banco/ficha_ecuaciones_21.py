"""Escribe la ficha ecuaciones-21 (Ecuaciones de primer grado, 1º ESO). Ficha de práctica.
Adaptación a 1º de la ficha Nº 15 (ecuaciones-02): sin paréntesis ni denominadores. Los 3 pasos:
transponer, reducir términos semejantes y despejar; el nivel 3, con negativos.

Los ejercicios están elegidos a mano; las soluciones las calcula recetas/ecuaciones_21.py.
Uso: python ficha_ecuaciones_21.py <tex_con_preambulo> <salida.tex>
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.stdout.reconfigure(encoding="utf-8")
from recetas.ecuaciones_21 import EJERCICIOS, N, X, solucion

PREAMBULO, SALIDA = sys.argv[1], sys.argv[2]

SOL = {i: solucion(*e) for i, e in EJERCICIOS.items()}
EJ_ENUN, EJ_SOL, _ = solucion((X(2), N(9)), (X(5), N(-6)))


def bloque(titulo, desc, ini, fin_, ncol=2):
    cuerpo = "".join(f"  \\item \\begin{{minipage}}[t]{{\\linewidth}}\\raggedright {SOL[i][1]}\\end{{minipage}}\n\\vspace{{4pt}}\n" for i in range(ini, fin_ + 1))
    return (f"\\nivel{{{titulo}}}{{{desc}}}\n"
            f"\\begin{{multicols}}{{{ncol}}}\\raggedcolumns\\raggedright\\widowpenalty=10000 \\clubpenalty=10000\n"
            f"\\begin{{soluciones}}{{{ini}}}\n" + cuerpo + "\\end{soluciones}\n\\end{multicols}\n\n")


items = lambda a, b: "".join(f"  \\item {SOL[i][0]}\n" for i in range(a, b + 1))


def chip(c, s):
    return f"\\fcolorbox{{{c}}}{{{c}!12}}{{\\makebox[1.0cm]{{\\color{{{c}}}${s}$}}}}"


def cambio(c, a, b, txt):
    return f"{chip(c, a)} $\\to$ {chip(c, b)} & {{\\scriptsize {txt}}} \\\\[2pt]"


def paso(n, nombre, ecu):
    return f"\\fcolorbox{{mpnNavy}}{{mpnIce}}{{\\makebox[1.9cm][l]{{\\textbf{{{n}.}} {nombre}}}}} & ${ecu}$ \\\\[3pt]"


VISTAZO = (r"{\footnotesize\textbf{Al pasar al otro lado}}\par\vspace{3pt}"
           "\n    {\\setlength{\\fboxsep}{1.5pt}\\footnotesize\\begin{tabular}{@{}c@{\\enspace}l@{}}\n      "
           + "\n      ".join([cambio("mpnRed", "+5", "-5", "suma $\\to$ resta"),
                              cambio("mpnRed", "-5", "+5", "resta $\\to$ suma"),
                              cambio("mpnBlue", "\\cdot 3", ":3", "multiplica $\\to$ divide"),
                              cambio("mpnBlue", "\\cdot (-2)", ":(-2)", "con su signo")])
           + "\n    \\end{tabular}}\\par\\vspace{5pt}"
           "\n    {\\footnotesize\\textbf{Los 3 pasos}}\\par\\vspace{1pt}"
           "\n    {\\footnotesize $5x - 4 = 2x + 8$}\\par\\vspace{2pt}"
           "\n    {\\setlength{\\fboxsep}{1.5pt}\\scriptsize\\begin{tabular}{@{}l@{\\enspace}l@{}}\n      "
           + "\n      ".join([paso(1, "Transponer", r"5x \cR{{}-2x} = 8 \cR{{}+4}"),
                              paso(2, "Reducir", r"3x = 12"),
                              paso(3, "Despejar", r"x = \frac{12}{\cA{3}} = 4")])
           + "\n    \\end{tabular}}")

zona = r"""\begin{document}

% =====================================================================
%  ZONA EDITABLE: rellenar solo lo marcado con [ ... ]
% =====================================================================
% Organización interna (no se imprime): Ficha Nº 103 · ecuaciones-21

\datosficha
  {Ecuaciones y Sistemas}
  {1º ESO}
  {Ecuaciones de primer grado}
  {Practica los tres pasos de las ecuaciones de primer grado: transponer, reducir términos semejantes y despejar la $x$, también con negativos, en 18 ejercicios con soluciones.}

\cabecera

% Colores: rojo, lo que cambia de lado; azul, lo que pasa dividiendo
\newcommand{\cR}[1]{{\color{mpnRed}#1}}\newcommand{\cA}[1]{{\color{mpnBlue}#1}}
\cuadrorepaso
  {%
    \item \textbf{Resolver} es hallar la $x$ que cumple la igualdad. Ejemplo: $5x - 4 = 2x + 8$, que se cumple con $x = 4$.
    \item \textbf{1.º Transponer:} las $x$ a un lado y los números al otro. Lo que \cR{cambia de lado, cambia de signo}.\par
    $5x \cR{{}-2x} = 8 \cR{{}+4}$
    \item \textbf{2.º Reducir términos semejantes:} se suman las $x$ entre sí y los números entre sí.\par
    $3x = 12$
    \item \textbf{3.º Despejar:} el número que \cA{multiplica} a la $x$ pasa \cA{dividiendo}, con su signo.\par
    $x = \dfrac{12}{\cA{3}} = 4$
  }
  {%
    """ + VISTAZO + r"""
  }
  {%
    Resuelve $""" + EJ_ENUN.strip("$") + r"""$:\par\vspace{3pt}
    """ + EJ_SOL + r"""
  }
  {%
    \textbf{1. Pasar sin cambiar el signo:}\par
    en $2x + 3 = 11$, el $3$ pasa restando: $2x = 11 - 3$, no $11 + 3$.\par\vspace{4pt}
    \textbf{2. Perder el signo al despejar:}\par
    en $-2x = 4$, el $-2$ pasa dividiendo con su signo: $x = 4 : (-2) = -2$, no $2$.
  }

% Disposición: \begin{ejercicios}{n} = 2 columnas; [1]{n} = 1 columna; [3]{n} = 3 columnas
\nivel{NIVEL 1 · BÁSICO}{Resuelve · ecuaciones muy sencillas}
\begin{ejercicios}[3]{1}
""" + items(1, 6) + r"""\end{ejercicios}

\nivel{NIVEL 2 · INTERMEDIO}{Resuelve · más términos que transponer y reducir}
\begin{ejercicios}[3]{7}
""" + items(7, 12) + r"""\end{ejercicios}

\nivel{NIVEL 3 · AVANZADO}{Resuelve · con números negativos}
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
assert "leftmargin=17pt" in pre
open(SALIDA, "w", encoding="utf-8", newline="\n").write(pre + zona)
print("escrita", SALIDA)
