"""Prepara las carpetas que revisa el agente evaluador.

Uso: python codigo/evaluacion/ronda.py <nombre> --azar 12 [--codigos c... ] [--anteriores c...] [--grupos 2]

  --azar        cuadros al azar entre los no evaluados (estiman la tasa de error)
  --codigos     cuadros elegidos (señalados por las pruebas o cambiados)
  --anteriores  cuadros cuya versión de HEAD se entrega a propósito, para medir
                si el evaluador detecta errores conocidos

Cada caso queda en codigo/evaluacion/trabajo/evaluacion/<nombre>/grupo<g>/<caso>/ con
el paquete, el enlace de origen, capturas y las filas que muestra el navegador.
La clave que dice qué es cada caso queda fuera de las carpetas de los grupos.
"""

import argparse
import csv
import json
import random
import shutil
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "extraccion"))

from playwright.sync_api import sync_playwright

from comun import DESCARGA, HTM, RAIZ, TRABAJO

EVALUACION = TRABAJO / "evaluacion"
ANCHO, ALTO, TRAMOS = 1500, 1000, 4


def capturar(pagina, codigo, destino):
    """Hasta TRAMOS capturas repartidas a lo alto de la hoja."""
    pagina.goto((HTM / f"{codigo}.htm").as_uri())
    total = pagina.evaluate("document.documentElement.scrollHeight")
    n = min(TRAMOS, max(1, -(-total // ALTO)))
    for k in range(n):
        y = 0 if n == 1 else round(k * (total - ALTO) / (n - 1))
        pagina.screenshot(
            path=destino / f"captura_{k + 1}.png",
            full_page=True,
            clip={"x": 0, "y": max(y, 0), "width": ANCHO, "height": min(ALTO, total)},
        )


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("nombre")
    ap.add_argument("--azar", type=int, default=0)
    ap.add_argument("--codigos", nargs="*", default=[])
    ap.add_argument("--anteriores", nargs="*", default=[])
    ap.add_argument("--grupos", type=int, default=2)
    ap.add_argument("--semilla", type=int, default=1)
    a = ap.parse_args()
    with (DESCARGA / "cuadros.csv").open(encoding="utf-8") as f:
        cuadros = {r["codigo"]: r for r in csv.DictReader(f)}
    evaluados = set()
    for clave in EVALUACION.glob("*/clave.json"):
        evaluados |= {c["codigo"] for c in json.loads(clave.read_text())}
    azar = random.Random(a.semilla)
    libres = sorted(set(cuadros) - evaluados - set(a.codigos) - set(a.anteriores))
    casos = (
        [(c, "azar") for c in azar.sample(libres, a.azar)]
        + [(c, "elegido") for c in a.codigos]
        + [(c, "anterior") for c in a.anteriores]
    )
    azar.shuffle(casos)
    base = EVALUACION / a.nombre
    if base.exists():
        raise SystemExit(f"{base} ya existe")
    base.mkdir(parents=True)
    clave = []
    with sync_playwright() as p:
        navegador = p.chromium.launch()
        contexto = navegador.new_context(viewport={"width": ANCHO, "height": ALTO}, java_script_enabled=False)
        contexto.route("http*://**", lambda ruta: ruta.abort())
        pagina = contexto.new_page()
        for i, (codigo, origen) in enumerate(casos):
            fila = cuadros[codigo]
            destino = base / f"grupo{i % a.grupos + 1}" / f"caso{i + 1:02}"
            destino.mkdir(parents=True)
            for archivo in ("readme.md", "datapackage.json", "datos.parquet"):
                ruta = f"{fila['paquete']}/{archivo}"
                if origen == "anterior":
                    contenido = subprocess.run(
                        ["git", "show", f"HEAD:{ruta}"], cwd=RAIZ, capture_output=True, check=True
                    ).stdout
                    (destino / archivo).write_bytes(contenido)
                else:
                    shutil.copy(RAIZ / ruta, destino / archivo)
            (destino / "enlace.txt").write_text(fila["url"] + "\n")
            shutil.copy(TRABAJO / "navegador" / f"{codigo}.json", destino / "navegador.json")
            capturar(pagina, codigo, destino)
            clave.append({"caso": destino.name, "grupo": destino.parent.name, "codigo": codigo, "origen": origen})
        navegador.close()
    (base / "clave.json").write_text(json.dumps(sorted(clave, key=lambda c: c["caso"]), indent=1))
    print(f"{len(casos)} casos en {base}")


if __name__ == "__main__":
    main()
