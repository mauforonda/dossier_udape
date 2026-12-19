"""Índices para encontrar el paquete que responde una pregunta.

  datos/catalogo.csv      una fila por paquete
  datos/etiquetas.parquet una fila por (paquete, columna, etiqueta)
  datos/README.md y datos/<area>/<subarea>/README.md
"""

import collections
import csv
import unicodedata

import pyarrow as pa
import pyarrow.parquet as pq

from comun import DATOS, RAIZ

NO_ETIQUETA = {"valor", "notas", "dato_faltante", "unidad", "departamento", "area_geografica", "sexo"}
AREAS = {"macroeconomico": "Macroeconómico", "sectorial": "Sectorial", "social": "Social"}


def normalizar(t):
    """Minúsculas sin tildes, para buscar con LIKE."""
    t = unicodedata.normalize("NFKD", t).encode("ascii", "ignore").decode()
    return " ".join(t.lower().split())


def _campos(p):
    """Campos de todos los recursos; los de un paquete contable se repiten en cada tabla."""
    vistos, r = set(), []
    for recurso in p["resources"]:
        for f in recurso["schema"]["fields"]:
            if f["name"] not in vistos:
                vistos.add(f["name"])
                r.append(f)
    return r


def _categorias(campo):
    return [c["value"] if isinstance(c, dict) else c for c in campo.get("categories", [])]


def _periodo(p):
    x = p.get("x-periodo", {})
    if not x:
        return ""
    return str(x["inicio"]) if x["inicio"] == x["fin"] else f"{x['inicio']}–{x['fin']}"


def _desglose(p):
    omitir = {"anio", "valor", "notas", "dato_faltante", "preliminar", "es_agregado", "nivel", "oculta_en_fuente"}
    return [f["name"] for f in _campos(p) if f["name"] not in omitir and not f["name"].endswith("_ruta")]


def revisar(p):
    """Hay filas que no se pueden distinguir o números sin leer."""
    return any("comparten todas sus dimensiones" in a or "no tienen encabezado" in a for a in p.get("x-advertencias", []))


def _ejemplos(p, n=6):
    if p.get("x-modelo"):
        return "; ".join(v["rotulo"] for r in p["resources"] for v in r["x-variables"])[:300].rsplit(";", 1)[0]
    for campo in _campos(p):
        nombre = campo["name"]
        if nombre not in NO_ETIQUETA and campo.get("categories") and not nombre.endswith("_ruta"):
            if nombre in ("medida", "periodo", "seccion", "serie", "provincia", "municipio"):
                continue
            return "; ".join(_categorias(campo)[:n])
    for campo in _campos(p):
        if campo["name"] == "medida" and campo.get("categories"):
            return "; ".join(_categorias(campo)[:n])
    return ""


def escribir_indices(cuadros, paquetes):
    filas, etiquetas = [], []
    for c in cuadros:
        p = paquetes[c["codigo"]]
        x = p.get("x-periodo", {})
        ruta = c["paquete"]
        unidad = "; ".join(p.get("x-unidades", []))
        filas.append(
            {
                "paquete": ruta,
                "titulo": p["title"],
                "area": c["area"],
                "subarea": c["subarea"],
                "actividad": c["actividad"],
                "unidad": unidad,
                "anio_inicial": x.get("inicio", ""),
                "anio_final": x.get("fin", ""),
                "frecuencia": x.get("frecuencia", ""),
                "territorio": p["x-territorio"],
                "desglose": " ".join(_desglose(p)),
                "ejemplos": _ejemplos(p),
                "filas": p["x-filas"],
                "revisar": "si" if revisar(p) else "no",
                "codigo": c["codigo"],
                "texto": normalizar(" ".join([p["title"], unidad, c["actividad"], c["subarea"], c["detalle"]])),
            }
        )
        vistos = set()
        for campo in _campos(p):
            if campo["name"] in NO_ETIQUETA or campo["name"].endswith("_ruta"):
                continue
            for v in _categorias(campo):
                if (campo["name"], v) not in vistos:
                    vistos.add((campo["name"], v))
                    etiquetas.append((ruta, campo["name"], v, normalizar(v)))
        # Paquetes contables: el rótulo legible y el de la fuente de cada variable.
        for recurso in p["resources"]:
            for v in recurso.get("x-variables", []):
                for rotulo in dict.fromkeys([v["rotulo"], v["rotulo_fuente"]]):
                    etiquetas.append((ruta, "variable", f"{rotulo} [{v['nombre']}]", normalizar(rotulo)))
        # Columnas con muchos rótulos distintos: se leen de los datos.
        for campo in _campos(p):
            nombre = campo["name"]
            if campo["type"] == "string" and "categories" not in campo and nombre not in NO_ETIQUETA | {"notas"}:
                if nombre.endswith("_ruta"):
                    continue
                columna = pq.read_table(RAIZ / ruta / "datos.parquet", columns=[nombre])[nombre]
                for v in columna.unique().to_pylist():
                    if v is not None:
                        etiquetas.append((ruta, nombre, v, normalizar(v)))

    with (DATOS / "catalogo.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(filas[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(filas)
    cols = list(zip(*etiquetas))
    pq.write_table(
        pa.table(dict(zip(["paquete", "columna", "etiqueta", "texto"], map(pa.array, cols)))),
        DATOS / "etiquetas.parquet",
        compression="zstd",
    )
    _readmes(filas)


def _celda(t):
    return str(t).replace("|", "\\|")


def _readmes(filas):
    grupos = collections.defaultdict(list)
    for f in filas:
        grupos[(f["area"], f["subarea"])].append(f)

    indice = [
        "# Datos del dossier de UDAPE",
        f"{len(filas)} paquetes, uno por cuadro, en `datos/<area>/<subarea>/<paquete>/`. "
        "Para buscar por palabra clave use [`catalogo.csv`](catalogo.csv) y `etiquetas.parquet` "
        "(vea el [readme principal](../README.md#cómo-usarlo)). Para recorrer por tema:",
    ]
    for area, titulo in AREAS.items():
        indice.append(f"## {titulo}")
        tabla = ["| Subárea | Paquetes | Temas |", "| --- | ---: | --- |"]
        for (a, s), fs in sorted(grupos.items()):
            if a != area:
                continue
            temas = "; ".join(dict.fromkeys(f["actividad"].capitalize() for f in fs))
            tabla.append(f"| [{s}]({a}/{s}/README.md) | {len(fs)} | {_celda(temas)} |")
        indice.append("\n".join(tabla))
    (DATOS / "README.md").write_text("\n\n".join(indice) + "\n", encoding="utf-8")

    for (area, subarea), fs in grupos.items():
        r = [
            f"# {AREAS[area]} / {subarea}",
            f"{len(fs)} paquetes. [Índice general](../../README.md). «Revisar» marca paquetes con filas que el "
            "extractor no pudo distinguir; lea sus advertencias.",
        ]
        actividades = collections.defaultdict(list)
        for f in fs:
            actividades[f["actividad"]].append(f)
        for actividad, grupo in actividades.items():
            r.append(f"## {actividad.capitalize()}")
            tabla = ["| Paquete | Qué contiene | Unidad | Periodo | Desglose |", "| --- | --- | --- | --- | --- |"]
            for f in grupo:
                nombre = f["paquete"].rsplit("/", 1)[1]
                periodo = (
                    f"{f['anio_inicial']}–{f['anio_final']} {f['frecuencia']}" if f["anio_inicial"] != "" else ""
                )
                marca = " (revisar)" if f["revisar"] == "si" else ""
                tabla.append(
                    f"| [{nombre}]({nombre}/readme.md){marca} | {_celda(f['titulo'])} | {_celda(f['unidad'])} | "
                    f"{periodo} | {f['desglose']} |"
                )
            r.append("\n".join(tabla))
        (DATOS / area / subarea / "README.md").write_text("\n\n".join(r) + "\n", encoding="utf-8")
