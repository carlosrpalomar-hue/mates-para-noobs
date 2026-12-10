"""Escribe la ficha aritmetica-03 (Sumas y restas de enteros, 1º ESO) a partir del banco.

Uso: python ficha_aritmetica_03.py <tex_con_preambulo> <salida.tex> [semilla]
- Sin semilla: los 18 ejercicios de la ficha aprobada.
- Con semilla: una ficha NUEVA con el mismo esquema (cada ejercicio, otra variante de su tipo).
  Es la misma idea que usará el generador de exámenes.
Necesita banco/salida/aritmetica-03.json (python generar_banco.py aritmetica_03).
"""
import json
import os
import random
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
sys.stdout.reconfigure(encoding="utf-8")
from motor_enteros import COLORES, enunciado_latex
from recetas import aritmetica_03 as R

PREAMBULO, SALIDA = sys.argv[1], sys.argv[2]
SEMILLA = int(sys.argv[3]) if len(sys.argv) > 3 else None

banco = json.load(open(os.path.join(AQUI, "salida", "aritmetica-03.json"), encoding="utf-8"))
por_tipo = {t["id"]: t["ejercicios"] for t in banco["tipos"]}
rng = random.Random(SEMILLA)

# Ejercicio i de la ficha -> su tipo (receta)
E = {}
for receta in R.RECETAS:
    lista = por_tipo[receta["id"]]
    nuevos = rng.sample([e for e in lista if not e.get("ficha")], len(receta["ejemplos"])) if SEMILLA is not None else None
    for k, i in enumerate(receta["ejemplos"]):
        if nuevos:
            E[i] = nuevos[k]
        else:
            E[i] = next(e for e in lista if e["enunciado"] == enunciado_latex(R.FICHA_APROBADA[i]))
assert sorted(E) == list(range(1, 19))

res = lambda i: str(E[i]["resultado"])


def pasos_tex(i):
    pasos = E[i]["pasos"]
    lineas = []
    for k, p in enumerate(pasos):
        t = ("" if k == 0 else "= ") + p["tex"]
        if len(pasos) == 1:   # un solo paso: el resultado va en la misma línea
            t += r" = \res{" + res(i) + "}"
        t += (r"\quad" if len(pasos) == 1 else r"\qquad") + r" {\scriptstyle\color{" + COLORES[k % len(COLORES)] + "}" + p["nota"] + "}"
        lineas.append(t)
    if len(pasos) > 1:
        lineas.append(r"= \res{" + res(i) + "}")
    return ("      {\\renewcommand{\\arraystretch}{1.3}$\\begin{array}[t]{@{}l@{}}\n        "
            + (r" \\[2pt]" + "\n        ").join(lineas) + "\n      \\end{array}$}\n")


def bloque(titulo, desc, ini, fin_, cols=2):
    return (f"\\nivel{{{titulo}}}{{{desc}}}\n"
            f"\\begin{{multicols}}{{{cols}}}\\raggedcolumns\\raggedright\\widowpenalty=10000 \\clubpenalty=10000\n"
            f"\\begin{{soluciones}}{{{ini}}}\n"
            + "".join(f"  \\item\n{pasos_tex(i)}\\vspace{{2pt}}\n" for i in range(ini, fin_ + 1))
            + "\\end{soluciones}\n\\end{multicols}\n\n")


items = lambda a, b: "".join(f"  \\item ${E[i]['enunciado']} =$\n" for i in range(a, b + 1))

zona = r"""\begin{document}

% =====================================================================
%  ZONA EDITABLE: rellenar solo lo marcado con [ ... ]
% =====================================================================
% Organización interna (no se imprime): Ficha Nº 83 · aritmetica-03

\datosficha
  {Aritmética y Números}
  {1º ESO}
  {Sumas y restas de números enteros}
  {Practica sumas y restas de números enteros, con y sin paréntesis, con resultados positivos y negativos, en 18 ejercicios con soluciones.}

\cabecera

\cuadrorepaso
  {%
    \item \textbf{Mismo signo:} se suman los números y se deja el signo que tienen ($-3 - 5 = -8$).
    \item \textbf{Distinto signo:} se restan y se pone el signo del que tiene mayor valor absoluto ($-9 + 4 = -5$).
    \item \textbf{Quitar paréntesis:} un $+$ delante deja el signo igual y un $-$ delante lo cambia: $-(-6) = +6$.
    \item \textbf{Operaciones dentro:} se hacen primero. Si sale negativo, se deja entre paréntesis: $3 - (2 - 7) = 3 - (-5)$.
  }
  {%
    {\footnotesize\textbf{Regla de los signos al quitar paréntesis}}\par\vspace{2pt}
    {\footnotesize$\begin{array}{l@{\qquad}l} +(+3) = {\color{mpnGreen}+3} & -(+3) = {\color{mpnRed}-3} \\ +(-3) = {\color{mpnRed}-3} & -(-3) = {\color{mpnGreen}+3} \end{array}$}\par\vspace{5pt}
    {\footnotesize\textbf{Sumar o restar dos enteros}}\par\vspace{2pt}
    {\footnotesize Mismo signo, se suman: \ ${\color{mpnGreen}-}3 \mathbin{\color{mpnGreen}-} 5 = {\color{mpnGreen}-}8$}\par\vspace{2pt}
    {\footnotesize Distinto signo, se restan y \\ se pone el signo del mayor: \ ${\color{mpnBlue}-9} + 4 = {\color{mpnBlue}-}5$}
  }
  {%
    $(-5) - (-8) + (2 - 9) =$\par\vspace{2pt}
    \textbf{1.} Paréntesis con operación: $2 - 9 = -7$.\par
    \textbf{2.} Quitamos paréntesis: $-5 + 8 - 7$.\par
    \textbf{3.} De izquierda a derecha: $-5 + 8 = 3$ y $3 - 7 = \res{-4}$.
  }
  {%
    \textbf{1. Olvidar que menos por menos es más:}\par
    en $7 - (-4)$ los dos signos menos se convierten en más: $7 + 4 = 11$, no $7 - 4 = 3$.\par\vspace{4pt}
    \textbf{2. Restar cuando los dos son negativos:}\par
    en $-3 - 5$ los dos números son negativos, así que se suman: $-8$, no $2$ ni $-2$.
  }

% Disposición: \begin{ejercicios}{n} = 2 columnas; [1]{n} = 1 columna; [3]{n} = 3 columnas
\nivel{NIVEL 1 · BÁSICO}{Calcula · sumas y restas de dos números enteros, con y sin paréntesis}
\begin{ejercicios}[3]{1}
""" + items(1, 6) + r"""\end{ejercicios}

\nivel{NIVEL 2 · INTERMEDIO}{Calcula · varios números seguidos, de izquierda a derecha o juntando positivos y negativos}
\begin{ejercicios}[3]{7}
""" + items(7, 12) + r"""\end{ejercicios}

\nivel{NIVEL 3 · AVANZADO}{Calcula · paréntesis y corchetes con operaciones dentro, de dentro hacia fuera}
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
print("escrita", SALIDA, "·", "ficha aprobada" if SEMILLA is None else f"variante con semilla {SEMILLA}")
