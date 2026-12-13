"""Escribe la ficha aritmetica-33 (Notación científica, 2º/3º ESO). Ficha Nº 127.

Los ejercicios están elegidos a mano; las soluciones las calcula recetas/aritmetica_33.py.
Uso: python ficha_aritmetica_33.py <tex_con_preambulo> <salida.tex>
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.stdout.reconfigure(encoding="utf-8")
from recetas.aritmetica_33 import EJERCICIOS, solucion, E

PREAMBULO, SALIDA = sys.argv[1], sys.argv[2]

SOL = {i: solucion(e) for i, e in EJERCICIOS.items()}
EJ_ENUN, EJ_SOL, _ = solucion(E("prod", fs=((2, 3), (4.5, 5)), ops=("·",)))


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
C = lambda x: f"{{\\color{{mpnRed}}{x}}}"
VISTAZO = (r"{\footnotesize\textbf{Números grandes y pequeños}}\par\vspace{2pt}"
           r"{\footnotesize\renewcommand{\arraystretch}{1.3}$\begin{array}{@{}l@{\quad}l@{}}"
           r"3.200.000 = 3{,}2 \cdot 10^{" + A("6") + r"} & \text{6 saltos a la izquierda}\\ "
           r"0{,}00051 = 5{,}1 \cdot 10^{" + C("-4") + r"} & \text{4 a la derecha}\end{array}$}\par\vspace{5pt}"
           r"{\footnotesize\textbf{Multiplicar y sumar}}\par\vspace{2pt}"
           r"{\footnotesize\renewcommand{\arraystretch}{1.3}$\begin{array}{@{}l@{}}"
           r"(2 \cdot 10^{3}) \cdot (3 \cdot 10^{4}) = " + A("6") + r" \cdot 10^{" + B("3 + 4") + r"} = 6 \cdot 10^{7}\\ "
           r"4 \cdot 10^{5} + 3 \cdot 10^{4} = (" + A("40 + 3") + r") \cdot 10^{4} = 4{,}3 \cdot 10^{5}\end{array}$}")

zona = r"""\begin{document}

% =====================================================================
%  ZONA EDITABLE: rellenar solo lo marcado con [ ... ]
% =====================================================================
% Organización interna (no se imprime): Ficha Nº 127 · aritmetica-33

\datosficha
  {Aritmética y Números}
  {2º/3º ESO}
  {Notación científica}
  {Escribe números muy grandes y muy pequeños en notación científica, pásalos a número y opera con ellos: productos, cocientes, sumas y restas, en 18 ejercicios con soluciones.}

\cabecera

\cuadrorepaso
  {%
    \item \textbf{Notación científica:} un número se escribe como $a \cdot 10^{n}$, con una sola cifra distinta de $0$ delante de la coma ($1 \leq a < 10$).
    \item \textbf{Pasar:} la coma salta hasta dejar una cifra delante; los saltos son el exponente. Positivo si el número es grande; negativo si es menor que 1.
    \item \textbf{Multiplicar y dividir:} números con números y potencias con potencias. Al multiplicar se suman los exponentes; al dividir, se restan.
    \item \textbf{Sumar y restar:} se ponen todos con la misma potencia de 10 (la menor) y se suman los números. Al final, se ajusta si hace falta.
  }
  {%
    """ + VISTAZO + r"""
  }
  {%
    Calcula $(2 \cdot 10^{3}) \cdot (4{,}5 \cdot 10^{5})$.\par\vspace{3pt}
    """ + EJ_SOL + r"""
  }
  {%
    \textbf{1. Dejar el resultado sin ajustar:} $30 \cdot 10^{4}$ no está en notación científica. Como $30 = 3 \cdot 10$, queda $3 \cdot 10^{5}$.\par\vspace{5pt}
    \textbf{2. Equivocarse de signo en los pequeños:} $0{,}0006$ no es $6 \cdot 10^{4}$. Es menor que 1: $6 \cdot 10^{-4}$.
  }

% Disposición: \begin{ejercicios}{n} = 2 columnas; [1]{n} = 1 columna; [3]{n} = 3 columnas
\nivel{NIVEL 1 · BÁSICO}{Escribe en notación científica · en el 5 y el 6, al revés}
\begin{ejercicios}[3]{1}
""" + items(1, 6) + r"""\end{ejercicios}

\nivel{NIVEL 2 · INTERMEDIO}{Calcula y da el resultado en notación científica · productos y cocientes}
\begin{ejercicios}{7}
""" + items(7, 12) + r"""\end{ejercicios}

\nivel{NIVEL 3 · AVANZADO}{Calcula y da el resultado en notación científica · sumas, restas y problemas}
\begin{ejercicios}{13}
""" + items(13, 17) + r"""  \item \parbox[t]{\linewidth}{""" + SOL[18][0] + r"""}
\end{ejercicios}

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
open(SALIDA, "w", encoding="utf-8", newline="\n").write(pre + zona)
print("escrita", SALIDA)
