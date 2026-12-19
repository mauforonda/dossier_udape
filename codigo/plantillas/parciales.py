"""Convierte en detalle parcial (`partes`) las identidades de suma que la fuente casi nunca cumple.

Uso: python codigo/plantillas/parciales.py c01060211 [--umbral 0.6] [--escribir]

Una identidad que falla en la mayoría de los periodos no es un error puntual de la fuente:
el detalle publicado no cubre el total (faltan rubros). Sin --escribir solo las lista.
Compruebe en el HTML que el detalle es incompleto antes de escribir.
"""

import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ / "codigo" / "extraccion"))
import modelo  # noqa: E402


def main(codigo, umbral, escribir):
    m = modelo.cargar(codigo)
    registros = modelo.asignar(codigo, m)
    ruta = modelo.MODELOS / f"{codigo}.yaml"
    texto = ruta.read_text(encoding="utf-8")
    for t in m["tablas"]:
        for x in modelo.comprobar(t, registros):
            if x.get("entre") or x.get("donde") or not modelo.es_lineal(x["formula"]) or len(x["no_cumple"]) < umbral * x["comprobada_en"]:
                continue
            izq, terminos = modelo.analizar(x["formula"])
            print(f"{t['nombre']}: {x['formula']}  ({len(x['no_cumple'])} de {x['comprobada_en']})")
            if not escribir:
                continue
            linea = next(l for l in texto.splitlines() if l.strip().removeprefix("- ").split("  #")[0].strip() == x["formula"])
            partes = "".join(f"      - {{parte: {n}, de: {izq}}}\n" for _, n in terminos)
            inicio = texto.index(f"  - nombre: {t['nombre']}\n")
            siguiente = texto.find("\n  - nombre: ", inicio + 1)
            fin = len(texto) if siguiente < 0 else siguiente
            tramo = texto[inicio:fin].replace("\n" + linea, "", 1)
            if re.search(r"^    partes:\n", tramo, re.M):
                tramo = tramo.replace("    partes:\n", "    partes:\n" + partes, 1)
            else:
                tramo = tramo.rstrip("\n") + "\n    partes:\n" + partes.rstrip("\n") + ("\n" if siguiente < 0 else "")
            texto = texto[:inicio] + tramo + texto[fin:]
    if escribir:
        ruta.write_text(texto.rstrip("\n") + "\n", encoding="utf-8")
        modelo.cargar(codigo)


if __name__ == "__main__":
    umbral = float(sys.argv[sys.argv.index("--umbral") + 1]) if "--umbral" in sys.argv else 0.6
    main(sys.argv[1], umbral, "--escribir" in sys.argv)
