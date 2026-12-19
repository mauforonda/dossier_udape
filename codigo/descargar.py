"""Descarga el catálogo de la API y el HTML de cada cuadro.

Uso: python codigo/descargar.py [--forzar]

Guarda en descarga/api/*.json y descarga/htm/<codigocuadro>.htm, y registra
cada archivo en descarga/manifiesto.csv (código, estado HTTP, bytes, sha256, fecha).
Sin --forzar reutiliza los archivos que ya existen.
"""

import argparse
import csv
import hashlib
import http.client
import json
import sys
import time
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / "extraccion"))

from comun import API, DESCARGA, HTM

ENDPOINTS = ["areassa", "sectoressa", "actividadessa", "cuadrossa", "graficossa"]
URL_API = "https://bdossier.udape.gob.bo/api/"


def pedir(url, intentos=4):
    """Devuelve (estado, cuerpo). Reintenta los errores transitorios."""
    for n in range(intentos):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "descarga-datos/1.0"})
            with urllib.request.urlopen(req, timeout=90) as r:
                return r.status, r.read()
        except urllib.error.HTTPError as e:
            if e.code < 500:
                return e.code, b""
        except (urllib.error.URLError, http.client.HTTPException, TimeoutError, ConnectionError):
            pass
        time.sleep(2**n)
    return 0, b""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--forzar", action="store_true", help="vuelve a descargar todo")
    forzar = ap.parse_args().forzar

    API.mkdir(parents=True, exist_ok=True)
    HTM.mkdir(parents=True, exist_ok=True)

    for nombre in ENDPOINTS:
        destino = API / f"{nombre}.json"
        if forzar or not destino.exists():
            estado, cuerpo = pedir(URL_API + nombre)
            if estado != 200:
                raise SystemExit(f"{nombre}: HTTP {estado}")
            destino.write_bytes(cuerpo)

    manifiesto = DESCARGA / "manifiesto.csv"
    previo = {}
    if manifiesto.exists():
        with manifiesto.open(encoding="utf-8") as f:
            previo = {r["codigocuadro"]: r for r in csv.DictReader(f)}

    cuadros = json.loads((API / "cuadrossa.json").read_text(encoding="utf-8"))

    def bajar(c):
        codigo = c["codigocuadro"]
        destino = HTM / f"{codigo}.htm"
        if not forzar and destino.exists() and codigo in previo:
            return previo[codigo]
        url = f"https://dossier.udape.gob.bo/assets/htms/{codigo}.htm"
        estado, cuerpo = pedir(url)
        # El sitio responde con la aplicación web (no un 404) cuando falta un archivo.
        es_cuadro = estado == 200 and b"<app-root" not in cuerpo
        if es_cuadro:
            destino.write_bytes(cuerpo)
        return {
            "codigocuadro": codigo,
            "url": url,
            "estado": estado if es_cuadro or estado != 200 else "sin_archivo",
            "bytes": len(cuerpo) if es_cuadro else 0,
            "sha256": hashlib.sha256(cuerpo).hexdigest() if es_cuadro else "",
            "descargado": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        }

    with ThreadPoolExecutor(6) as pool:
        filas = sorted(pool.map(bajar, cuadros), key=lambda r: r["codigocuadro"])

    with manifiesto.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(filas[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(filas)

    fallos = [r for r in filas if str(r["estado"]) != "200"]
    print(f"{len(filas) - len(fallos)} cuadros descargados, {len(fallos)} sin archivo")
    for r in fallos:
        print(" ", r["codigocuadro"], r["estado"])


if __name__ == "__main__":
    main()
