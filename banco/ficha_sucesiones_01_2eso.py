"""Escribe la ficha sucesiones-01-2eso (Progresiones aritméticas: término general, 2º ESO).

Adaptación a 2º de la ficha sucesiones-01 (3º), del mismo vídeo (UnhS3NvLpuA), sin repetir sus ejercicios.
Las soluciones las hace recetas/sucesiones_01_2eso.py.
Uso: python ficha_sucesiones_01_2eso.py <tex_con_preambulo> <salida.tex>
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.stdout.reconfigure(encoding="utf-8")
from recetas.sucesiones_01_2eso import EJERCICIOS, solucion

PREAMBULO, SALIDA = sys.argv[1], sys.argv[2]

SOL = {i: solucion(e) for i, e in EJERCICIOS.items()}
EJ_ENUN, EJ_SOL, _ = solucion(("general", (6, 10, 14, 18), 20))


def bloque(titulo, desc, ini, fin_, cols=2):
    cuerpo = "".join(f"  \\item \\begin{{minipage}}[t]{{\\linewidth}}\\raggedright {SOL[i][1]}\\end{{minipage}}\n\\vspace{{4pt}}\n"
                     for i in range(ini, fin_ + 1))
    return (f"\\needspace{{15\\baselineskip}}\n\\nivel{{{titulo}}}{{{desc}}}\n"
            f"\\begin{{multicols}}{{{cols}}}\\raggedcolumns\\raggedright\\widowpenalty=10000 \\clubpenalty=10000\n"
            f"\\begin{{soluciones}}{{{ini}}}\n" + cuerpo + "\\end{soluciones}\n\\end{multicols}\n\n")


items = lambda a, b: "".join(f"  \\item {SOL[i][0]}\n" for i in range(a, b + 1))
items2 = lambda a, b: "".join(f"  \\item \\parbox[t]{{\\linewidth}}{{\\raggedright {SOL[i][0]}}}\n" for i in range(a, b + 1))

G = lambda t: rf"\xrightarrow{{\color{{mpnGreen}}{t}}}"
VISTAZO = (r"{\footnotesize\textbf{Cada salto suma $d$}}\par\vspace{4pt}"
           r"$6 " + G("+4") + " 10 " + G("+4") + " 14 " + G("+4") + r" 18$\par\vspace{1pt}"
           r"{\scriptsize $a_1 \qquad\;\; a_2 \qquad\;\; a_3 \qquad\;\; a_4$}\par\vspace{5pt}"
           r"{\footnotesize\textbf{De $a_1$ a $a_n$ hay $n - 1$ saltos}}\par\vspace{2pt}"
           r"$a_n = 6 + (n - 1) \cdot 4 = {\color{mpnBlue}4n + 2}$\par\vspace{2pt}"
           r"{\footnotesize $a_{20} = 4 \cdot 20 + 2 = 82$}")

zona = r"""\begin{document}

% =====================================================================
%  ZONA EDITABLE: rellenar solo lo marcado con [ ... ]
% =====================================================================
% Organización interna (no se imprime): Ficha Nº 132 · sucesiones-01 (2º ESO)

\datosficha
  {Sucesiones y Progresiones}
  {2º ESO}
  {Progresiones aritméticas: término general}
  {Descubre la regla de una sucesión, calcula la diferencia $d$ y el término general $a_n$, y resuelve problemas, en 18 ejercicios con soluciones.}

\cabecera

\cuadrorepaso
  {%
    \item \textbf{Sucesión:} una lista ordenada de números. $a_n$ es el término que ocupa el lugar $n$: $a_1$ el primero, $a_2$ el segundo\ldots
    \item \textbf{Progresión aritmética:} cada término es el anterior más una cantidad fija, la diferencia $d = a_2 - a_1$. Si $d < 0$, la sucesión baja.
    \item \textbf{Término general:} $a_n = a_1 + (n - 1) \cdot d$. Con él se calcula cualquier término sin escribir toda la lista.
    \item \textbf{¿Es un término?:} iguala $a_n$ al número y despeja $n$. Si $n$ sale natural, sí lo es; si no, no.
  }
  {%
    """ + VISTAZO + r"""
  }
  {%
    """ + EJ_ENUN + r"""\par\vspace{3pt}
    """ + EJ_SOL + r"""
  }
  {%
    \textbf{1. Multiplicar $d$ por $n$:} de $a_1$ a $a_{20}$ hay $19$ saltos, no $20$: el factor es $(n - 1)$.\par\vspace{6pt}
    \textbf{2. Confundir lugar y valor:} $a_3$ es el número que está en el tercer lugar, no el número $3$.
  }

% Disposición: \begin{ejercicios}{n} = 2 columnas; [1]{n} = 1 columna; [3]{n} = 3 columnas
\nivel{NIVEL 1 · BÁSICO}{Escribe los tres términos siguientes y explica la regla}
\begin{ejercicios}[3]{1}
""" + items(1, 6) + r"""\end{ejercicios}

\nivel{NIVEL 2 · INTERMEDIO}{Calcula términos, la diferencia $d$ y el término general $a_n$}
\begin{ejercicios}{7}
""" + items2(7, 12) + r"""\end{ejercicios}

\nivel{NIVEL 3 · AVANZADO}{Resuelve · problemas con progresiones aritméticas}
\begin{ejercicios}{13}
""" + items2(13, 18) + r"""\end{ejercicios}

% Cuadro de soluciones finales, justo después del Nivel 3
% SOLO el resultado de cada ejercicio, sin desarrollo
\cuadroresumen[\footnotesize]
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
open(SALIDA, "w", encoding="utf-8", newline="\n").write(pre + zona)
print("escrita", SALIDA)
