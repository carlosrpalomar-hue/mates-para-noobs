"""Escribe la ficha aritmetica-25 (Suma y resta de fracciones, 1º ESO).
3.ª de las 5 fichas de fracciones de 1º. Sustituye en 1º a la Nº 81 (que queda para 2º). Sin vídeo.

Los ejercicios están elegidos a mano; las soluciones las calcula recetas/aritmetica_25.py.
Uso: python ficha_aritmetica_25.py <tex_con_preambulo> <salida.tex>
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.stdout.reconfigure(encoding="utf-8")
from recetas.aritmetica_24 import flechas
from recetas.aritmetica_25 import EJERCICIOS, enunciado, solucion

PREAMBULO, SALIDA = sys.argv[1], sys.argv[2]

SOL = {i: solucion(*e) for i, e in EJERCICIOS.items()}
EJ_ENUN, EJ_SOL, _ = solucion("opera", "5/6 + 1/4")


def ver(i):
    """Solo la expresión: se resuelve en el cuaderno (sin puntos ni cuadros)."""
    return f"${enunciado(*EJERCICIOS[i])}$"


def bloque(titulo, desc, ini, fin_, ncol=2):
    cuerpo = "".join(f"  \\item \\begin{{minipage}}[t]{{\\linewidth}}\\raggedright {SOL[i][1]}\\end{{minipage}}\n\\vspace{{4pt}}\n"
                     for i in range(ini, fin_ + 1))
    return (f"\\nivel{{{titulo}}}{{{desc}}}\n"
            f"\\begin{{multicols}}{{{ncol}}}\\raggedcolumns\\raggedright\\widowpenalty=10000 \\clubpenalty=10000\n"
            f"\\begin{{soluciones}}{{{ini}}}\n" + cuerpo + "\\end{soluciones}\n\\end{multicols}\n\n")


items = lambda a, b: "".join(f"  \\item {ver(i)}\n" for i in range(a, b + 1))


def barra(n, partes, ancho=3.0):
    """Barra de n casillas; partes = [(cuántas, color), ...] y el resto en blanco."""
    w = ancho / n
    colores = [c for k, c in partes for _ in range(k)]
    colores += ["white"] * (n - len(colores))
    cajas = "".join(f"\\fcolorbox{{mpnSlate}}{{{c}}}{{\\makebox[{w - 0.03:.3f}cm]{{\\rule{{0pt}}{{7pt}}}}}}" for c in colores)
    return f"{{\\setlength{{\\fboxsep}}{{0pt}}\\setlength{{\\fboxrule}}{{0.4pt}}{cajas}}}"


VISTAZO = (r"{\footnotesize\textbf{Mismo denominador}}\par\vspace{2pt}"
           "\n    {\\scriptsize " + barra(8, [(3, "mpnBlue!45"), (2, "mpnGreen!45")])
           + r"\par\vspace{2pt}$\dfrac{{\color{mpnBlue}3}}{8} + \dfrac{{\color{mpnGreen}2}}{8} = \dfrac{{\color{mpnBlue}3} + {\color{mpnGreen}2}}{8} = \dfrac{5}{8}$}\par\vspace{5pt}"
           "\n    {\\footnotesize\\textbf{Distinto denominador: $\\frac{1}{2} + \\frac{1}{3}$}}\\par\\vspace{2pt}"
           "\n    {\\scriptsize m.c.m.$(2, 3) = 6$\\par\\vspace{1pt}"
           r"{\renewcommand{\arraystretch}{1.9}$\begin{array}{@{}r@{\;}l@{}}"
           + flechas(1, 2, 6) + r" & \qquad " + flechas(1, 3, 6)
           + r"\end{array}$}\par\vspace{1pt}"
           r"$\dfrac{3}{6} + \dfrac{2}{6} = \dfrac{5}{6}$}\par\vspace{5pt}"
           "\n    {\\footnotesize\\textbf{Paréntesis: regla de los signos}}\\par\\vspace{2pt}"
           r"{\scriptsize$\dfrac{1}{4} {\color{mpnRed}-} \left({\color{mpnRed}-}\dfrac{2}{3}\right) = \dfrac{1}{4} {\color{mpnGreen}+} \dfrac{2}{3}$}")

zona = r"""\begin{document}

% =====================================================================
%  ZONA EDITABLE: rellenar solo lo marcado con [ ... ]
% =====================================================================
% Organización interna (no se imprime): Ficha Nº 108 · aritmetica-25

\datosficha
  {Aritmética y Números}
  {1º ESO}
  {Suma y resta de fracciones}
  {Suma y resta fracciones con el mismo y con distinto denominador, con números enteros y con negativos, en 18 ejercicios con soluciones.}

\cabecera

\newcommand{\ejA}{$\dfrac{1}{2} + \dfrac{1}{3} = \dfrac{3}{6} + \dfrac{2}{6} = \dfrac{5}{6}$}
\newcommand{\ejB}{$\dfrac{2}{6} - \dfrac{5}{6} = \dfrac{2 - 5}{6} = -\dfrac{3}{6}$}
\cuadrorepaso
  {%
    \item \textbf{Mismo denominador:} sumamos o restamos los numeradores y dejamos el mismo denominador: $\frac{2}{7} + \frac{3}{7} = \frac{5}{7}$.
    \item \textbf{Distinto denominador:} primero, común denominador con el m.c.m. y las flechas; después, como en la clave 1:\par\vspace{2pt}\ejA
    \item \textbf{Enteros y negativos:} un entero es una fracción con denominador 1: $2 = \frac{2}{1}$. Si el numerador sale negativo, la fracción es negativa:\par\vspace{2pt}\ejB
    \item \textbf{Paréntesis y simplificar:} quitamos los paréntesis con la regla de los signos: $-\left(-\frac{2}{3}\right) = +\frac{2}{3}$. Al final, simplificamos: $\frac{3}{12} = \frac{1}{4}$.
  }
  {%
    """ + VISTAZO + r"""
  }
  {%
    Calcula: $""" + enunciado("opera", "5/6 + 1/4") + r"""$\par\vspace{3pt}
    """ + EJ_SOL + r"""
  }
  {%
    \textbf{1. Sumar arriba y abajo:} $\dfrac{1}{2} + \dfrac{1}{3}$ no es $\dfrac{2}{5}$.\par
    Primero, común denominador: $\dfrac{3}{6} + \dfrac{2}{6} = \dfrac{5}{6}$.\par\vspace{4pt}
    \textbf{2. Restar el entero al numerador:} $2 - \dfrac{3}{5}$ no es $-\dfrac{1}{5}$.\par
    El $2$ se escribe $\dfrac{10}{5}$: $\dfrac{10}{5} - \dfrac{3}{5} = \dfrac{7}{5}$.
  }

% Disposición: \begin{ejercicios}{n} = 2 columnas; [1]{n} = 1 columna; [3]{n} = 3 columnas
\nivel{NIVEL 1 · BÁSICO}{Calcula y simplifica · mismo denominador (1 al 3) · un denominador es múltiplo del otro (4 al 6)}
\begin{ejercicios}[3]{1}
""" + items(1, 6) + r"""\end{ejercicios}

\nivel{NIVEL 2 · INTERMEDIO}{Calcula y simplifica · con el m.c.m., con enteros, con cuatro fracciones y con resultado negativo}
\begin{ejercicios}[3]{7}
""" + items(7, 12) + r"""\end{ejercicios}

\nivel{NIVEL 3 · AVANZADO}{Calcula y simplifica · fracciones negativas, paréntesis y cuatro fracciones}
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
