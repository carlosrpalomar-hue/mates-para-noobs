"""Escribe la ficha aritmetica-37 (Sumas, restas y producto de radicales, 3º ESO). Ficha Nº 187, sin vídeo.

Usa escribir() de ficha_estadistica_04.py: soluciones por parejas, en vertical, empezando por el enunciado.
Uso: python ficha_aritmetica_37.py <tex_con_preambulo> <salida.tex>
"""
import sys

from ficha_estadistica_04 import Am, R, V, escribir

CFG = {
    "organizacion": "Ficha Nº 187 · aritmetica-37 (1.ª de las tres de radicales: 187 operar 3º, 188 racionalizar 4º, 144 repaso 4º)",
    "marca": "% resultados-irracionales-permitidos (los resultados son radicales)",
    "bloque": "Aritmética y Números",
    "curso": "3º ESO",
    "titulo": "Sumas, restas y producto de radicales",
    "subtitulo": "Extrae factores, junta radicales semejantes y multiplica raíces, en 18 ejercicios con soluciones paso a paso.",
    "claves": [
        r"\textbf{Extraer factores:} descompón el radicando; cada cuadrado sale fuera como su base: $\sqrt{2^2 \cdot 3} = 2\sqrt{3}$.",
        r"\textbf{Semejantes:} mismo índice y mismo radicando. Solo esos se suman o restan, operando sus coeficientes.",
        r"\textbf{Producto:} con el mismo índice se multiplica dentro, $\sqrt{a} \cdot \sqrt{b} = \sqrt{a \cdot b}$, y después se simplifica.",
        r"\textbf{Paréntesis:} se reparte como con letras; $\sqrt{a} \cdot \sqrt{a} = a$ y las identidades notables funcionan igual.",
    ],
    "vistazo": (r"{\footnotesize\textbf{Extraer factores}}\par\vspace{3pt}"
                r"$\sqrt{12} = \sqrt{" + Am(r"2^2") + r" \cdot 3} = " + Am(r"2") + r"\sqrt{3}$"
                r"\par\vspace{6pt}{\footnotesize\textbf{Semejantes}}\par\vspace{3pt}"
                r"$2" + V(r"\sqrt{3}") + r" + 5" + V(r"\sqrt{3}") + r" = 7" + V(r"\sqrt{3}") + r"$\qquad "
                r"$" + R(r"\sqrt{2} + \sqrt{3} \neq \sqrt{5}") + r"$"
                r"\par\vspace{6pt}{\footnotesize\textbf{Producto}}\par\vspace{3pt}"
                r"$\sqrt{2} \cdot \sqrt{8} = \sqrt{16} = 4$"),
    "ejemplo": (r"Calcula $\sqrt{8} + \sqrt{18}$.\par\vspace{3pt}"
                r"\textbf{1.} Descomponemos: $8 = 2^2 \cdot 2$ y $18 = 3^2 \cdot 2$.\par"
                r"\textbf{2.} Los cuadrados salen fuera: $2\sqrt{2} + 3\sqrt{2}$.\par"
                r"\textbf{3.} Son semejantes: sumamos los coeficientes, $2 + 3 = 5$.\par\vspace{2pt}"
                r"Solución: @RES@."),
    "fallos": (r"\textbf{1. Sumar los radicandos:} $\sqrt{2} + \sqrt{3}$ no es $\sqrt{5}$. Solo se suman radicales semejantes, y lo que se suma son los coeficientes.\par\vspace{5pt}"
               r"\textbf{2. No extraer factores:} $\sqrt{12}$ y $\sqrt{27}$ parecen distintos, pero al extraer factores los dos son de $\sqrt{3}$ y se pueden sumar."),
    "niveles": [("Opera · radicales semejantes y producto de raíces", 3),
                ("Extrae factores y después suma, resta o multiplica", 3),
                ("Coeficientes, raíces cúbicas, paréntesis e identidades", 2)],
}

if __name__ == "__main__":
    from recetas import aritmetica_37
    escribir(aritmetica_37, CFG, sys.argv[1], sys.argv[2])
