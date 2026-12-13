"""Escribe la ficha ecuaciones-18-3eso (Repaso general de ecuaciones, 3º ESO). Ficha Nº 134.

Adaptación a 3º de la Nº 31 (ecuaciones-18, de 4º): solo ecuaciones de 1.º y 2.º grado, sin repetir sus ejercicios.
Las soluciones las calcula recetas/ecuaciones_18_3eso.py; van por parejas lado a lado (sin huecos).
Uso: python ficha_ecuaciones_18_3eso.py <tex_con_preambulo> <salida.tex>
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.stdout.reconfigure(encoding="utf-8")
from recetas.ecuaciones_18_3eso import EJEMPLO, EJERCICIOS, solucion

PREAMBULO, SALIDA = sys.argv[1], sys.argv[2]

SOL = {i: solucion(e) for i, e in EJERCICIOS.items()}
EJ_ENUN, EJ_SOL, _ = solucion(EJEMPLO)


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


items = lambda a, b: "".join(f"  \\item \\parbox[t]{{\\linewidth}}{{{SOL[i][0]}}}\n" for i in range(a, b + 1))

def forma(c, ec, como):
    return (f"\\fcolorbox{{{c}}}{{{c}!12}}{{\\makebox[2.3cm]{{\\color{{{c}}}${ec}$}}}} $\\to$ "
            f"\\fcolorbox{{{c}}}{{{c}!12}}{{\\makebox[2.3cm]{{{como}}}}} \\\\[2pt]")


VISTAZO = (r"{\footnotesize\textbf{¿Qué ecuación queda?}}\par\vspace{3pt}"
           "\n    {\\setlength{\\fboxsep}{1.5pt}\\scriptsize\\begin{tabular}{@{}l@{}}\n      "
           + "\n      ".join([forma("mpnBlue", "ax = b", "despeja $x$"),
                              forma("mpnGreen", "ax^2 + c = 0", r"$x = \pm\sqrt{\cdots}$"),
                              forma("mpnGreen", "ax^2 + bx = 0", r"$x\,(ax + b) = 0$"),
                              forma("mpnRed", "ax^2 + bx + c = 0", "fórmula")])
           + "\n    \\end{tabular}}\\par\\vspace{4pt}\n"
           r"    $x = \dfrac{-b \pm \sqrt{\Delta}}{2a}$, \enspace $\Delta = b^2 - 4ac$\par\vspace{2pt}"
           "\n    {\\scriptsize $\\Delta > 0$: dos \\enspace $\\Delta = 0$: una \\enspace $\\Delta < 0$: ninguna}")

zona = r"""\begin{document}

% =====================================================================
%  ZONA EDITABLE: rellenar solo lo marcado con [ ... ]
% =====================================================================
% Organización interna (no se imprime): Ficha Nº 134 · ecuaciones-18-3eso (adaptación de la Nº 31)

\datosficha
  {Ecuaciones y Sistemas}
  {3º ESO}
  {Repaso general de ecuaciones}
  {Repasa las ecuaciones de primer y segundo grado: prepáralas quitando denominadores y paréntesis, mira qué tipo queda y resuélvelas, en 18 ejercicios con soluciones.}

\cabecera

\cuadrorepaso
  {%
    \item \textbf{Prepara:} quita denominadores (por el m.c.m.) y paréntesis, desarrolla las identidades notables y reduce.
    \item \textbf{Mira el grado:} si no queda $x^2$, es de 1.er grado: transpone y despeja $x$.
    \item \textbf{Incompletas:} sin $b$, despeja $x^2$ y saca la raíz ($\pm$); sin $c$, saca factor común $x$: una solución es $0$.
    \item \textbf{Completas:} déjala como $ax^2 + bx + c = 0$ y usa la fórmula; el discriminante $\Delta$ dice cuántas soluciones hay.
  }
  {%
    """ + VISTAZO + r"""
  }
  {%
    """ + EJ_ENUN + r"""\par\vspace{3pt}
    """ + EJ_SOL + r"""
  }
  {%
    \textbf{1. Dividir entre $x$:} en $3x^2 = 12x$, si divides entre $x$ pierdes la solución $x = 0$. Pasa todo a un lado y saca factor común.\par\vspace{5pt}
    \textbf{2. El menos delante:} $-\dfrac{x - 2}{3}$ por $6$ da $-2(x - 2) = -2x + 4$; cambia el signo de todo. Y $(a - b)^2 = a^2 - 2ab + b^2$, no $a^2 - b^2$.
  }

% Disposición: \begin{ejercicios}{n} = 2 columnas; [1]{n} = 1 columna; [3]{n} = 3 columnas
\nivel{NIVEL 1 · BÁSICO}{Resuelve · un ejemplo de cada tipo}
\begin{ejercicios}[3]{1}
""" + items(1, 6) + r"""\end{ejercicios}

\nivel{NIVEL 2 · INTERMEDIO}{Resuelve · prepara antes: denominadores, productos e identidades notables}
\begin{ejercicios}{7}
""" + items(7, 12) + r"""\end{ejercicios}

\nivel{NIVEL 3 · AVANZADO}{Resuelve · todo junto: denominadores, paréntesis, productos e identidades notables}
\begin{ejercicios}{13}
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
