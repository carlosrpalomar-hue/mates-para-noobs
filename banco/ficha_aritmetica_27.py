"""Escribe la ficha aritmetica-27 (Operaciones combinadas con fracciones, 1º ESO).
5.ª y última de las fichas de fracciones de 1º. Adapta a 1º la antigua Nº 82 (sin potencias ni raíces). Sin vídeo.

Los ejercicios están elegidos a mano; las soluciones las calcula recetas/aritmetica_27.py.
Uso: python ficha_aritmetica_27.py <tex_con_preambulo> <salida.tex>
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.stdout.reconfigure(encoding="utf-8")
from recetas.aritmetica_27 import EJERCICIOS, enunciado, solucion

PREAMBULO, SALIDA = sys.argv[1], sys.argv[2]

SOL = {i: solucion(e) for i, e in EJERCICIOS.items()}
EJEMPLO = "3/4 - 1/2 * 1/3"
_, EJ_SOL, _ = solucion(EJEMPLO)


def ver(i):
    """Solo la expresión: se resuelve en el cuaderno (sin puntos ni cuadros)."""
    return f"${enunciado(EJERCICIOS[i])}$"


def bloque(titulo, desc, ini, fin_, ncol=2):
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
A = lambda x: f"{{\\color{{mpnAmberText}}{x}}}"

VISTAZO = (r"{\footnotesize\textbf{El orden}}\par\vspace{2pt}"
           r"{\footnotesize$" + A(r"\text{1.º}\ (\;)\ [\;]") + r"\;\Rightarrow\;" + G(r"\text{2.º}\ \cdot\ :")
           + r"\;\Rightarrow\;" + B(r"\text{3.º}\ +\ -") + r"$\par\vspace{1pt}{\scriptsize "
           r"los paréntesis, de dentro a fuera; $\cdot$ y $:$, de izquierda a derecha}}\par\vspace{5pt}"
           "\n    {\\footnotesize\\textbf{Primero el producto}}\\par\\vspace{2pt}"
           r"{\footnotesize$\dfrac{1}{2} + \underbrace{\dfrac{1}{2} \cdot \dfrac{2}{3}}_{" + G(r"\text{1.º}")
           + r"} = \underbrace{\dfrac{1}{2} + \dfrac{2}{6}}_{" + B(r"\text{2.º}") + r"} = \dfrac{3}{6} + \dfrac{2}{6} = \dfrac{5}{6}$}"
           r"\par\vspace{5pt}"
           "\n    {\\footnotesize\\textbf{En cada paso, todo}}\\par\\vspace{2pt}"
           r"{\scriptsize lo que no se calcula se copia igual:}\par"
           r"{\footnotesize$\dfrac{5}{6} - \left(\dfrac{1}{2} - \dfrac{1}{3}\right) \cdot 3 = \dfrac{5}{6} - \dfrac{1}{6} \cdot 3$}")

zona = r"""\begin{document}

% =====================================================================
%  ZONA EDITABLE: rellenar solo lo marcado con [ ... ]
% =====================================================================
% Organización interna (no se imprime): Ficha Nº 110 · aritmetica-27

\datosficha
  {Aritmética y Números}
  {1º ESO}
  {Operaciones combinadas con fracciones}
  {Combina sumas, restas, multiplicaciones y divisiones de fracciones con paréntesis y corchetes, en el orden correcto, en 18 ejercicios con soluciones.}

\cabecera

\cuadrorepaso
  {%
    \item \textbf{El orden:} primero paréntesis y corchetes (de dentro a fuera); después multiplicaciones y divisiones, de izquierda a derecha; al final, sumas y restas.
    \item \textbf{Multiplicar y dividir:} en línea y en cruz: $\dfrac{1}{2} \cdot \dfrac{2}{3} = \dfrac{2}{6}$ \enspace y \enspace $\dfrac{1}{2} : \dfrac{2}{3} = \dfrac{3}{4}$.
    \item \textbf{Sumar y restar:} con el m.c.m. pasamos a común denominador y operamos los numeradores: $\dfrac{1}{2} + \dfrac{1}{3} = \dfrac{3}{6} + \dfrac{2}{6} = \dfrac{5}{6}$.
    \item \textbf{Paso a paso:} en cada «=» escribe la expresión entera, copiando lo que no se calcula. Simplificamos al final, poco a poco si los números son grandes.
  }
  {%
    """ + VISTAZO + r"""
  }
  {%
    Calcula: $""" + enunciado(EJEMPLO) + r"""$\par\vspace{3pt}
    """ + EJ_SOL + r"""\par\vspace{4pt}
    {\small\textbf{1.} Primero el producto, en línea: $\dfrac{1}{2} \cdot \dfrac{1}{3} = \dfrac{1}{6}$; el $\dfrac{3}{4}$ se copia.\par
    \textbf{2.} Después la resta, con el m.c.m.$(4, 6) = 12$.}
  }
  {%
    \textbf{1. Operar en el orden en que se lee:} $\dfrac{1}{2} + \dfrac{1}{2} \cdot \dfrac{2}{3}$ no es $1 \cdot \dfrac{2}{3}$.\par
    Primero el producto: $\dfrac{1}{2} + \dfrac{2}{6} = \dfrac{5}{6}$.\par\vspace{4pt}
    \textbf{2. Escribir solo un trozo:} en $\dfrac{5}{6} - \left(\dfrac{1}{2} - \dfrac{1}{3}\right) \cdot 3$ no pongas $= \dfrac{1}{6} \cdot 3$.\par
    El $\dfrac{5}{6}$ se copia: $= \dfrac{5}{6} - \dfrac{1}{6} \cdot 3$.
  }

% Disposición: \begin{ejercicios}{n} = 2 columnas; [1]{n} = 1 columna; [3]{n} = 3 columnas
\nivel{NIVEL 1 · BÁSICO}{Calcula y simplifica · sin paréntesis: primero multiplica o divide}
\begin{ejercicios}[3]{1}
""" + items(1, 6) + r"""\end{ejercicios}

\nivel{NIVEL 2 · INTERMEDIO}{Calcula y simplifica · con paréntesis, con enteros y con signos}
\begin{ejercicios}[3]{7}
""" + items(7, 12) + r"""\end{ejercicios}

\nivel{NIVEL 3 · AVANZADO}{Calcula y simplifica · con corchetes y varios pasos}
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
