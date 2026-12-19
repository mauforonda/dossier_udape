"""Construye todos los paquetes, los índices de búsqueda y sus readmes.

Uso: python codigo/construir.py

Reemplaza por completo la carpeta datos/.
"""

import csv
import shutil
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / "extraccion"))

import pyarrow as pa
import pyarrow.parquet as pq

from comun import DATOS, DESCARGA, RAIZ
from indices import escribir_indices
from paquete import generar


def uno(codigo):
    _, p = generar(codigo)
    return codigo, p


def main():
    with (DESCARGA / "cuadros.csv").open(encoding="utf-8") as f:
        cuadros = list(csv.DictReader(f))
    if DATOS.exists():
        shutil.rmtree(DATOS)
    with ProcessPoolExecutor() as p:
        paquetes = dict(p.map(uno, [c["codigo"] for c in cuadros]))
    escribir_indices(cuadros, paquetes)
    print(f"{len(paquetes)} paquetes en {DATOS.relative_to(RAIZ)}/")


if __name__ == "__main__":
    main()
