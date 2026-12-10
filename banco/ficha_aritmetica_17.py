"""Escribe la ficha aritmetica-17 (Magnitudes directamente proporcionales, 1º ESO). Ficha 1 de las 3 de proporcionalidad.

Los ejercicios están elegidos a mano; las soluciones las calcula recetas/aritmetica_17.py.
Uso: python ficha_aritmetica_17.py <tex_con_preambulo> <salida.tex>
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.stdout.reconfigure(encoding="utf-8")
from recetas.aritmetica_17 import EJERCICIOS, hueco, solucion, tabla

PREAMBULO, SALIDA = sys.argv[1], sys.argv[2]

SOL = {i: solucion(*e) for i, e in EJERCICIOS.items()}
EJ_DATO = ("completa", ("Kilos", "Precio (€)"), (2, 5, None), (6, None, 21))
EJ_TABLA, EJ_SOL, _ = solucion(*EJ_DATO)


def bloque(titulo, desc, ini, fin_, ncol=2):
    cuerpo = "".join(f"  \\item \\begin{{minipage}}[t]{{\\linewidth}}\\raggedright {SOL[i][1]}\\end{{minipage}}\n\\vspace{{2pt}}\n" for i in range(ini, fin_ + 1))
    return (f"\\nivel{{{titulo}}}{{{desc}}}\n"
            f"\\begin{{multicols}}{{{ncol}}}\\raggedcolumns\\raggedright\\widowpenalty=10000 \\clubpenalty=10000\n"
            f"\\begin{{soluciones}}{{{ini}}}\n" + cuerpo + "\\end{soluciones}\n\\end{multicols}\n\n")


HUECOS = {**{i: f"\\par\\vspace{{4pt}}¿Proporcionales? {hueco(1.2)} \\quad $k =$ {hueco(1.2)}" for i in range(1, 7)},
          **{i: "" for i in range(7, 13)},
          **{i: "" for i in range(13, 19)}}   # los problemas se resuelven en el cuaderno: sin hueco
caja = lambda i: f"\\begin{{minipage}}[t]{{\\linewidth}}{SOL[i][0]}{HUECOS[i]}\\end{{minipage}}"
items = lambda a, b: "".join(f"  \\item {caja(i)}\n\\vspace{{4pt}}\n" for i in range(a, b + 1))
items_problema = lambda a, b: "".join(f"  \\item {SOL[i][0]}{HUECOS[i]}\n" for i in range(a, b + 1))

zona = r"""\begin{document}

% =====================================================================
%  ZONA EDITABLE: rellenar solo lo marcado con [ ... ]
% =====================================================================
% Organización interna (no se imprime): Ficha Nº 97 · aritmetica-17

\datosficha
  {Aritmética y Números}
  {1º ESO}
  {Magnitudes directamente proporcionales}
  {Reconoce si dos magnitudes son directamente proporcionales, calcula la constante de proporcionalidad, completa tablas y resuelve problemas por reducción a la unidad, en 18 ejercicios con soluciones.}

\cabecera

\cuadrorepaso
  {%
    \item \textbf{Directamente proporcionales:} si una se multiplica por $2$, por $3$... la otra también. Más kilos, más precio, y en la misma proporción.
    \item \textbf{Constante de proporcionalidad $k$:} dividiendo cada valor de abajo entre el de arriba sale \textbf{siempre lo mismo}.
    \item \textbf{Completar una tabla:} de arriba a abajo se \textbf{multiplica} por $k$; de abajo a arriba se \textbf{divide} entre $k$.
    \item \textbf{Reducción a la unidad:} primero se calcula lo que vale $1$ (dividiendo) y luego se multiplica o se divide.
  }
  {%
    {\footnotesize\textbf{Tabla con $k = 3$}}\par\vspace{3pt}
    {\footnotesize""" + tabla(("Kilos", "Precio (€)"), (1, 2, 4), (3, 6, 12)) + r"""}\par\vspace{4pt}
    {\footnotesize ${\color{mpnBlue}\text{arriba} \cdot k = \text{abajo}}$\par
    ${\color{mpnGreen}\text{abajo} : k = \text{arriba}}$}
  }
  {%
    Completa la tabla:\par\vspace{2pt}
    {\small """ + EJ_TABLA + r"""}\par\vspace{4pt}
    """ + EJ_SOL + r"""
  }
  {%
    \textbf{1. Creer que todo lo que crece a la vez es proporcional:}\par
    la edad y el peso crecen juntos, pero no en la misma proporción.\par\vspace{4pt}
    \textbf{2. Dividir al revés:}\par
    $k$ es abajo entre arriba: $6 : 2 = 3$, no $2 : 6$.
  }

% Disposición: \begin{ejercicios}{n} = 2 columnas; [1]{n} = 1 columna; [3]{n} = 3 columnas
\nivel{NIVEL 1 · BÁSICO}{¿Son directamente proporcionales? Si lo son, da la constante}
\begin{ejercicios}{1}
""" + items(1, 6) + r"""\end{ejercicios}

\nivel{NIVEL 2 · INTERMEDIO}{Completa la tabla de proporcionalidad directa}
\begin{ejercicios}{7}
""" + items(7, 12) + r"""\end{ejercicios}

\nivel{NIVEL 3 · AVANZADO}{Resuelve por reducción a la unidad}
\begin{ejercicios}[1]{13}
""" + items_problema(13, 18) + r"""\end{ejercicios}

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
