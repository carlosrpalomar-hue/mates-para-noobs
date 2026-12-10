"""Escribe la ficha aritmetica-20 (Problemas de proporcionalidad, directa e inversa mezcladas, 1º y 2º ESO).
Ficha de repaso que mezcla las tres de proporcionalidad (Nº 97 a 99).

Los ejercicios están elegidos a mano; las soluciones las calcula recetas/aritmetica_20.py.
El nivel 1 lleva huecos (se responde en la ficha); los problemas, no.
Uso: python ficha_aritmetica_20.py <tex_con_preambulo> <salida.tex>
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.stdout.reconfigure(encoding="utf-8")
from recetas.aritmetica_17 import hueco
from recetas.aritmetica_20 import EJERCICIOS, solucion

PREAMBULO, SALIDA = sys.argv[1], sys.argv[2]

SOL = {i: solucion(*e) for i, e in EJERCICIOS.items()}
EJ_ENUN, EJ_SOL, _ = solucion("problema", "grifos", 2, 6, 3)


def bloque(titulo, desc, ini, fin_, ncol=2):
    cuerpo = "".join(f"  \\item \\begin{{minipage}}[t]{{\\linewidth}}\\raggedright {SOL[i][1]}\\end{{minipage}}\n\\vspace{{3pt}}\n" for i in range(ini, fin_ + 1))
    return (f"\\nivel{{{titulo}}}{{{desc}}}\n"
            f"\\begin{{multicols}}{{{ncol}}}\\raggedcolumns\\raggedright\\widowpenalty=10000 \\clubpenalty=10000\n"
            f"\\begin{{soluciones}}{{{ini}}}\n" + cuerpo + "\\end{soluciones}\n\\end{multicols}\n\n")


HUECOS = {**{i: f"\\par\\vspace{{4pt}}\\hfill {hueco(2.4)}" for i in range(1, 4)},
          **{i: f"\\par\\vspace{{4pt}}¿Cuál es? {hueco(1.8)} \\quad $k =$ {hueco(1.0)}" for i in range(4, 7)}}
caja = lambda i: f"\\begin{{minipage}}[t]{{\\linewidth}}{SOL[i][0]}{HUECOS[i]}\\end{{minipage}}"
items = lambda a, b: "".join(f"  \\item {SOL[i][0]}\n" for i in range(a, b + 1))
items_caja = lambda a, b: "".join(f"  \\item {caja(i)}\n\\vspace{{4pt}}\n" for i in range(a, b + 1))

zona = r"""\begin{document}

% =====================================================================
%  ZONA EDITABLE: rellenar solo lo marcado con [ ... ]
% =====================================================================
% Organización interna (no se imprime): Ficha Nº 100 · aritmetica-20

\datosficha
  {Aritmética y Números}
  {1º/2º ESO}
  {Problemas de proporcionalidad}
  {Decide si cada situación es de proporcionalidad directa, inversa o ninguna, y resuelve problemas mezclados con la regla de tres directa o inversa, en 18 ejercicios con soluciones.}

\cabecera

\cuadrorepaso
  {%
    \item \textbf{Lo primero, decide:} «más..., \textbf{más}...» es \textbf{directa}; «más..., \textbf{menos}...» es \textbf{inversa}.
    \item \textbf{Directa:} el \textbf{cociente} sale siempre igual; en la regla de tres se multiplica \textbf{en cruz}.
    \item \textbf{Inversa:} el \textbf{producto} sale siempre igual; se multiplica la \textbf{misma fila}.
    \item \textbf{Ninguna:} si no se cumple ni una ni otra (la edad y la altura), no se puede usar la regla de tres.
  }
  {%
    {\footnotesize\textbf{¿Directa o inversa?}}\par\vspace{3pt}
    {\footnotesize$\begin{array}{@{}l@{\quad}l@{\quad}l@{}}
      & {\color{mpnGreen}\textbf{Directa}} & {\color{mpnBlue}\textbf{Inversa}} \\[2pt]
      \text{Cambian} & \text{más, más} & \text{más, menos} \\
      \text{Constante} & y : x & x \cdot y \\
      \text{Se multiplica} & \text{en cruz} & \text{la fila}
    \end{array}$}
  }
  {%
    """ + EJ_ENUN + r"""\par\vspace{3pt}
    """ + EJ_SOL + r"""
  }
  {%
    \textbf{1. Hacerlas todas como directas:}\par
    con 3 grifos no se tarda $3 \cdot 6 : 2 = 9$ h: más grifos, \textbf{menos} horas.\par\vspace{4pt}
    \textbf{2. Olvidar el paso de antes o de después:}\par
    pasa horas a minutos antes de la regla de tres, y al final contesta lo que se pregunta.
  }

% Disposición: \begin{ejercicios}{n} = 2 columnas; [1]{n} = 1 columna; [3]{n} = 3 columnas
\nivel{NIVEL 1 · BÁSICO}{¿Directa, inversa o ninguna? En las tablas, da también la constante}
\begin{ejercicios}{1}
""" + items_caja(1, 6) + r"""\end{ejercicios}

\nivel{NIVEL 2 · INTERMEDIO}{Decide si es directa o inversa y resuelve}
\begin{ejercicios}[1]{7}
""" + items(7, 12) + r"""\end{ejercicios}

\nivel{NIVEL 3 · AVANZADO}{Decide si es directa o inversa y resuelve · con un paso más}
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
