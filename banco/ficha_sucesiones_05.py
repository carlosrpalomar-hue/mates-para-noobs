"""Escribe la ficha sucesiones-05 (Progresiones geométricas, 3º ESO). Ficha Nº 138, sin vídeo.

Tema nuevo, pareja de las aritméticas. Las soluciones las hace recetas/sucesiones_05.py.
Las soluciones van por parejas lado a lado (sin huecos), con las dos a la misma altura.
Uso: python ficha_sucesiones_05.py <tex_con_preambulo> <salida.tex>
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.stdout.reconfigure(encoding="utf-8")
from recetas.sucesiones_05 import EJEMPLO, EJERCICIOS, solucion

PREAMBULO, SALIDA = sys.argv[1], sys.argv[2]

SOL = {i: solucion(e) for i, e in EJERCICIOS.items()}
EJ_ENUN, EJ_SOL, _ = solucion(EJEMPLO)


def bloque(titulo, desc, ini, fin_):
    """Soluciones por parejas lado a lado. El número de la derecha va a mano (\\leavevmode\\refstepcounter):
    una lista en la minipage derecha la bajaba y las dos soluciones quedaban a distinta altura."""
    filas = ""
    for i in range(ini, fin_ + 1, 2):
        filas += ("  \\filbreak\n" if i != ini else "") + (
            f"  \\setcounter{{enumi}}{{{i - 1}}}\\item \\begin{{minipage}}[t]{{0.47\\linewidth}}\\raggedright {SOL[i][1]}\\end{{minipage}}\\hfill"
            f"\\begin{{minipage}}[t]{{0.5\\linewidth}}\\leavevmode\\refstepcounter{{enumi}}\\makebox[16pt][l]{{\\textbf{{\\color{{mpnNavy}}\\arabic{{enumi}}.}}}}"
            f"\\begin{{minipage}}[t]{{\\dimexpr\\linewidth-16pt\\relax}}\\raggedright {SOL[i + 1][1]}\\end{{minipage}}\\end{{minipage}}\n\\vspace{{6pt}}\n")
    return (f"\\nivel{{{titulo}}}{{{desc}}}\n"
            f"\\begin{{soluciones}}{{{ini}}}\n" + filas + "\\end{soluciones}\n\\filbreak\n\n")


items = lambda a, b: "".join(f"  \\item {SOL[i][0]}\n" for i in range(a, b + 1))
items2 = lambda a, b: "".join(f"  \\item \\parbox[t]{{\\linewidth}}{{\\raggedright {SOL[i][0]}}}\n" for i in range(a, b + 1))

B = lambda t: rf"\xrightarrow{{\color{{mpnBlue}}{t}}}"
VISTAZO = (r"{\footnotesize\textbf{Cada salto multiplica por $r$}}\par\vspace{4pt}"
           r"$3 " + B(r"\cdot 2") + " 6 " + B(r"\cdot 2") + " 12 " + B(r"\cdot 2") + r" 24$\par\vspace{1pt}"
           r"{\scriptsize $a_1 \qquad\;\;\; a_2 \qquad\;\;\; a_3 \qquad\;\;\; a_4$}\par\vspace{5pt}"
           r"{\footnotesize\textbf{De $a_1$ a $a_n$ hay $n - 1$ saltos}}\par\vspace{2pt}"
           r"$a_n = 3 \cdot 2^{\,{\color{mpnBlue}n - 1}} \;\Rightarrow\; a_5 = 3 \cdot 2^{4} = 48$\par\vspace{5pt}"
           r"{\footnotesize\textbf{Suma de los 4 primeros}}\par\vspace{2pt}"
           r"$S_4 = \dfrac{3 \cdot (2^4 - 1)}{2 - 1} = 45 = 3 + 6 + 12 + 24$")

zona = r"""\begin{document}

% =====================================================================
%  ZONA EDITABLE: rellenar solo lo marcado con [ ... ]
% =====================================================================
% Organización interna (no se imprime): Ficha Nº 138 · sucesiones-05

\datosficha
  {Sucesiones y Progresiones}
  {3º ESO}
  {Progresiones geométricas}
  {Calcula la razón, el término general y la suma de los primeros términos de una progresión geométrica, y resuelve problemas, en 18 ejercicios con soluciones.}

\cabecera

\cuadrorepaso
  {%
    \item \textbf{Progresión geométrica:} cada término es el anterior multiplicado por un número fijo, la razón $r = a_2 : a_1$.
    \item \textbf{Término general:} $a_n = a_1 \cdot r^{\,n - 1}$. De $a_1$ a $a_n$ hay $n - 1$ multiplicaciones por $r$.
    \item \textbf{Suma de $n$ términos:} $S_n = \dfrac{a_1 \cdot (r^{\,n} - 1)}{r - 1}$ (con $r \neq 1$).
    \item \textbf{Cómo es según $r$:} si $r > 1$, crece; si $0 < r < 1$, decrece; si $r < 0$, los signos se alternan.
  }
  {%
    """ + VISTAZO + r"""
  }
  {%
    """ + EJ_ENUN + r"""\par\vspace{3pt}
    """ + EJ_SOL + r"""
  }
  {%
    \textbf{1. Elevar a $n$ en vez de a $n - 1$:} $a_5 = 3 \cdot 2^{4}$, no $3 \cdot 2^{5}$: de $a_1$ a $a_5$ hay 4 saltos.\par\vspace{6pt}
    \textbf{2. Multiplicar antes de la potencia:} $3 \cdot 2^{4}$ no es $6^{4}$. Primero la potencia: $3 \cdot 16 = 48$.
  }

% Disposición: \begin{ejercicios}{n} = 2 columnas; [1]{n} = 1 columna; [3]{n} = 3 columnas
\nivel{NIVEL 1 · BÁSICO}{Halla la razón $r$ y escribe los tres términos siguientes}
\begin{ejercicios}[3]{1}
""" + items(1, 6) + r"""\end{ejercicios}

\nivel{NIVEL 2 · INTERMEDIO}{Término general, razón desde dos términos y suma de $n$ términos}
\begin{ejercicios}{7}
""" + items2(7, 12) + r"""\end{ejercicios}

\nivel{NIVEL 3 · AVANZADO}{Resuelve · problemas con progresiones geométricas}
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
open(SALIDA, "w", encoding="utf-8", newline="\n").write(pre + zona)
print("escrita", SALIDA)
