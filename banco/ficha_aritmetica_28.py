"""Escribe la ficha aritmetica-28 (Potencias y raíces: propiedades, 2º ESO). Tema nuevo, sin vídeo.

Los ejercicios están elegidos a mano; las soluciones las calcula recetas/aritmetica_28.py.
Uso: python ficha_aritmetica_28.py <tex_con_preambulo> <salida.tex>
"""
import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.stdout.reconfigure(encoding="utf-8")
from recetas.aritmetica_28 import EJERCICIOS, M, Pf, solucion

PREAMBULO, SALIDA = sys.argv[1], sys.argv[2]

SOL = {i: solucion(*e) for i, e in EJERCICIOS.items()}
EJ_ENUN, EJ_SOL, _ = solucion("misma-base", M(Pf(4, 9, 2), "·", Pf(2, 3, 3)), F(2, 3))


def bloque(titulo, desc, ini, fin_, ncol=2):
    cuerpo = "".join(f"  \\item \\begin{{minipage}}[t]{{\\linewidth}}\\raggedright {SOL[i][1]}\\end{{minipage}}\n\\vspace{{3pt}}\n"
                     for i in range(ini, fin_ + 1))
    return (f"\\nivel{{{titulo}}}{{{desc}}}\n"
            f"\\begin{{multicols}}{{{ncol}}}\\raggedcolumns\\raggedright\\widowpenalty=10000 \\clubpenalty=10000\n"
            f"\\begin{{soluciones}}{{{ini}}}\n" + cuerpo + "\\end{soluciones}\n\\end{multicols}\n\n")


def hueco(cm):
    """Puntos para escribir la respuesta en la ficha."""
    return f"\\makebox[{cm}cm]{{\\dotfill}}"


HUECOS = {**{i: f" $=$ {hueco(1.6)}" for i in range(1, 13)}, **{i: f" $=$ {hueco(2.2)}" for i in range(13, 19)}}
items = lambda a, b: "".join(f"  \\item ${SOL[i][0]}${HUECOS[i]}\n" for i in range(a, b + 1))

A = lambda t: rf"{{\color{{mpnBlue}}{t}}}"
V = lambda t: rf"{{\color{{mpnGreen}}{t}}}"
VISTAZO = (r"{\footnotesize\textbf{Potencia y raíz de una fracción}}\par\vspace{3pt}"
           r"$\left(\dfrac{2}{3}\right)^{" + A("3") + r"} = \dfrac{2^{" + A("3") + r"}}{3^{" + A("3") + r"}} = \dfrac{8}{27}"
           r"\qquad \sqrt{\dfrac{9}{25}} = \dfrac{\sqrt{9}}{\sqrt{25}} = \dfrac{3}{5}$"
           r"\par\vspace{6pt}{\footnotesize\textbf{Bases distintas: busca la misma}}\par\vspace{3pt}"
           r"$4^3 \cdot 2^5 = \left(" + V("2^2") + r"\right)^3 \cdot 2^5 = 2^{6} \cdot 2^{5} = 2^{11}$")

zona = r"""\begin{document}

% =====================================================================
%  ZONA EDITABLE: rellenar solo lo marcado con [ ... ]
% =====================================================================
% Organización interna (no se imprime): Ficha Nº 117 · aritmetica-28
% resultados-irracionales-permitidos  (no hay irracionales: lo pide el verificador para las fracciones con denominador > 12, normales en potencias)

\datosficha
  {Aritmética y Números}
  {2º ESO}
  {Potencias y raíces: propiedades}
  {Calcula potencias y raíces de fracciones y aplica las propiedades de las potencias con enteros y fracciones, buscando la misma base, en 18 ejercicios con soluciones.}

\cabecera

\cuadrorepaso
  {%
    \item \textbf{Potencia de una fracción:} se elevan el numerador y el denominador. Con base negativa, exponente par da positivo e impar, negativo.
    \item \textbf{Raíz de una fracción:} raíz del numerador entre raíz del denominador: $\sqrt{\frac{9}{25}} = \frac{3}{5}$, porque $\left(\frac{3}{5}\right)^2 = \frac{9}{25}$.
    \item \textbf{Propiedades:} las mismas que con enteros: misma base (se suman o restan los exponentes), potencia de potencia y mismo exponente.
    \item \textbf{Bases distintas:} escríbelas como potencias del mismo número: $4 = 2^2$, $27 = 3^3$, $\frac{4}{9} = \left(\frac{2}{3}\right)^2$.
  }
  {%
    """ + VISTAZO + r"""
  }
  {%
    Expresa como una sola potencia: $""" + EJ_ENUN + r"""$\par\vspace{3pt}
    """ + EJ_SOL + r"""
  }
  {%
    \textbf{1. Elevar solo el numerador:} $\left(\frac{2}{3}\right)^3$ no es $\frac{2^3}{3} = \frac{8}{3}$.\par
    Se elevan los dos: $\frac{2^3}{3^3} = \frac{8}{27}$.\par\vspace{5pt}
    \textbf{2. Juntar bases distintas:} $4^3 \cdot 2^5$ no es $2^8$ ni $8^8$.\par
    Primero $4 = 2^2$: $2^6 \cdot 2^5 = 2^{11}$.
  }

% Disposición: \begin{ejercicios}{n} = 2 columnas; [1]{n} = 1 columna; [3]{n} = 3 columnas
\nivel{NIVEL 1 · BÁSICO}{Calcula · potencias y raíces de fracciones}
\begin{ejercicios}[3]{1}
""" + items(1, 6) + r"""\end{ejercicios}

\nivel{NIVEL 2 · INTERMEDIO}{Expresa como una sola potencia · propiedades con fracciones}
\begin{ejercicios}{7}
""" + items(7, 12) + r"""\end{ejercicios}

\nivel{NIVEL 3 · AVANZADO}{Expresa como una sola potencia · escribe antes las bases como potencias del mismo número}
\begin{ejercicios}{13}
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
