"""Escribe la ficha geometria-15 (Áreas y volúmenes de cuerpos geométricos, 2º/3º ESO). Ficha Nº 130, sin vídeo.

Los ejercicios están elegidos a mano; las soluciones y los dibujos los hace recetas/geometria_15.py.
Uso: python ficha_geometria_15.py <tex_con_preambulo> <salida.tex>
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.stdout.reconfigure(encoding="utf-8")
from recetas.geometria_15 import EJERCICIOS, E, dibujo, solucion, tabla, resolver

PREAMBULO, SALIDA = sys.argv[1], sys.argv[2]

SOL = {i: solucion(e) for i, e in EJERCICIOS.items()}
EJEMPLO = E("v_cilindro", r=2, h=6)
EJ_AREA = E("a_cilindro", r=2, h=6)
EJ_FILAS = resolver(EJEMPLO) + resolver(EJ_AREA)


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
    "prisma": icono(r"\fill[mpnBlue!10] (0,0) rectangle (0.6,0.6) (0.6,0) -- (0.85,0.18) -- (0.85,0.78) -- (0.25,0.78) -- (0,0.6) -- (0.6,0.6) -- cycle;"
                    r"\draw[mpnBlue, thick] (0,0) rectangle (0.6,0.6) (0.6,0) -- (0.85,0.18) -- (0.85,0.78) -- (0.25,0.78) -- (0,0.6) (0.6,0.6) -- (0.85,0.78);"
                    r"\fill[mpnBlue!10] (1.3,0.05) ellipse (0.28 and 0.09) (1.02,0.05) rectangle (1.58,0.7);"
                    r"\draw[mpnBlue, thick] (1.02,0.05) -- (1.02,0.7) (1.58,0.05) -- (1.58,0.7) (1.3,0.7) ellipse (0.28 and 0.09) (1.02,0.05) arc (180:360:0.28 and 0.09);"),
    "piramide": icono(r"\filldraw[draw=mpnBlue, fill=mpnBlue!10, thick] (0,0) -- (0.6,0) -- (0.85,0.18) -- (0.42,0.85) -- cycle;"
                      r"\draw[mpnBlue, thick] (0.6,0) -- (0.42,0.85);"
                      r"\filldraw[draw=mpnBlue, fill=mpnBlue!10, thick] (1.02,0.05) arc (180:360:0.28 and 0.09) -- (1.3,0.85) -- cycle;"),
    "esfera": icono(r"\filldraw[draw=mpnBlue, fill=mpnBlue!10, thick] (0.4,0.4) circle (0.38);"
                    r"\draw[mpnBlue, thin] (0.02,0.4) arc (180:360:0.38 and 0.11);"),
}


def par(fig, formula):
    return f"{ICONOS[fig]} & {F(formula)}"


VISTAZO = (r"{\footnotesize\textbf{Volúmenes y áreas}}\par\vspace{2pt}"
           r"{\footnotesize\renewcommand{\arraystretch}{2.5}$\begin{array}{@{}c@{\;\;}l@{}}"
           + par("prisma", r"V = A_b \cdot h") + r"\\ "
           + par("piramide", r"V = \dfrac{A_b \cdot h}{3}") + r"\\ "
           + par("esfera", r"V = \dfrac{4}{3} \cdot \pi \cdot r^3, \;\; A = 4 \cdot \pi \cdot r^2")
           + r"\end{array}$}\par\vspace{2pt}"
           r"{\footnotesize $1\ \text{dm}^3 = 1\ \text{L}$, \quad $1\ \text{m}^3 = 1000\ \text{L}$, \quad $\pi \approx 3{,}14$}")

zona = r"""\begin{document}

% =====================================================================
%  ZONA EDITABLE: rellenar solo lo marcado con [ ... ]
% =====================================================================
% Organización interna (no se imprime): Ficha Nº 130 · geometria-15
% resultados-irracionales-permitidos

\datosficha
  {Geometría y Vectores}
  {2º/3º ESO}
  {Áreas y volúmenes de cuerpos geométricos}
  {Calcula volúmenes y áreas de prismas, pirámides, cilindros, conos y esferas, y resuelve problemas con litros, en 18 ejercicios con soluciones.}

\cabecera

\cuadrorepaso
  {%
    \item \textbf{Prisma y cilindro:} el volumen es el área de la base por la altura. En el cilindro la base es un círculo: $V = \pi \cdot r^2 \cdot h$.
    \item \textbf{Pirámide y cono:} su volumen es la tercera parte del prisma o cilindro con la misma base y altura.
    \item \textbf{Área total:} suma las áreas de todas las caras (el desarrollo plano). En el cono, $A_L = \pi \cdot r \cdot g$, con $g$ la generatriz.
    \item \textbf{Capacidad:} $1\ \text{dm}^3 = 1$ litro; $1\ \text{m}^3 = 1000$ litros; $1000\ \text{cm}^3 = 1$ litro.
  }
  {%
    """ + VISTAZO + r"""
  }
  {%
    \begin{minipage}[t]{0.6\linewidth}\vspace{0pt}\raggedright
    Calcula el volumen y el área total de un cilindro de $2$ cm de radio y $6$ cm de altura.
    \end{minipage}\hfill
    \begin{minipage}[t]{0.36\linewidth}\vspace{0pt}\centering
    """ + dibujo(EJEMPLO).replace("scale=", "scale=0.8*") + r"""
    \end{minipage}\par\vspace{3pt}
    {\small """ + tabla(EJ_FILAS) + r"""}
  }
  {%
    \textbf{1. Olvidar el «entre 3»:} la pirámide y el cono no son $A_b \cdot h$. Su volumen es $\dfrac{A_b \cdot h}{3}$.\par\vspace{4pt}
    \textbf{2. Pasar mal a litros:} $1\ \text{m}^3$ no es $1$ litro, son $1000$. Y $1\ \text{cm}^3$ es solo $1$ mililitro.
  }

% Disposición: \begin{ejercicios}{n} = 2 columnas; [1]{n} = 1 columna; [3]{n} = 3 columnas
\nivel{NIVEL 1 · BÁSICO}{Calcula el volumen · prismas, cilindro, pirámide, cono y esfera}
\begin{ejercicios}[3]{1}
""" + items(1, 6) + r"""\end{ejercicios}

\nivel{NIVEL 2 · INTERMEDIO}{Calcula el área total · en la pirámide halla antes la apotema «?»}
\begin{ejercicios}[3]{7}
""" + items(7, 12) + r"""\end{ejercicios}

\nivel{NIVEL 3 · AVANZADO}{Resuelve · problemas de capacidad, áreas y volúmenes}
\begin{ejercicios}{13}
""" + items(13, 18) + r"""\end{ejercicios}

% Cuadro de soluciones finales, justo después del Nivel 3
% SOLO el resultado de cada ejercicio, sin desarrollo
\cuadroresumen[\footnotesize]
"""
for a, b in ((1, 6), (7, 12), (13, 18)):
    zona += "  {%\n" + "".join(f"    \\item {SOL[i][2]}\n" for i in range(a, b + 1)) + "  }\n"
zona += "\n% Sin saltos de página manuales: las soluciones paso a paso siguen justo después del cuadro resumen\n\\needspace{18\\baselineskip}\n\\cabecerasoluciones\n\n"
zona += bloque("SOLUCIONES · NIVEL 1 · BÁSICO", "Ejercicios 1 al 6", 1, 6)
zona += bloque("SOLUCIONES · NIVEL 2 · INTERMEDIO", "Ejercicios 7 al 12", 7, 12)
zona += bloque("SOLUCIONES · NIVEL 3 · AVANZADO", "Ejercicios 13 al 18", 13, 18)
zona += "\\end{document}\n"

pre = open(PREAMBULO, encoding="utf-8").read()
pre = pre[:pre.index(r"\begin{document}")]
open(SALIDA, "w", encoding="utf-8", newline="\n").write(pre + zona)
print("escrita", SALIDA)
