"""Señales de que un cuadro sin modelo necesita uno, o una revisión a mano.

Uso: python codigo/evaluacion/evaluacion.py

Lee los paquetes publicados en datos/ y la verificación de codigo/evaluacion/trabajo/verificacion.csv
(escrita por codigo/evaluacion/verificar.py). Escribe codigo/evaluacion/evaluacion_cuadros.csv con una fila por
cuadro sin modelo y las señales que tiene:

  totales_no_cuadran   grupos cuyo detalle difiere del total en algunos periodos (advertencia del paquete)
  jerarquia            grupos cuyo detalle no suma el total en casi ningún periodo
  sin_periodo          filas con valor y sin año ni periodo (sin contar ponderaciones de índices)
  sin_leer             cifras de la hoja que la extracción no asignó
  revisar              el catálogo marca el paquete para revisión
  mezcla_unidades      el cuadro mezcla unidades en una columna `unidad` (el readme pide filtrar por ella)
  grafias_de_unidad    unidades que son la misma escrita de otra forma («En Hectáreas», «En hectáreas»)

Un cuadro con la clave `revisado` en codigo/ajustes.json ya se revisó a mano: sus señales quedan en
la tabla, pero sin sugerencia. La columna `sugerencia` resume: «modelo» si el cuadro tiene una estructura que la extracción genérica
no representa (jerarquía o periodos perdidos), «revisar» si solo hay diferencias puntuales, «documentar»
si una misma unidad aparece con dos grafías, y vacío si no hay señales.
"""

import csv
import json
import sys
from pathlib import Path

import duckdb

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "extraccion"))
from ajustes import ajustes_de  # noqa: E402
from tabla import _clave_unidad  # noqa: E402

RAIZ = Path(__file__).resolve().parents[2]
DATOS = RAIZ / "datos"
MODELOS = RAIZ / "codigo" / "modelos"
VERIFICACION = RAIZ / "codigo" / "evaluacion" / "trabajo" / "verificacion.csv"
SALIDA = RAIZ / "codigo" / "evaluacion" / "evaluacion_cuadros.csv"


def _grafias_repetidas(datos):
    """Unidades escritas de dos formas (la misma unidad separada en dos valores de `unidad`)."""
    unidades = [u for (u,) in duckdb.sql(f"select distinct unidad from '{datos}' where unidad is not null").fetchall()]
    return len(unidades) - len({_clave_unidad(u) for u in unidades})


def main():
    modelados = {p.stem for p in MODELOS.glob("*.yaml")}
    sin_leer = {}
    if VERIFICACION.exists():
        with VERIFICACION.open(encoding="utf-8") as f:
            for r in csv.DictReader(f):
                sin_leer[r["codigo"]] = int(r.get("sin_leer") or 0)
    filas = []
    for dp in sorted(DATOS.glob("**/datapackage.json")):
        p = json.loads(dp.read_text(encoding="utf-8"))
        if "x-modelo" in p:
            continue
        cuadro = p["x-cuadro"]["codigo"]
        datos = dp.parent / "datos.parquet"
        cols = {c for (c,) in duckdb.sql(f"select column_name from (describe select * from '{datos}')").fetchall()}
        sin_periodo = 0
        tiempo = [c for c in ("anio", "periodo", "mes", "trimestre") if c in cols]
        if tiempo:
            cond = " and ".join(f'"{c}" is null' for c in tiempo) + " and valor is not null"
            # Las ponderaciones de un índice no son de ningún periodo.
            texto = [c for c in ("concepto", "medida", "indicador") if c in cols]
            if texto:
                cond += " and not (" + " or ".join(f"coalesce(\"{c}\", '') ilike '%ponderaci%'" for c in texto) + ")"
            sin_periodo = duckdb.sql(f"select count(*) from '{datos}' where {cond}").fetchone()[0]
        advert = p.get("x-advertencias", [])
        no_cuadran = sum(1 for a in advert if "difiere de la suma de su detalle" in a)
        jerarquia = len(p.get("x-jerarquia-por-revisar", []))
        s = {
            "totales_no_cuadran": no_cuadran,
            "jerarquia": jerarquia,
            "sin_periodo": sin_periodo,
            "sin_leer": sin_leer.get(cuadro, 0),
            "mezcla_unidades": int("unidad" in cols),
            "grafias_de_unidad": _grafias_repetidas(datos) if "unidad" in cols else 0,
        }
        if ajustes_de(cuadro).get("revisado"):
            sugerencia = ""
        elif jerarquia or sin_periodo:
            sugerencia = "modelo"
        elif no_cuadran or s["sin_leer"]:
            sugerencia = "revisar"
        elif s["grafias_de_unidad"]:
            sugerencia = "documentar"
        else:
            sugerencia = ""
        if cuadro in modelados:
            continue
        filas.append({"codigo": cuadro, "paquete": str(dp.parent.relative_to(RAIZ)), **s, "revisado": int(bool(ajustes_de(cuadro).get("revisado"))),
                      "sugerencia": sugerencia})
    with SALIDA.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(filas[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(filas)
    resumen = {}
    for r in filas:
        resumen[r["sugerencia"] or "sin señales"] = resumen.get(r["sugerencia"] or "sin señales", 0) + 1
    print(f"{len(filas)} cuadros sin modelo:", ", ".join(f"{k}: {n}" for k, n in sorted(resumen.items())))


if __name__ == "__main__":
    main()
