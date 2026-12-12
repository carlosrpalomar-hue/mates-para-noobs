"""Escribe la ficha geometria-11 (Áreas y perímetros de figuras planas, 1º ESO). Tema nuevo, sin vídeo.

Los ejercicios están elegidos a mano; las soluciones y los dibujos los hace recetas/geometria_11.py.
Uso: python ficha_geometria_11.py <tex_con_preambulo> <salida.tex>
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.stdout.reconfigure(encoding="utf-8")
from recetas.geometria_11 import EJERCICIOS, E, dibujo, solucion, tabla, resolver

PREAMBULO, SALIDA = sys.argv[1], sys.argv[2]

SOL = {i: solucion(e) for i, e in EJERCICIOS.items()}
EJEMPLO = E("romboide", b=8, h=3, lado=5)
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
}
ICONOS["hexagono"] = ICONOS["hexagono"].replace("baseline={(0,0.18)}", "baseline={(0,-0.2)}")
ICONOS["circulo"] = ICONOS["circulo"].replace("baseline={(0,0.18)}", "baseline={(0,-0.2)}")


def par(fig, formula):
    return f"{ICONOS[fig]} & {F(formula)}"


VISTAZO = (r"{\footnotesize\textbf{Perímetro y área}}\par\vspace{2pt}"
           r"{\scriptsize perímetro: el borde (cm) \quad área: lo de dentro (cm$^2$)}\par\vspace{5pt}"
           "\n    {\\footnotesize\\textbf{Fórmulas de las áreas}}\\par\\vspace{3pt}"
           r"{\footnotesize\renewcommand{\arraystretch}{2.2}$\begin{array}{@{}c@{\;\;}l@{\qquad}c@{\;\;}l@{}}"
           + par("cuadrado", "l^2") + " & " + par("rectangulo", r"b \cdot h") + r" \\ "
           + par("romboide", r"b \cdot h") + " & " + par("triangulo", r"\dfrac{b \cdot h}{2}") + r" \\ "
           + par("rombo", r"\dfrac{D \cdot d}{2}") + " & " + par("trapecio", r"\dfrac{(B + b) \cdot h}{2}") + r" \\ "
           + par("hexagono", r"\dfrac{P \cdot ap}{2}") + " & " + par("circulo", r"\pi \cdot r^2")
           + r"\end{array}$}\par\vspace{3pt}"
           r"{\footnotesize Circunferencia: $L = " + F(r"2 \cdot \pi \cdot r") + r"$, con $\pi \approx 3{,}14$}")

zona = r"""\begin{document}

% =====================================================================
%  ZONA EDITABLE: rellenar solo lo marcado con [ ... ]
% =====================================================================
% Organización interna (no se imprime): Ficha Nº 111 · geometria-11
% resultados-irracionales-permitidos

\datosficha
  {Geometría y Vectores}
  {1º ESO}
  {Áreas y perímetros de figuras planas}
  {Calcula el perímetro y el área de polígonos y del círculo, halla una medida a partir de ellos y resuelve problemas, en 18 ejercicios con soluciones.}

\cabecera

\cuadrorepaso
  {%
    \item \textbf{Perímetro:} es la longitud del borde: sumamos todos los lados. Se mide en cm, m\dots
    \item \textbf{Área:} es la superficie de dentro. Se mide en unidades al cuadrado: cm$^2$, m$^2$\dots
    \item \textbf{La altura:} es perpendicular a la base. En el triángulo, el romboide y el trapecio se usa la altura, no el lado inclinado.
    \item \textbf{Polígono regular y círculo:} el área del polígono regular es $\dfrac{P \cdot ap}{2}$. En el círculo, $\pi \approx 3{,}14$; si te dan el diámetro, el radio es la mitad.
  }
  {%
    """ + VISTAZO + r"""
  }
  {%
    \begin{minipage}[t]{0.62\linewidth}\vspace{0pt}\raggedright
    Calcula el perímetro y el área de un romboide de base $8$ cm, lado $5$ cm y altura $3$ cm.
    \end{minipage}\hfill
    \begin{minipage}[t]{0.34\linewidth}\vspace{0pt}\centering
    """ + dibujo(EJEMPLO) + r"""
    \end{minipage}\par\vspace{3pt}
    """ + tabla(EJ_FILAS) + r"""\par\vspace{3pt}
    {\small El perímetro usa los lados ($8$ y $5$); el área, la base y la altura ($8$ y $3$).}
  }
  {%
    \textbf{1. Tomar el lado como altura:} en el romboide de base $8$, lado $5$ y altura $3$, el área no es $8 \cdot 5 = 40$.\par
    Se usa la altura: $8 \cdot 3 = 24$ cm$^2$.\par\vspace{4pt}
    \textbf{2. Usar el diámetro como radio:} en un círculo de diámetro $10$ cm, el área no es $\pi \cdot 10^2$.\par
    El radio es $5$: $\pi \cdot 5^2 = 25\pi \approx 78{,}5$ cm$^2$.
  }

% Disposición: \begin{ejercicios}{n} = 2 columnas; [1]{n} = 1 columna; [3]{n} = 3 columnas
\nivel{NIVEL 1 · BÁSICO}{Calcula el perímetro y el área · cuadrado, rectángulo, triángulos, romboide y rombo}
\begin{ejercicios}[3]{1}
""" + items(1, 6) + r"""\end{ejercicios}

\nivel{NIVEL 2 · INTERMEDIO}{Calcula el perímetro y el área · trapecio, polígonos regulares y círculo}
\begin{ejercicios}[3]{7}
""" + items(7, 12) + r"""\end{ejercicios}

\nivel{NIVEL 3 · AVANZADO}{Resuelve · halla una medida a partir del perímetro o del área, y problemas}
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
