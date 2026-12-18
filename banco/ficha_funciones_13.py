"""Escribe la ficha funciones-13 (Dominio y recorrido de una función, 3º ESO). Ficha Nº 143, adaptación de la Nº 40.

Usa escribir() de ficha_estadistica_04.py. Soluciones por parejas con la gráfica (dominio en azul, recorrido en verde)
o la recta real del dominio.
Uso: python ficha_funciones_13.py <tex_con_preambulo> <salida.tex>
"""
import sys

from ficha_estadistica_04 import A, Am, R, V, escribir

CFG = {
    "organizacion": "Ficha Nº 143 · funciones-13 (adaptación a 3º de la Nº 40, funciones-01)",
    "marca": "% Resultados: intervalos con enteros",
    "bloque": "Funciones y Límites",
    "curso": "3º ESO",
    "titulo": "Dominio y recorrido de una función",
    "subtitulo": "Lee el dominio y el recorrido en gráficas, calcúlalos en fórmulas sencillas y en problemas, en 18 ejercicios con soluciones.",
    "resumen": r"[\footnotesize]",
    "claves": [
        r"\textbf{Dominio:} los valores de $x$ que tienen imagen. En la gráfica, lo que ocupa la curva sobre el eje $X$.",
        r"\textbf{Recorrido:} los valores de $y$ que toma la función. En la gráfica, lo que ocupa sobre el eje $Y$.",
        r"\textbf{Extremos:} punto relleno, entra (corchete); punto hueco, no entra (paréntesis). Una flecha indica que sigue hasta $\infty$.",
        r"\textbf{Fórmulas:} los polinomios tienen dominio $\mathbb{R}$; el denominador no puede valer $0$ y el radicando no puede ser negativo.",
    ],
    "vistazo": (r"{\footnotesize\textbf{Dónde se mira}}\par\vspace{3pt}"
                r"{\footnotesize " + Am(r"Dom: eje $X$ (horizontal)") + r"\quad " + V(r"Rec: eje $Y$ (vertical)") + r"}"
                r"\par\vspace{6pt}{\footnotesize\textbf{Extremos}}\par\vspace{3pt}"
                r"{\footnotesize relleno $\to$ " + r"$\boldsymbol{[\;]}$" + r"\qquad hueco $\to$ " + R(r"$(\;)$") + r"\qquad $\infty \to$ " + R(r"$(\;)$") + r"}"
                r"\par\vspace{6pt}{\footnotesize\textbf{Fórmulas}}\par\vspace{3pt}"
                r"$\dfrac{1}{" + R(r"x - 2") + r"} \to x \neq 2 \qquad \sqrt{" + Am(r"x - 2") + r"} \to x \geq 2$"),
    "ejemplo": (r"Dominio y recorrido de $f(x) = \sqrt{x - 2}$.\par\vspace{3pt}"
                r"\textbf{1.} El radicando no puede ser negativo: $x - 2 \geq 0$, es decir, $x \geq 2$.\par"
                r"\textbf{2.} Una raíz cuadrada nunca es negativa y empieza en $f(2) = 0$.\par"
                r"\textbf{3.} Al crecer $x$, la raíz crece sin límite.\par\vspace{2pt}"
                r"Solución: @RES@."),
    "fallos": (r"\textbf{1. Cambiar los ejes:} el dominio se lee en horizontal (valores de $x$) y el recorrido en vertical (valores de $y$).\par\vspace{5pt}"
               r"\textbf{2. Corchete donde no toca:} un punto hueco o el infinito van siempre con paréntesis: $(-2, 3]$, $[0, +\infty)$."),
    "niveles": [("Lee en cada gráfica el dominio y el recorrido", 3),
                ("Gráficas con huecos (dominio y recorrido) y fórmulas (dominio)", 3),
                ("Contexto y dos condiciones", 1)],
}

if __name__ == "__main__":
    from recetas import funciones_13
    escribir(funciones_13, CFG, sys.argv[1], sys.argv[2])
