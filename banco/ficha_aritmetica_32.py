"""Escribe la ficha aritmetica-32 (Números decimales y fracción generatriz, 2º/3º ESO). Ficha Nº 126.

Los ejercicios están elegidos a mano; las soluciones las calcula recetas/aritmetica_32.py.
Uso: python ficha_aritmetica_32.py <tex_con_preambulo> <salida.tex>
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.stdout.reconfigure(encoding="utf-8")
from recetas.aritmetica_32 import EJERCICIOS, solucion, E, MACROS

PREAMBULO, SALIDA = sys.argv[1], sys.argv[2]

SOL = {i: solucion(e) for i, e in EJERCICIOS.items()}
EJ_ENUN, EJ_SOL, _ = solucion(E("gen", d=("0", "58", "3")))


def bloque(titulo, desc, ini, fin_, ncol=2):
    cuerpo = "".join(f"  \\item \\begin{{minipage}}[t]{{\\linewidth}}\\raggedright {SOL[i][1]}\\end{{minipage}}\n\\vspace{{3pt}}\n"
                     for i in range(ini, fin_ + 1))
    if ncol == 1:
        return f"\\nivel{{{titulo}}}{{{desc}}}\n\\begin{{soluciones}}{{{ini}}}\n" + cuerpo + "\\end{soluciones}\n\n"
    return (f"\\nivel{{{titulo}}}{{{desc}}}\n"
            f"\\begin{{multicols}}{{{ncol}}}\\raggedcolumns\\raggedright\\widowpenalty=10000 \\clubpenalty=10000\n"
            f"\\begin{{soluciones}}{{{ini}}}\n" + cuerpo + "\\end{soluciones}\n\\end{multicols}\n\n")


items = lambda a, b: "".join(f"  \\item {SOL[i][0]}\n" for i in range(a, b + 1))

A = lambda x: f"{{\\color{{mpnBlue}}{x}}}"
B = lambda x: f"{{\\color{{mpnGreen}}{x}}}"
C = lambda x: f"{{\\color{{mpnAmberText}}{x}}}"
G = lambda x: f"{{\\color{{mpnMuted}}{x}}}"
VISTAZO = (r"{\footnotesize\textbf{Tres tipos de decimal}}\par\vspace{2pt}"
           r"{\footnotesize\renewcommand{\arraystretch}{1.25}$\begin{array}{@{}l@{\quad}l@{}}"
           r"0{,}75 & \text{exacto}\\ 0{,}\per{6} = 0{,}666\ldots & \text{periódico puro}\\ "
           r"0{,}8\per{3} = 0{,}8333\ldots & \text{periódico mixto}\end{array}$}\par\vspace{5pt}"
           r"{\footnotesize\textbf{Fracción generatriz}}\par\vspace{2pt}"
           r"{\footnotesize$0{,}8\per{3} = \dfrac{" + A("83") + " - " + C("8") + "}{" + B("9") + G("0") + r"}"
           r" = \dfrac{75}{90} = \boldsymbol{\dfrac{5}{6}}$}\par\vspace{2pt}"
           r"{\scriptsize " + B("un 9 por cifra del periodo") + ", " + G("un 0 por cifra de antes") + r"}")

zona = r"""\begin{document}

% =====================================================================
%  ZONA EDITABLE: rellenar solo lo marcado con [ ... ]
% =====================================================================
% Organización interna (no se imprime): Ficha Nº 126 · aritmetica-32

\datosficha
  {Aritmética y Números}
  {2º/3º ESO}
  {Números decimales y fracción generatriz}
  {Pasa fracciones a decimal y di si son exactos o periódicos, halla la fracción generatriz de decimales exactos y periódicos, también largos y negativos, en 18 ejercicios con soluciones.}

\cabecera

\cuadrorepaso
  {%
    \item \textbf{De fracción a decimal:} se divide el numerador entre el denominador. Si el resto llega a $0$, es exacto; si se repite un resto, es periódico.
    \item \textbf{Tipos:} exacto ($0{,}75$); periódico puro, si el periodo empieza justo tras la coma ($0{,}\per{6}$); mixto, si antes hay otras cifras, el anteperiodo ($0{,}8\per{3}$).
    \item \textbf{Fracción generatriz:} arriba, el número sin coma menos lo de antes del periodo; abajo, un 9 por cifra del periodo y un 0 por cifra del anteperiodo. Después se simplifica.
    \item \textbf{Ceros y negativos:} los ceros cuentan como cifras: en $0{,}0\per{45}$ hay una cifra antes del periodo. Si es negativo, se hace sin el signo y se pone delante.
  }
  {%
    """ + VISTAZO + r"""
  }
  {%
    Halla la fracción generatriz de $0{,}58\per{3}$.\par\vspace{3pt}
    """ + EJ_SOL + r"""
  }
  {%
    \textbf{1. Poner un 9 por cada decimal:} $0{,}8\per{3}$ no es $\frac{83}{99}$, que sería $0{,}\per{83}$. Solo el $3$ se repite: $\frac{83 - 8}{90}$.\par\vspace{5pt}
    \textbf{2. Olvidar restar lo de antes del periodo:} $2{,}\per{45}$ no es $\frac{245}{99}$. Hay que restar el $2$: $\frac{245 - 2}{99} = \frac{27}{11}$.
  }

% Disposición: \begin{ejercicios}{n} = 2 columnas; [1]{n} = 1 columna; [3]{n} = 3 columnas
\nivel{NIVEL 1 · BÁSICO}{Pasa a decimal con la división y di si es exacto, periódico puro o periódico mixto}
\begin{ejercicios}[3]{1}
""" + items(1, 6) + r"""\end{ejercicios}

\nivel{NIVEL 2 · INTERMEDIO}{Halla la fracción generatriz y simplifícala}
\begin{ejercicios}[3]{7}
""" + items(7, 12) + r"""\end{ejercicios}

\nivel{NIVEL 3 · AVANZADO}{Halla la fracción generatriz · periodos largos, ceros y negativos}
\begin{ejercicios}[3]{13}
""" + items(13, 18) + r"""\end{ejercicios}

% Cuadro de soluciones finales, justo después del Nivel 3
% SOLO el resultado de cada ejercicio, sin desarrollo
\cuadroresumen
"""
for a, b in ((1, 6), (7, 12), (13, 18)):
    zona += "  {%\n" + "".join(f"    \\item {SOL[i][2]}\n" for i in range(a, b + 1)) + "  }\n"
zona += "\n% Sin saltos de página manuales: las soluciones paso a paso siguen justo después del cuadro resumen\n\\cabecerasoluciones\n\n"
zona += bloque("SOLUCIONES · NIVEL 1 · BÁSICO", "Ejercicios 1 al 6", 1, 6, 3)
zona += bloque("SOLUCIONES · NIVEL 2 · INTERMEDIO", "Ejercicios 7 al 12", 7, 12)
zona += bloque("SOLUCIONES · NIVEL 3 · AVANZADO", "Ejercicios 13 al 18", 13, 18)
zona += "\\end{document}\n"

pre = open(PREAMBULO, encoding="utf-8").read()
pre = pre[:pre.index(r"\begin{document}")]
assert "leftmargin=17pt" in pre
open(SALIDA, "w", encoding="utf-8", newline="\n").write(pre + MACROS + "\n" + zona)
print("escrita", SALIDA)
