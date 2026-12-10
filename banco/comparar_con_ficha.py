"""Compara los pasos del motor con los de la ficha aprobada aritmetica-03 (hechos a mano).
Uso: python comparar_con_ficha.py <generador_aprobado.py>"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.stdout.reconfigure(encoding="utf-8")
from motor_enteros import leer, resolver

src = open(sys.argv[1], encoding="utf-8").read()
ns = {}
exec(src[:src.index("def tx(")].replace("PREAMBULO, SALIDA = sys.argv[1], sys.argv[2]", ""), ns)
E, S, N = ns["E"], ns["S"], ns["N"]
vis = lambda s: s.replace("\x01", "«").replace("\x02", "»").replace("\x03", "‹").replace("\x04", "›")

lineas_distintas = notas_distintas = 0
for i in E:
    lin, v = resolver(leer(E[i][0]), agrupar=i in (9, 12))
    assert v == E[i][1], i
    a = [(vis(s), n) for s, n in zip(S[i], N[i])]
    m = [(vis(s), n) for s, n in lin]
    if a == m:
        continue
    print(f"--- {i}: {E[i][0]}")
    for k in range(max(len(a), len(m))):
        x = a[k] if k < len(a) else ("", "")
        y = m[k] if k < len(m) else ("", "")
        marca = "   " if x == y else (" n " if x[0] == y[0] else " * ")
        lineas_distintas += marca == " * "
        notas_distintas += marca == " n "
        print(marca + f"ficha: {x[0]:40} {x[1]:30} | motor: {y[0]:40} {y[1]}")
print(f"líneas distintas: {lineas_distintas} · solo cambia la nota: {notas_distintas}")
