"""Escribe la ficha geometria-12 (Teorema de Pitágoras y aplicaciones, 2º ESO). Ficha Nº 122, tema nuevo, sin vídeo.

Los ejercicios están elegidos a mano; las soluciones y los dibujos los hace recetas/geometria_12.py.
Uso: python ficha_geometria_12.py <tex_con_preambulo> <salida.tex>
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.stdout.reconfigure(encoding="utf-8")
from recetas.geometria_12 import EJERCICIOS, E, dibujo, solucion, tabla, resolver, triangulo

PREAMBULO, SALIDA = sys.argv[1], sys.argv[2]

SOL = {i: solucion(e) for i, e in EJERCICIOS.items()}
EJEMPLO = E("hip", b=16, c=12)
EJ_FILAS = resolver(EJEMPLO)


def bloque(titulo, desc, ini, fin_):
    cuerpo = "".join(f"  \\item \\begin{{minipage}}[t]{{\\linewidth}}\\raggedright {SOL[i][1]}\\end{{minipage}}\n\\vspace{{4pt}}\n"
                     for i in range(ini, fin_ + 1))
    return (f"\\nivel{{{titulo}}}{{{desc}}}\n"
            f"\\begin{{multicols}}{{2}}\\raggedcolumns\\raggedright\\widowpenalty=10000 \\clubpenalty=10000\n"
            f"\\begin{{soluciones}}{{{ini}}}\n" + cuerpo + "\\end{soluciones}\n\\end{multicols}\n\n")


items = lambda a, b: "".join(f"  \\item {SOL[i][0]}\n" for i in range(a, b + 1))

F = lambda x: f"{{\\color{{mpnAmberText}}{x}}}"
# Icono del triángulo rectángulo con sus letras (TikZ pequeño en «En un vistazo», como en la Nº 111).
_EST = "draw=mpnBlue, fill=mpnBlue!8, thick"
ICONO = (r"\tikz[baseline={(0,0.45)}, x=0.75cm, y=0.75cm, line join=round, every node/.style={font=\scriptsize, inner sep=1pt}]{"
         rf"\filldraw[{_EST}] (0,0) -- (1.6,0) -- (0,1.1) -- cycle;"
         r"\draw[mpnMuted] (0,0.18) -- (0.18,0.18) -- (0.18,0);"
         r"\node[below] at (0.8,0) {$b$};\node[left] at (0,0.55) {$c$};"
         r"\node[above right] at (0.8,0.55) {\color{mpnRed}$a$};}")

VISTAZO = (r"{\footnotesize\textbf{El triángulo rectángulo}}\par\vspace{3pt}"
           r"{\footnotesize\renewcommand{\arraystretch}{1.9}$\begin{array}{@{}c@{\quad}l@{}}"
           + ICONO + r" & \begin{array}{@{}l@{}}{\color{mpnRed}a}\text{: hipotenusa}\\ \text{\scriptsize (enfrente del ángulo recto)}\\ b,\ c\text{: catetos}\end{array}"
           + r"\end{array}$}\par\vspace{5pt}"
           r"{\footnotesize\textbf{Qué fórmula usar}}\par\vspace{2pt}"
           r"{\footnotesize\renewcommand{\arraystretch}{1.7}$\begin{array}{@{}l@{\;\Rightarrow\;}l@{}}"
           r"\text{Falta la hipotenusa} & " + F(r"a^2 = b^2 + c^2") + r" \\ "
           r"\text{Falta un cateto} & " + F(r"b^2 = a^2 - c^2") + r" \\ "
           r"\text{¿Es rectángulo?} & 3^2 + 4^2 = 25 = 5^2\ \checkmark"
           r"\end{array}$}")

zona = r"""\begin{document}

% =====================================================================
%  ZONA EDITABLE: rellenar solo lo marcado con [ ... ]
% =====================================================================
% Organización interna (no se imprime): Ficha Nº 122 · geometria-12
% resultados-irracionales-permitidos

\datosficha
  {Geometría y Vectores}
  {2º ESO}
  {Teorema de Pitágoras y aplicaciones}
  {Halla la hipotenusa o un cateto, comprueba si un triángulo es rectángulo y resuelve problemas reales, en 18 ejercicios con soluciones.}

\cabecera

\cuadrorepaso
  {%
    \item \textbf{Hipotenusa y catetos:} en un triángulo rectángulo, los catetos forman el ángulo recto y la hipotenusa está enfrente: es el lado más largo.
    \item \textbf{Teorema de Pitágoras:} la hipotenusa al cuadrado es igual a la suma de los cuadrados de los catetos: $a^2 = b^2 + c^2$.
    \item \textbf{Si falta un cateto:} se resta: $b^2 = a^2 - c^2$. Al final, haz la raíz; si no es exacta, redondea a dos decimales.
    \item \textbf{¿Es rectángulo?:} eleva al cuadrado el lado mayor y súmale los cuadrados de los otros dos. Si sale lo mismo, sí es rectángulo.
  }
  {%
    """ + VISTAZO + r"""
  }
  {%
    \begin{minipage}[t]{0.58\linewidth}\vspace{0pt}\raggedright
    Los catetos de un triángulo rectángulo miden $16$ y $12$ cm. ¿Cuánto mide la hipotenusa?
    \end{minipage}\hfill
    \begin{minipage}[t]{0.38\linewidth}\vspace{0pt}\centering
    """ + dibujo(EJEMPLO) + r"""
    \end{minipage}\par\vspace{3pt}
    """ + tabla(EJ_FILAS) + r"""\par\vspace{3pt}
    {\small Comprobación: la hipotenusa ($20$) es más larga que los dos catetos.}
  }
  {%
    \textbf{1. Sumar al buscar un cateto:} con hipotenusa $13$ y cateto $5$, no es $13^2 + 5^2$.\par
    Se resta: $b^2 = 169 - 25 = 144$, $b = 12$.\par\vspace{4pt}
    \textbf{2. Olvidar la raíz:} si $a^2 = 25$, la hipotenusa no mide $25$.\par
    Falta la raíz: $a = \sqrt{25} = 5$.
  }

% Disposición: \begin{ejercicios}{n} = 2 columnas; [1]{n} = 1 columna; [3]{n} = 3 columnas
\nivel{NIVEL 1 · BÁSICO}{Halla la hipotenusa · el lado marcado con ?}
\begin{ejercicios}[3]{1}
""" + items(1, 6) + r"""\end{ejercicios}

\nivel{NIVEL 2 · INTERMEDIO}{Halla el cateto marcado con ? y comprueba si el triángulo es rectángulo}
\begin{ejercicios}{7}
""" + items(7, 12) + r"""\end{ejercicios}

\nivel{NIVEL 3 · AVANZADO}{Resuelve · escaleras, pantallas, diagonales y otros problemas reales}
\begin{ejercicios}[1]{13}
""" + items(13, 18) + r"""\end{ejercicios}

% Cuadro de soluciones finales, justo después del Nivel 3
% SOLO el resultado de cada ejercicio, sin desarrollo
\cuadroresumen[\footnotesize]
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
open(SALIDA, "w", encoding="utf-8", newline="\n").write(pre + zona)
print("escrita", SALIDA)
