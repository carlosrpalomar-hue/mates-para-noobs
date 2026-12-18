"""Escribe la ficha estadistica-05 (Probabilidad: diagramas de árbol, 3º ESO). Ficha Nº 186, sin vídeo.

Usa escribir() de ficha_estadistica_04.py. Soluciones por parejas con el árbol debajo de los pasos.
Uso: python ficha_estadistica_05.py <tex_con_preambulo> <salida.tex>
"""
import sys

from ficha_estadistica_04 import A, Am, R, V, escribir

CFG = {
    "organizacion": "Ficha Nº 186 · estadistica-05",
    "curso": "3º ESO",
    "titulo": "Probabilidad: diagramas de árbol",
    "subtitulo": "Calcula probabilidades de experimentos compuestos con diagramas de árbol: con y sin reemplazamiento, «al menos uno» y dos caminos, en 18 ejercicios con soluciones.",
    "claves": [
        r"\textbf{El árbol:} cada etapa del experimento abre ramas, y en cada rama se escribe su probabilidad. Las ramas que salen de un punto suman $1$.",
        r"\textbf{Por la rama se multiplica:} seguir una rama es una intersección: $P(R_1 \cap R_2)$ es el producto de las probabilidades de sus ramas.",
        r"\textbf{Entre ramas se suma:} si varios caminos (intersecciones) cumplen lo pedido, se suman sus probabilidades.",
        r"\textbf{Sin reemplazamiento:} en la siguiente etapa hay un elemento menos. Para «al menos uno», mejor $1 - P(\text{ninguno})$.",
    ],
    # Excepción pedida por el usuario (18-12-2026): árbol de ejemplo dibujado en «En un vistazo» (forma corta \tikz{...})
    "vistazo": (r"{\footnotesize\textbf{En el árbol: por la rama $\times$, entre ramas $+$}}\par\vspace{4pt}"
                r"\tikz[x=1cm, y=1cm, font=\scriptsize, inner sep=1.5pt, baseline=(current bounding box.center)]{"
                r"\fill[mpnNavy] (0,0) circle (1.2pt) coordinate (o);"
                r"\node (r) at (0.85,0.55) {R}; \node[text=mpnGreen] (a) at (0.85,-0.6) {A};"
                r"\node (rr) at (1.7,0.95) {R}; \node[text=mpnGreen] (ra) at (1.7,0.2) {A}; \node[text=mpnGreen] (ar) at (1.7,-0.6) {R};"
                r"\draw[mpnMuted] (r.east) -- (rr.west) node[midway, above] {$\tfrac12$};"
                r"\draw[mpnGreen, thick] (o) -- (r.west) node[midway, above left] (p1) {$\tfrac23$};"
                r"\draw[mpnGreen, thick] (r.east) -- (ra.west) node[midway, below] {$\tfrac12$};"
                r"\draw[mpnGreen, thick] (o) -- (a.west) node[midway, below left] (p2) {$\tfrac13$};"
                r"\draw[mpnBlue, thick, dotted] (p1.west) to[bend right=50] (p2.west);"
                r"\node[anchor=east, text=mpnBlue, align=center] at (-0.35,-0.02) {suman\\$1$};"
                r"\draw[mpnGreen, thick] (a.east) -- (ar.west) node[midway, above] {$1$};"
                r"\node[anchor=west, text=mpnMuted] at (1.85,0.95) {$\tfrac23 \cdot \tfrac12$};"
                r"\node[anchor=west, text=mpnAmberText] at (1.85,0.2) {$\tfrac23 \cdot \tfrac12 = \tfrac13$};"
                r"\node[anchor=west, text=mpnAmberText] at (1.85,-0.6) {$\tfrac13 \cdot 1 = \tfrac13$};"
                r"\draw[mpnGreen, thick] (3.35,0.2) -- (3.55,0.2) -- (3.55,-0.6) -- (3.35,-0.6);"
                r"\node[anchor=west, text=mpnGreen] at (3.6,-0.2) {$+ \to \tfrac23$};"
                r"}\par\vspace{2pt}{\scriptsize " + Am(r"$\times$ por la rama ($R_1 \cap A_2$)") + r" \quad " + V(r"$+$ entre ramas") + r"\\" + A(r"las ramas de un mismo punto suman $1$") + r"}"
                r"\par\vspace{6pt}{\footnotesize\textbf{Al menos uno}}\par\vspace{3pt}"
                r"$1 - " + R(r"P(\text{ninguno})") + r"$"),
    "ejemplo": (r"Urna con $2$ bolas rojas y $1$ azul; se sacan dos sin reemplazamiento. Probabilidad de una de cada color.\par\vspace{3pt}"
                r"\textbf{1.} $P(R_1 \cap A_2) = \frac{2}{3} \cdot \frac{1}{2} = \frac{1}{3}$.\par"
                r"\textbf{2.} $P(A_1 \cap R_2) = \frac{1}{3} \cdot \frac{2}{2} = \frac{1}{3}$ (solo quedan rojas).\par"
                r"\textbf{3.} Sumamos las ramas: $\frac{1}{3} + \frac{1}{3}$.\par\vspace{2pt}"
                r"Solución: @RES@."),
    "fallos": (r"\textbf{1. Sumar donde hay que multiplicar:} a lo largo de una rama (intersección) se multiplica; solo se suman caminos distintos que cumplen lo pedido.\par\vspace{5pt}"
               r"\textbf{2. Olvidar que no se devuelve:} sin reemplazamiento, dos blancas de $4$ entre $10$ es $\frac{4}{10} \cdot \frac{3}{9}$, no $\frac{4}{10} \cdot \frac{4}{10}$."),
    "niveles": [("Una rama: se multiplica", 2),
                ("Varias ramas y sin reemplazamiento", 1),
                ("Tres etapas, «al menos uno» y dos caminos", 1)],
}

if __name__ == "__main__":
    from recetas import estadistica_05
    escribir(estadistica_05, CFG, sys.argv[1], sys.argv[2])
