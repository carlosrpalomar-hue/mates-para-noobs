"""Escribe la ficha aritmetica-22 (Problemas de porcentajes, 1º ESO). Ficha 2 de las 2 de porcentajes.

Los ejercicios están elegidos a mano; las soluciones las calcula recetas/aritmetica_22.py.
Son problemas: sin huecos.
Uso: python ficha_aritmetica_22.py <tex_con_preambulo> <salida.tex>
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.stdout.reconfigure(encoding="utf-8")
from recetas.aritmetica_22 import EJERCICIOS, solucion

PREAMBULO, SALIDA = sys.argv[1], sys.argv[2]

SOL = {i: solucion(*e) for i, e in EJERCICIOS.items()}
EJ_ENUN, EJ_SOL, _ = solucion("cantidad", "pantalon", 30, 40)


def bloque(titulo, desc, ini, fin_, ncol=2):
    cuerpo = "".join(f"  \\item \\begin{{minipage}}[t]{{\\linewidth}}\\raggedright {SOL[i][1]}\\end{{minipage}}\n\\vspace{{3pt}}\n" for i in range(ini, fin_ + 1))
    return (f"\\nivel{{{titulo}}}{{{desc}}}\n"
            f"\\begin{{multicols}}{{{ncol}}}\\raggedcolumns\\raggedright\\widowpenalty=10000 \\clubpenalty=10000\n"
            f"\\begin{{soluciones}}{{{ini}}}\n" + cuerpo + "\\end{soluciones}\n\\end{multicols}\n\n")


def barra(titulo, partes, pie, ancho=5.0):
    """Barra de porcentajes hecha con cajas de color (sin TikZ): partes = [(fracción, color, texto)]."""
    cajas = "".join(f"\\fcolorbox{{{c}}}{{{c}!18}}{{\\makebox[{ancho * f - 0.08:.2f}cm]{{\\strut\\color{{{c}}}{txt}}}}}"
                    for f, c, txt in partes)
    return (r"{\footnotesize\textbf{" + titulo + r"}}\par\vspace{1pt}"
            + "\n    {\\setlength{\\fboxsep}{1pt}\\scriptsize " + cajas + "}\\par\\vspace{1pt}"
            + "\n    {\\scriptsize " + pie + r"}\par\vspace{5pt}")


VISTAZO = "\n    ".join([
    barra(r"Descuento del 15\%", [(0.85, "mpnGreen", r"pagas el 85\%"), (0.15, "mpnRed", r"15\%")],
          r"Camiseta de 20~€: descuento \textcolor{mpnRed}{3~€}, pagas \textcolor{mpnGreen}{17~€}"),
    barra(r"IVA del 21\%", [(1, "mpnGreen", r"precio: 100\%"), (0.21, "mpnRed", r"21\%")],
          r"600~€ + IVA \textcolor{mpnRed}{126~€} = \textcolor{mpnGreen}{726~€}", ancho=4.2),
    barra(r"Aprueban 20 de 25", [(0.8, "mpnGreen", r"aprueban el 80\%"), (0.2, "mpnRed", r"20\%")],
          r"Suspenden \textcolor{mpnRed}{$25 - 20 = 5$}, que es el \textcolor{mpnRed}{20\%}"),
])

items = lambda a, b: "".join(f"  \\item {SOL[i][0]}\n" for i in range(a, b + 1))

zona = r"""\begin{document}

% =====================================================================
%  ZONA EDITABLE: rellenar solo lo marcado con [ ... ]
% =====================================================================
% Organización interna (no se imprime): Ficha Nº 102 · aritmetica-22

\datosficha
  {Aritmética y Números}
  {1º ESO}
  {Problemas de porcentajes}
  {Resuelve problemas de descuentos, IVA y de la vida diaria: el porcentaje de una cantidad, la cantidad que falta y el porcentaje que falta, en 18 ejercicios con soluciones.}

\cabecera

% Colores del repaso: porcentaje azul, cantidad verde, resultado rojo
\newcommand{\cP}[1]{{\color{mpnBlue}#1}}\newcommand{\cC}[1]{{\color{mpnGreen}#1}}\newcommand{\cR}[1]{{\color{mpnRed}#1}}
\cuadrorepaso
  {%
    \item \textbf{Lo primero, busca los datos:} uno de los tres falta.\par
    $\cP{\text{porcentaje}\%}$ de $\cC{\text{cantidad}} = \cR{\text{resultado}}$\par
    $\cP{30\%}$ de $\cC{70} = \cR{21}$
    \item \textbf{Si falta el resultado:}\par
    $\cR{\text{resultado}} = \dfrac{\cP{\text{porcentaje}} \cdot \cC{\text{cantidad}}}{100}$
    \item \textbf{Si falta la cantidad:}\par
    $\cC{\text{cantidad}} = \dfrac{\cR{\text{resultado}} \cdot 100}{\cP{\text{porcentaje}}}$
    \item \textbf{Si falta el porcentaje:}\par
    $\cP{\text{porcentaje}} = \dfrac{\cR{\text{resultado}} \cdot 100}{\cC{\text{cantidad}}}$
  }
  {%
""" + VISTAZO + r"""
  }
  {%
    """ + EJ_ENUN + r"""\par\vspace{3pt}
    """ + EJ_SOL + r"""
  }
  {%
    \textbf{1. Contestar con el descuento:}\par
    si piden lo que pagas, no es el descuento: $20 - 3 = 17$~€.\par\vspace{4pt}
    \textbf{2. Usar la parte que no es:}\par
    si aprueban $20$ de $25$ y piden los que suspenden, primero $25 - 20 = 5$.
  }

% Disposición: \begin{ejercicios}{n} = 2 columnas; [1]{n} = 1 columna; [3]{n} = 3 columnas
\nivel{NIVEL 1 · BÁSICO}{Falta el resultado: calcula el porcentaje de la cantidad}
\begin{ejercicios}[1]{1}
""" + items(1, 6) + r"""\end{ejercicios}

\nivel{NIVEL 2 · INTERMEDIO}{Falta la cantidad}
\begin{ejercicios}[1]{7}
""" + items(7, 12) + r"""\end{ejercicios}

\nivel{NIVEL 3 · AVANZADO}{Falta el porcentaje}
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
