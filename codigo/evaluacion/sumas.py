"""Cuántos grupos de una jerarquía suman su detalle, antes y después de un cambio.

Uso: python codigo/evaluacion/sumas.py <referencia de git>

Lee solo los parquet: para cada rótulo con detalle y cada combinación de las demás
columnas, compara su valor con la suma de sus hijos directos. Escribe en
codigo/evaluacion/trabajo/sumas.csv los paquetes en que cambia la proporción.
"""

import collections
import csv
import io
import subprocess
import sys
import tarfile
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "extraccion"))

import pyarrow.parquet as pq

from comun import DATOS, RAIZ, TRABAJO

MEDIDAS = {"valor", "dato_faltante", "preliminar", "es_agregado", "notas", "nivel", "oculta_en_fuente"}


def contar(ruta):
    """(comparaciones, aciertos) de un paquete."""
    t = pq.ParquetFile(ruta).read()
    columna = next((c for c in t.column_names if c.endswith("_ruta")), None)
    if not columna:
        return 0, 0
    concepto = columna.removesuffix("_ruta")
    filas = t.to_pylist()
    otras = [c for c in t.column_names if c not in MEDIDAS | {columna, concepto}]
    propios, hijos = {}, collections.defaultdict(list)
    for f in filas:
        if f["valor"] is None or not f[columna]:
            continue
        llave = tuple(f[c] for c in otras)
        partes = f[columna].split(" > ")
        # Las filas con una dimensión y el rótulo del total son su detalle.
        propios[(llave, tuple(partes))] = f["valor"]
        for n in range(len(partes) - 1, 0, -1):
            hijos[(llave, tuple(partes[:n]))].append((tuple(partes), f["valor"]))
    n = bien = 0
    for llave, v in propios.items():
        detalle = hijos.get(llave)
        if not detalle:
            continue
        presentes = {p for p, _ in detalle}
        directos = [x for p, x in detalle if not any(p[:k] in presentes for k in range(len(llave[1]) + 1, len(p)))]
        n += 1
        bien += abs(sum(directos) - v) <= max(abs(v) * 0.002, 0.6)
    return n, bien


def main(referencia):
    with tempfile.TemporaryDirectory() as tmp:
        tar = subprocess.run(["git", "archive", referencia, "datos"], cwd=RAIZ, capture_output=True, check=True)
        tarfile.open(fileobj=io.BytesIO(tar.stdout)).extractall(tmp, filter="data")
        filas, totales = [], collections.Counter()
        for despues in sorted(DATOS.glob("*/*/*/datos.parquet")):
            nombre = despues.parent.relative_to(DATOS)
            antes = Path(tmp) / "datos" / nombre / "datos.parquet"
            if not antes.exists():
                continue
            (n0, b0), (n1, b1) = contar(antes), contar(despues)
            totales.update(n0=n0, b0=b0, n1=n1, b1=b1)
            if (n0, b0) != (n1, b1):
                filas.append([str(nombre), n0, b0, n1, b1, round(b0 / n0, 3) if n0 else "", round(b1 / n1, 3) if n1 else ""])
    with (TRABAJO / "sumas.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["paquete", "antes_n", "antes_bien", "ahora_n", "ahora_bien", "antes", "ahora"])
        w.writerows(filas)
    print("antes: {b0} de {n0} sumas cuadran; ahora: {b1} de {n1}".format(**totales))
    peor = [f for f in filas if f[5] != "" and f[6] != "" and f[6] < f[5] - 0.02]
    mejor = [f for f in filas if f[5] != "" and f[6] != "" and f[6] > f[5] + 0.02]
    perdidas = [f for f in filas if f[4] < f[2]]
    print(f"paquetes que mejoran: {len(mejor)}; empeoran: {len(peor)}; con menos sumas comprobadas: {len(perdidas)}")


if __name__ == "__main__":
    main(sys.argv[1])
