"""Escribe la ficha ecuaciones-28 (Problemas de sistemas de ecuaciones, 2º ESO). Ficha Nº 121.

Los problemas están elegidos a mano; las soluciones las calcula recetas/ecuaciones_28.py.
Son problemas: sin huecos.
Uso: python ficha_ecuaciones_28.py <tex_con_preambulo> <salida.tex>
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.stdout.reconfigure(encoding="utf-8")
from recetas.ecuaciones_28 import EJERCICIOS, solucion

PREAMBULO, SALIDA = sys.argv[1], sys.argv[2]

SOL = {i: solucion(*e) for i, e in EJERCICIOS.items()}
EJ_ENUN, EJ_SOL, _ = solucion("numeros", 13, 7)


def bloque(titulo, desc, ini, fin_, ncol=2):
    cuerpo = "".join(f"  \\item \\begin{{minipage}}[t]{{\\linewidth}}\\raggedright {SOL[i][1]}\\end{{minipage}}\n\\vspace{{3pt}}\n"
                     for i in range(ini, fin_ + 1))
    return (f"\\nivel{{{titulo}}}{{{desc}}}\n"
            f"\\begin{{multicols}}{{{ncol}}}\\raggedcolumns\\raggedright\\widowpenalty=10000 \\clubpenalty=10000\n"
            f"\\begin{{soluciones}}{{{ini}}}\n" + cuerpo + "\\end{soluciones}\n\\end{multicols}\n\n")


items = lambda a, b: "".join(f"  \\item {SOL[i][0]}\n" for i in range(a, b + 1))

def traduce(c, palabras, expr):
    return (f"\\fcolorbox{{{c}}}{{{c}!12}}{{\\makebox[2.5cm]{{{palabras}}}}} $\\to$ "
            f"\\fcolorbox{{{c}}}{{{c}!12}}{{\\makebox[1.6cm]{{\\color{{{c}}}${expr}$}}}} \\\\[2pt]")


VISTAZO = (r"{\footnotesize\textbf{Del enunciado a la ecuación}}\par\vspace{3pt}"
           "\n    {\\setlength{\\fboxsep}{1.5pt}\\scriptsize\\begin{tabular}{@{}l@{}}\n      "
           + "\n      ".join([traduce("mpnBlue", "suman 30", "x + y = 30"),
                              traduce("mpnBlue", "se llevan 9", "x - y = 9"),
                              traduce("mpnGreen", "uno es el triple", "x = 3y"),
                              traduce("mpnGreen", "6 años más", "x = y + 6"),
                              traduce("mpnRed", "a 8 € y a 5 €", "8x + 5y"),
                              traduce("mpnRed", "patas: 2 y 4", "2x + 4y")])
           + "\n    \\end{tabular}}")

zona = r"""\begin{document}

% =====================================================================
%  ZONA EDITABLE: rellenar solo lo marcado con [ ... ]
% =====================================================================
% Organización interna (no se imprime): Ficha Nº 121 · ecuaciones-28

\datosficha
  {Ecuaciones y Sistemas}
  {2º ESO}
  {Problemas de sistemas de ecuaciones}
  {Plantea un sistema de dos ecuaciones con dos incógnitas a partir del enunciado y resuélvelo por el método más cómodo: números, edades, monedas, precios y mezclas, en 18 ejercicios con soluciones.}

\cabecera

\cuadrorepaso
  {%
    \item \textbf{Datos:} llama $x$ e $y$ a lo que te preguntan y escríbelo: «$x$ = gallinas, $y$ = conejos».
    \item \textbf{Plantea:} cada dato del enunciado da una ecuación. Con dos datos, un sistema de dos ecuaciones.
    \item \textbf{Resuelve} por el método más cómodo: \textbf{sustitución} si una letra está despejada o lleva un 1; \textbf{reducción} si una letra tiene el mismo número u opuesto.
    \item \textbf{Responde} a todo lo que se pregunta, con sus unidades, y comprueba los números en el enunciado.
  }
  {%
    """ + VISTAZO + r"""
  }
  {%
    """ + EJ_ENUN + r"""\par\vspace{3pt}
    """ + EJ_SOL + r"""
  }
  {%
    \textbf{1. Olvidar multiplicar por lo que vale cada uno:} 17 gallinas tienen $2 \cdot 17$ patas. Las patas son $2x + 4y = 86$, y no $x + y = 86$.\par\vspace{5pt}
    \textbf{2. Quedarse en la $x$ y la $y$:} «$x = 17$, $y = 13$» no es la respuesta. La respuesta es «17 gallinas y 13 conejos».
  }

% Disposición: \begin{ejercicios}{n} = 2 columnas; [1]{n} = 1 columna; [3]{n} = 3 columnas
\nivel{NIVEL 1 · BÁSICO}{Plantea y resuelve · números, edades, granja y precios}
\begin{ejercicios}[1]{1}
""" + items(1, 6) + r"""\end{ejercicios}

\nivel{NIVEL 2 · INTERMEDIO}{Plantea y resuelve · monedas, compras, test y rectángulos}
\begin{ejercicios}[1]{7}
""" + items(7, 12) + r"""\end{ejercicios}

\nivel{NIVEL 3 · AVANZADO}{Plantea y resuelve · edades con «dentro de» y «hace», mezclas, cifras y un cálculo más}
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
