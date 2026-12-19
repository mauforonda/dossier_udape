"""Casos comprobados en pantalla que deben seguir cumpliéndose tras cada cambio.

Uso: python codigo/evaluacion/referencia.py

Cada caso de referencia.json fija un valor y las columnas que lo identifican:
  [codigo, {columna: texto buscado}, valor, {columna: valor exacto}, tabla]
`tabla` (opcional) es el recurso de un cuadro contable con modelo: se lee <tabla>.parquet.
El texto buscado debe estar contenido en la columna; null exige que sea nula.
Las columnas exactas se comprueban en la fila hallada.
"""

import csv
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "extraccion"))

import duckdb

from comun import DESCARGA, RAIZ


def main():
    with (DESCARGA / "cuadros.csv").open(encoding="utf-8") as f:
        paquetes = {r["codigo"]: r["paquete"] for r in csv.DictReader(f)}
    casos = json.loads(Path(__file__).with_name("referencia.json").read_text(encoding="utf-8"))
    con = duckdb.connect()
    fallos = 0
    for codigo, filtro, valor, exactas, *tabla in casos:
        donde, parametros = ["abs(valor - ?) <= ?"], [valor, max(abs(valor) * 1e-9, 1e-12)]
        for columna, buscado in filtro.items():
            if buscado is None:
                donde.append(f'"{columna}" is null')
            elif isinstance(buscado, str):
                donde.append(f'strpos(lower("{columna}"), lower(?)) > 0')
                parametros.append(buscado)
            else:
                donde.append(f'"{columna}" = ?')
                parametros.append(buscado)
        for columna, esperado in exactas.items():
            donde.append(f'"{columna}" is not distinct from ?')
            parametros.append(esperado)
        ruta = RAIZ / paquetes[codigo] / f"{tabla[0] if tabla else 'datos'}.parquet"
        try:
            n = con.execute(f"select count(*) from '{ruta}' where {' and '.join(donde)}", parametros).fetchone()[0]
        except duckdb.Error as e:
            n, error = 0, str(e).splitlines()[0]
        else:
            error = ""
        if not n:
            fallos += 1
            print(f"FALLA {codigo} {filtro} = {valor} {exactas} {error}")
    print(f"{len(casos) - fallos} de {len(casos)} casos de referencia se cumplen")
    return 1 if fallos else 0


if __name__ == "__main__":
    sys.exit(main())
