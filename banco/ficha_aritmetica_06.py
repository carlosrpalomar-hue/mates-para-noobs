"""Escribe la ficha aritmetica-06 (Problemas con números enteros, 1º ESO).

Cada problema: enunciado, la operación con enteros que lo resuelve (el motor la calcula paso a paso
y la comprueba), una frase que explica cómo se plantea y la respuesta interpretada.
Uso: python ficha_aritmetica_06.py <tex_con_preambulo> <salida.tex>
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.stdout.reconfigure(encoding="utf-8")
from motor_combinadas import COLORES, a_latex, enunciado_latex, leer, nota_latex, pasos_con_color, resolver

PREAMBULO, SALIDA = sys.argv[1], sys.argv[2]
from recetas.aritmetica_06 import EUR, G, PROBLEMAS   # los 18 problemas aprobados viven en la receta

PASOS = {}
for i, (_, expr, _, esperado, _) in PROBLEMAS.items():
    lineas, r = resolver(leer(expr))
    assert r == esperado, (i, expr, r, esperado)
    PASOS[i] = (lineas, r)


def operacion_tex(i):
    lineas_motor, r = PASOS[i]
    colores = pasos_con_color(lineas_motor)
    lineas = []
    for k, (t, nt) in enumerate(lineas_motor):
        p = colores[k]
        s = ("" if k == 0 else "= ") + a_latex(t, p)
        if len(lineas_motor) == 1:
            s += f" = {r}"
        nota = r"{\scriptstyle\color{" + COLORES[p % len(COLORES)] + "}" + nota_latex(nt, p) + "}"
        s += (r"\quad" if len(lineas_motor) == 1 or "\x05" in t else r"\qquad") + " " + nota
        lineas.append(s)
    if len(lineas_motor) > 1:
        lineas.append(f"= {r}")
    return ("{\\renewcommand{\\arraystretch}{1.3}$\\begin{array}[t]{@{}l@{}}\n      "
            + (r" \\[2pt]" + "\n      ").join(lineas) + "\n    \\end{array}$}")


def bloque(titulo, desc, ini, fin_):
    cuerpo = ""
    for i in range(ini, fin_ + 1):
        _, _, plantea, _, resp = PROBLEMAS[i]
        cuerpo += (f"  \\item {plantea}\\par\\nobreak\n    {operacion_tex(i)}\\par\\nobreak\n"
                   f"    Solución: {resp}.\n\\vspace{{2pt}}\n")
    return (f"\\nivel{{{titulo}}}{{{desc}}}\n"
            f"\\begin{{multicols}}{{2}}\\raggedcolumns\\raggedright\\widowpenalty=10000 \\clubpenalty=10000\n"
            f"\\begin{{soluciones}}{{{ini}}}\n" + cuerpo + "\\end{soluciones}\n\\end{multicols}\n\n")


items = lambda a, b: "".join(f"  \\item {PROBLEMAS[i][0]}\n" for i in range(a, b + 1))
corto = lambda i: PROBLEMAS[i][4].split(",")[0].split(":")[0]

zona = r"""\begin{document}

% =====================================================================
%  ZONA EDITABLE: rellenar solo lo marcado con [ ... ]
% =====================================================================
% Organización interna (no se imprime): Ficha Nº 86 · aritmetica-06

\datosficha
  {Aritmética y Números}
  {1º ESO}
  {Problemas con números enteros}
  {Resuelve problemas de temperaturas, alturas, saldos, ascensores y fechas traduciendo cada dato a un número entero, en 18 ejercicios con soluciones.}

\cabecera

\cuadrorepaso
  {%
    \item \textbf{Traduce cada dato a un entero:} lo que sube, se gana o está sobre cero es positivo; lo que baja, se debe o está bajo cero es negativo.
    \item \textbf{Escribe la operación entera} antes de calcular: $8 + 5 \cdot (-3)$.
    \item \textbf{Calcula en orden:} paréntesis, multiplicaciones y divisiones, y después sumas y restas.
    \item \textbf{Interpreta el resultado:} $-15$ """ + EUR + r""" es una deuda de $15$ """ + EUR + r""" y la planta $-2$ es el segundo sótano.
  }
  {%
    {\footnotesize\textbf{De palabras a enteros}}\par\vspace{3pt}
    {\footnotesize$\begin{array}{l@{\quad}l}
      {\color{mpnGreen}\text{sube, gana, sobre cero}} & {\color{mpnGreen}+} \\
      {\color{mpnRed}\text{baja, debe, bajo cero}} & {\color{mpnRed}-} \\
      {\color{mpnRed}\text{sótano, a. C., profundidad}} & {\color{mpnRed}-}
    \end{array}$}\par\vspace{4pt}
    {\footnotesize Diferencia $=$ mayor $-$ menor}
  }
  {%
    A las 6 h hay $-5$ """ + G + r""" y la temperatura sube $2$ """ + G + r""" cada hora. ¿Qué temperatura hay a las 10 h?\par\vspace{2pt}
    \textbf{1.} De las 6 h a las 10 h pasan $4$ horas: sube $4 \cdot 2$.\par
    \textbf{2.} Operación: $-5 + 4 \cdot 2 = -5 + 8 = 3$.\par
    \textbf{3.} A las 10 h hay $\res{3}$ """ + G + r""".
  }
  {%
    \textbf{1. Restar mal una diferencia:}\par
    entre $14$ """ + G + r""" y $-6$ """ + G + r""" hay $14 - (-6) = 20$ grados, no $14 - 6 = 8$.\par\vspace{4pt}
    \textbf{2. No interpretar el signo:}\par
    un saldo de $-15$ """ + EUR + r""" no son $15$ """ + EUR + r""" que tienes, sino $15$ """ + EUR + r""" que debes.
  }

% Disposición: \begin{ejercicios}{n} = 2 columnas; [1]{n} = 1 columna; [3]{n} = 3 columnas
\nivel{NIVEL 1 · BÁSICO}{Resuelve · una suma o una resta}
\begin{ejercicios}[1]{1}
""" + items(1, 6) + r"""\end{ejercicios}

\nivel{NIVEL 2 · INTERMEDIO}{Resuelve · varias operaciones seguidas o una multiplicación o división}
\begin{ejercicios}[1]{7}
""" + items(7, 12) + r"""\end{ejercicios}

\nivel{NIVEL 3 · AVANZADO}{Resuelve · problemas de varios pasos con operaciones combinadas}
\begin{ejercicios}[1]{13}
""" + items(13, 18) + r"""\end{ejercicios}

% Cuadro de soluciones finales, justo después del Nivel 3
% SOLO el resultado de cada ejercicio, sin desarrollo
\cuadroresumen
"""
for a, b in ((1, 6), (7, 12), (13, 18)):
    zona += "  {%\n" + "".join(f"    \\item {corto(i)}\n" for i in range(a, b + 1)) + "  }\n"
zona += "\n% Sin saltos de página manuales: las soluciones paso a paso siguen justo después del cuadro resumen\n\\cabecerasoluciones\n\n"
zona += bloque("SOLUCIONES · NIVEL 1 · BÁSICO", "Ejercicios 1 al 6", 1, 6)
# al final de la página 2 solo cabía el problema 7 y quedaba la columna izquierda vacía
zona += "\\needspace{16\\baselineskip}\n" + bloque("SOLUCIONES · NIVEL 2 · INTERMEDIO", "Ejercicios 7 al 12", 7, 12)
zona += bloque("SOLUCIONES · NIVEL 3 · AVANZADO", "Ejercicios 13 al 18", 13, 18)
zona += "\\end{document}\n"

pre = open(PREAMBULO, encoding="utf-8").read()
pre = pre[:pre.index(r"\begin{document}")] + "\\usepackage{needspace}  % salta de página solo si no cabe el comienzo de un nivel\n\n"
open(SALIDA, "w", encoding="utf-8", newline="\n").write(pre + zona)
print("escrita", SALIDA)
