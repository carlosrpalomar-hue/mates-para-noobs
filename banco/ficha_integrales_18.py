"""Escribe la ficha integrales-18 (Derivadas: reglas de derivación, 2º Bachillerato CCSS). Ficha Nº 185, sin vídeo.

Pedida por el usuario a partir de su tabla de reglas de derivación; el nivel avanzado, con derivadas grandes.
Soluciones por parejas lado a lado; las muy anchas del nivel 3, en fila entera.
Uso: python ficha_integrales_18.py <tex_con_preambulo> <salida.tex>
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.stdout.reconfigure(encoding="utf-8")
from recetas.integrales_18 import EJEMPLO, EJERCICIOS, solucion

PREAMBULO, SALIDA = sys.argv[1], sys.argv[2]

SOL = {i: solucion(*e) for i, e in EJERCICIOS.items()}
EJ = solucion(*EJEMPLO)


def par(i, j, izq=0.47):
    der = round(0.97 - izq, 2)
    return (f"  \\setcounter{{enumi}}{{{i - 1}}}\\item \\begin{{minipage}}[t]{{{izq}\\linewidth}}\\raggedright {SOL[i][1]}\\end{{minipage}}\\hfill"
            f"\\begin{{minipage}}[t]{{{der}\\linewidth}}\\leavevmode\\refstepcounter{{enumi}}\\makebox[16pt][l]{{\\textbf{{\\color{{mpnNavy}}\\arabic{{enumi}}.}}}}"
            f"\\begin{{minipage}}[t]{{\\dimexpr\\linewidth-16pt\\relax}}\\raggedright {SOL[j][1]}\\end{{minipage}}\\end{{minipage}}\n\\vspace{{6pt}}\n")


def fila(i):
    return f"  \\setcounter{{enumi}}{{{i - 1}}}\\item {SOL[i][1]}\n\\vspace{{6pt}}\n"


def bloque(titulo, desc, ini, filas):
    cuerpo = "  \\filbreak\n".join(par(*f) if len(f) >= 2 else fila(*f) for f in filas)
    return f"\\nivel{{{titulo}}}{{{desc}}}\n\\begin{{soluciones}}{{{ini}}}\n" + cuerpo + "\\end{soluciones}\n\\filbreak\n\n"


items = lambda a, b: "".join(f"  \\item {SOL[i][0]}\n" for i in range(a, b + 1))

V, A, R = (lambda t: rf"{{\color{{mpnGreen}}{t}}}"), (lambda t: rf"{{\color{{mpnBlue}}{t}}}"), (lambda t: rf"{{\color{{mpnRed}}{t}}}")
VISTAZO = (r"{\footnotesize\textbf{Producto y cociente}}\par\vspace{3pt}"
           r"$(u \cdot v)' = " + A("u'") + r"v + u" + A("v'") + r"$\par\vspace{3pt}"
           r"$\left(\dfrac{u}{v}\right)' = \dfrac{" + A("u'") + r"v - u" + A("v'") + r"}{v^2}$"
           r"\par\vspace{6pt}{\footnotesize\textbf{Cadena: capa a capa}}\par\vspace{3pt}"
           r"$\big(e^{x^2}\big)' = e^{x^2} \cdot " + R("2x") + r"$\par\vspace{3pt}"
           r"$\big(e^{\sqrt{x^2+1}}\big)' = e^{\sqrt{x^2+1}} \cdot " + R(r"\dfrac{1}{2\sqrt{x^2+1}}") + r" \cdot " + A("2x") + r"$")

zona = r"""\begin{document}

% =====================================================================
%  ZONA EDITABLE: rellenar solo lo marcado con [ ... ]
% =====================================================================
% resultados-irracionales-permitidos
% Organización interna (no se imprime): Ficha Nº 185 · integrales-18

\datosficha
  {Integrales y Derivadas}
  {2º Bachillerato}
  {Derivadas: reglas de derivación}
  {Deriva potencias, raíces, exponenciales y logaritmos con las reglas del producto, del cociente y de la cadena, en 18 ejercicios con soluciones.}

\cabecera

\cuadrorepaso
  {%
    \item \textbf{Potencias y raíces:} escribe raíces y $x$ del denominador como potencias y usa $(x^n)' = n\,x^{n-1}$.
    \item \textbf{Exponenciales y logaritmos:} $(e^x)' = e^x$, $(a^x)' = a^x \ln a$, $(\ln x)' = \frac{1}{x}$ y $(\log_a x)' = \frac{1}{x \ln a}$.
    \item \textbf{Producto y cociente:} $(u \cdot v)' = u'v + uv'$ y $\left(\frac{u}{v}\right)' = \frac{u'v - uv'}{v^2}$.
    \item \textbf{Regla de la cadena:} con funciones unas dentro de otras, deriva de fuera hacia dentro, capa a capa, y multiplica todas las derivadas.
  }
  {%
    """ + VISTAZO + r"""
  }
  {%
    $f(x) = x^3 e^{2x}$\par\vspace{3pt}
    \textbf{1.} Producto: $f'(x) = 3x^2 \cdot e^{2x} + x^3 \cdot (e^{2x})'$.\par
    \textbf{2.} Cadena: $(e^{2x})' = e^{2x} \cdot 2$.\par
    \textbf{3.} Factor común $x^2 e^{2x}$.\par\vspace{2pt}
    Solución: """ + EJ[2] + r""".
  }
  {%
    \textbf{1. Olvidar la derivada de dentro:} $\big(e^{x^2}\big)' = e^{x^2} \cdot 2x$, no $e^{x^2}$. Con $\ln$, $\sqrt{\phantom{x}}$ o potencias, igual.\par\vspace{5pt}
    \textbf{2. Derivar el cociente por separado:} $\left(\frac{u}{v}\right)' \neq \frac{u'}{v'}$. Usa $\frac{u'v - uv'}{v^2}$, con la resta en ese orden.
  }

% Disposición: \begin{ejercicios}{n} = 2 columnas; [1]{n} = 1 columna; [3]{n} = 3 columnas
\nivel{NIVEL 1 · BÁSICO}{Deriva · reglas directas}
\begin{ejercicios}[3]{1}
""" + items(1, 6) + r"""\end{ejercicios}

\nivel{NIVEL 2 · INTERMEDIO}{Deriva · producto, cociente y regla de la cadena}
\begin{ejercicios}[3]{7}
""" + items(7, 12) + r"""\end{ejercicios}

\nivel{NIVEL 3 · AVANZADO}{Deriva · regla de la cadena varias veces seguidas, de fuera hacia dentro}
\begin{ejercicios}{13}
""" + items(13, 18) + r"""\end{ejercicios}

% Cuadro de soluciones finales, justo después del Nivel 3
% SOLO el resultado de cada ejercicio, sin desarrollo
\filbreak
\cuadroresumen[\footnotesize]
"""
for a, b in ((1, 6), (7, 12), (13, 18)):
    zona += "  {%\n" + "".join(f"    \\item {SOL[i][2]}\n" for i in range(a, b + 1)) + "  }\n"
zona += "\n% Sin saltos de página manuales: las soluciones paso a paso siguen justo después del cuadro resumen\n\\filbreak\n\\cabecerasoluciones\n\n"
zona += bloque("SOLUCIONES · NIVEL 1 · BÁSICO", "Ejercicios 1 al 6", 1, [(1, 2), (3, 4), (5, 6)])
zona += bloque("SOLUCIONES · NIVEL 2 · INTERMEDIO", "Ejercicios 7 al 12", 7, [(7, 8), (9, 10), (11, 12)])
zona += bloque("SOLUCIONES · NIVEL 3 · AVANZADO", "Ejercicios 13 al 18", 13, [(13, 14), (15, 16), (17, 18)])
zona += "\\end{document}\n"

pre = open(PREAMBULO, encoding="utf-8").read()
pre = pre[:pre.index(r"\begin{document}")]
assert "leftmargin=17pt" in pre
open(SALIDA, "w", encoding="utf-8", newline="\n").write(pre + zona)
print("escrita", SALIDA)
