"""Escribe la ficha estadistica-03 (Estadística: tablas de frecuencias y parámetros, 3º ESO). Ficha Nº 141, sin vídeo.

Tema nuevo. Parte de las de 1º y 2º y añade lo de 3º: cuartiles, recorrido intercuartílico, percentiles, desviación típica
y coeficiente de variación. Las soluciones las hace recetas/estadistica_03.py.
Las soluciones van por parejas lado a lado (sin huecos), con las dos a la misma altura.
Uso: python ficha_estadistica_03.py <tex_con_preambulo> <salida.tex>
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.stdout.reconfigure(encoding="utf-8")
from recetas.estadistica_03 import EJEMPLO, EJERCICIOS, solucion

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
# En una columna, \filbreak antes de cada ejercicio (si no, LaTeX salta de página antes del título del nivel)
items1 = lambda a, b: "".join(f"  {'' if i == a else chr(92) + 'filbreak '}\\item {SOL[i][0]}\n" for i in range(a, b + 1))

VISTAZO = (r"{\footnotesize\textbf{Cuartiles (datos ordenados, $N = 7$)}}\par\vspace{2pt}"
           r"$\begin{array}{@{}c@{\;\;}c@{\;\;}c@{\;\;}c@{\;\;}c@{\;\;}c@{\;\;}c@{}}"
           r"2 & {\color{mpnBlue}\boldsymbol{4}} & 5 & {\color{mpnRed}\boldsymbol{7}} & 8 & {\color{mpnGreen}\boldsymbol{9}} & 12 \\"
           r" & {\scriptstyle\color{mpnBlue}Q_1} & & {\scriptstyle\color{mpnRed}\mathrm{Me}} & & {\scriptstyle\color{mpnGreen}Q_3} & "
           r"\end{array}$\par\vspace{1pt}"
           r"{\scriptsize $\tfrac{7}{4} = 1{,}75 \to$ el 2.\textsuperscript{o}; \enspace RI $= 9 - 4 = 5$}\par\vspace{5pt}"
           r"{\footnotesize\textbf{Desviación típica}}\par\vspace{2pt}"
           r"$\sigma = \sqrt{\dfrac{\sum ({\color{mpnBlue}x - \bar{x}})^2 \cdot f}{N}}$\par\vspace{1pt}"
           r"{\scriptsize la varianza es $\sigma^2$ (lo de dentro de la raíz)}")

zona = r"""\begin{document}

% =====================================================================
%  ZONA EDITABLE: rellenar solo lo marcado con [ ... ]
% =====================================================================
% Organización interna (no se imprime): Ficha Nº 141 · estadistica-03

\datosficha
  {Estadística y Probabilidad}
  {3º ESO}
  {Estadística: tablas de frecuencias y parámetros}
  {Calcula e interpreta cuartiles, percentiles y la desviación típica, y compara grupos, en 18 ejercicios con soluciones.}

\cabecera

\cuadrorepaso
  {%
    \item \textbf{Cuartiles:} $Q_1$, Me y $Q_3$ parten los datos ordenados en cuatro partes iguales. Sus puestos son $\tfrac{N}{4}$, $\tfrac{N}{2}$ y $\tfrac{3N}{4}$.
    \item \textbf{El puesto:} si sale decimal, se toma el puesto siguiente; si sale entero, la media de ese dato y el siguiente.
    \item \textbf{Recorrido intercuartílico:} RI $= Q_3 - Q_1$ mide cuánto ocupa el $50\%$ central. No le afectan los datos extremos.
    \item \textbf{Desviación típica $\sigma$:} cuánto se separan los datos de la media. Para comparar grupos con medias distintas, $\mathrm{CV} = \tfrac{\sigma}{\bar{x}} \cdot 100$.
  }
  {%
    """ + VISTAZO + r"""
  }
  {%
    Calcula la media y la desviación típica de $2,\ 4,\ 4,\ 10$.\par\vspace{3pt}
    """ + EJ_SOL + r"""
  }
  {%
    \textbf{1. Olvidar la raíz:} $\tfrac{\sum (x - \bar{x})^2 \cdot f}{N}$ es la varianza; $\sigma$ es su raíz cuadrada, en las mismas unidades que los datos.\par\vspace{6pt}
    \textbf{2. Dar el puesto en vez del dato:} $\tfrac{N}{4}$ dice qué puesto mirar; el cuartil es el dato que está en ese puesto, con los datos ordenados.
  }

% Disposición: \begin{ejercicios}{n} = 2 columnas; [1]{n} = 1 columna; [3]{n} = 3 columnas
\nivel{NIVEL 1 · BÁSICO}{Del 1 al 3, cuartiles y recorrido intercuartílico (RI); del 4 al 6, media y desviación típica $\sigma$}
\begin{ejercicios}[3]{1}
""" + items(1, 6) + r"""\end{ejercicios}

\nivel{NIVEL 2 · INTERMEDIO}{Cuartiles con $F$, $\sigma$ con tabla, regularidad, interpretar cuartiles y coeficiente de variación}
\begin{ejercicios}[1]{7}
""" + items1(7, 12) + r"""\end{ejercicios}

\nivel{NIVEL 3 · AVANZADO}{Razona con los cuartiles, los percentiles y la desviación típica}
\begin{ejercicios}[1]{13}
""" + items1(13, 18) + r"""\end{ejercicios}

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
open(SALIDA, "w", encoding="utf-8", newline="\n").write(pre + zona)
print("escrita", SALIDA)
