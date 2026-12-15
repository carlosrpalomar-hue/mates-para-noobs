"""Escribe la ficha funciones-18 (Repaso de límites, asíntotas y continuidad, 2º Bachillerato). Ficha Nº 184, sin vídeo.

Repaso pedido a partir de la ficha del tema 4 del usuario, con ejercicios nuevos.
Soluciones: por parejas lado a lado, o en fila con su gráfica (TikZ) a la derecha en las de asíntotas y continuidad.
Uso: python ficha_funciones_18.py <tex_con_preambulo> <salida.tex>
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.stdout.reconfigure(encoding="utf-8")
from recetas.funciones_18 import EJEMPLO, EJERCICIOS, solucion

PREAMBULO, SALIDA = sys.argv[1], sys.argv[2]

SOL = {i: solucion(*e) for i, e in EJERCICIOS.items()}
EJ = solucion(*EJEMPLO)


def par(i, j):
    return (f"  \\setcounter{{enumi}}{{{i - 1}}}\\item \\begin{{minipage}}[t]{{0.47\\linewidth}}\\raggedright {SOL[i][1]}\\end{{minipage}}\\hfill"
            f"\\begin{{minipage}}[t]{{0.5\\linewidth}}\\leavevmode\\refstepcounter{{enumi}}\\makebox[16pt][l]{{\\textbf{{\\color{{mpnNavy}}\\arabic{{enumi}}.}}}}"
            f"\\begin{{minipage}}[t]{{\\dimexpr\\linewidth-16pt\\relax}}\\raggedright {SOL[j][1]}\\end{{minipage}}\\end{{minipage}}\n\\vspace{{6pt}}\n")


def fila(i):
    return (f"  \\setcounter{{enumi}}{{{i - 1}}}\\item \\begin{{minipage}}[t]{{0.62\\linewidth}}\\raggedright {SOL[i][1]}\\end{{minipage}}\\hfill"
            f"\\begin{{minipage}}[t]{{0.34\\linewidth}}\\centering\n{SOL[i][3]}\n\\end{{minipage}}\n\\vspace{{6pt}}\n")


def bloque(titulo, desc, ini, filas):
    cuerpo = "  \\filbreak\n".join(par(*f) if len(f) == 2 else fila(*f) for f in filas)
    return f"\\nivel{{{titulo}}}{{{desc}}}\n\\begin{{soluciones}}{{{ini}}}\n" + cuerpo + "\\end{soluciones}\n\\filbreak\n\n"


items = lambda a, b: "".join(f"  \\item {SOL[i][0]}\n" for i in range(a, b + 1))
items_caja = lambda a, b: "".join(f"  \\item \\parbox[t]{{\\linewidth}}{{\\raggedright {SOL[i][0]}}}\n" for i in range(a, b + 1))

V, A, R = (lambda t: rf"{{\color{{mpnGreen}}{t}}}"), (lambda t: rf"{{\color{{mpnBlue}}{t}}}"), (lambda t: rf"{{\color{{mpnRed}}{t}}}")
VISTAZO = (r"{\footnotesize\textbf{Cada indeterminación, su truco}}\par\vspace{3pt}"
           r"{\footnotesize\renewcommand{\arraystretch}{1.25}\begin{tabular}{@{}l@{\;$\to$\;}l@{}}"
           r"$\frac{0}{0}$ & " + V("factorizar o conjugado") + r"\\"
           r"$\frac{\infty}{\infty}$ & " + A("mayor grado") + r"\\"
           r"$\infty - \infty$ & " + R("conjugado") + r"\end{tabular}}"
           r"\par\vspace{6pt}{\footnotesize\textbf{Continua en $x = a$}}\par\vspace{3pt}"
           r"$\lim\limits_{x \to a^-} f = \lim\limits_{x \to a^+} f = " + V(r"f(a)") + r"$")

zona = r"""\begin{document}

% =====================================================================
%  ZONA EDITABLE: rellenar solo lo marcado con [ ... ]
% =====================================================================
% Organización interna (no se imprime): Ficha Nº 184 · funciones-18

\datosficha
  {Funciones y Límites}
  {2º Bachillerato}
  {Repaso de límites, asíntotas y continuidad}
  {Resuelve indeterminaciones, halla asíntotas y estudia la continuidad con parámetros, en 18 ejercicios con soluciones.}

\cabecera

\cuadrorepaso
  {%
    \item \textbf{Indeterminación $0/0$:} factoriza (Ruffini) y simplifica el factor que se anula. Con raíces, multiplica por el conjugado.
    \item \textbf{En el infinito:} en un cociente mandan los términos de mayor grado. $\infty - \infty$ con raíces se resuelve con el conjugado.
    \item \textbf{Asíntotas:} vertical $x = a$ si el límite en $a$ es $\pm\infty$; horizontal $y = k$ si el límite en $\pm\infty$ es $k$; oblicua si el grado de arriba es uno más.
    \item \textbf{Continuidad en $a$:} los dos laterales valen $f(a)$. Si el límite existe y no vale $f(a)$, es evitable; si los laterales difieren, salto finito; si uno es infinito, salto infinito.
  }
  {%
    """ + VISTAZO + r"""
  }
  {%
    $\displaystyle\lim_{x \to 2}\frac{x^2 - 3x + 2}{x^2 - 4}$\par\vspace{3pt}
    \textbf{1.} Sustituimos: sale $\frac{0}{0}$.\par
    \textbf{2.} Factorizamos: $\frac{(x - 2)(x - 1)}{(x - 2)(x + 2)}$.\par
    \textbf{3.} Simplificamos y sustituimos: $\frac{2 - 1}{2 + 2}$.\par\vspace{2pt}
    Solución: """ + EJ[2] + r""".
  }
  {%
    \textbf{1. Creer que todo cero del denominador es una asíntota:} si también anula el numerador, calcula el límite: puede ser un agujero (evitable).\par\vspace{5pt}
    \textbf{2. Hacer $\infty - \infty = 0$:} es una indeterminación. Con raíces, multiplica y divide por el conjugado.
  }

% Disposición: \begin{ejercicios}{n} = 2 columnas; [1]{n} = 1 columna; [3]{n} = 3 columnas
\nivel{NIVEL 1 · BÁSICO}{Calcula · indeterminaciones $0/0$, $\infty/\infty$ e $\infty - \infty$}
\begin{ejercicios}[3]{1}
""" + items(1, 6) + r"""\end{ejercicios}

\nivel{NIVEL 2 · INTERMEDIO}{Límites con potencias y parámetros, y asíntotas}
\begin{ejercicios}{7}
""" + items_caja(7, 12) + r"""\end{ejercicios}

\nivel{NIVEL 3 · AVANZADO}{Continuidad: clasifica las discontinuidades y halla los parámetros}
\begin{ejercicios}[1]{13}
""" + items(13, 18) + r"""\end{ejercicios}

% Cuadro de soluciones finales, justo después del Nivel 3
% SOLO el resultado de cada ejercicio, sin desarrollo
\filbreak
\cuadroresumen[\footnotesize]
"""
for a, b in ((1, 6), (7, 12), (13, 18)):
    zona += "  {%\n" + "".join(f"    \\item {SOL[i][2]}\n" for i in range(a, b + 1)) + "  }\n"
zona += "\n% Sin saltos de página manuales: las soluciones paso a paso siguen justo después del cuadro resumen\n\\filbreak\n\\cabecerasoluciones\n\n"
zona += bloque("SOLUCIONES · NIVEL 1 · BÁSICO", "Ejercicios 1 al 6", 1, [(1, 2), (3, 4), (5, 6)])
zona += bloque("SOLUCIONES · NIVEL 2 · INTERMEDIO", "Ejercicios 7 al 12", 7, [(7, 8), (9,), (10,), (11,), (12,)])
zona += bloque("SOLUCIONES · NIVEL 3 · AVANZADO", "Ejercicios 13 al 18", 13, [(13,), (14,), (15, 16), (17, 18)])
zona += "\\end{document}\n"

pre = open(PREAMBULO, encoding="utf-8").read()
pre = pre[:pre.index(r"\begin{document}")]
assert "leftmargin=17pt" in pre
open(SALIDA, "w", encoding="utf-8", newline="\n").write(pre + zona)
print("escrita", SALIDA)
