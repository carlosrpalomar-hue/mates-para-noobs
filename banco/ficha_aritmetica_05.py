"""Escribe la ficha aritmetica-05 (Operaciones combinadas con números enteros, 1º ESO).

Los 18 ejercicios están elegidos a mano (FICHA); el motor escribe y comprueba los pasos.
Uso: python ficha_aritmetica_05.py <tex_con_preambulo> <salida.tex>
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.stdout.reconfigure(encoding="utf-8")
from motor_combinadas import COLORES, a_latex, enunciado_latex, leer, nota_latex, pasos_con_color, resolver

PREAMBULO, SALIDA = sys.argv[1], sys.argv[2]

FICHA = {
    # Nivel 1 · una multiplicación o división y una suma o resta
    1: "5 + 3 · (-2)", 2: "12 - 4 · 5", 3: "(-18) : 3 + 7",
    4: "-9 - 20 : (-4)", 5: "2 · (-7) - (-3)", 6: "(-24) : (-6) - 9",
    # Nivel 2 · varias operaciones sin paréntesis de operación
    7: "3 · (-4) + 15 : (-5)", 8: "-8 + 6 · (-2) - 10", 9: "20 : (-4) - 3 · (-6)",
    10: "7 - 2 · (-3) · (-1) + 8", 11: "(-36) : 4 : (-3) - 5", 12: "(-4) · 5 + 30 : (-6) - (-12)",
    # Nivel 3 · con paréntesis y corchetes
    13: "6 - 2 · (5 - 9)", 14: "(-3) · (4 - 7) + (8 - 20) : 4", 15: "15 : (-3 - 2) - 4 · (-2 + 6)",
    16: "10 - [3 · (-2) + 4]", 17: "(-2) · [5 - (1 - 4)]", 18: "[12 - 3 · (-2)] : (-6) + (-4) · (3 - 5)",
}

PASOS = {i: resolver(leer(e)) for i, e in FICHA.items()}
res = lambda i: str(PASOS[i][1])


def pasos_tex(i):
    lineas_motor = PASOS[i][0]
    colores = pasos_con_color(lineas_motor)
    lineas = []
    for k, (t, nt) in enumerate(lineas_motor):
        p = colores[k]
        s = ("" if k == 0 else "= ") + a_latex(t, p)
        if len(lineas_motor) == 1:
            s += r" = \res{" + res(i) + "}"
        nota = r"{\scriptstyle\color{" + COLORES[p % len(COLORES)] + "}" + nota_latex(nt, p) + "}"
        s += (r"\quad" if len(lineas_motor) == 1 or "\x05" in t else r"\qquad") + " " + nota
        lineas.append(s)
    if len(lineas_motor) > 1:
        lineas.append(r"= \res{" + res(i) + "}")
    return ("      {\\renewcommand{\\arraystretch}{1.3}$\\begin{array}[t]{@{}l@{}}\n        "
            + (r" \\[2pt]" + "\n        ").join(lineas) + "\n      \\end{array}$}\n")


def bloque(titulo, desc, ini, fin_, cols=2):
    return (f"\\nivel{{{titulo}}}{{{desc}}}\n"
            f"\\begin{{multicols}}{{{cols}}}\\raggedcolumns\\raggedright\\widowpenalty=10000 \\clubpenalty=10000\n"
            f"\\begin{{soluciones}}{{{ini}}}\n"
            + "".join(f"  \\item\n{pasos_tex(i)}\\vspace{{2pt}}\n" for i in range(ini, fin_ + 1))
            + "\\end{soluciones}\n\\end{multicols}\n\n")


items = lambda a, b: "".join(f"  \\item ${enunciado_latex(FICHA[i])} =$\n" for i in range(a, b + 1))

zona = r"""\begin{document}

% =====================================================================
%  ZONA EDITABLE: rellenar solo lo marcado con [ ... ]
% =====================================================================
% Organización interna (no se imprime): Ficha Nº 85 · aritmetica-05

\datosficha
  {Aritmética y Números}
  {1º ESO}
  {Operaciones combinadas con números enteros}
  {Practica la jerarquía de operaciones con números enteros: sumas, restas, multiplicaciones y divisiones, con paréntesis y corchetes, en 18 ejercicios con soluciones.}

\cabecera

\cuadrorepaso
  {%
    \item \textbf{Orden de las operaciones:} primero paréntesis y corchetes, después multiplicaciones y divisiones, y por último sumas y restas.
    \item \textbf{Multiplicar y dividir antes que sumar:} en $5 + 3 \cdot (-2)$ se multiplica primero: $5 + (-6)$.
    \item \textbf{De izquierda a derecha:} si hay varias del mismo tipo, se hacen en el orden en que aparecen.
    \item \textbf{Resultados negativos:} si aún hay que operar con ellos, se dejan entre paréntesis y después se quitan con la regla de los signos: $5 - (-6) = 5 + 6$.
  }
  {%
    {\footnotesize\textbf{Orden de las operaciones}}\par\vspace{3pt}
    {\footnotesize {\color{mpnBlue}\textbf{1.} Paréntesis y corchetes}}\par\vspace{1pt}
    {\footnotesize {\color{mpnGreen}\textbf{2.} Multiplicaciones y divisiones}}\par\vspace{1pt}
    {\footnotesize {\color{mpnAmberText}\textbf{3.} Quitar paréntesis: $-(-) = +$}}\par\vspace{1pt}
    {\footnotesize {\color{mpnRed}\textbf{4.} Sumas y restas}}\par\vspace{3pt}
    {\footnotesize Las del mismo tipo, de izquierda a derecha.}
  }
  {%
    $(-10) \mathbin{:} 2 - 3 \cdot (-4) =$\par\vspace{2pt}
    \textbf{1.} Primero la división y la multiplicación: $(-5) - (-12)$.\par
    \textbf{2.} Quitamos paréntesis: $-5 + 12$.\par
    \textbf{3.} Restamos y signo del $12$: $\res{7}$.
  }
  {%
    \textbf{1. Sumar antes de multiplicar:}\par
    en $5 + 3 \cdot (-2)$ no se hace $8 \cdot (-2)$: primero $3 \cdot (-2) = -6$, y queda $5 - 6 = -1$.\par\vspace{4pt}
    \textbf{2. Perder el signo al quitar el paréntesis:}\par
    en $6 - 2 \cdot (-4) = 6 - (-8)$ los dos menos dan más: $6 + 8 = 14$, no $-2$.
  }

% Disposición: \begin{ejercicios}{n} = 2 columnas; [1]{n} = 1 columna; [3]{n} = 3 columnas
\nivel{NIVEL 1 · BÁSICO}{Calcula · una multiplicación o división y una suma o resta}
\begin{ejercicios}[3]{1}
""" + items(1, 6) + r"""\end{ejercicios}

\nivel{NIVEL 2 · INTERMEDIO}{Calcula · varias operaciones, respetando el orden}
\begin{ejercicios}{7}
""" + items(7, 12) + r"""\end{ejercicios}

\nivel{NIVEL 3 · AVANZADO}{Calcula · con paréntesis y corchetes, de dentro hacia fuera}
\begin{ejercicios}{13}
""" + items(13, 18) + r"""\end{ejercicios}

% Cuadro de soluciones finales, justo después del Nivel 3
% SOLO el resultado de cada ejercicio, sin desarrollo
\cuadroresumen
"""
for a, b in ((1, 6), (7, 12), (13, 18)):
    zona += "  {%\n" + "".join(f"    \\item $\\res{{{res(i)}}}$\n" for i in range(a, b + 1)) + "  }\n"
zona += "\n% Sin saltos de página manuales: las soluciones paso a paso siguen justo después del cuadro resumen\n\\cabecerasoluciones\n\n"
zona += bloque("SOLUCIONES · NIVEL 1 · BÁSICO", "Ejercicios 1 al 6", 1, 6, cols=3)
zona += bloque("SOLUCIONES · NIVEL 2 · INTERMEDIO", "Ejercicios 7 al 12", 7, 12)
zona += bloque("SOLUCIONES · NIVEL 3 · AVANZADO", "Ejercicios 13 al 18", 13, 18)
zona += "\\end{document}\n"

pre = open(PREAMBULO, encoding="utf-8").read()
pre = pre[:pre.index(r"\begin{document}")]
open(SALIDA, "w", encoding="utf-8", newline="\n").write(pre + zona)
print("escrita", SALIDA)
