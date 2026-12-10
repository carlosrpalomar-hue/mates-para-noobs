"""Escribe la ficha aritmetica-19 (Regla de tres inversa, 1º y 2º ESO). Ficha 3 de las 3 de proporcionalidad.

Los ejercicios están elegidos a mano; las soluciones las calcula recetas/aritmetica_19.py.
El nivel 1 lleva huecos (se responde en la ficha); los problemas, no.
Uso: python ficha_aritmetica_19.py <tex_con_preambulo> <salida.tex>
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.stdout.reconfigure(encoding="utf-8")
from recetas.aritmetica_17 import hueco
from recetas.aritmetica_19 import EJERCICIOS, solucion, tabla

PREAMBULO, SALIDA = sys.argv[1], sys.argv[2]

SOL = {i: solucion(*e) for i, e in EJERCICIOS.items()}
EJ_ENUN, EJ_SOL, _ = solucion("problema", "grifos", 2, 6, 3)


def bloque(titulo, desc, ini, fin_, ncol=2):
    cuerpo = "".join(f"  \\item \\begin{{minipage}}[t]{{\\linewidth}}\\raggedright {SOL[i][1]}\\end{{minipage}}\n\\vspace{{3pt}}\n" for i in range(ini, fin_ + 1))
    return (f"\\nivel{{{titulo}}}{{{desc}}}\n"
            f"\\begin{{multicols}}{{{ncol}}}\\raggedcolumns\\raggedright\\widowpenalty=10000 \\clubpenalty=10000\n"
            f"\\begin{{soluciones}}{{{ini}}}\n" + cuerpo + "\\end{soluciones}\n\\end{multicols}\n\n")


HUECOS = {i: f"\\par\\vspace{{4pt}}¿Inversamente proporcionales? {hueco(0.8)} \\ $k =$ {hueco(0.8)}" for i in range(1, 7)}
caja = lambda i: f"\\begin{{minipage}}[t]{{\\linewidth}}{SOL[i][0]}{HUECOS[i]}\\end{{minipage}}"
items = lambda a, b: "".join(f"  \\item {SOL[i][0]}{HUECOS.get(i, '')}\n" for i in range(a, b + 1))
items_tabla = lambda a, b: "".join(f"  \\item {caja(i)}\n\\vspace{{4pt}}\n" for i in range(a, b + 1))

zona = r"""\begin{document}

% =====================================================================
%  ZONA EDITABLE: rellenar solo lo marcado con [ ... ]
% =====================================================================
% Organización interna (no se imprime): Ficha Nº 99 · aritmetica-19

\datosficha
  {Aritmética y Números}
  {1º/2º ESO}
  {Regla de tres inversa}
  {Reconoce si dos magnitudes son inversamente proporcionales, calcula su constante y resuelve problemas con la regla de tres inversa, en 18 ejercicios con soluciones.}

\cabecera

\cuadrorepaso
  {%
    \item \textbf{Inversamente proporcionales:} si una se multiplica por $2$, por $3$... la otra se \textbf{divide} entre $2$, entre $3$... \textbf{Más} de una, \textbf{menos} de la otra.
    \item \textbf{Constante:} en una tabla inversa, el \textbf{producto} de cada pareja sale siempre igual.
    \item \textbf{Regla de tres inversa:} se multiplican los dos números de la \textbf{misma fila} y se divide entre el otro.
    \item \textbf{Comprueba:} más obreros, \textbf{menos} días. Si te sale al revés, has hecho una directa.
  }
  {%
    {\footnotesize\textbf{Tabla inversa con $k = 12$}}\par\vspace{3pt}
    {\footnotesize""" + tabla(("Obreros", "Días"), (1, 2, 4), (12, 6, 3)) + r"""}\par\vspace{4pt}
    {\footnotesize ${\color{mpnBlue}\text{doble de obreros, mitad de días}}$\par
    ${\color{mpnGreen}1 \cdot 12 = 2 \cdot 6 = 4 \cdot 3 = 12}$}
  }
  {%
    """ + EJ_ENUN + r"""\par\vspace{3pt}
    """ + EJ_SOL + r"""
  }
  {%
    \textbf{1. Hacerla como si fuera directa:}\par
    si 4 obreros tardan 6 días, 8 obreros no tardan 12: más obreros, \textbf{menos} días.\par\vspace{4pt}
    \textbf{2. Multiplicar en cruz en la inversa:}\par
    en la inversa se multiplica la fila completa: $4 \cdot 6 : 8 = 3$.
  }

% Disposición: \begin{ejercicios}{n} = 2 columnas; [1]{n} = 1 columna; [3]{n} = 3 columnas
\nivel{NIVEL 1 · BÁSICO}{¿Son inversamente proporcionales? Si lo son, da la constante}
\begin{ejercicios}{1}
""" + items_tabla(1, 6) + r"""\end{ejercicios}

\nivel{NIVEL 2 · INTERMEDIO}{Resuelve con una regla de tres inversa}
\begin{ejercicios}[1]{7}
""" + items(7, 12) + r"""\end{ejercicios}

\nivel{NIVEL 3 · AVANZADO}{Resuelve con una regla de tres inversa · la x a la izquierda o un paso más}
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
