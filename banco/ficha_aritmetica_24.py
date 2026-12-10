"""Escribe la ficha aritmetica-24 (Reducir a común denominador y comparar fracciones, 1º ESO).
2.ª de las 5 fichas de fracciones de 1º. Tema nuevo (sin ficha antigua ni vídeo).

Los ejercicios están elegidos a mano; las soluciones las calcula recetas/aritmetica_24.py.
Uso: python ficha_aritmetica_24.py <tex_con_preambulo> <salida.tex>
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.stdout.reconfigure(encoding="utf-8")
from recetas.aritmetica_24 import EJERCICIOS, flechas, ftex, solucion

PREAMBULO, SALIDA = sys.argv[1], sys.argv[2]

SOL = {i: solucion(*e) for i, e in EJERCICIOS.items()}
EJ_ENUN, EJ_SOL, _ = solucion("ordena", ((3, 4), (5, 8), (1, 2)))


def ver(i):
    """Solo las fracciones: se resuelven en el cuaderno (sin puntos ni cuadros)."""
    tipo, fs = EJERCICIOS[i]
    if tipo == "compara":
        (a, b), (c, d) = fs
        return f"${ftex(a, b)}$ \\ y \\ ${ftex(c, d)}$"
    return "$" + ", \\quad ".join(ftex(a, b) for a, b in fs) + "$"


def bloque(titulo, desc, ini, fin_, ncol=2):
    cuerpo = "".join(f"  \\item \\begin{{minipage}}[t]{{\\linewidth}}\\raggedright {SOL[i][1]}\\end{{minipage}}\n\\vspace{{4pt}}\n"
                     for i in range(ini, fin_ + 1))
    return (f"\\nivel{{{titulo}}}{{{desc}}}\n"
            f"\\begin{{multicols}}{{{ncol}}}\\raggedcolumns\\raggedright\\widowpenalty=10000 \\clubpenalty=10000\n"
            f"\\begin{{soluciones}}{{{ini}}}\n" + cuerpo + "\\end{soluciones}\n\\end{multicols}\n\n")


items = lambda a, b: "".join(f"  \\item {ver(i)}\n" for i in range(a, b + 1))


def barra(n, k, ancho=3.0, color="mpnBlue!35"):
    w = ancho / n
    cajas = "".join(f"\\fcolorbox{{mpnSlate}}{{{color if j < k else 'white'}}}{{\\makebox[{w - 0.03:.3f}cm]{{\\rule{{0pt}}{{7pt}}}}}}"
                    for j in range(n))
    return f"{{\\setlength{{\\fboxsep}}{{0pt}}\\setlength{{\\fboxrule}}{{0.4pt}}{cajas}}}"


def chip(c, s):
    return f"\\fcolorbox{{{c}}}{{{c}!12}}{{\\color{{{c}}}{s}}}"


VISTAZO = (r"{\footnotesize\textbf{Comparar $\frac{2}{3}$ y $\frac{3}{4}$}}\par\vspace{3pt}"
           "\n    {\\scriptsize m.c.m.$(3, 4) = 12$\\par\\vspace{2pt}"
           r"{\renewcommand{\arraystretch}{1.9}$\begin{array}{@{}r@{\;}l@{}}"
           + flechas(2, 3, 12) + r" & \qquad " + flechas(3, 4, 12)
           + r"\end{array}$}\par\vspace{2pt}"
           r"{\color{mpnBlue}abajo: el m.c.m. entre el denominador}\par{\color{mpnGreen}arriba: ese número por el numerador}\par\vspace{2pt}"
           r"$8 < 9 \;\to\; \dfrac{2}{3} < \dfrac{3}{4}$}\par\vspace{5pt}"
           "\n    {\\footnotesize\\textbf{Con barras de 12 partes}}\\par\\vspace{2pt}"
           "\n    {\\scriptsize\\begin{tabular}{@{}l@{\\ \\ }c@{}}\n      "
           + barra(12, 8) + r" & $\frac{8}{12} = \frac{2}{3}$ \\[4pt]" + "\n      "
           + barra(12, 9) + r" & $\frac{9}{12} = \frac{3}{4}$" + "\n    \\end{tabular}}\\par\\vspace{3pt}"
           "\n    {\\scriptsize Mismo denominador: \\textbf{mayor numerador, mayor fracción}.}")

zona = r"""\begin{document}

% =====================================================================
%  ZONA EDITABLE: rellenar solo lo marcado con [ ... ]
% =====================================================================
% Organización interna (no se imprime): Ficha Nº 107 · aritmetica-24

\datosficha
  {Aritmética y Números}
  {1º ESO}
  {Reducir a común denominador y comparar fracciones}
  {Reduce fracciones a común denominador con el m.c.m., compáralas y ordénalas de menor a mayor, también con números enteros, en 18 ejercicios con soluciones.}

\cabecera

\newcommand{\ejA}{$\dfrac{3}{4} """ + flechas(3, 4, 12).split(r"\dfrac{3}{4} ", 1)[1] + r"""$ \quad $\dfrac{5}{6} """ + flechas(5, 6, 12).split(r"\dfrac{5}{6} ", 1)[1] + r"""$}
\newcommand{\ejB}{$\dfrac{9}{12} < \dfrac{10}{12}$, así que $\dfrac{3}{4} < \dfrac{5}{6}$}
\cuadrorepaso
  {%
    \item \textbf{Común denominador:} es el m.c.m. de los denominadores. Para $\frac{3}{4}$ y $\frac{5}{6}$: múltiplos de $4$: $4, 8, {\color{mpnBlue}12}$; de $6$: $6, {\color{mpnBlue}12}$. m.c.m.$(4, 6) = 12$.
    \item \textbf{Transformar cada fracción:} abajo, el m.c.m. entre el denominador ({\color{mpnBlue}$12 : 4 = 3$}); arriba, ese número por el numerador ({\color{mpnGreen}$3 \cdot 3 = 9$}):\par\vspace{2pt}\ejA
    \item \textbf{Mismo denominador:} es mayor la de mayor numerador: $\frac{7}{12} > \frac{5}{12}$, porque $7 > 5$.
    \item \textbf{Distinto denominador:} redúcelas a común denominador y compara los numeradores:\par\vspace{2pt}\ejB.\par Un entero se escribe como fracción: $2 = \frac{6}{3}$.
  }
  {%
    """ + VISTAZO + r"""
  }
  {%
    """ + EJ_ENUN + r"""\par\vspace{3pt}
    """ + EJ_SOL + r"""
  }
  {%
    \textbf{1. Multiplicar solo el denominador:}\par
    $\frac{3}{4} = \frac{3}{12}$ está mal: el numerador también cambia: $12 : 4 \cdot 3 = 9$, así que $\frac{9}{12}$.\par\vspace{4pt}
    \textbf{2. Creer que $\frac{1}{5}$ es mayor que $\frac{1}{3}$ porque $5 > 3$:}\par
    con el mismo numerador, cuantas más partes, más pequeñas: $\frac{1}{5} < \frac{1}{3}$.
  }

% Disposición: \begin{ejercicios}{n} = 2 columnas; [1]{n} = 1 columna; [3]{n} = 3 columnas
\nivel{NIVEL 1 · BÁSICO}{Compara (1 y 2) · reduce a común denominador (3 al 6)}
\begin{ejercicios}[3]{1}
""" + items(1, 6) + r"""\end{ejercicios}

\nivel{NIVEL 2 · INTERMEDIO}{Reduce a común denominador (7 al 9) · compara (10 al 12)}
\begin{ejercicios}[3]{7}
""" + items(7, 12) + r"""\end{ejercicios}

\nivel{NIVEL 3 · AVANZADO}{Ordena de menor a mayor (13, 14, 15 y 18) · compara (16 y 17)}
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
