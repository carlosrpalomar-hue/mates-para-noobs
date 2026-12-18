"""Escribe la ficha estadistica-06 (Probabilidad: problemas de Laplace y árboles, 4º ESO). Ficha Nº 150, sin vídeo.

Usa escribir() de ficha_estadistica_04.py. Soluciones por parejas; tablas 6 × 6 de dados al lado y árboles debajo.
Uso: python ficha_estadistica_06.py <tex_con_preambulo> <salida.tex>
"""
import sys

from ficha_estadistica_04 import A, Am, R, V, escribir

CFG = {
    "organizacion": "Ficha Nº 150 · estadistica-06",
    "curso": "4º ESO",
    "titulo": "Probabilidad: problemas de Laplace y árboles",
    "subtitulo": "Resuelve problemas de probabilidad eligiendo entre la regla de Laplace, la unión, el suceso contrario y los diagramas de árbol, en 18 ejercicios con soluciones.",
    "claves": [
        r"\textbf{¿Laplace o árbol?:} si todos los casos son igual de probables, se cuentan (Laplace); si el experimento va por etapas, árbol.",
        r"\textbf{Unión y contrario:} $P(A \cup B) = P(A) + P(B) - P(A \cap B)$, y «ni $A$ ni $B$» es $1 - P(A \cup B)$.",
        r"\textbf{En el árbol:} seguir una rama es una intersección y se multiplica; los caminos que sirven se suman.",
        r"\textbf{Dos caminos:} si primero se elige algo (urna, enfermo o sano), se suman todas las ramas que acaban en lo pedido.",
    ],
    "vistazo": (r"{\footnotesize\textbf{Contar o hacer árbol}}\par\vspace{3pt}"
                r"{\footnotesize " + A(r"casos iguales $\to$ Laplace") + r"\quad " + Am(r"por etapas $\to$ árbol") + r"}"
                r"\par\vspace{6pt}{\footnotesize\textbf{Ni A ni B}}\par\vspace{3pt}"
                r"$P(\overline{A} \cap \overline{B}) = 1 - " + R(r"P(A \cup B)") + r"$"
                r"\par\vspace{6pt}{\footnotesize\textbf{Dos caminos}}\par\vspace{3pt}"
                r"$P(R) = " + Am(r"P(A \cap R)") + r" + " + Am(r"P(B \cap R)") + r"$"),
    "ejemplo": (r"Bolsa con $3$ bolas rojas y $1$ azul; se sacan dos sin devolver. Probabilidad de al menos una azul.\par\vspace{3pt}"
                r"\textbf{1.} Contrario: ninguna azul, $R_1 \cap R_2$.\par"
                r"\textbf{2.} $P(R_1 \cap R_2) = \frac{3}{4} \cdot \frac{2}{3} = \frac{1}{2}$.\par"
                r"\textbf{3.} $P = 1 - \frac{1}{2}$.\par\vspace{2pt}"
                r"Solución: @RES@."),
    "fallos": (r"\textbf{1. «Ni A ni B» no es $1 - P(A) - P(B)$:} así se resta dos veces lo común; es $1 - P(A \cup B)$.\par\vspace{5pt}"
               r"\textbf{2. Olvidar los órdenes:} «exactamente dos caras» o «gana en el tercer set» salen por varias ramas (CCX, CXC, XCC) y hay que sumarlas todas."),
    "niveles": [("Laplace, contrario, unión y con reemplazamiento", 2),
                ("Porcentajes, tablas y extracciones sin reemplazamiento", 1),
                ("Problemas con árbol", 1)],
}

if __name__ == "__main__":
    from recetas import estadistica_06
    escribir(estadistica_06, CFG, sys.argv[1], sys.argv[2])
