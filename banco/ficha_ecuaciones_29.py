"""Escribe la ficha ecuaciones-29 (Problemas de sistemas de ecuaciones, 3º ESO). Ficha Nº 133.

Los problemas están elegidos a mano (sin repetir los de la Nº 121 de 2º); las soluciones las calcula recetas/ecuaciones_29.py.
Son problemas: sin huecos.
Uso: python ficha_ecuaciones_29.py <tex_con_preambulo> <salida.tex>
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.stdout.reconfigure(encoding="utf-8")
from recetas.ecuaciones_29 import EJERCICIOS, solucion

PREAMBULO, SALIDA = sys.argv[1], sys.argv[2]

SOL = {i: solucion(*e) for i, e in EJERCICIOS.items()}
EJ_ENUN, EJ_SOL, _ = solucion("barca", 10, 2, 2, 3)


def bloque(titulo, desc, ini, fin_, ncol=2):
    """Soluciones por parejas lado a lado (7 con 8, 9 con 10…): cada fila empieza donde acaba la anterior.
    En dos columnas (multicols) una solución que no cabía saltaba entera y dejaba huecos o columnas vacías."""
    filas = ""
    for i in range(ini, fin_ + 1, 2):
        # \\filbreak entre filas: una página que acaba en una fila puede quedar corta sin que LaTeX prefiera
        # saltar antes del título del nivel y dejar media página en blanco
        filas += ("  \\filbreak\n" if i != ini else "") + (f"  \\setcounter{{enumi}}{{{i - 1}}}\\item \\begin{{minipage}}[t]{{0.47\\linewidth}}\\raggedright {SOL[i][1]}\\end{{minipage}}\\hfill"
                  f"\\begin{{minipage}}[t]{{0.5\\linewidth}}\\begin{{enumerate}}[leftmargin=16pt, topsep=0pt, partopsep=0pt, parsep=0pt, itemsep=0pt, label=\\textbf{{\\color{{mpnNavy}}\\arabic*.}}, start={i + 1}]"
                  f"\\item \\raggedright {SOL[i + 1][1]}\\end{{enumerate}}\\end{{minipage}}\n\\vspace{{6pt}}\n")
    return (f"\\nivel{{{titulo}}}{{{desc}}}\n"
            f"\\begin{{soluciones}}{{{ini}}}\n" + filas + "\\end{soluciones}\n\\filbreak\n\n")


items = lambda a, b: "".join(f"  \\item {SOL[i][0]}\n" for i in range(a, b + 1))

def traduce(c, palabras, expr):
    return (f"\\fcolorbox{{{c}}}{{{c}!12}}{{\\makebox[2.5cm]{{{palabras}}}}} $\\to$ "
            f"\\fcolorbox{{{c}}}{{{c}!12}}{{\\makebox[1.6cm]{{\\color{{{c}}}${expr}$}}}} \\\\[2pt]")


VISTAZO = (r"{\footnotesize\textbf{Del enunciado a la ecuación}}\par\vspace{3pt}"
           "\n    {\\setlength{\\fboxsep}{1.5pt}\\scriptsize\\begin{tabular}{@{}l@{}}\n      "
           + "\n      ".join([traduce("mpnBlue", "baja un 20 \\%", "0{,}8x"),
                              traduce("mpnBlue", "sube un 10 \\%", "1{,}1x"),
                              traduce("mpnBlue", "el 5 \\% de $y$", "0{,}05y"),
                              traduce("mpnGreen", "los $\\tfrac{2}{3}$ de $x$", "\\tfrac{2}{3}x"),
                              traduce("mpnGreen", "cociente 3, resto 2", "x = 3y + 2"),
                              traduce("mpnRed", "cifras $x$ e $y$", "10x + y")])
           + "\n    \\end{tabular}}")

zona = r"""\begin{document}

% =====================================================================
%  ZONA EDITABLE: rellenar solo lo marcado con [ ... ]
% =====================================================================
% Organización interna (no se imprime): Ficha Nº 133 · ecuaciones-29

\datosficha
  {Ecuaciones y Sistemas}
  {3º ESO}
  {Problemas de sistemas de ecuaciones}
  {Plantea sistemas con decimales, porcentajes y fracciones, ordénalos y resuélvelos por el método más cómodo: precios, intereses, mezclas, cifras y velocidades, en 18 ejercicios con soluciones.}

\cabecera

\cuadrorepaso
  {%
    \item \textbf{Datos y planteamiento:} llama $x$ e $y$ a lo que te preguntan; cada dato del enunciado da una ecuación.
    \item \textbf{Ordena antes de resolver:} quita paréntesis y denominadores (en cruz o por el m.c.m.) hasta tener $ax + by = c$. Los decimales se pueden dejar.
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
    \textbf{1. Restar el porcentaje al total:} si $x$ baja un 20\,\%, ahora vale $0{,}8x$; no es $x - 20$.\par\vspace{5pt}
    \textbf{2. Invertir las cifras mal:} con decenas $x$ y unidades $y$ el número es $10x + y$, no $xy$; al invertirlas queda $10y + x$.
  }

% Disposición: \begin{ejercicios}{n} = 2 columnas; [1]{n} = 1 columna; [3]{n} = 3 columnas
\nivel{NIVEL 1 · BÁSICO}{Plantea y resuelve · ángulos, habitaciones, lados, árboles, pesos y mesas}
\begin{ejercicios}[1]{1}
""" + items(1, 6) + r"""\end{ejercicios}

\nivel{NIVEL 2 · INTERMEDIO}{Plantea y resuelve · cuotas, rebajas, intereses, porcentajes y divisiones con resto}
\begin{ejercicios}[1]{7}
""" + items(7, 12) + r"""\end{ejercicios}

\nivel{NIVEL 3 · AVANZADO}{Ordena y resuelve · fracciones, cifras, mezclas, velocidades y un cálculo más}
\begin{ejercicios}[1]{13}
""" + items(13, 18) + r"""\end{ejercicios}

% Cuadro de soluciones finales, justo después del Nivel 3
% SOLO el resultado de cada ejercicio, sin desarrollo
\cuadroresumen
"""
for a, b in ((1, 6), (7, 12), (13, 18)):
    zona += "  {%\n" + "".join(f"    \\item {SOL[i][2]}\n" for i in range(a, b + 1)) + "  }\n"
zona += "\n% Sin saltos de página manuales: las soluciones paso a paso siguen justo después del cuadro resumen\n\\needspace{20\\baselineskip}\n\\cabecerasoluciones\n\n"
zona += bloque("SOLUCIONES · NIVEL 1 · BÁSICO", "Ejercicios 1 al 6", 1, 6)
zona += bloque("SOLUCIONES · NIVEL 2 · INTERMEDIO", "Ejercicios 7 al 12", 7, 12)
zona += bloque("SOLUCIONES · NIVEL 3 · AVANZADO", "Ejercicios 13 al 18", 13, 18)
zona += "\\end{document}\n"

pre = open(PREAMBULO, encoding="utf-8").read()
pre = pre[:pre.index(r"\begin{document}")]
assert "leftmargin=17pt" in pre
open(SALIDA, "w", encoding="utf-8", newline="\n").write(pre + zona)
print("escrita", SALIDA)
