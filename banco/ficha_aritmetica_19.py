"""Escribe la ficha aritmetica-19 (Proporcionalidad inversa, 1º y 2º ESO).

Nueva Nº 99 (13-12-2026), mismo modelo que la Nº 98: nivel 1 tablas con huecos y constante (el producto),
nivel 2 problemas sencillos por reducción a la unidad, nivel 3 regla de tres inversa más difícil. La primera versión
(«Regla de tres inversa») queda como motor en recetas/regla_de_tres_inversa.py.
Los ejercicios están elegidos a mano; las soluciones las calcula recetas/aritmetica_19.py.
Los problemas se resuelven en el cuaderno: solo las tablas llevan huecos.
Uso: python ficha_aritmetica_19.py <tex_con_preambulo> <salida.tex>
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.stdout.reconfigure(encoding="utf-8")
from recetas.aritmetica_19 import EJERCICIOS, solucion
from recetas.proporcionalidad_directa import hueco

PREAMBULO, SALIDA = sys.argv[1], sys.argv[2]

SOL = {i: solucion(*e) for i, e in EJERCICIOS.items()}
EJ_ENUN, EJ_SOL, _ = solucion("unidad", "grifos", 3, 8, 6)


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

VISTAZO = (r"{\footnotesize\textbf{La tabla: doble arriba, mitad abajo}}\par\vspace{3pt}"
           r"{\footnotesize$\renewcommand{\arraystretch}{1.2}\begin{array}{|c|c|c|}\hline 1 & 2 & 4 \\ \hline "
           r"12 & 6 & 3 \\ \hline\end{array}"
           r"\quad k = 2 \cdot 6 = {\color{mpnBlue}\boldsymbol{12}}$}\par\vspace{6pt}"
           r"{\footnotesize\textbf{La regla de tres inversa}}\par\vspace{3pt}"
           r"{\footnotesize$\begin{array}{@{}r@{\ \ \longrightarrow\ \ }l@{}}"
           r"{\color{mpnBlue}a} & {\color{mpnBlue}b} \\ {\color{mpnGreen}c} & x \end{array}"
           r"\quad x = \dfrac{{\color{mpnBlue}a} \cdot {\color{mpnBlue}b}}{{\color{mpnGreen}c}}$}")

zona = r"""\begin{document}

% =====================================================================
%  ZONA EDITABLE: rellenar solo lo marcado con [ ... ]
% =====================================================================
% Organización interna (no se imprime): Ficha Nº 99 · aritmetica-19 (nueva versión, 13-12-2026)

\datosficha
  {Aritmética y Números}
  {1º/2º ESO}
  {Proporcionalidad inversa}
  {Completa tablas de proporcionalidad inversa y halla la constante, resuelve problemas por reducción a la unidad y con la regla de tres inversa, en 18 ejercicios con soluciones.}

\cabecera

\cuadrorepaso
  {%
    \item \textbf{Inversamente proporcionales:} al doble de una le corresponde la mitad de la otra. Más de una, \textbf{menos} de la otra.
    \item \textbf{Constante y tabla:} el \textbf{producto} de cada pareja es siempre $k$. Cada hueco es $k$ entre el otro número de su columna.
    \item \textbf{Reducción a la unidad:} primero lo que corresponde a 1 (se \textbf{multiplica}) y después se \textbf{divide}.
    \item \textbf{Regla de tres inversa:} se multiplican los dos números de la \textbf{misma fila} y se divide entre el otro.
  }
  {%
    """ + VISTAZO + r"""
  }
  {%
    """ + EJ_ENUN + r"""\par\vspace{3pt}
    """ + EJ_SOL + r"""
  }
  {%
    \textbf{1. Hacerla como si fuera directa:} si 3 grifos tardan 8 horas, 6 grifos no tardan 16: más grifos, \textbf{menos} horas.\par\vspace{5pt}
    \textbf{2. Hallar $k$ dividiendo:} en la inversa la constante es el \textbf{producto}: $2 \cdot 6 = 12$, no $6 : 2$.
  }

% Disposición: \begin{ejercicios}{n} = 2 columnas; [1]{n} = 1 columna; [3]{n} = 3 columnas
\nivel{NIVEL 1 · BÁSICO}{Completa la tabla de proporcionalidad inversa y halla la constante}
\begin{ejercicios}{1}
""" + items(1, 6) + r"""\end{ejercicios}

\nivel{NIVEL 2 · INTERMEDIO}{Resuelve · problemas sencillos (reducción a la unidad)}
\begin{ejercicios}[1]{7}
""" + items(7, 12) + r"""\end{ejercicios}

\nivel{NIVEL 3 · AVANZADO}{Resuelve con la regla de tres inversa · la x a la izquierda o un paso más}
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
zona += "\\needspace{20\\baselineskip}\n"   # que el título no se quede solo al final de la página
zona += bloque("SOLUCIONES · NIVEL 3 · AVANZADO", "Ejercicios 13 al 18", 13, 18)
zona += "\\end{document}\n"

pre = open(PREAMBULO, encoding="utf-8").read()
pre = pre[:pre.index(r"\begin{document}")]
assert "leftmargin=17pt" in pre
open(SALIDA, "w", encoding="utf-8", newline="\n").write(pre + zona)
print("escrita", SALIDA)
