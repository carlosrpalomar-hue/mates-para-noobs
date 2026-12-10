"""Escribe la ficha aritmetica-15 (Raíz cuadrada, 1º ESO). Ficha 3 de las 4 de potencias.

Los ejercicios están elegidos a mano; las soluciones las calcula y comprueba este script.
Uso: python ficha_aritmetica_15.py <tex_con_preambulo> <salida.tex>
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.stdout.reconfigure(encoding="utf-8")
from recetas.aritmetica_15 import EJERCICIOS, solucion

PREAMBULO, SALIDA = sys.argv[1], sys.argv[2]

SOL = {i: solucion(*e) for i, e in EJERCICIOS.items()}
EJ = solucion("entera", 75)[1]   # ejemplo resuelto: raíz entera de 75


def bloque(titulo, desc, ini, fin_, ncol=3):
    cuerpo = "".join(f"  \\item \\begin{{minipage}}[t]{{\\linewidth}}\\raggedright {SOL[i][1]}\\end{{minipage}}\n\\vspace{{2pt}}\n" for i in range(ini, fin_ + 1))
    return (f"\\nivel{{{titulo}}}{{{desc}}}\n"
            f"\\begin{{multicols}}{{{ncol}}}\\raggedcolumns\\raggedright\\widowpenalty=10000 \\clubpenalty=10000\n"
            f"\\begin{{soluciones}}{{{ini}}}\n" + cuerpo + "\\end{soluciones}\n\\end{multicols}\n\n")


def hueco(cm):
    """Puntos para escribir la respuesta en la ficha."""
    return f"\\makebox[{cm}cm]{{\\dotfill}}"


HUECOS = {**{i: f" $=$ {hueco(1.8)}" for i in range(1, 13)},
          **{i: f": raíz {hueco(1.6)}, resto {hueco(1.6)}" for i in range(13, 19)}}
items = lambda a, b: "".join(f"  \\item {SOL[i][0]}{HUECOS[i]}\n" for i in range(a, b + 1))

CUADRADOS = r" \\ ".join(" & ".join(f"{a}^2 = {a * a}" for a in range(f, 16, 5)) for f in range(1, 6))

zona = r"""\begin{document}

% =====================================================================
%  ZONA EDITABLE: rellenar solo lo marcado con [ ... ]
% =====================================================================
% Organización interna (no se imprime): Ficha Nº 95 · aritmetica-15

\datosficha
  {Aritmética y Números}
  {1º ESO}
  {Raíz cuadrada}
  {Calcula raíces cuadradas exactas, de memoria y por tanteo, y raíces enteras con su resto, en 18 ejercicios con soluciones.}

\cabecera

\cuadrorepaso
  {%
    \item \textbf{Raíz cuadrada:} el número que, elevado al cuadrado, da el de dentro. $\sqrt{49} = 7$ porque $7^2 = 49$.
    \item \textbf{Cuadrado perfecto:} un número que tiene raíz exacta: $1, 4, 9, 16, 25\ldots$
    \item \textbf{Por tanteo:} primero decenas ($20^2 = 400$, $30^2 = 900$). La última cifra ayuda: si acaba en $6$, la raíz acaba en $4$ o en $6$.
    \item \textbf{Raíz entera:} el mayor número cuyo cuadrado no se pasa. \textbf{Resto} $=$ número $-$ raíz$^2$.
  }
  {%
    {\footnotesize\textbf{Cuadrados perfectos}}\par\vspace{3pt}
    {\scriptsize$\begin{array}{l@{\quad}l@{\quad}l}
      """ + CUADRADOS + r"""
    \end{array}$}
  }
  {%
    Raíz entera de $75$:\par\vspace{2pt}
    \textbf{1.} Se busca entre qué cuadrados está: $8^2 = 64$ no se pasa y $9^2 = 81$ sí.\par
    \textbf{2.} La raíz entera es $8$ y el resto, lo que falta hasta $75$:\par\vspace{2pt}
    """ + EJ + r"""
  }
  {%
    \textbf{1. Dividir entre 2:}\par
    $\sqrt{64}$ no es $64 : 2 = 32$, sino $8$, porque $8^2 = 64$.\par\vspace{4pt}
    \textbf{2. Restar mal el resto:}\par
    el resto de $\sqrt{75}$ es $75 - 8^2 = 75 - 64 = 11$, no $75 - 8 = 67$.
  }

% Disposición: \begin{ejercicios}{n} = 2 columnas; [1]{n} = 1 columna; [3]{n} = 3 columnas
\nivel{NIVEL 1 · BÁSICO}{Calcula la raíz exacta · cuadrados perfectos pequeños}
\begin{ejercicios}[3]{1}
""" + items(1, 6) + r"""\end{ejercicios}

\nivel{NIVEL 2 · INTERMEDIO}{Calcula la raíz exacta por tanteo · números más grandes}
\begin{ejercicios}[3]{7}
""" + items(7, 12) + r"""\end{ejercicios}

\nivel{NIVEL 3 · AVANZADO}{Calcula la raíz entera y el resto}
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
zona += bloque("SOLUCIONES · NIVEL 3 · AVANZADO", "Ejercicios 13 al 18", 13, 18, ncol=2)
zona += "\\end{document}\n"

pre = open(PREAMBULO, encoding="utf-8").read()
pre = pre[:pre.index(r"\begin{document}")]
assert "leftmargin=17pt" in pre
open(SALIDA, "w", encoding="utf-8", newline="\n").write(pre + zona)
print("escrita", SALIDA)
