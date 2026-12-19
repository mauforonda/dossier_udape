"""Comprueba en los datos lo que cada readme promete.

Uso: python codigo/evaluacion/reglas.py

Escribe codigo/evaluacion/trabajo/reglas.csv (cuadro, prueba, evidencia). Cada fila es
una afirmación o consulta del paquete que los datos no cumplen.
"""

import collections
import csv
import json
import re
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "extraccion"))

import duckdb

from comun import DESCARGA, RAIZ, TRABAJO

ADITIVA = re.compile(r"\b(en miles|en millones|miles de|millones de|n[uú]mero|toneladas|hect[aá]reas|metros c|personas)\b", re.I)
RELATIVA = re.compile(r"porcent|%|[ií]ndice|tasa|por cada|bolivianos por|promedio|cotizaci|^base [\w .]+$", re.I)
SUBANUAL = re.compile(r"trimestre|\b(enero|febrero|marzo|abril|junio|julio|agosto|septiembre|octubre|noviembre|diciembre)\b", re.I)
TIEMPO = ["anio", "semestre", "trimestre", "mes", "periodo"]


def revisar(fila):
    carpeta = RAIZ / fila["paquete"]
    p = json.loads((carpeta / "datapackage.json").read_text(encoding="utf-8"))
    if p.get("x-modelo"):
        return []  # cuadro contable: sus consultas las prueba verificar.py
    campos = [c["name"] for c in p["resources"][0]["schema"]["fields"]]
    reglas = " ".join(p.get("x-reglas", []))
    s = []

    def anotar(prueba, evidencia):
        s.append({"codigo": fila["codigo"], "paquete": fila["paquete"], "prueba": prueba, "evidencia": str(evidencia)[:300]})

    con = duckdb.connect()
    datos = f"'{carpeta / 'datos.parquet'}'"
    relativa = f"'{fila['paquete']}/datos.parquet'"

    # Consultas de ejemplo: una fila por periodo o por elemento comparado.
    for q in p.get("x-consultas", []):
        sql = q["sql"].replace(relativa, datos).rstrip(";")
        r = con.execute(sql)
        columnas = [d[0] for d in r.description]
        filas = r.fetchall()
        if q["titulo"].startswith("Serie"):
            llave = [i for i, c in enumerate(columnas) if c in TIEMPO]
            n = collections.Counter(tuple(f[i] for i in llave) for f in filas)
            if any(k > 1 for k in n.values()):
                anotar("serie_con_periodos_repetidos", f"{max(n.values())} filas en un periodo")
            elif "anio" in columnas:
                anios = con.execute(f"select count(distinct anio) from {datos}").fetchone()[0]
                if anios >= 5 and len(filas) <= 1:
                    anotar("serie_de_un_solo_punto", f"{anios} años en los datos")
        elif q["titulo"].startswith("Comparar"):
            n = collections.Counter(f[0] for f in filas)
            if any(k > 1 for k in n.values()):
                anotar("comparacion_mezcla_filas", f"{q['titulo']}: {n.most_common(1)}")

    unidades = p.get("x-unidades", [])
    if "unidad es relativa" in reglas:
        texto = " ".join(unidades)
        if ADITIVA.search(texto) and not RELATIVA.search(texto):
            anotar("dice_relativa_y_es_cantidad", unidades)
    if "`departamento` nulo son del ámbito nacional" in reglas and "es_agregado" in campos:
        n = con.execute(f"select count(*) from {datos} where departamento is null and not es_agregado").fetchone()[0]
        if n:
            anotar("departamento_nulo_no_es_nacional", f"{n} filas")
    for c in ("area_geografica", "sexo"):
        if f"`{c}` nulo no distingue" in reglas and "es_agregado" in campos:
            n = con.execute(f'select count(*) from {datos} where "{c}" is null and not es_agregado').fetchone()[0]
            total = con.execute(f"select count(*) from {datos}").fetchone()[0]
            if n > 0.5 * total:
                anotar(f"{c}_nulo_no_es_total", f"{n} de {total} filas")
    if "notas" not in campos and any(n for n in p.get("x-notas", [])):
        if "La columna `notas`" in (carpeta / "readme.md").read_text(encoding="utf-8"):
            anotar("menciona_columna_notas_inexistente", "")
    periodo = p.get("x-periodo", {})
    if periodo.get("frecuencia") == "anual" and "periodo" not in campos:
        for c in ("medida", "periodo", "concepto", "seccion"):
            if c in campos:
                v = [x for (x,) in con.execute(f'select distinct "{c}" from {datos} where "{c}" is not null').fetchall()]
                sub = [x for x in v if SUBANUAL.search(x)]
                if len(sub) >= 2:
                    anotar("dice_anual_con_meses_o_trimestres", f"{c}: {sub[:3]}")
                    break
    # Total publicado = suma de las filas no agregadas que cuelgan de él.
    ruta = next((c for c in campos if c.endswith("_ruta")), None)
    if ruta and "es_agregado" in campos and "nivel" in campos and any("es_agregado = false" in r for r in p.get("x-reglas", [])):
        otras = [c for c in campos if c not in (ruta, ruta[:-5], "valor", "es_agregado", "nivel", "notas", "dato_faltante",
                 "preliminar", "oculta_en_fuente")]  # fmt: skip
        if not (unidades and all(RELATIVA.search(u) for u in unidades)):
            llave = ", ".join(f'"{c}"' for c in otras) or "1"
            # Un total sin departamento suma también el detalle de todos los departamentos.
            igual = " and ".join(
                f'(a."{c}" is null or a."{c}" = b."{c}")' if c == "departamento" else f'a."{c}" is not distinct from b."{c}"'
                for c in otras
            ) or "true"
            # Los grupos que el paquete ya declara que no cuadran, y las proporciones, no son una promesa.
            declarados = [x for t in p.get("x-advertencias", []) for x in re.findall("«(.*?)»", t)]
            fuera = "".join(f""" and not starts_with('{d.replace("'", "''")}', "{ruta}")""" for d in declarados)
            fuera += f""" and not regexp_matches("{ruta}", '%|Rel\\.|Proporci|Incidencia')"""
            resta = f"""case when regexp_matches(b."{ruta[:-5]}", '(?i)^\\s*(menos\\b|\\(\\s*-)') then -abs(b.valor) else b.valor end"""
            n, mal = con.execute(
                f"""with a as (select * from {datos} where nivel = 1 and es_agregado and valor is not null{fuera}),
                s as (select a.rowid_, count(b.valor) k, sum({resta}) v, any_value(a.valor) t from
                      (select row_number() over () rowid_, * from a) a join {datos} b
                      on {igual} and starts_with(b."{ruta}", a."{ruta}" || ' > ') and not b.es_agregado
                      group by a.rowid_)
                select count(*), count(*) filter (abs(v - t) > greatest(abs(t) * 0.005, 1.5)) from s where k > 0"""
            ).fetchone()
            if n >= 5 and mal > 0.2 * n:
                anotar("sumar_hojas_no_da_el_total", f"{mal} de {n} totales de primer nivel")
    return s


def main():
    with (DESCARGA / "cuadros.csv").open(encoding="utf-8") as f:
        cuadros = list(csv.DictReader(f))
    with ProcessPoolExecutor() as p:
        hallazgos = [x for s in p.map(revisar, cuadros) for x in s]
    with (TRABAJO / "reglas.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["codigo", "paquete", "prueba", "evidencia"], lineterminator="\n")
        w.writeheader()
        w.writerows(hallazgos)
    for prueba, n in sorted(collections.Counter(x["prueba"] for x in hallazgos).items()):
        print(f"{prueba:40} {n}")
    print(f"paquetes con alguna promesa incumplida: {len({x['codigo'] for x in hallazgos})} de {len(cuadros)}")


if __name__ == "__main__":
    main()
