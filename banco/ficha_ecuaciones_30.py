"""Escribe la ficha ecuaciones-30 (Repaso de sistemas lineales y no lineales, 4º ESO). Ficha Nº 182, sin vídeo.

Mezcla lineales algo más difíciles que los de la Nº 32 con no lineales como los de la Nº 33, sin repetir sus ejercicios.
Las soluciones las calcula y comprueba recetas/ecuaciones_30.py; van por parejas lado a lado (sin huecos).
Uso: python ficha_ecuaciones_30.py <tex_con_preambulo> <salida.tex>
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.stdout.reconfigure(encoding="utf-8")
from recetas.ecuaciones_30 import EJEMPLO, EJERCICIOS, solucion

PREAMBULO, SALIDA = sys.argv[1], sys.argv[2]

SOL = {i: solucion(e) for i, e in EJERCICIOS.items()}
EJ_ENUN, EJ_SOL, _ = solucion(EJEMPLO)


def bloque(titulo, desc, ini, fin_):
    """Soluciones por parejas lado a lado; el número de la derecha va a mano para que las dos empiecen a la misma altura."""
    filas = ""
    for i in range(ini, fin_ + 1, 2):
        filas += ("  \\filbreak\n" if i != ini else "") + (
            f"  \\setcounter{{enumi}}{{{i - 1}}}\\item \\begin{{minipage}}[t]{{0.47\\linewidth}}\\raggedright {SOL[i][1]}\\end{{minipage}}\\hfill"
            f"\\begin{{minipage}}[t]{{0.5\\linewidth}}\\leavevmode\\refstepcounter{{enumi}}\\makebox[16pt][l]{{\\textbf{{\\color{{mpnNavy}}\\arabic{{enumi}}.}}}}"
            f"\\begin{{minipage}}[t]{{\\dimexpr\\linewidth-16pt\\relax}}\\raggedright {SOL[i + 1][1]}\\end{{minipage}}\\end{{minipage}}\n\\vspace{{6pt}}\n")
    return (f"\\nivel{{{titulo}}}{{{desc}}}\n"
            f"\\begin{{soluciones}}{{{ini}}}\n" + filas + "\\end{soluciones}\n\\filbreak\n\n")


items = lambda a, b: "".join(f"  \\item {SOL[i][0]}\n" for i in range(a, b + 1))

VISTAZO = (r"{\footnotesize\textbf{Lineal: prepara cada ecuación}}\par\vspace{3pt}"
           r"$\dfrac{x}{2} + \dfrac{y}{3} = 4 \;\xrightarrow{\;{\color{mpnGreen}\cdot\, 6}\;}\; 3x + 2y = 24$\par\vspace{6pt}"
           r"{\footnotesize\textbf{No lineal: despeja y sustituye}}\par\vspace{3pt}"
           r"$\begin{array}{@{}l@{}}x + y = 5 \;\Rightarrow\; {\color{mpnBlue}y = 5 - x}\\[2pt]"
           r"x\,{\color{mpnBlue}(5 - x)} = 6 \;\Rightarrow\; x^2 - 5x + 6 = 0\\[2pt]"
           r"x = 3 \to {\color{mpnGreen}y = 2}, \quad x = 2 \to {\color{mpnGreen}y = 3}\end{array}$")

zona = r"""\begin{document}

% =====================================================================
%  ZONA EDITABLE: rellenar solo lo marcado con [ ... ]
% =====================================================================
% Organización interna (no se imprime): Ficha Nº 182 · ecuaciones-30

\datosficha
  {Ecuaciones y Sistemas}
  {4º ESO}
  {Repaso de sistemas lineales y no lineales}
  {Repasa los sistemas de 4º: lineales con paréntesis, fracciones y decimales, y no lineales con potencias, exponenciales, logaritmos y raíces, en 18 ejercicios con soluciones.}

\cabecera

\cuadrorepaso
  {%
    \item \textbf{Lineales:} quita denominadores (por el m.c.m.) o decimales ($\cdot\,10$), luego paréntesis, y ordena hasta $ax + by = c$. Después, el método más cómodo.
    \item \textbf{No lineales:} despeja una incógnita en la ecuación más sencilla y sustituye en la otra. Suele quedar una ecuación de 2.º grado.
    \item \textbf{Exponenciales y logaritmos:} iguala exponentes o cambia $u = 2^x$; junta los logaritmos ($\log x + \log y = \log xy$) y quítalos con la definición.
    \item \textbf{Cada $x$ con su $y$:} calcula la otra incógnita para cada valor y comprueba en el enunciado. Con logaritmos, raíces o $\tfrac{1}{x}$, mira que valgan.
  }
  {%
    """ + VISTAZO + r"""
  }
  {%
    Resuelve:\par\vspace{2pt}
    {\footnotesize """ + EJ_SOL + r"""}
  }
  {%
    \textbf{1. Emparejar mal:} con dos valores de $x$, cada uno tiene su $y$. Calcúlala en la ecuación más sencilla y no mezcles las parejas.\par\vspace{5pt}
    \textbf{2. Multiplicar solo un término:} al quitar denominadores, el m.c.m. multiplica a todos, también al número del otro lado. Y el menos delante de una fracción cambia todo el numerador.
  }

% Disposición: \begin{ejercicios}{n} = 2 columnas; [1]{n} = 1 columna; [3]{n} = 3 columnas
\nivel{NIVEL 1 · BÁSICO}{Resuelve · lineales con paréntesis, fracciones y decimales (1–3) y no lineales sencillos (4–6)}
\begin{ejercicios}[3]{1}
""" + items(1, 6) + r"""\end{ejercicios}

\nivel{NIVEL 2 · INTERMEDIO}{Resuelve · lineales con fracciones (7–8), circunferencia y recta, factor común, dos bases y logaritmos}
\begin{ejercicios}[3]{7}
""" + items(7, 12) + r"""\end{ejercicios}

\nivel{NIVEL 3 · AVANZADO}{Resuelve · lineales con todo junto (13 y 15), parábola, raíces, logaritmo con exponencial y $\tfrac{1}{x}$}
\begin{ejercicios}[3]{13}
""" + items(13, 18) + r"""\end{ejercicios}

% Cuadro de soluciones finales, justo después del Nivel 3
% SOLO el resultado de cada ejercicio, sin desarrollo
\filbreak
\cuadroresumen[\footnotesize]
"""
for a, b in ((1, 6), (7, 12), (13, 18)):
    zona += "  {%\n" + "".join(f"    \\item {SOL[i][2]}\n" for i in range(a, b + 1)) + "  }\n"
zona += "\n% Sin saltos de página manuales: las soluciones paso a paso siguen justo después del cuadro resumen\n\\filbreak\n\\cabecerasoluciones\n\n"
zona += bloque("SOLUCIONES · NIVEL 1 · BÁSICO", "Ejercicios 1 al 6", 1, 6)
zona += bloque("SOLUCIONES · NIVEL 2 · INTERMEDIO", "Ejercicios 7 al 12", 7, 12)
zona += bloque("SOLUCIONES · NIVEL 3 · AVANZADO", "Ejercicios 13 al 18", 13, 18)
zona += "\\end{document}\n"

pre = open(PREAMBULO, encoding="utf-8").read()
pre = pre[:pre.index(r"\begin{document}")]
assert "leftmargin=17pt" in pre
open(SALIDA, "w", encoding="utf-8", newline="\n").write(pre + zona)
print("escrita", SALIDA)
