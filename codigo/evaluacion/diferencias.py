"""Qué paquetes cambiaron respecto a una versión guardada en git.

Uso: python codigo/evaluacion/diferencias.py [referencia]     (por defecto HEAD)

Escribe codigo/evaluacion/trabajo/diferencias.csv, una fila por paquete distinto:
filas antes y después, columnas añadidas y retiradas, rango de años, filas sin
año, filas que desaparecen o aparecen (comparando las columnas comunes) y
rótulos nuevos o perdidos.
"""

import csv
import io
import subprocess
import sys
import tarfile
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "extraccion"))

import duckdb

from comun import DATOS, RAIZ, TRABAJO


def _columnas(con, ruta):
    return {r[0]: r[1] for r in con.execute(f"describe from '{ruta}'").fetchall()}


def _comparar(con, antes, despues):
    a, d = _columnas(con, antes), _columnas(con, despues)
    comunes = [c for c in a if c in d]
    sel = ", ".join(f'cast("{c}" as varchar)' for c in comunes)
    uno = lambda sql: con.execute(sql).fetchone()
    r = {
        "filas_antes": uno(f"select count(*) from '{antes}'")[0],
        "filas_despues": uno(f"select count(*) from '{despues}'")[0],
        "columnas_nuevas": " ".join(c for c in d if c not in a),
        "columnas_retiradas": " ".join(c for c in a if c not in d),
    }
    for nombre, ruta, cols in (("antes", antes, a), ("despues", despues, d)):
        if "anio" in cols:
            lo, hi, nulos = uno(f"select min(anio), max(anio), count(*) filter (anio is null) from '{ruta}'")
            r[f"anios_{nombre}"], r[f"sin_anio_{nombre}"] = f"{lo}-{hi}", nulos
        else:
            r[f"anios_{nombre}"], r[f"sin_anio_{nombre}"] = "", ""
    r["filas_que_desaparecen"] = uno(
        f"select count(*) from (select {sel} from '{antes}' except all select {sel} from '{despues}')"
    )[0]
    r["filas_que_aparecen"] = uno(
        f"select count(*) from (select {sel} from '{despues}' except all select {sel} from '{antes}')"
    )[0]
    perdidos, nuevos = [], []
    for c in comunes:
        if d[c] == "VARCHAR":
            for destino, x, y in ((perdidos, antes, despues), (nuevos, despues, antes)):
                destino += [
                    f"{c}={v}"
                    for (v,) in con.execute(
                        f'select distinct "{c}" from \'{x}\' where "{c}" is not null '
                        f'except select distinct "{c}" from \'{y}\' order by 1 limit 4'
                    ).fetchall()
                ]
    r["rotulos_perdidos"] = "; ".join(perdidos[:8])
    r["rotulos_nuevos"] = "; ".join(nuevos[:8])
    return r


def main(referencia="HEAD"):
    TRABAJO.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        tar = subprocess.run(["git", "archive", referencia, "datos"], cwd=RAIZ, capture_output=True, check=True)
        tarfile.open(fileobj=io.BytesIO(tar.stdout)).extractall(tmp, filter="data")
        base = Path(tmp) / "datos"
        antes = {str(p.parent.relative_to(base)): p for p in base.glob("*/*/*/datos.parquet")}
        despues = {str(p.parent.relative_to(DATOS)): p for p in DATOS.glob("*/*/*/datos.parquet")}
        con = duckdb.connect()
        filas = []
        for nombre in sorted(antes.keys() | despues.keys()):
            if nombre not in antes or nombre not in despues:
                filas.append({"paquete": nombre, "estado": "nuevo" if nombre in despues else "retirado"})
            elif antes[nombre].read_bytes() != despues[nombre].read_bytes():
                filas.append({"paquete": nombre, "estado": "cambiado", **_comparar(con, antes[nombre], despues[nombre])})
    campos = list(dict.fromkeys(k for f in filas for k in f)) or ["paquete", "estado"]
    with (TRABAJO / "diferencias.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=campos, lineterminator="\n")
        w.writeheader()
        w.writerows(filas)
    estados = [f["estado"] for f in filas]
    print(
        f"respecto a {referencia}: {estados.count('cambiado')} cambiados, "
        f"{estados.count('nuevo')} nuevos, {estados.count('retirado')} retirados"
    )
    perdidas = [f for f in filas if f.get("filas_que_desaparecen")]
    print(f"paquetes donde desaparecen o cambian filas: {len(perdidas)}")


if __name__ == "__main__":
    main(*sys.argv[1:2])
