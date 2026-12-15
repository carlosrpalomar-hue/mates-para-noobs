"""Escribe la ficha aritmetica-35 (Magnitudes: ¿directa, inversa o ninguna?, 1º/2º ESO). Ficha Nº 183, sin vídeo.

Ficha entera como el nivel 3 de la Nº 97 (aritmetica-17): decidir si dos magnitudes son directa o inversamente
proporcionales o ninguna cosa. En el nivel 3, razonado con un ejemplo con números (comprobado en la receta).
Uso: python ficha_aritmetica_35.py <tex_con_preambulo> <salida.tex>
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.stdout.reconfigure(encoding="utf-8")
from recetas.aritmetica_35 import EJERCICIOS, hueco, solucion

PREAMBULO, SALIDA = sys.argv[1], sys.argv[2]

SOL = {i: solucion(*e) for i, e in EJERCICIOS.items()}


def bloque(titulo, desc, ini, fin_, ncol=2):
    cuerpo = "".join(f"  \\item \\begin{{minipage}}[t]{{\\linewidth}}\\raggedright {SOL[i][1]}\\end{{minipage}}\n\\vspace{{3pt}}\n"
                     for i in range(ini, fin_ + 1))
    if ncol == 1:
        return (f"\\nivel{{{titulo}}}{{{desc}}}\n\\begin{{soluciones}}{{{ini}}}\n" + cuerpo + "\\end{soluciones}\n\n")
    return (f"\\nivel{{{titulo}}}{{{desc}}}\n"
            f"\\begin{{multicols}}{{{ncol}}}\\raggedcolumns\\raggedright\\widowpenalty=10000 \\clubpenalty=10000\n"
            f"\\begin{{soluciones}}{{{ini}}}\n" + cuerpo + "\\end{soluciones}\n\\end{multicols}\n\n")


# hueco al final de la línea, a la derecha; si no cabe, en la línea siguiente (truco del TeXbook)
RESP = (f"{{\\unskip\\nobreak\\hfil\\penalty50\\hskip1em\\hbox{{}}\\nobreak\\hfill"
        f"\\mbox{{{hueco(2.2)}}}\\parfillskip=0pt\\par}}")
# cada enunciado en su minipage: así no se parte entre las dos columnas
items = lambda a, b: "".join(f"  \\item \\begin{{minipage}}[t]{{\\linewidth}}{SOL[i][0]}{RESP}\\end{{minipage}}\n"
                             for i in range(a, b + 1))

V, A, R = (lambda t: rf"{{\color{{mpnGreen}}{t}}}"), (lambda t: rf"{{\color{{mpnBlue}}{t}}}"), (lambda t: rf"{{\color{{mpnRed}}{t}}}")
VISTAZO = (r"{\footnotesize\textbf{Duplica una y mira la otra}}\par\vspace{3pt}"
           r"{\footnotesize\renewcommand{\arraystretch}{1.3}\begin{tabular}{@{}l@{\;$\to$\;}l@{}}"
           r"doble $\to$ doble & " + V(r"\textbf{directa}") + r"\\"
           r"doble $\to$ mitad & " + A(r"\textbf{inversa}") + r"\\"
           r"ni doble ni mitad & " + R(r"\textbf{ninguna}") + r"\end{tabular}}"
           r"\par\vspace{6pt}{\footnotesize\textbf{Con números}}\par\vspace{3pt}"
           r"$\dfrac{6}{1} = \dfrac{12}{2} = " + V(r"\boldsymbol{6}") + r"$ {\scriptsize cociente fijo}\par\vspace{3pt}"
           r"$2 \cdot 4 = 4 \cdot 2 = " + A(r"\boldsymbol{8}") + r"$ {\scriptsize producto fijo}")

zona = r"""\begin{document}

% =====================================================================
%  ZONA EDITABLE: rellenar solo lo marcado con [ ... ]
% =====================================================================
% Organización interna (no se imprime): Ficha Nº 183 · aritmetica-35

\datosficha
  {Aritmética y Números}
  {1º/2º ESO}
  {Magnitudes: ¿directa, inversa o ninguna?}
  {Decide si dos magnitudes son directamente proporcionales, inversamente o ninguna cosa, y razónalo con ejemplos con números, en 18 ejercicios con soluciones.}

\cabecera

\cuadrorepaso
  {%
    \item \textbf{Directa:} al doble le corresponde el doble y al triple, el triple. El cociente entre las dos es siempre el mismo.
    \item \textbf{Inversa:} al doble le corresponde la mitad y al triple, la tercera parte. El producto de las dos es siempre el mismo.
    \item \textbf{Ninguna:} que dos cosas suban (o bajen) a la vez no basta. Si con el doble no sale el doble ni la mitad, no son proporcionales.
    \item \textbf{Cómo comprobarlo:} pon un ejemplo con números: duplica una magnitud y mira qué le pasa a la otra.
  }
  {%
    """ + VISTAZO + r"""
  }
  {%
    Los minutos que un grifo está abierto y los litros que salen.\par\vspace{3pt}
    \textbf{1.} 1 minuto $\to$ 12 litros; 2 minutos $\to$ 24 litros.\par
    \textbf{2.} El doble de minutos da el doble de litros.\par
    \textbf{3.} El cociente es fijo: $\tfrac{12}{1} = \tfrac{24}{2} = 12$.\par\vspace{2pt}
    Son \textbf{directamente proporcionales}.
  }
  {%
    \textbf{1. Creer que si suben juntas son directas:} las horas de estudio y la nota suben juntas, pero el doble de horas no asegura el doble de nota.\par\vspace{5pt}
    \textbf{2. Creer que si una baja es inversa:} una vela baja al pasar el tiempo, pero con el doble de tiempo no queda la mitad: no es inversa.
  }

% Disposición: \begin{ejercicios}{n} = 2 columnas; [1]{n} = 1 columna; [3]{n} = 3 columnas
\nivel{NIVEL 1 · BÁSICO}{¿Directamente proporcionales o inversamente? Situaciones claras}
\begin{ejercicios}{1}
""" + items(1, 6) + r"""\end{ejercicios}

\nivel{NIVEL 2 · INTERMEDIO}{¿Directamente, inversamente o ninguna? Ojo, alguna no es proporcional}
\begin{ejercicios}{7}
""" + items(7, 12) + r"""\end{ejercicios}

\nivel{NIVEL 3 · AVANZADO}{¿Directamente, inversamente o ninguna? Demuéstralo con números}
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
zona += bloque("SOLUCIONES · NIVEL 3 · AVANZADO", "Ejercicios 13 al 18", 13, 18, ncol=1)
zona += "\\end{document}\n"

pre = open(PREAMBULO, encoding="utf-8").read()
pre = pre[:pre.index(r"\begin{document}")]
assert "leftmargin=17pt" in pre
open(SALIDA, "w", encoding="utf-8", newline="\n").write(pre + zona)
print("escrita", SALIDA)
