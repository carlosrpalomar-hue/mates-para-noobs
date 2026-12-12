"""Escribe la ficha aritmetica-26 (Multiplicación y división de fracciones, 1º ESO).
4.ª de las 5 fichas de fracciones de 1º. Sustituye en 1º a la Nº 81 (que queda para 2º). Sin vídeo.

Los ejercicios están elegidos a mano; las soluciones las calcula recetas/aritmetica_26.py.
Uso: python ficha_aritmetica_26.py <tex_con_preambulo> <salida.tex>
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.stdout.reconfigure(encoding="utf-8")
from recetas.aritmetica_26 import EJERCICIOS, enunciado, solucion

PREAMBULO, SALIDA = sys.argv[1], sys.argv[2]

SOL = {i: solucion(e) for i, e in EJERCICIOS.items()}
EJEMPLO = "3/4 * 2/9"
_, EJ_SOL, _ = solucion(EJEMPLO)


def ver(i):
    """Solo la expresión: se resuelve en el cuaderno (sin puntos ni cuadros)."""
    return f"${enunciado(EJERCICIOS[i])}$"


def bloque(titulo, desc, ini, fin_, ncol=2):
    """Soluciones en dos columnas; las cadenas largas del nivel 3, en una (ncol=1)."""
    cuerpo = "".join(f"  \\item \\begin{{minipage}}[t]{{\\linewidth}}\\raggedright {SOL[i][1]}\\end{{minipage}}\n\\vspace{{4pt}}\n"
                     for i in range(ini, fin_ + 1))
    if ncol == 1:
        return (f"\\nivel{{{titulo}}}{{{desc}}}\n\\begin{{soluciones}}{{{ini}}}\n" + cuerpo + "\\end{soluciones}\n\n")
    return (f"\\nivel{{{titulo}}}{{{desc}}}\n"
            f"\\begin{{multicols}}{{{ncol}}}\\raggedcolumns\\raggedright\\widowpenalty=10000 \\clubpenalty=10000\n"
            f"\\begin{{soluciones}}{{{ini}}}\n" + cuerpo + "\\end{soluciones}\n\\end{multicols}\n\n")


items = lambda a, b: "".join(f"  \\item {ver(i)}\n" for i in range(a, b + 1))

G = lambda x: f"{{\\color{{mpnGreen}}{x}}}"
B = lambda x: f"{{\\color{{mpnBlue}}{x}}}"

VISTAZO = (r"{\footnotesize\textbf{Multiplicar en línea}}\par\vspace{2pt}"
           "\n    {\\footnotesize$\\dfrac{" + G(2) + "}{" + B(3) + r"} \cdot \dfrac{" + G(5) + "}{" + B(4)
           + r"} = \dfrac{" + G(r"2 \cdot 5") + "}{" + B(r"3 \cdot 4") + r"} = \dfrac{10}{12} = \dfrac{5}{6}$\par\vspace{2pt}{\scriptsize"
           r"{\color{mpnGreen}arriba por arriba}, {\color{mpnBlue}abajo por abajo}}}\par\vspace{5pt}"
           "\n    {\\footnotesize\\textbf{Dividir en cruz}}\\par\\vspace{2pt}"
           "\n    {\\footnotesize$\\dfrac{" + G(3) + "}{" + B(4) + r"} : \dfrac{" + B(1) + "}{" + G(2)
           + r"} = \dfrac{" + G(r"3 \cdot 2") + "}{" + B(r"4 \cdot 1") + r"} = \dfrac{6}{4} = \dfrac{3}{2}$\par\vspace{2pt}{\scriptsize"
           r"{\color{mpnGreen}arriba: 1.º de arriba por 2.º de abajo}\par{\color{mpnBlue}abajo: 1.º de abajo por 2.º de arriba}}}\par\vspace{5pt}"
           "\n    {\\footnotesize\\textbf{Regla de los signos}}\\par\\vspace{2pt}"
           r"{\scriptsize$+ \cdot + = {\color{mpnGreen}+}$ \quad $- \cdot - = {\color{mpnGreen}+}$ \quad $+ \cdot - = {\color{mpnRed}-}$\par"
           r" \par\vspace{2pt}{\footnotesize Al dividir: $-\dfrac{1}{2} : \dfrac{4}{5} = -\dfrac{1 \cdot 5}{2 \cdot 4} = -\dfrac{5}{8}$}}")

zona = r"""\begin{document}

% =====================================================================
%  ZONA EDITABLE: rellenar solo lo marcado con [ ... ]
% =====================================================================
% Organización interna (no se imprime): Ficha Nº 109 · aritmetica-26

\datosficha
  {Aritmética y Números}
  {1º ESO}
  {Multiplicación y división de fracciones}
  {Multiplica fracciones en línea, divídelas en cruz y simplifica, también con enteros, con signos y con varias operaciones, en 18 ejercicios con soluciones.}

\cabecera

\cuadrorepaso
  {%
    \item \textbf{Multiplicar en línea:} numerador por numerador y denominador por denominador: $\dfrac{2}{3} \cdot \dfrac{5}{4} = \dfrac{2 \cdot 5}{3 \cdot 4} = \dfrac{10}{12}$.
    \item \textbf{Dividir en cruz:} arriba, el numerador de la 1.ª por el denominador de la 2.ª; abajo, el denominador de la 1.ª por el numerador de la 2.ª: $\dfrac{3}{4} : \dfrac{1}{2} = \dfrac{3 \cdot 2}{4 \cdot 1}$.
    \item \textbf{Enteros y signos:} un entero es una fracción con denominador 1: $3 = \frac{3}{1}$. El signo sale con la regla de los signos, como en los enteros: $- \cdot - = +$.
    \item \textbf{Varias operaciones y simplificar:} de izquierda a derecha, y simplificamos al final: $\frac{10}{12} = \frac{5}{6}$. Con números grandes, poco a poco: entre 10, entre 2, entre 3\dots
  }
  {%
    """ + VISTAZO + r"""
  }
  {%
    Calcula: $""" + enunciado(EJEMPLO) + r"""$\par\vspace{3pt}
    """ + EJ_SOL + r"""\par\vspace{4pt}
    {\small\textbf{1.} En línea: arriba $3 \cdot 2 = 6$ y abajo $4 \cdot 9 = 36$.\par
    \textbf{2.} Simplificamos dividiendo arriba y abajo entre $6$: $\dfrac{6}{36} = \dfrac{1}{6}$.}
  }
  {%
    \textbf{1. Dividir en línea:} $\dfrac{3}{4} : \dfrac{1}{2}$ no es $\dfrac{3}{8}$.\par
    Se divide en cruz: $\dfrac{3 \cdot 2}{4 \cdot 1} = \dfrac{6}{4} = \dfrac{3}{2}$.\par\vspace{4pt}
    \textbf{2. Entero arriba y abajo:} $3 \cdot \dfrac{2}{9}$ no es $\dfrac{6}{27}$.\par
    El $3$ es $\dfrac{3}{1}$: $\dfrac{3 \cdot 2}{1 \cdot 9} = \dfrac{6}{9} = \dfrac{2}{3}$.
  }

% Disposición: \begin{ejercicios}{n} = 2 columnas; [1]{n} = 1 columna; [3]{n} = 3 columnas
\nivel{NIVEL 1 · BÁSICO}{Calcula y simplifica · multiplica (1 al 3) · divide (4 al 6)}
\begin{ejercicios}[3]{1}
""" + items(1, 6) + r"""\end{ejercicios}

\nivel{NIVEL 2 · INTERMEDIO}{Calcula y simplifica · con números enteros y con signos}
\begin{ejercicios}[3]{7}
""" + items(7, 12) + r"""\end{ejercicios}

\nivel{NIVEL 3 · AVANZADO}{Calcula y simplifica · varias operaciones, de izquierda a derecha}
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
