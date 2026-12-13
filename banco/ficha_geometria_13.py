"""Escribe la ficha geometria-13 (Áreas y perímetros de figuras planas, 2º ESO). Ficha Nº 128, sin vídeo.

Los ejercicios están elegidos a mano; las soluciones y los dibujos los hace recetas/geometria_13.py.
Uso: python ficha_geometria_13.py <tex_con_preambulo> <salida.tex>
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.stdout.reconfigure(encoding="utf-8")
from recetas.geometria_13 import EJERCICIOS, E, dibujo, solucion, tabla, resolver

PREAMBULO, SALIDA = sys.argv[1], sys.argv[2]

SOL = {i: solucion(e) for i, e in EJERCICIOS.items()}
EJEMPLO = E("pit_rect", b=8, diag=10)
EJ_FILAS = resolver(EJEMPLO)


def bloque(titulo, desc, ini, fin_):
    cuerpo = "".join(f"  \\item \\begin{{minipage}}[t]{{\\linewidth}}\\raggedright {SOL[i][1]}\\end{{minipage}}\n\\vspace{{4pt}}\n"
                     for i in range(ini, fin_ + 1))
    return (f"\\nivel{{{titulo}}}{{{desc}}}\n"
            f"\\begin{{multicols}}{{2}}\\raggedcolumns\\raggedright\\widowpenalty=10000 \\clubpenalty=10000\n"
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
    "cuadrado": icono(rf"\filldraw[{_EST}] (0,0) rectangle (0.8,0.8);"),
    "rectangulo": icono(rf"\filldraw[{_EST}] (0,0) rectangle (1.3,0.7);"),
    "romboide": icono(rf"\filldraw[{_EST}] (0,0) -- (1,0) -- (1.35,0.7) -- (0.35,0.7) -- cycle;"
                      rf"\draw[{_AUX}] (0.35,0) -- (0.35,0.7);"),
    "triangulo": icono(rf"\filldraw[{_EST}] (0,0) -- (1.2,0) -- (0.6,0.8) -- cycle;"
                       rf"\draw[{_AUX}] (0.6,0) -- (0.6,0.8);"),
    "rombo": icono(rf"\filldraw[{_EST}] (0,0.4) -- (0.6,0) -- (1.2,0.4) -- (0.6,0.8) -- cycle;"
                   rf"\draw[{_AUX}] (0,0.4) -- (1.2,0.4) (0.6,0) -- (0.6,0.8);"),
    "trapecio": icono(rf"\filldraw[{_EST}] (0,0) -- (1.3,0) -- (1,0.7) -- (0.3,0.7) -- cycle;"
                      rf"\draw[{_AUX}] (0.3,0) -- (0.3,0.7);"),
    "hexagono": icono(rf"\filldraw[{_EST}] (0:0.45) -- (60:0.45) -- (120:0.45) -- (180:0.45) -- (240:0.45) -- (300:0.45) -- cycle;"
                      rf"\draw[{_AUX}] (0,0) -- (0,-0.39);"),
    "circulo": icono(rf"\filldraw[{_EST}] (0,0) circle (0.42);\draw[{_AUX}] (0,0) -- (0.42,0);"),
    "pitagoras": icono(rf"\filldraw[{_EST}] (0,0) -- (1.2,0) -- (0,0.8) -- cycle;\draw[mpnMuted] (0,0) rectangle (0.15,0.15);"
                       r"\node[font=\tiny] at (0.6,-0.18) {$b$};\node[font=\tiny] at (-0.15,0.4) {$c$};\node[font=\tiny, mpnRed] at (0.75,0.55) {$a$};"),
    "sector": icono(rf"\filldraw[{_EST}] (0,0) -- (0.6,0) arc (0:120:0.6) -- cycle;"),
    "corona": icono(rf"\filldraw[{_EST}, even odd rule] (0,0) circle (0.42) (0,0) circle (0.22);"),
}
ICONOS["sector"] = ICONOS["sector"].replace("baseline={(0,0.18)}", "baseline={(0,0.1)}")
ICONOS["corona"] = ICONOS["corona"].replace("baseline={(0,0.18)}", "baseline={(0,-0.2)}")
ICONOS["hexagono"] = ICONOS["hexagono"].replace("baseline={(0,0.18)}", "baseline={(0,-0.2)}")
ICONOS["circulo"] = ICONOS["circulo"].replace("baseline={(0,0.18)}", "baseline={(0,-0.2)}")


def par(fig, formula):
    return f"{ICONOS[fig]} & {F(formula)}"


VISTAZO = (r"{\footnotesize\textbf{Lo nuevo de 2º}}\par\vspace{3pt}"
           r"{\footnotesize\renewcommand{\arraystretch}{2.3}$\begin{array}{@{}c@{\;\;}l@{}}"
           + par("pitagoras", r"a^2 = b^2 + c^2") + r"\\ "
           + par("sector", r"L = \dfrac{2 \cdot \pi \cdot r \cdot n^\circ}{360}, \;\; A = \dfrac{\pi \cdot r^2 \cdot n^\circ}{360}") + r"\\ "
           + par("corona", r"A = \pi \cdot R^2 - \pi \cdot r^2")
           + r"\end{array}$}\par\vspace{4pt}"
           r"{\footnotesize\textbf{Figuras compuestas:} se parten en figuras conocidas y se suman o se restan las áreas.}")

zona = r"""\begin{document}

% =====================================================================
%  ZONA EDITABLE: rellenar solo lo marcado con [ ... ]
% =====================================================================
% Organización interna (no se imprime): Ficha Nº 128 · geometria-13
% resultados-irracionales-permitidos

\datosficha
  {Geometría y Vectores}
  {2º ESO}
  {Áreas y perímetros de figuras planas}
  {Calcula perímetros y áreas de polígonos y círculos, halla con Pitágoras la medida que falta, y resuelve figuras compuestas y problemas, en 18 ejercicios con soluciones.}

\cabecera

\cuadrorepaso
  {%
    \item \textbf{Perímetro y área:} el perímetro es el borde (cm) y el área, lo de dentro (cm$^2$). Se usan las fórmulas de 1º, con $\pi \approx 3{,}14$.
    \item \textbf{La medida que falta:} si falta una altura, un lado o una diagonal, busca un triángulo rectángulo y usa Pitágoras: $a^2 = b^2 + c^2$.
    \item \textbf{Sector y corona:} el sector es un trozo del círculo ($\frac{n^\circ}{360}$ de él); la corona, el círculo grande menos el pequeño.
    \item \textbf{Figuras compuestas:} se parten en figuras conocidas y se suman o se restan sus áreas. El perímetro es solo el borde de fuera.
  }
  {%
    """ + VISTAZO + r"""
  }
  {%
    \begin{minipage}[t]{0.62\linewidth}\vspace{0pt}\raggedright
    Un rectángulo tiene $8$ cm de base y su diagonal mide $10$ cm. Calcula su perímetro y su área.
    \end{minipage}\hfill
    \begin{minipage}[t]{0.34\linewidth}\vspace{0pt}\centering
    """ + dibujo(EJEMPLO).replace("2.1", "1.6") + r"""
    \end{minipage}\par\vspace{3pt}
    """ + tabla(EJ_FILAS) + r"""
  }
  {%
    \textbf{1. Usar el lado inclinado como altura:} en un trapecio, la altura es la perpendicular entre las bases. Si no la dan, se halla con Pitágoras.\par\vspace{4pt}
    \textbf{2. Contar el borde de dentro en el perímetro:} en una figura compuesta, las líneas por donde se parte no son borde. Solo se suma lo de fuera.
  }

% Disposición: \begin{ejercicios}{n} = 2 columnas; [1]{n} = 1 columna; [3]{n} = 3 columnas
\nivel{NIVEL 1 · BÁSICO}{Calcula el perímetro y el área · las figuras de 1º}
\begin{ejercicios}[3]{1}
""" + items(1, 6) + r"""\end{ejercicios}

\nivel{NIVEL 2 · INTERMEDIO}{Calcula el perímetro y el área · antes halla con Pitágoras la medida «?»; sector y corona}
\begin{ejercicios}[3]{7}
""" + items(7, 12) + r"""\end{ejercicios}

\nivel{NIVEL 3 · AVANZADO}{Resuelve · figuras compuestas y problemas}
\begin{ejercicios}{13}
""" + items(13, 18) + r"""\end{ejercicios}

% Cuadro de soluciones finales, justo después del Nivel 3
% SOLO el resultado de cada ejercicio, sin desarrollo
\cuadroresumen[\footnotesize]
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
open(SALIDA, "w", encoding="utf-8", newline="\n").write(pre + zona)
print("escrita", SALIDA)
