"""Crea el banco de ejercicios de una ficha a partir de sus recetas.

Uso: python generar_banco.py aritmetica_03 [variantes_por_tipo=150]
Escribe banco/salida/<ficha>.json con, para cada tipo de ejercicio, muchas variantes
ya resueltas paso a paso (en LaTeX, con colores) y comprobadas por el motor.
Los ejercicios de la ficha aprobada van primero en su tipo, marcados con "ficha": true.
"""
import importlib
import json
import os
import random
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
sys.stdout.reconfigure(encoding="utf-8")
nombre = sys.argv[1]
POR_TIPO = int(sys.argv[2]) if len(sys.argv) > 2 else 150
R = importlib.import_module(f"recetas.{nombre}")
M = importlib.import_module(getattr(R, "MOTOR", "motor_enteros"))   # cada ficha dice qué motor usa
a_latex, enunciado_latex, leer, nota_latex, resolver = M.a_latex, M.enunciado_latex, M.leer, M.nota_latex, M.resolver


def colores(lineas):
    """Color de cada paso (una línea con dos cosas a la vez gasta dos colores)."""
    return M.pasos_con_color(lineas) if hasattr(M, "pasos_con_color") else list(range(len(lineas)))


def ejercicio(receta, texto):
    """Resuelve y comprueba un enunciado; None si no vale para esta receta."""
    if R.forma(texto) not in receta["forma"]:
        return None
    try:
        extra = {"agrupar": receta["agrupar"]} if receta.get("agrupar") else {}
        lineas, res = resolver(leer(texto), **extra)
    except AssertionError:          # algún paso daría 0, una división no exacta u otra cosa no permitida
        return None
    if not R.valido(receta, texto, lineas, res):
        return None
    cs = colores(lineas)
    return {
        "enunciado": enunciado_latex(texto),
        "resultado": res,
        "pasos": [{"tex": a_latex(t, cs[k]), "nota": nota_latex(nt, cs[k]) if hasattr(M, "pasos_con_color") else nota_latex(nt)}
                  for k, (t, nt) in enumerate(lineas)],
    }


rng = random.Random(2026)
tipos = []
for receta in R.RECETAS:
    vistos, lista = set(), []
    for i in receta["ejemplos"]:
        texto = R.FICHA_APROBADA[i]
        e = ejercicio(receta, texto)
        assert e, f"el ejercicio {i} de la ficha no cumple su receta {receta['id']}: {texto}"
        lista.append({**e, "ficha": True})
        vistos.add(texto)
    intentos = 0
    while len(lista) < POR_TIPO and intentos < 50000:
        intentos += 1
        texto = receta["crear"](rng)
        if texto in vistos:
            continue
        vistos.add(texto)
        e = ejercicio(receta, texto)
        if e:
            lista.append(e)
    tipos.append({k: receta[k] for k in ("id", "nivel", "descripcion")} | {"ejercicios": lista})
    print(f"  nivel {receta['nivel']} · {receta['id']:30} {len(lista):4} variantes")

salida = os.path.join(AQUI, "salida", R.FICHA["id"] + ".json")
with open(salida, "w", encoding="utf-8") as f:
    json.dump(R.FICHA | {"tipos": tipos}, f, ensure_ascii=False, indent=1)
print("escrito", salida, f"· {sum(len(t['ejercicios']) for t in tipos)} ejercicios")
