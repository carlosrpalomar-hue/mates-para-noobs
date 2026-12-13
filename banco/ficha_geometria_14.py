"""Escribe la ficha geometria-14 (Semejanza y teorema de Tales, 2º/3º ESO). Ficha Nº 129, sin vídeo.

Los ejercicios están elegidos a mano; las soluciones y los dibujos los hace recetas/geometria_14.py.
Uso: python ficha_geometria_14.py <tex_con_preambulo> <salida.tex>
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.stdout.reconfigure(encoding="utf-8")
from recetas.geometria_14 import EJERCICIOS, E, dibujo, solucion, tabla, resolver

PREAMBULO, SALIDA = sys.argv[1], sys.argv[2]

SOL = {i: solucion(e) for i, e in EJERCICIOS.items()}
EJEMPLO = E("tales", r=[4, 10], s=[6, 15], inc=[("s", 1)])
EJ_FILAS = resolver(EJEMPLO)


def bloque(titulo, desc, ini, fin_, cols=2):
    cuerpo = "".join(f"  \\item \\begin{{minipage}}[t]{{\\linewidth}}\\raggedright {SOL[i][1]}\\end{{minipage}}\n\\vspace{{4pt}}\n"
                     for i in range(ini, fin_ + 1))
    return (f"\\nivel{{{titulo}}}{{{desc}}}\n"
            f"\\begin{{multicols}}{{{cols}}}\\raggedcolumns\\raggedright\\widowpenalty=10000 \\clubpenalty=10000\n"
            f"\\begin{{soluciones}}{{{ini}}}\n" + cuerpo + "\\end{soluciones}\n\\end{multicols}\n\n")


items = lambda a, b: "".join(f"  \\item {SOL[i][0]}\n" for i in range(a, b + 1))

F = lambda x: f"{{\\color{{mpnAmberText}}{x}}}"
# Iconos de las figuras (TikZ pequeño, mismo estilo que los dibujos de los ejercicios).
# Ojo: la plantilla no pone TikZ en «En un vistazo»; el usuario lo pidió expresamente (12-12-2026).
_EST = "draw=mpnBlue, fill=mpnBlue!8, thick"
_AUX = "mpnMuted, dashed, thin"


def icono(cuerpo):
    return (r"\tikz[baseline={(0,0.18)}, x=0.68cm, y=0.68cm, line join=round]{" + cuerpo + "}")


ICONOS = {
    "tales": icono(r"\draw[mpnBlue, thick] (-0.1,0) -- (1.4,0) (-0.1,0.35) -- (1.4,0.35) (-0.1,0.8) -- (1.4,0.8);"
                   r"\draw[black!75, thick] (0.45,-0.1) -- (0.15,0.9) (0.75,-0.1) -- (1.15,0.9);"
                   r"\node[font=\tiny] at (0.15,0.17) {$a$};\node[font=\tiny] at (0.03,0.57) {$b$};"
                   r"\node[font=\tiny] at (1.0,0.17) {$a'$};\node[font=\tiny] at (1.2,0.57) {$b'$};"),
    "ptales": icono(r"\filldraw[draw=mpnBlue, fill=mpnBlue!8, thick] (0,0) -- (1.3,0) -- (0.45,0.85) -- cycle;"
                    r"\filldraw[draw=mpnAmberText, fill=mpnAmberText!15, thick] (0.45,0.85) -- (0.18,0.34) -- (0.98,0.34) -- cycle;"),
    "k": icono(r"\filldraw[draw=mpnBlue, fill=mpnBlue!8, thick] (0,0) rectangle (0.4,0.3);"
               r"\filldraw[draw=mpnAmberText, fill=mpnAmberText!12, thick] (0.6,0) rectangle (1.4,0.6);"),
}
ICONOS["tales"] = ICONOS["tales"].replace("baseline={(0,0.18)}", "baseline={(0,0.3)}")
ICONOS["ptales"] = ICONOS["ptales"].replace("baseline={(0,0.18)}", "baseline={(0,0.3)}")


def par(fig, formula):
    return f"{ICONOS[fig]} & {F(formula)}"


VISTAZO = (r"{\footnotesize\renewcommand{\arraystretch}{2.6}$\begin{array}{@{}c@{\;\;}l@{}}"
           + par("tales", r"\dfrac{a}{b} = \dfrac{a'}{b'}") + r"\\ "
           + par("ptales", r"\dfrac{\text{lado pequeño}}{\text{lado grande}} \text{ igual en los tres}") + r"\\ "
           + par("k", r"\text{lados y perímetro} \cdot k, \;\; \text{área} \cdot k^2")
           + r"\end{array}$}\par\vspace{2pt}"
           r"{\footnotesize\textbf{Escala} $1:200$: 1 cm del plano son 200 cm reales.}")

zona = r"""\begin{document}

% =====================================================================
%  ZONA EDITABLE: rellenar solo lo marcado con [ ... ]
% =====================================================================
% Organización interna (no se imprime): Ficha Nº 129 · geometria-14
% resultados-irracionales-permitidos

\datosficha
  {Geometría y Vectores}
  {2º/3º ESO}
  {Semejanza y teorema de Tales}
  {Usa el teorema de Tales y la razón de semejanza para hallar medidas, y resuelve problemas de sombras, escalas y ampliaciones, en 18 ejercicios con soluciones.}

\cabecera

\cuadrorepaso
  {%
    \item \textbf{Teorema de Tales:} si unas rectas paralelas cortan a dos secantes, los segmentos que se forman son proporcionales.
    \item \textbf{Posición de Tales:} un triángulo dentro de otro con un lado paralelo. Son semejantes: sus lados son proporcionales.
    \item \textbf{Razón de semejanza $k$:} lado grande entre su lado pequeño. Los lados y el perímetro se multiplican por $k$; el área, por $k^2$.
    \item \textbf{Escalas y sombras:} en la escala $1:n$, lo real es $n$ veces el plano. A la misma hora, altura y sombra son proporcionales.
  }
  {%
    """ + VISTAZO + r"""
  }
  {%
    \begin{minipage}[t]{0.55\linewidth}\vspace{0pt}\raggedright
    Las rectas azules son paralelas. Halla $x$.
    \end{minipage}\hfill
    \begin{minipage}[t]{0.42\linewidth}\vspace{0pt}\centering
    """ + dibujo(EJEMPLO) + r"""
    \end{minipage}\par\vspace{3pt}
    """ + tabla(EJ_FILAS) + r"""
  }
  {%
    \textbf{1. Emparejar mal los lados:} en la posición de Tales, $\frac{AD}{DB}$ no es igual a $\frac{DE}{BC}$. Con $DE$ y $BC$ se usa el lado entero: $\frac{AD}{AB}$.\par\vspace{4pt}
    \textbf{2. Multiplicar el área por $k$:} si los lados son el triple ($k = 3$), el área no se triplica: se multiplica por $3^2 = 9$.
  }

% Disposición: \begin{ejercicios}{n} = 2 columnas; [1]{n} = 1 columna; [3]{n} = 3 columnas
\nivel{NIVEL 1 · BÁSICO}{Halla $x$ (e $y$) · las rectas azules son paralelas; medidas en cm}
\begin{ejercicios}[3]{1}
""" + items(1, 6) + r"""\end{ejercicios}

\nivel{NIVEL 2 · INTERMEDIO}{Resuelve · posición de Tales, triángulos semejantes, razón $k$ y escalas}
\begin{ejercicios}{7}
""" + items(7, 12) + r"""\end{ejercicios}

\nivel{NIVEL 3 · AVANZADO}{Resuelve · problemas de sombras, escalas y ampliaciones}
\begin{ejercicios}{13}
""" + items(13, 18) + r"""\end{ejercicios}

% Cuadro de soluciones finales, justo después del Nivel 3
% SOLO el resultado de cada ejercicio, sin desarrollo
\cuadroresumen[\footnotesize]
"""
for a, b in ((1, 6), (7, 12), (13, 18)):
    zona += "  {%\n" + "".join(f"    \\item {SOL[i][2]}\n" for i in range(a, b + 1)) + "  }\n"
zona += "\n% Sin saltos de página manuales: las soluciones paso a paso siguen justo después del cuadro resumen\n\\cabecerasoluciones\n\n"
zona += bloque("SOLUCIONES · NIVEL 1 · BÁSICO", "Ejercicios 1 al 6", 1, 6, 3)
zona += bloque("SOLUCIONES · NIVEL 2 · INTERMEDIO", "Ejercicios 7 al 12", 7, 12)
zona += bloque("SOLUCIONES · NIVEL 3 · AVANZADO", "Ejercicios 13 al 18", 13, 18)
zona += "\\end{document}\n"

pre = open(PREAMBULO, encoding="utf-8").read()
pre = pre[:pre.index(r"\begin{document}")]
open(SALIDA, "w", encoding="utf-8", newline="\n").write(pre + zona)
print("escrita", SALIDA)
