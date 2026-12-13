"""Escribe la ficha aritmetica-18 (Proporcionalidad directa, 1º y 2º ESO).

Nueva Nº 98 (13-12-2026): nivel 1 tablas con huecos y constante, nivel 2 problemas sencillos por reducción a la
unidad, nivel 3 regla de tres directa con problemas más difíciles. La primera versión («Regla de tres directa»)
queda como motor en recetas/regla_de_tres_directa.py.
Los ejercicios están elegidos a mano; las soluciones las calcula recetas/aritmetica_18.py.
Los problemas se resuelven en el cuaderno: solo las tablas llevan huecos.
Uso: python ficha_aritmetica_18.py <tex_con_preambulo> <salida.tex>
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.stdout.reconfigure(encoding="utf-8")
from recetas.aritmetica_18 import EJERCICIOS, solucion
from recetas.proporcionalidad_directa import hueco

PREAMBULO, SALIDA = sys.argv[1], sys.argv[2]

SOL = {i: solucion(*e) for i, e in EJERCICIOS.items()}
EJ_ENUN, EJ_SOL, _ = solucion("unidad", "cuadernos", 4, 10, 7)


def bloque(titulo, desc, ini, fin_, ncol=2):
    cuerpo = "".join(f"  \\item \\begin{{minipage}}[t]{{\\linewidth}}\\raggedright {SOL[i][1]}\\end{{minipage}}\n\\vspace{{3pt}}\n"
                     for i in range(ini, fin_ + 1))
    return (f"\\nivel{{{titulo}}}{{{desc}}}\n"
            f"\\begin{{multicols}}{{{ncol}}}\\raggedcolumns\\raggedright\\widowpenalty=10000 \\clubpenalty=10000\n"
            f"\\begin{{soluciones}}{{{ini}}}\n" + cuerpo + "\\end{soluciones}\n\\end{multicols}\n\n")


def item(i):
    if EJERCICIOS[i][0] == "tabla":
        return f"  \\item \\begin{{minipage}}[t]{{\\linewidth}}{SOL[i][0]}\\par\\vspace{{4pt}}$k =$ {hueco(1.2)}\\end{{minipage}}\n"
    return f"  \\item {SOL[i][0]}\n"


items = lambda a, b: "".join(item(i) for i in range(a, b + 1))

VISTAZO = (r"{\footnotesize\textbf{La tabla: por $k$ y entre $k$}}\par\vspace{3pt}"
           r"{\footnotesize$\renewcommand{\arraystretch}{1.2}\begin{array}{|c|c|c|}\hline 1 & 2 & 4 \\ \hline "
           r"{\color{mpnBlue}3} & 6 & 12 \\ \hline\end{array}"
           r"\quad k = 6 : 2 = {\color{mpnBlue}\boldsymbol{3}}$}\par\vspace{6pt}"
           r"{\footnotesize\textbf{La regla de tres}}\par\vspace{3pt}"
           r"{\footnotesize$\begin{array}{@{}r@{\ \ \longrightarrow\ \ }l@{}}"
           r"{\color{mpnGreen}a} & {\color{mpnBlue}b} \\ {\color{mpnBlue}c} & x \end{array}"
           r"\quad x = \dfrac{{\color{mpnBlue}c} \cdot {\color{mpnBlue}b}}{{\color{mpnGreen}a}}$}")

zona = r"""\begin{document}

% =====================================================================
%  ZONA EDITABLE: rellenar solo lo marcado con [ ... ]
% =====================================================================
% Organización interna (no se imprime): Ficha Nº 98 · aritmetica-18 (nueva versión, 13-12-2026)

\datosficha
  {Aritmética y Números}
  {1º/2º ESO}
  {Proporcionalidad directa}
  {Completa tablas de proporcionalidad directa y halla la constante, resuelve problemas por reducción a la unidad y con la regla de tres directa, en 18 ejercicios con soluciones.}

\cabecera

\cuadrorepaso
  {%
    \item \textbf{Constante:} si son directamente proporcionales, abajo entre arriba sale siempre lo mismo: es la constante $k$.
    \item \textbf{Completar la tabla:} de arriba a abajo se multiplica por $k$; de abajo a arriba se divide entre $k$.
    \item \textbf{Reducción a la unidad:} primero se calcula lo que corresponde a 1 y después se multiplica.
    \item \textbf{Regla de tres directa:} cada magnitud en su columna; se multiplican los dos en cruz y se divide entre el otro.
  }
  {%
    """ + VISTAZO + r"""
  }
  {%
    """ + EJ_ENUN + r"""\par\vspace{3pt}
    """ + EJ_SOL + r"""
  }
  {%
    \textbf{1. Hallar $k$ al revés:} la constante es abajo entre arriba. En la tabla del vistazo, $k = 6 : 2 = 3$, no $2 : 6$.\par\vspace{5pt}
    \textbf{2. Multiplicar los que no están en cruz:} con $4 \to 10$ y $7 \to x$, es $x = 7 \cdot 10 : 4$, no $4 \cdot 10 : 7$.
  }

% Disposición: \begin{ejercicios}{n} = 2 columnas; [1]{n} = 1 columna; [3]{n} = 3 columnas
\nivel{NIVEL 1 · BÁSICO}{Completa la tabla de proporcionalidad directa y halla la constante}
\begin{ejercicios}{1}
""" + items(1, 6) + r"""\end{ejercicios}

\nivel{NIVEL 2 · INTERMEDIO}{Resuelve · problemas sencillos (reducción a la unidad)}
\begin{ejercicios}[1]{7}
""" + items(7, 12) + r"""\end{ejercicios}

\nivel{NIVEL 3 · AVANZADO}{Resuelve con la regla de tres directa · escalas, unidades y un paso más}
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
