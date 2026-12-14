"""Escribe la ficha aritmetica-34 (Operaciones combinadas con fracciones, 3º ESO). Ficha Nº 135.
Adapta a 3º la antigua Nº 82 (de 2º) con potencias de exponente negativo, sin repetir sus ejercicios ni los
de la Nº 110 (1º). Sin vídeo.

Los ejercicios están elegidos a mano; las soluciones las calcula recetas/aritmetica_34.py.
Las soluciones van por parejas lado a lado (sin huecos), como las de 3º.
Uso: python ficha_aritmetica_34.py <tex_con_preambulo> <salida.tex>
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.stdout.reconfigure(encoding="utf-8")
from recetas.aritmetica_34 import EJEMPLO, EJERCICIOS, enunciado, solucion  # el ejemplo empieza en su cadena: «Calcula:» y el enunciado acabado en «=»

PREAMBULO, SALIDA = sys.argv[1], sys.argv[2]

SOL = {i: solucion(e) for i, e in EJERCICIOS.items()}
_, EJ_SOL, _ = solucion(EJEMPLO)


def ver(i):
    """Solo la expresión: se resuelve en el cuaderno (sin puntos ni cuadros)."""
    return f"${enunciado(EJERCICIOS[i])}$"


def bloque(titulo, desc, ini, fin_):
    """Soluciones por parejas lado a lado (1 con 2, 3 con 4…): cada fila empieza donde acaba la anterior."""
    filas = ""
    for i in range(ini, fin_ + 1, 2):
        filas += ("  \\filbreak\n" if i != ini else "") + (
            f"  \\setcounter{{enumi}}{{{i - 1}}}\\item \\begin{{minipage}}[t]{{0.47\\linewidth}}\\raggedright {SOL[i][1]}\\end{{minipage}}\\hfill"
            # número a mano y minipage [t] dentro: así la 1.ª línea de las dos soluciones queda a la misma altura
            # número a mano: una lista (enumerate) en la minipage derecha la bajaba y las dos quedaban a distinta altura
            f"\\begin{{minipage}}[t]{{0.5\\linewidth}}\\leavevmode\\refstepcounter{{enumi}}\\makebox[16pt][l]{{\\textbf{{\\color{{mpnNavy}}\\arabic{{enumi}}.}}}}"
            f"\\begin{{minipage}}[t]{{\\dimexpr\\linewidth-16pt\\relax}}\\raggedright {SOL[i + 1][1]}\\end{{minipage}}\\end{{minipage}}\n\\vspace{{6pt}}\n")
    return (f"\\nivel{{{titulo}}}{{{desc}}}\n"
            f"\\begin{{soluciones}}{{{ini}}}\n" + filas + "\\end{soluciones}\n\\filbreak\n\n")


items = lambda a, b: "".join(f"  \\item {ver(i)}\n" for i in range(a, b + 1))

G = lambda x: f"{{\\color{{mpnGreen}}{x}}}"
B = lambda x: f"{{\\color{{mpnBlue}}{x}}}"
A = lambda x: f"{{\\color{{mpnAmberText}}{x}}}"
R = lambda x: f"{{\\color{{mpnRed}}{x}}}"

VISTAZO = (r"{\footnotesize\textbf{El orden}}\par\vspace{2pt}"
           r"{\footnotesize$" + A(r"\text{1.º}\ (\;)\ [\;]") + r"\Rightarrow" + R(r"\text{2.º}\ a^{n}\ \sqrt{\;}")
           + r"\Rightarrow" + G(r"\text{3.º}\ \cdot\ :") + r"\Rightarrow" + B(r"\text{4.º}\ +\ -") + r"$}\par\vspace{5pt}"
           "\n    {\\footnotesize\\textbf{Exponente negativo: damos la vuelta}}\\par\\vspace{2pt}"
           r"{\footnotesize$\left(\dfrac{" + R("2") + "}{" + B("3") + r"}\right)^{-2} = \left(\dfrac{" + B("3") + "}{" + R("2")
           + r"}\right)^{2} = \dfrac{9}{4} \qquad 2^{-3} = \left(\dfrac{1}{2}\right)^{3} = \dfrac{1}{8}$}\par\vspace{5pt}"
           "\n    {\\footnotesize\\textbf{El signo no cambia}}\\par\\vspace{2pt}"
           r"{\footnotesize$\left(-\dfrac{1}{2}\right)^{-3} = (-2)^{3} = " + R("-8") + r" \qquad \left(\dfrac{5}{7}\right)^{0} = " + G("1") + "$}")

zona = r"""\begin{document}

% =====================================================================
%  ZONA EDITABLE: rellenar solo lo marcado con [ ... ]
% =====================================================================
% Organización interna (no se imprime): Ficha Nº 135 · aritmetica-34 (adaptación de la Nº 82)

\datosficha
  {Aritmética y Números}
  {3º ESO}
  {Operaciones combinadas con fracciones}
  {Combina las cuatro operaciones con fracciones, potencias de exponente negativo y raíces, con paréntesis y corchetes, en el orden correcto, en 18 ejercicios con soluciones.}

\cabecera

\cuadrorepaso
  {%
    \item \textbf{El orden:} paréntesis y corchetes (de dentro a fuera); potencias y raíces; multiplicaciones y divisiones; al final, sumas y restas.
    \item \textbf{Exponente negativo:} damos la vuelta a la base y el exponente pasa a positivo: $\left(\dfrac{2}{3}\right)^{-2} = \left(\dfrac{3}{2}\right)^{2} = \dfrac{9}{4}$.
    \item \textbf{Exponente 0 y raíces:} todo número (no nulo) elevado a 0 vale 1; la raíz, arriba y abajo: $\sqrt{\dfrac{9}{16}} = \dfrac{3}{4}$.
    \item \textbf{Paso a paso:} en cada «=» escribe la expresión entera, copiando lo que no se calcula; simplificamos al final.
  }
  {%
    """ + VISTAZO + r"""
  }
  {%
    Calcula:\par\vspace{3pt}
    """ + EJ_SOL + r"""\par\vspace{4pt}
    {\small\textbf{1.} Primero la potencia: damos la vuelta a $\dfrac{1}{2}$ y queda $2^{2} = 4$.\par
    \textbf{2.} Después el producto y, al final, la resta con el m.c.m.}
  }
  {%
    \textbf{1. El exponente negativo no da un número negativo:} $2^{-3}$ no es $-8$ ni $-\dfrac{1}{8}$.\par
    Damos la vuelta: $2^{-3} = \left(\dfrac{1}{2}\right)^{3} = \dfrac{1}{8}$.\par\vspace{4pt}
    \textbf{2. Dar la vuelta antes de operar el paréntesis:} en $\left(\dfrac{1}{2} + \dfrac{1}{4}\right)^{-2}$ primero el paréntesis:\par
    $\left(\dfrac{3}{4}\right)^{-2} = \left(\dfrac{4}{3}\right)^{2}$, y no $(2 + 4)^{2}$.
  }

% Disposición: \begin{ejercicios}{n} = 2 columnas; [1]{n} = 1 columna; [3]{n} = 3 columnas
\nivel{NIVEL 1 · BÁSICO}{Calcula y simplifica · exponente negativo y 0, y la jerarquía}
\begin{ejercicios}[3]{1}
""" + items(1, 6) + r"""\end{ejercicios}

\nivel{NIVEL 2 · INTERMEDIO}{Calcula y simplifica · paréntesis, bases negativas y raíces}
\begin{ejercicios}[3]{7}
""" + items(7, 12) + r"""\end{ejercicios}

\nivel{NIVEL 3 · AVANZADO}{Calcula y simplifica · corchetes y varios pasos}
\begin{ejercicios}{13}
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
zona += "\\needspace{20\\baselineskip}\n" + bloque("SOLUCIONES · NIVEL 3 · AVANZADO", "Ejercicios 13 al 18", 13, 18)
zona += "\\end{document}\n"

pre = open(PREAMBULO, encoding="utf-8").read()
pre = pre[:pre.index(r"\begin{document}")]
open(SALIDA, "w", encoding="utf-8", newline="\n").write(pre + zona)
print("escrita", SALIDA)
