"""Escribe la ficha aritmetica-17 (Razón, proporción y magnitudes proporcionales, 1º y 2º ESO).

Nueva Nº 97 (13-12-2026): introducción al bloque de proporcionalidad. La primera versión (tablas y reducción
a la unidad) pasa a la ficha de proporcionalidad directa (Nº 98).
Los ejercicios están elegidos a mano; las soluciones las calcula recetas/aritmetica_17.py.
Uso: python ficha_aritmetica_17.py <tex_con_preambulo> <salida.tex>
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.stdout.reconfigure(encoding="utf-8")
from recetas.aritmetica_17 import EJERCICIOS, hueco, solucion

PREAMBULO, SALIDA = sys.argv[1], sys.argv[2]

SOL = {i: solucion(*e) for i, e in EJERCICIOS.items()}
EJ_ENUN, EJ_SOL, _ = solucion("termino", 2, 5, None, 15)


def bloque(titulo, desc, ini, fin_, ncol=2):
    cuerpo = "".join(f"  \\item \\begin{{minipage}}[t]{{\\linewidth}}\\raggedright {SOL[i][1]}\\end{{minipage}}\n\\vspace{{3pt}}\n"
                     for i in range(ini, fin_ + 1))
    return (f"\\nivel{{{titulo}}}{{{desc}}}\n"
            f"\\begin{{multicols}}{{{ncol}}}\\raggedcolumns\\raggedright\\widowpenalty=10000 \\clubpenalty=10000\n"
            f"\\begin{{soluciones}}{{{ini}}}\n" + cuerpo + "\\end{soluciones}\n\\end{multicols}\n\n")


def respuesta(i):
    """Hueco para responder en la ficha (todas las respuestas son directas)."""
    tipo = EJERCICIOS[i][0]
    if tipo == "razon":
        # al final de la línea, a la derecha; si no cabe, en la línea siguiente, también a la derecha (truco del TeXbook)
        return (f"{{\\unskip\\nobreak\\hfil\\penalty50\\hskip1em\\hbox{{}}\\nobreak\\hfill"
                f"\\mbox{{Razón: {hueco(1.4)}}}\\parfillskip=0pt\\par}}")
    if tipo == "termino":
        return f" \\enspace $x =$ {hueco(1.2)}"
    if tipo == "ordena":
        return f"\\par\\nobreak\\vspace{{3pt}}{hueco(3)}"
    if tipo in ("forman", "serie"):
        return f" \\enspace {hueco(1.6)}"
    return f"\\par\\nobreak\\vspace{{2pt}}{hueco(2.4)}"


items = lambda a, b: "".join(f"  \\item {SOL[i][0]}{respuesta(i)}\n" for i in range(a, b + 1))

V, A, R = (lambda t: rf"{{\color{{mpnGreen}}{t}}}"), (lambda t: rf"{{\color{{mpnBlue}}{t}}}"), (lambda t: rf"{{\color{{mpnRed}}{t}}}")
VISTAZO = (r"{\footnotesize\textbf{Proporción: productos en cruz}}\par\vspace{3pt}"
           r"$\dfrac{2}{3} = \dfrac{4}{6} \;\Rightarrow\; 2 \cdot 6 = " + V("12") + r" = 3 \cdot 4$"
           r"\par\vspace{6pt}{\footnotesize\textbf{¿Directa, inversa o ninguna?}}\par\vspace{3pt}"
           r"{\footnotesize\renewcommand{\arraystretch}{1.25}\begin{tabular}{@{}l@{\;$\to$\;}l@{}}"
           r"doble $\to$ doble & " + V(r"\textbf{directa}") + r"\\"
           r"doble $\to$ mitad & " + A(r"\textbf{inversa}") + r"\\"
           r"ni lo uno ni lo otro & " + R(r"\textbf{ninguna}") + r"\end{tabular}}")

zona = r"""\begin{document}

% =====================================================================
%  ZONA EDITABLE: rellenar solo lo marcado con [ ... ]
% =====================================================================
% Organización interna (no se imprime): Ficha Nº 97 · aritmetica-17 (nueva versión, 13-12-2026)

\datosficha
  {Aritmética y Números}
  {1º/2º ESO}
  {Razón, proporción y magnitudes proporcionales}
  {Escribe razones, comprueba proporciones, halla el término desconocido y la constante, y reconoce si dos magnitudes son directa o inversamente proporcionales, en 18 ejercicios con soluciones.}

\cabecera

\cuadrorepaso
  {%
    \item \textbf{Razón:} es el cociente entre dos cantidades, $\frac{a}{b}$. El primero que se nombra va arriba: chicos y chicas, $\frac{\text{chicos}}{\text{chicas}}$.
    \item \textbf{Proporción:} es la igualdad de dos razones, $\frac{a}{b} = \frac{c}{d}$. Se cumple si los productos en cruz son iguales: $a \cdot d = b \cdot c$.
    \item \textbf{Término desconocido y constante:} se multiplican en cruz los dos conocidos y se divide entre el otro. Lo que valen las razones iguales es la constante $k$.
    \item \textbf{Magnitudes:} directamente proporcionales si al doble le corresponde el doble; inversamente, si al doble le corresponde la mitad.
  }
  {%
    """ + VISTAZO + r"""
  }
  {%
    Halla $x$: \ """ + EJ_ENUN + r"""\par\vspace{3pt}
    """ + EJ_SOL + r"""\par\vspace{2pt}
    {\small Comprobación: $2 \cdot 15 = 30 = 5 \cdot 6$.}
  }
  {%
    \textbf{1. Creer que todo lo que crece a la vez es proporcional:} la edad y la altura crecen juntas, pero con el doble de edad no se mide el doble: no son proporcionales.\par\vspace{5pt}
    \textbf{2. Escribir la razón al revés:} la razón entre chicos y chicas es $\frac{\text{chicos}}{\text{chicas}}$, no $\frac{\text{chicas}}{\text{chicos}}$.
  }

% Disposición: \begin{ejercicios}{n} = 2 columnas; [1]{n} = 1 columna; [3]{n} = 3 columnas
\nivel{NIVEL 1 · BÁSICO}{Razón entre dos cantidades: escríbela, simplifícala y di qué significa}
\begin{ejercicios}[1]{1}
""" + items(1, 6) + r"""\end{ejercicios}

\nivel{NIVEL 2 · INTERMEDIO}{Proporciones: comprueba, halla el término desconocido y la constante}
\begin{ejercicios}{7}
""" + items(7, 12) + r"""\end{ejercicios}

\nivel{NIVEL 3 · AVANZADO}{¿Directamente proporcionales, inversamente o ninguna? Sin números: razónalo}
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
zona += bloque("SOLUCIONES · NIVEL 3 · AVANZADO", "Ejercicios 13 al 18", 13, 18)
zona += "\\end{document}\n"

pre = open(PREAMBULO, encoding="utf-8").read()
pre = pre[:pre.index(r"\begin{document}")]
assert "leftmargin=17pt" in pre
open(SALIDA, "w", encoding="utf-8", newline="\n").write(pre + zona)
print("escrita", SALIDA)
