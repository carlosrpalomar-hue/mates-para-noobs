"""Escribe la ficha aritmetica-38 (Racionalizar, 4º ESO). Ficha Nº 188, sin vídeo.

Usa escribir() de ficha_estadistica_04.py: soluciones por parejas, en vertical, empezando por el enunciado.
Uso: python ficha_aritmetica_38.py <tex_con_preambulo> <salida.tex>
"""
import sys

from ficha_estadistica_04 import Am, R, V, escribir

CFG = {
    "organizacion": "Ficha Nº 188 · aritmetica-38 (2.ª de las tres de radicales: 187 operar 3º, 188 racionalizar 4º, 144 repaso 4º)",
    "marca": "% resultados-irracionales-permitidos (los resultados son radicales)",
    "bloque": "Aritmética y Números",
    "curso": "4º ESO",
    "titulo": "Racionalizar",
    "subtitulo": "Quita las raíces del denominador en los tres casos: raíz cuadrada, raíz de otro índice y binomio con el conjugado.",
    "claves": [
        r"\textbf{Racionalizar:} quitar las raíces del denominador. Se multiplica arriba y abajo por lo mismo, así la fracción no cambia.",
        r"\textbf{Raíz cuadrada:} se multiplica por esa misma raíz, porque $\sqrt{a} \cdot \sqrt{a} = a$.",
        r"\textbf{Otro índice:} en $\sqrt[n]{a^m}$ se multiplica por $\sqrt[n]{a^{n - m}}$, para llegar a $\sqrt[n]{a^n} = a$.",
        r"\textbf{Binomio:} se multiplica por el conjugado (el mismo con el signo del medio cambiado): $(a + b)(a - b) = a^2 - b^2$.",
    ],
    "vistazo": (r"{\footnotesize\textbf{Raíz cuadrada}}\par\vspace{3pt}"
                r"$\dfrac{6}{\sqrt{2}} \cdot " + Am(r"\dfrac{\sqrt{2}}{\sqrt{2}}") + r" = \dfrac{6\sqrt{2}}{2} = 3\sqrt{2}$"
                r"\par\vspace{5pt}{\footnotesize\textbf{Otro índice}}\par\vspace{3pt}"
                r"$\dfrac{1}{\sqrt[3]{2}} \cdot " + Am(r"\dfrac{\sqrt[3]{2^2}}{\sqrt[3]{2^2}}") + r" = \dfrac{\sqrt[3]{4}}{2}$"
                r"\par\vspace{5pt}{\footnotesize\textbf{Conjugado}}\par\vspace{3pt}"
                r"$\dfrac{1}{\sqrt{3} + 1} \cdot " + Am(r"\dfrac{\sqrt{3} - 1}{\sqrt{3} - 1}") + r"$; abajo " + R(r"$3 - 1$")),
    "ejemplo": (r"Racionaliza $\dfrac{10}{\sqrt{5}}$.\par\vspace{3pt}"
                r"\textbf{1.} Multiplicamos por $\frac{\sqrt{5}}{\sqrt{5}}$: $\dfrac{10}{\sqrt{5}} \cdot \dfrac{\sqrt{5}}{\sqrt{5}}$.\par\vspace{2pt}"
                r"\textbf{2.} Abajo, $\sqrt{5} \cdot \sqrt{5} = 5$: queda $\dfrac{10\sqrt{5}}{5}$.\par\vspace{2pt}"
                r"\textbf{3.} Simplificamos $10$ entre $5$.\par\vspace{2pt}"
                r"Solución: @RES@."),
    "fallos": (r"\textbf{1. Multiplicar solo abajo:} si solo se multiplica el denominador, la fracción cambia. Siempre arriba y abajo por lo mismo.\par\vspace{5pt}"
               r"\textbf{2. Repetir el binomio:} $\frac{1}{\sqrt{3} + 1}$ se multiplica por $\sqrt{3} - 1$ (el conjugado), no por $\sqrt{3} + 1$, que deja raíces abajo."),
    "niveles": [("Racionaliza · una raíz cuadrada en el denominador", 3),
                ("Raíz de otro índice: completa el exponente", 3),
                ("Binomio con raíces: multiplica por el conjugado", 3)],
}

if __name__ == "__main__":
    from recetas import aritmetica_38
    escribir(aritmetica_38, CFG, sys.argv[1], sys.argv[2])
