"""Escribe la ficha aritmetica-36 (Radicales: operaciones y racionalización, 4º ESO). Ficha Nº 144, sin vídeo.

Repaso mixto de radicales (3.ª de las tres: 187 operar 3º, 188 racionalizar 4º, 144 repaso 4º).
Usa escribir() de ficha_estadistica_04.py: soluciones por parejas, en vertical, empezando por el enunciado.
Uso: python ficha_aritmetica_36.py <tex_con_preambulo> <salida.tex>
"""
import sys

from ficha_estadistica_04 import Am, R, V, escribir

CFG = {
    "organizacion": "Ficha Nº 144 · aritmetica-36 (3.ª de las tres de radicales: 187 operar 3º, 188 racionalizar 4º, 144 repaso 4º)",
    "marca": "% resultados-irracionales-permitidos (los resultados son radicales)",
    "bloque": "Aritmética y Números",
    "curso": "4º ESO",
    "titulo": "Radicales: operaciones y racionalización",
    "subtitulo": "Repasa todo lo de radicales: extraer e introducir factores, operar, índice común y racionalizar, en 18 ejercicios con soluciones.",
    "claves": [
        r"\textbf{Extraer e introducir:} sale un factor por cada vez que su exponente llega al índice; para meterlo, se eleva al índice: $2\sqrt[3]{5} = \sqrt[3]{2^3 \cdot 5}$.",
        r"\textbf{Índice:} índice y exponente se pueden dividir o multiplicar por el mismo número. Para multiplicar raíces de distinto índice, se pasan al m.c.m.",
        r"\textbf{Operar:} solo se suman los semejantes; los paréntesis se reparten y las identidades notables funcionan igual.",
        r"\textbf{Racionalizar:} se multiplica arriba y abajo por la misma raíz, por lo que falta para llegar al índice o por el conjugado.",
    ],
    "vistazo": (r"{\footnotesize\textbf{Extraer e introducir}}\par\vspace{3pt}"
                r"$\sqrt{98} = \sqrt{" + Am(r"7^2") + r" \cdot 2} = " + Am(r"7") + r"\sqrt{2}$\qquad $" + Am(r"2") + r"\sqrt[3]{5} = \sqrt[3]{" + Am(r"2^3") + r" \cdot 5}$"
                r"\par\vspace{5pt}{\footnotesize\textbf{Índice común}}\par\vspace{3pt}"
                r"$\sqrt{2} \cdot \sqrt[3]{2} = \sqrt[" + V(r"6") + r"]{2^3} \cdot \sqrt[" + V(r"6") + r"]{2^2} = \sqrt[6]{2^5}$"
                r"\par\vspace{5pt}{\footnotesize\textbf{Racionalizar}}\par\vspace{3pt}"
                r"$\dfrac{5}{\sqrt{5}} \cdot " + Am(r"\dfrac{\sqrt{5}}{\sqrt{5}}") + r"\qquad \dfrac{1}{2 - \sqrt{3}} \cdot " + R(r"\dfrac{2 + \sqrt{3}}{2 + \sqrt{3}}") + r"$"),
    "ejemplo": (r"Calcula $\sqrt{20} + \dfrac{5}{\sqrt{5}}$.\par\vspace{3pt}"
                r"\textbf{1.} Extraemos factores: $\sqrt{20} = \sqrt{2^2 \cdot 5} = 2\sqrt{5}$.\par\vspace{2pt}"
                r"\textbf{2.} Racionalizamos: $\dfrac{5}{\sqrt{5}} \cdot \dfrac{\sqrt{5}}{\sqrt{5}} = \dfrac{5\sqrt{5}}{5} = \sqrt{5}$.\par\vspace{2pt}"
                r"\textbf{3.} Sumamos los semejantes: $2\sqrt{5} + \sqrt{5}$.\par\vspace{2pt}"
                r"Solución: @RES@."),
    "fallos": (r"\textbf{1. Multiplicar raíces de distinto índice tal cual:} $\sqrt{2} \cdot \sqrt[3]{2}$ no es $\sqrt[6]{4}$. Primero el índice común: $\sqrt[6]{2^3 \cdot 2^2}$.\par\vspace{5pt}"
               r"\textbf{2. El signo al restar una fracción:} $-\,(2 - \sqrt{3}) = -2 + \sqrt{3}$. El menos cambia el signo de todo el numerador."),
    "niveles": [("Extrae factores (o haz lo que se indica)", 3),
                ("Opera y simplifica · semejantes, índice común e identidades", 3),
                ("Racionaliza y opera", 2)],
}

if __name__ == "__main__":
    from recetas import aritmetica_36
    escribir(aritmetica_36, CFG, sys.argv[1], sys.argv[2])
