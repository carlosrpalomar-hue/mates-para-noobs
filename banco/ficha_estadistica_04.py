"""Escribe la ficha estadistica-04 (Probabilidad: regla de Laplace, 3º ESO). Ficha Nº 142, sin vídeo.

Soluciones por parejas lado a lado; las de dos dados llevan al lado la tabla 6 × 6.
La función escribir() la usan también ficha_estadistica_05.py (árboles) y ficha_estadistica_06.py (mezcla, 4º ESO).
Uso: python ficha_estadistica_04.py <tex_con_preambulo> <salida.tex>
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.stdout.reconfigure(encoding="utf-8")

V, A, R, Am = ((lambda t: rf"{{\color{{mpnGreen}}{t}}}"), (lambda t: rf"{{\color{{mpnBlue}}{t}}}"),
               (lambda t: rf"{{\color{{mpnRed}}{t}}}"), (lambda t: rf"{{\color{{mpnAmberText}}{t}}}"))


def escribir(mod, cfg, preambulo, salida):
    """mod = módulo de recetas; cfg = textos de la ficha (claves, vistazo, ejemplo, fallos, niveles)."""
    SOL = {i: mod.solucion(*e) for i, e in mod.EJERCICIOS.items()}
    EJ = mod.solucion(*mod.EJEMPLO)

    def par(i, j):
        return (f"  \\setcounter{{enumi}}{{{i - 1}}}\\item \\begin{{minipage}}[t]{{0.47\\linewidth}}\\raggedright {SOL[i][1]}\\end{{minipage}}\\hfill"
                f"\\begin{{minipage}}[t]{{0.5\\linewidth}}\\leavevmode\\refstepcounter{{enumi}}\\makebox[16pt][l]{{\\textbf{{\\color{{mpnNavy}}\\arabic{{enumi}}.}}}}"
                f"\\begin{{minipage}}[t]{{\\dimexpr\\linewidth-16pt\\relax}}\\raggedright {SOL[j][1]}\\end{{minipage}}\\end{{minipage}}\n\\vspace{{8pt}}\n")

    def bloque(titulo, ini):
        cuerpo = "  \\filbreak\n".join(par(i, i + 1) for i in range(ini, ini + 6, 2))
        return (f"\\nivel{{SOLUCIONES · {titulo}}}{{Ejercicios {ini} al {ini + 5}}}\n\\begin{{soluciones}}{{{ini}}}\n"
                + cuerpo + "\\end{soluciones}\n\\filbreak\n\n")

    def items(a, b):
        return "".join(f"  \\item \\parbox[t]{{\\linewidth}}{{\\raggedright {SOL[i][0]}}}\n" for i in range(a, b + 1))

    t = (r"""\begin{document}

% =====================================================================
%  ZONA EDITABLE: rellenar solo lo marcado con [ ... ]
% =====================================================================
""" + cfg.get("marca", "% resultados-irracionales-permitidos (en probabilidad salen denominadores como 36 o 40)") + r"""
% Organización interna (no se imprime): """ + cfg["organizacion"] + r"""

\datosficha
  {""" + cfg.get("bloque", "Estadística y Probabilidad") + r"""}
  {""" + cfg["curso"] + r"""}
  {""" + cfg["titulo"] + r"""}
  {""" + cfg["subtitulo"] + r"""}

\cabecera

\cuadrorepaso
  {%
""" + "".join(f"    \\item {c}\n" for c in cfg["claves"]) + r"""  }
  {%
    """ + cfg["vistazo"] + r"""
  }
  {%
    """ + cfg["ejemplo"].replace("@RES@", EJ[2]) + r"""
  }
  {%
    """ + cfg["fallos"] + r"""
  }

% Disposición: \begin{ejercicios}{n} = 2 columnas; [1]{n} = 1 columna; [3]{n} = 3 columnas
""")
    niveles = ("NIVEL 1 · BÁSICO", "NIVEL 2 · INTERMEDIO", "NIVEL 3 · AVANZADO")
    for k, (nom, (desc, cols)) in enumerate(zip(niveles, cfg["niveles"])):
        ini = 6 * k + 1
        op = "" if cols == 2 else f"[{cols}]"
        t += f"\\nivel{{{nom}}}{{{desc}}}\n\\begin{{ejercicios}}{op}{{{ini}}}\n" + items(ini, ini + 5) + "\\end{ejercicios}\n\n"
    t += "% Cuadro de soluciones finales, justo después del Nivel 3\n% SOLO el resultado de cada ejercicio, sin desarrollo\n\\filbreak\n\\cuadroresumen" + cfg.get("resumen", "") + "\n"
    for a, b in ((1, 6), (7, 12), (13, 18)):
        t += "  {%\n" + "".join(f"    \\item {SOL[i][2]}\n" for i in range(a, b + 1)) + "  }\n"
    t += "\n% Sin saltos de página manuales: las soluciones paso a paso siguen justo después del cuadro resumen\n\\filbreak\n\\cabecerasoluciones\n\n"
    for k, nom in enumerate(niveles):
        t += bloque(nom, 6 * k + 1)
    t += "\\end{document}\n"

    pre = open(preambulo, encoding="utf-8").read()
    pre = pre[:pre.index(r"\begin{document}")]
    assert "leftmargin=17pt" in pre
    open(salida, "w", encoding="utf-8", newline="\n").write(pre + t)
    print("escrita", salida)


CFG = {
    "organizacion": "Ficha Nº 142 · estadistica-04",
    "curso": "3º ESO",
    "titulo": "Probabilidad: regla de Laplace",
    "subtitulo": "Calcula probabilidades contando casos favorables y posibles: suceso contrario, unión, tablas y dos dados, en 18 ejercicios con soluciones.",
    "claves": [
        r"\textbf{Regla de Laplace:} si todos los casos son igual de probables, $P(A) = \frac{\text{casos favorables}}{\text{casos posibles}}$.",
        r"\textbf{Suceso contrario:} $P(\overline{A}) = 1 - P(A)$. A veces es más fácil contar lo que \textbf{no} queremos.",
        r"\textbf{Unión («o»):} $P(A \cup B) = P(A) + P(B) - P(A \cap B)$. Lo común se resta para no contarlo dos veces.",
        r"\textbf{Dos dados:} hay $6 \cdot 6 = 36$ casos; $(1, 6)$ y $(6, 1)$ son distintos. Se cuentan en una tabla de $6 \times 6$.",
    ],
    "vistazo": (r"{\footnotesize\textbf{Regla de Laplace}}\par\vspace{3pt}"
                r"$P(A) = \dfrac{" + V(r"\text{favorables}") + r"}{" + A(r"\text{posibles}") + r"}$"
                r"\par\vspace{6pt}{\footnotesize\textbf{Suceso contrario}}\par\vspace{3pt}"
                r"$P(\text{no } A) = 1 - " + R(r"P(A)") + r"$"
                r"\par\vspace{6pt}{\footnotesize\textbf{Unión}}\par\vspace{3pt}"
                r"$P(A \cup B) = P(A) + P(B) " + Am(r"- P(A \cap B)") + r"$"),
    "ejemplo": (r"Se lanzan dos monedas: probabilidad de sacar al menos una cara.\par\vspace{3pt}"
                r"\textbf{1.} Casos posibles: CC, CX, XC, XX $\to 4$.\par"
                r"\textbf{2.} Favorables (alguna C): CC, CX, XC $\to 3$.\par"
                r"\textbf{3.} Laplace: $\frac{3}{4}$ (o bien $1 - P(XX) = 1 - \frac{1}{4}$).\par\vspace{2pt}"
                r"Solución: @RES@."),
    "fallos": (r"\textbf{1. Contar dos veces lo común:} en «oros o figura» las $3$ figuras de oros están en los dos grupos; hay que restarlas una vez.\par\vspace{5pt}"
               r"\textbf{2. Creer que con dos dados hay 21 casos:} $(2, 5)$ y $(5, 2)$ son casos distintos; en total hay $36$."),
    "niveles": [("Un experimento: favorables entre posibles", 2),
                ("Suceso contrario, unión y tablas", 2),
                ("Dos dados: la tabla de 36 casos", 2)],
}

if __name__ == "__main__":
    from recetas import estadistica_04
    escribir(estadistica_04, CFG, sys.argv[1], sys.argv[2])
