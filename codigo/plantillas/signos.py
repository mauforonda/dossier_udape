"""Propone `cambio_signo` para los años en que la fuente publica en positivo las partidas «(-)».

Uso: python codigo/plantillas/signos.py c01060211 [--escribir]

Para cada tabla, busca los años en que alguna identidad no cuadra con el signo publicado
pero todas cuadran al invertir el signo de las filas cuyo rótulo empieza con «(-)».
Compruebe en el HTML que la fuente cambió de convención.
"""

import copy
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ / "codigo" / "extraccion"))
sys.path.insert(0, str(RAIZ / "codigo" / "plantillas"))
import modelo  # noqa: E402
from sin_desglose import tramos  # noqa: E402


def fallas_por_anio(tabla, registros):
    r = {}
    for x in modelo.comprobar(tabla, registros):
        for f in x["no_cumple"]:
            r[f["anio"]] = r.get(f["anio"], 0) + 1
    return r


def main(codigo, escribir):
    m = modelo.cargar(codigo)
    registros = modelo.asignar(codigo, m)
    ruta = modelo.MODELOS / f"{codigo}.yaml"
    texto = ruta.read_text(encoding="utf-8")
    for t in m["tablas"]:
        restan = sorted({f[1] for f in t["filas"] if str(f[0]).lstrip().startswith("(-)")})
        if not restan:
            continue
        antes = fallas_por_anio(t, registros)
        invertidos = copy.deepcopy(registros)
        for x in invertidos:
            if x["tabla"] == t["nombre"] and x["variable"] in restan and x["valor"]:
                x["valor"] = -x["valor"]
        despues = fallas_por_anio(t, invertidos)
        # Se propone si invertir el signo deja ese año con a lo sumo un tercio de las fallas.
        anios = sorted(a for a, n in antes.items() if n >= 2 and despues.get(a, 0) <= n // 3)
        if not anios:
            continue
        ultimo = max(x["anio"] for x in registros)
        for a0, a1 in tramos(anios):
            fin = 2100 if a1 == ultimo else a1
            print(f"{t['nombre']}: invertir {a0}–{fin}: {', '.join(restan)}")
            if escribir:
                cuando = f"En {a0}" if a0 == a1 else (f"Desde {a0}" if fin == 2100 else f"De {a0} a {a1}")
                inicio = texto.index(f"  - nombre: {t['nombre']}\n")
                siguiente = texto.find("\n  - nombre: ", inicio + 1)
                tramo = texto[inicio: len(texto) if siguiente < 0 else siguiente]
                cabeza = "" if re.search(r"^    cambio_signo:", tramo, re.M) else "\n    cambio_signo:"
                bloque = (f"{cabeza}\n      - variables: [{', '.join(restan)}]\n        anios: [{a0}, {fin}]\n"
                          f"        motivo: {cuando} la fuente publica en positivo las partidas que se restan (-); en los "
                          "demás años, en negativo. Con el signo invertido, todos los años cumplen las mismas fórmulas.")
                inicio = texto.index(f"  - nombre: {t['nombre']}\n")
                siguiente = texto.find("\n  - nombre: ", inicio + 1)
                fin_txt = len(texto.rstrip("\n")) if siguiente < 0 else siguiente
                texto = texto[:fin_txt] + bloque + texto[fin_txt:]
    if escribir:
        ruta.write_text(texto.rstrip("\n") + "\n", encoding="utf-8")
        modelo.cargar(codigo)


if __name__ == "__main__":
    main(sys.argv[1], "--escribir" in sys.argv)
