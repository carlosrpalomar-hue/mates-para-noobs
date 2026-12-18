"""Escribe la ficha trigonometria-01 (Razones trigonométricas de un ángulo agudo, 4º ESO). Ficha Nº 145, sin vídeo.

Usa escribir() de ficha_estadistica_04.py: soluciones por parejas, con el triángulo coloreado al lado
(opuesto rojo, contiguo azul, hipotenusa verde).
Uso: python ficha_trigonometria_01.py <tex_con_preambulo> <salida.tex>
"""
import sys

from ficha_estadistica_04 import escribir

TRI = (r"\tikz[baseline={(0,0.35)}, line join=round]{"
       r"\draw[mpnBlue, thick] (0,0) -- (1.7,0); \draw[mpnRed, thick] (0,0) -- (0,1.05); \draw[mpnGreen, thick] (0,1.05) -- (1.7,0);"
       r"\draw[mpnMuted] (0.14,0) -- (0.14,0.14) -- (0,0.14);"
       r"\draw[mpnAmberText] (1.7,0) ++(180:0.3) arc (180:148.3:0.3); \node[mpnAmberText] at (1.2,0.13) {\tiny$\alpha$};"
       r"\node[left, text=mpnRed, inner sep=1pt] at (0,0.52) {\tiny opuesto};"
       r"\node[below, text=mpnBlue, inner sep=1pt] at (0.85,0) {\tiny contiguo};"
       r"\node[above right, text=mpnGreen, inner sep=0pt] at (0.85,0.55) {\tiny hipotenusa};}")

CFG = {
    "organizacion": "Ficha Nº 145 · trigonometria-01 (1.ª de las cinco de trigonometría de 4º: 145, 189, 190, 191, 192)",
    "marca": "% resultados-irracionales-permitidos (razones con denominadores como 13, 17 o 25 y valores de calculadora)",
    "bloque": "Trigonometría",
    "curso": "4º ESO",
    "titulo": "Razones trigonométricas",
    "subtitulo": "Razones de un ángulo agudo: calcula el seno, el coseno y la tangente en un triángulo rectángulo, usa la calculadora y halla lados a partir de una razón.",
    "claves": [
        r"\textbf{Seno y coseno:} $\operatorname{sen}\alpha = \frac{\text{opuesto}}{\text{hipotenusa}}$ y $\cos\alpha = \frac{\text{contiguo}}{\text{hipotenusa}}$. El opuesto está enfrente de $\alpha$; el contiguo lo toca.",
        r"\textbf{Tangente:} $\operatorname{tg}\alpha = \frac{\text{opuesto}}{\text{contiguo}}$. Puede valer más de $1$; el seno y el coseno de un ángulo agudo, no.",
        r"\textbf{Solo dependen del ángulo:} dos triángulos semejantes tienen los mismos ángulos y las mismas razones, sean del tamaño que sean.",
        r"\textbf{Calculadora (modo DEG):} sin, cos y tan dan la razón; sin$^{-1}$, cos$^{-1}$ y tan$^{-1}$ dan el ángulo. La tecla $^\circ\,'\,''$ lo pasa a minutos.",
    ],
    "vistazo": (r"{\footnotesize\textbf{Los tres lados}}\par\vspace{3pt}"
                + TRI + r"\quad{\renewcommand{\arraystretch}{1.25}$\begin{array}{@{}l@{}}"
                r"\operatorname{sen}\alpha = \dfrac{{\color{mpnRed}\text{op.}}}{{\color{mpnGreen}\text{hip.}}}\\"
                r"\cos\alpha = \dfrac{{\color{mpnBlue}\text{cont.}}}{{\color{mpnGreen}\text{hip.}}}\\"
                r"\operatorname{tg}\alpha = \dfrac{{\color{mpnRed}\text{op.}}}{{\color{mpnBlue}\text{cont.}}}\end{array}$}"
                r"\par\vspace{6pt}{\footnotesize\textbf{Calculadora}}\par\vspace{3pt}"
                r"{\footnotesize razón: $\operatorname{sen} 30^\circ = {\color{mpnGreen}0{,}5}$\qquad ángulo: $\operatorname{sen}^{-1} 0{,}5 = {\color{mpnAmberText}30^\circ}$}"),
    "ejemplo": (r"Catetos $9$ y $12$, hipotenusa $15$; $\alpha$ es el ángulo opuesto al $9$.\par\vspace{3pt}"
                r"\textbf{1.} $\operatorname{sen}\alpha = \frac{9}{15} = \frac{3}{5}$ (opuesto entre hipotenusa).\par\vspace{2pt}"
                r"\textbf{2.} $\cos\alpha = \frac{12}{15} = \frac{4}{5}$ (contiguo entre hipotenusa).\par\vspace{2pt}"
                r"\textbf{3.} $\operatorname{tg}\alpha = \frac{9}{12} = \frac{3}{4}$ (opuesto entre contiguo).\par\vspace{2pt}"
                r"Solución: @RES@."),
    "fallos": (r"\textbf{1. Cambiar opuesto y contiguo:} dependen del ángulo que miras. Para el otro ángulo agudo se intercambian.\par\vspace{5pt}"
               r"\textbf{2. Calculadora en modo RAD:} $\operatorname{sen} 30$ sale $-0{,}988$ en vez de $0{,}5$. Comprueba que pone DEG."),
    "niveles": [(r"Calcula $\operatorname{sen}\alpha$, $\cos\alpha$ y $\operatorname{tg}\alpha$ en cada triángulo", 3),
                ("Usa la calculadora y razona", 2),
                ("De la razón al triángulo: halla lados y ángulos", 1)],
    "resumen": r"[\footnotesize]",
}

if __name__ == "__main__":
    from recetas import trigonometria_01
    escribir(trigonometria_01, CFG, sys.argv[1], sys.argv[2])
