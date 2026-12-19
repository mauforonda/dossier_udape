"""Comprueba los paquetes contra el HTML sin usar la lógica de bloques del extractor.

Uso: python codigo/evaluacion/verificar.py [codigo ...]   (sin argumentos, todos)

Para cada cuadro compara los números visibles de la hoja con los que se leyeron (en los
cuadros con modelo, con los valores de sus parquet publicados):
  sin_leer   números de la hoja (fuera de la primera columna y de las filas de
             años) que no aparecen entre los valores leídos;
  ajenos     valores leídos que no están en la hoja.
Escribe codigo/evaluacion/trabajo/verificacion.csv, que además resume las alertas de cada cuadro.
Sin argumentos comprueba también los paquetes publicados: que cada readme sea el
que sale de su datapackage, que el parquet coincida con su hash y su esquema, que la clave (`primaryKey`) no se
repita ni tenga nulos, y
que las consultas de ejemplo devuelvan filas.
"""

import collections
import csv
import hashlib
import json
import re
import sys
from concurrent.futures import ProcessPoolExecutor
from functools import cache
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "extraccion"))

import duckdb
import pyarrow.parquet as pq

from ajustes import ajustes_de
from comun import TRABAJO
from bloques import corregir_anios, corregir_anios_sueltos, es_anio, visibles
from comun import DATOS, DESCARGA, HTM, RAIZ
from extraer import extraer
from readme import readme
from rejilla import leer
from tabla import construir
from valores import numero

ENCABEZADO_DE_PAGINA = re.compile(r"^\s*[ÁA]REA\s+(?:MACROECON|SECTORIAL|SOCIAL)", re.I)


ANIO_ENTRE_PARENTESIS = re.compile(r"^\(\s*(?:19|20)\d\d\s*\)$")


@cache
def _paquetes_con_modelo():
    """{código: carpeta} de los paquetes publicados con modelo."""
    r = {}
    for ruta in DATOS.glob("*/*/*/datapackage.json"):
        p = json.loads(ruta.read_text(encoding="utf-8"))
        if "x-modelo" in p:
            r[p["x-cuadro"]["codigo"]] = ruta.parent
    return r


def _numeros_de_la_hoja(codigo, decimal):
    """Cifras visibles de la hoja que deberían estar en los datos, y todas las cifras de la hoja."""
    tablas, _ = leer(HTM / f"{codigo}.htm")
    filas = visibles(tablas)
    omitir = ajustes_de(codigo).get("omitir_filas", [])
    filas = [f for i, f in enumerate(filas) if i not in omitir]
    corregir_anios(filas)
    corregir_anios_sueltos(filas)
    hoja = collections.Counter()
    for f in filas:
        celdas = [c for c in f.values() if c.texto]
        # Filas de encabezado: la mayoría de sus celdas son años.
        if celdas and sum(es_anio(c.texto) for c in celdas) >= max(2, 0.6 * (len(celdas) - 1)):
            continue
        # Encabezado de página («ÁREA MACROECONÓMICA SECTOR EXTERNO»): sus cifras sueltas no son datos.
        if celdas and ENCABEZADO_DE_PAGINA.match(celdas[0].texto):
            continue
        # Filas de relleno: sin rótulo y solo con ceros (el extractor las descarta).
        if celdas and all(c.texto.strip() in ("0", "0,0", "0.0") for c in celdas):
            continue
        for j, c in f.items():
            if not c.texto or es_anio(c.texto) or ANIO_ENTRE_PARENTESIS.match(c.texto.strip()):
                continue
            n = numero(c.texto, decimal)
            if j > 0 and n and not (c.texto.startswith("(") and n[0] == int(n[0]) and abs(n[0]) < 20):
                hoja[round(n[0], 8)] += 1
    todos = {round(n[0], 8) for f in filas for c in f.values() if c.texto and (n := numero(c.texto, decimal))}
    return hoja, todos


def revisar(codigo):
    carpeta = _paquetes_con_modelo().get(codigo)
    if carpeta:
        # Cuadro con modelo: se compara la hoja con los valores publicados. El signo no cuenta,
        # porque el modelo puede invertirlo (`cambio_signo`), y los ceros tampoco: el modelo no guarda
        # los ceros de partidas que la fuente no desglosa.
        hoja, todos = _numeros_de_la_hoja(codigo, ",")
        hoja = collections.Counter([abs(k) for k, n in hoja.items() for _ in range(n) if k])
        todos = {abs(x) for x in todos}
        leidos = collections.Counter()
        for datos in carpeta.glob("*.parquet"):
            for (v,) in duckdb.sql(f"select valor from '{datos}' where valor is not null").fetchall():
                leidos[abs(round(v, 8))] += 1
        return {
            "codigo": codigo,
            "filas": sum(leidos.values()),
            "numeros_en_hoja": sum(hoja.values()),
            "sin_leer": sum((hoja - leidos).values()),
            "ajenos": sum(k for v, k in leidos.items() if v not in todos),
            "claves_duplicadas": 0,
            "sin_encabezado": 0,
            "textos_en_valores": 0,
            "rotulos_que_no_suman": 0,
        }
    ex = extraer(codigo)
    hoja, todos = _numeros_de_la_hoja(codigo, ex.decimal)
    leidos = collections.Counter(round(r.valor, 8) for r in ex.registros if r.valor is not None)
    sin_leer = sum((hoja - leidos).values())
    ajenos = sum(k for v, k in leidos.items() if v not in todos)
    t = construir(codigo)
    v = t.verificacion
    return {
        "codigo": codigo,
        "filas": len(t.filas),
        "numeros_en_hoja": sum(hoja.values()),
        "sin_leer": sin_leer,
        "ajenos": ajenos,
        "claves_duplicadas": v["claves_duplicadas"],
        "sin_encabezado": v["valores_sin_encabezado"],
        "textos_en_valores": sum(a.startswith("texto en") for a in t.avisos),
        "rotulos_que_no_suman": sum(p < 0.8 for p in v["sumas_de_detalle"].values()),
    }


def revisar_paquetes():
    """Devuelve los problemas de coherencia de los paquetes publicados."""
    problemas = []
    con = duckdb.connect()
    con.execute(f"set file_search_path='{RAIZ}'")
    rutas = sorted(DATOS.glob("*/*/*/datapackage.json"))
    for ruta in rutas:
        carpeta = ruta.parent
        p = json.loads(ruta.read_text(encoding="utf-8"))
        nombre = str(carpeta.relative_to(RAIZ))
        if (carpeta / "readme.md").read_text(encoding="utf-8") != readme(p):
            problemas.append(f"{nombre}: el readme no coincide con el datapackage")
        for recurso in p["resources"]:
            datos = carpeta / recurso["path"]
            if recurso["hash"] != "sha256:" + hashlib.sha256(datos.read_bytes()).hexdigest():
                problemas.append(f"{nombre}: el hash de {recurso['path']} no coincide")
            if pq.read_schema(datos).names != [c["name"] for c in recurso["schema"]["fields"]]:
                problemas.append(f"{nombre}: las columnas de {recurso['path']} no coinciden con el esquema")
            pk = recurso["schema"].get("primaryKey")
            if pk:
                cols = ", ".join(f'"{k}"' for k in pk)
                dup = con.execute(
                    f"select count(*) from (select {cols}, count(*) n from '{datos}' group by all having n > 1)"
                ).fetchone()[0]
                if dup:
                    problemas.append(f"{nombre}: {dup} claves duplicadas en {recurso['path']}")
                nulos = con.execute(
                    f"select count(*) from '{datos}' where " + " or ".join(f'"{k}" is null' for k in pk)
                ).fetchone()[0]
                if nulos:
                    problemas.append(f"{nombre}: {nulos} filas con la clave incompleta en {recurso['path']}")
        sobrantes = {x.name for x in carpeta.glob("*.parquet")} - {r["path"] for r in p["resources"]}
        if sobrantes:
            problemas.append(f"{nombre}: parquet sin recurso: {sorted(sobrantes)}")
        for q in p.get("x-consultas", []):
            if not con.execute(q["sql"]).fetchone():
                problemas.append(f"{nombre}: consulta sin resultados: {q['titulo']}")
    return len(rutas), problemas


def main(codigos):
    if not codigos:
        with (DESCARGA / "cuadros.csv").open(encoding="utf-8") as f:
            codigos = [r["codigo"] for r in csv.DictReader(f)]
    with ProcessPoolExecutor() as p:
        r = list(p.map(revisar, codigos))
    if len(codigos) > 100:
        n, problemas = revisar_paquetes()
        print(f"paquetes publicados: {n}; problemas de coherencia: {len(problemas)}")
        for x in problemas[:20]:
            print(" ", x)
        with (TRABAJO / "verificacion.csv").open("w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=list(r[0]), lineterminator="\n")
            w.writeheader()
            w.writerows(r)
    for k in ("sin_leer", "ajenos", "claves_duplicadas", "sin_encabezado"):
        con = [x for x in r if x[k]]
        print(f"{k}: {len(con)} cuadros, {sum(x[k] for x in con)} casos")
    peores = sorted(r, key=lambda x: -x["sin_leer"] / max(x["numeros_en_hoja"], 1))
    for x in peores[:30]:
        if x["sin_leer"]:
            print(f"  {x['codigo']} sin leer {x['sin_leer']} de {x['numeros_en_hoja']}")


if __name__ == "__main__":
    main(sys.argv[1:])
