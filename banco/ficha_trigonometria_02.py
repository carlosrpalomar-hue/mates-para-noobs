"""Escribe la ficha trigonometria-02 (Relaciones fundamentales y ángulos notables, 4º ESO). Ficha Nº 189, sin vídeo.

Usa escribir() de ficha_estadistica_04.py: soluciones por parejas.
Uso: python ficha_trigonometria_02.py <tex_con_preambulo> <salida.tex>
"""
import sys

from ficha_estadistica_04 import escribir

S, C, T = r"\operatorname{sen}", r"\cos", r"\operatorname{tg}"

CFG = {
    "organizacion": "Ficha Nº 189 · trigonometria-02 (2.ª de las cinco de trigonometría de 4º: 145, 189, 190, 191, 192)",
    "marca": "% resultados-irracionales-permitidos (razones exactas con raíces y denominadores como 13)",
    "bloque": "Trigonometría",
    "curso": "4º ESO",
    "titulo": "Relaciones y ángulos notables",
    "subtitulo": "Usa sen² + cos² = 1 y tg = sen / cos para hallar unas razones a partir de otras, y las razones exactas de 30°, 45° y 60°.",
    "claves": [
        rf"\textbf{{Fundamental:}} ${S}^2\alpha + {C}^2\alpha = 1$. Es el teorema de Pitágoras dividido entre la hipotenusa al cuadrado.",
        rf"\textbf{{Tangente:}} ${T}\alpha = \frac{{{S}\alpha}}{{{C}\alpha}}$. Dividiendo la fundamental entre ${C}^2\alpha$ sale $1 + {T}^2\alpha = \frac{{1}}{{{C}^2\alpha}}$.",
        r"\textbf{Ángulos notables:} $30^\circ$ y $60^\circ$ salen de medio triángulo equilátero de lado $2$; $45^\circ$, del cuadrado de lado $1$ y su diagonal $\sqrt{2}$.",
        r"\textbf{Ángulo agudo:} sus tres razones son positivas. Al despejar con una raíz, nos quedamos con la positiva.",
    ],
    "vistazo": (r"{\footnotesize\textbf{Tabla de ángulos notables}}\par\vspace{3pt}"
                r"{\renewcommand{\arraystretch}{1.35}$\begin{array}{c|ccc} & 30^\circ & 45^\circ & 60^\circ\\\hline "
                + S + r" & \tfrac{1}{2} & \tfrac{\sqrt{2}}{2} & {\color{mpnGreen}\tfrac{\sqrt{3}}{2}}\\ "
                + C + r" & {\color{mpnGreen}\tfrac{\sqrt{3}}{2}} & \tfrac{\sqrt{2}}{2} & \tfrac{1}{2}\\ "
                + T + r" & \tfrac{\sqrt{3}}{3} & 1 & \sqrt{3}\end{array}$}"
                r"\par\vspace{5pt}{\footnotesize\textbf{Las dos relaciones}}\par\vspace{3pt}"
                r"${\color{mpnAmberText}" + S + r"^2\alpha + " + C + r"^2\alpha = 1}\qquad {\color{mpnBlue}" + T + r"\alpha = \dfrac{" + S + r"\alpha}{" + C + r"\alpha}}$"),
    "ejemplo": (rf"Si ${S}\alpha = \frac{{4}}{{5}}$ y $\alpha$ es agudo, halla ${C}\alpha$ y ${T}\alpha$.\par\vspace{{3pt}}"
                rf"\textbf{{1.}} ${C}^2\alpha = 1 - \frac{{16}}{{25}} = \frac{{9}}{{25}}$.\par\vspace{{2pt}}"
                rf"\textbf{{2.}} Raíz positiva: ${C}\alpha = \frac{{3}}{{5}}$.\par\vspace{{2pt}}"
                rf"\textbf{{3.}} ${T}\alpha = \frac{{4/5}}{{3/5}} = \frac{{4}}{{3}}$.\par\vspace{{2pt}}"
                r"Solución: @RES@."),
    "fallos": (rf"\textbf{{1. Leer mal el cuadrado:}} ${S}^2\alpha$ es $({S}\alpha)^2$: ${S}^2 45^\circ = \left(\tfrac{{\sqrt{{2}}}}{{2}}\right)^2 = \tfrac{{1}}{{2}}$.\par\vspace{{5pt}}"
               rf"\textbf{{2. Olvidar la raíz:}} de ${C}^2\alpha = \frac{{9}}{{25}}$ sale ${C}\alpha = \frac{{3}}{{5}}$, no $\frac{{9}}{{25}}$."),
    "niveles": [("Calcula con los ángulos notables", 3),
                (r"Dada una razón de $\alpha$ agudo, halla las otras dos", 2),
                ("Razona, simplifica y demuestra", 2)],
}

if __name__ == "__main__":
    from recetas import trigonometria_02
    escribir(trigonometria_02, CFG, sys.argv[1], sys.argv[2])
