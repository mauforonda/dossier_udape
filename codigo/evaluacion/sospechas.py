"""Pruebas que señalan paquetes sospechosos, para orientar la revisión.

Uso: python codigo/evaluacion/navegador.py && python codigo/evaluacion/sospechas.py

Compara los datos publicados con el HTML leído sin las reglas del extractor y con
lo que muestra el navegador. Escribe codigo/evaluacion/trabajo/sospechas.csv (cuadro,
prueba, gravedad, evidencia). Una sospecha no es un error: hay que comprobarla.
Gravedad: alta (valor, año o rótulo probablemente erróneo, o datos omitidos),
media, baja.
"""

import bisect
import collections
import csv
import hashlib
import json
import re
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "extraccion"))

import pyarrow.parquet as pq
from lxml import html as lh

from comun import DESCARGA, HTM, RAIZ, TRABAJO, limpiar, slug

ANIO = re.compile(r"(?<![\d.,])((?:19[5-9]|20[0-3])\d)(?![\d.,])")
NUMERO = re.compile(r"^\(?-?\s?(\d{1,3}(?:[.,]\d{3})+(?:[.,]\d+)?|\d+(?:[.,]\d+)?)\)?\s?%?$")
CAPITALES = ["la_paz", "cochabamba", "oruro", "potosi", "tarija"]
DEPARTAMENTOS = {*CAPITALES, "chuquisaca", "santa_cruz", "beni", "pando"}
ENCABEZADOS = re.compile(
    r"^(detalle|conceptos?|descripcion|departamentos?|municipios?|provincias?|productos?|mineral(es)?|"
    r"pais(es)?|partidas?|indicador(es)?|ramos?|sectores?|periodo|gestion|ano|variable|actividad(es)?|"
    r"[a-z]+_anos?)$"
)
VACIAS = {"de", "del", "la", "las", "el", "los", "en", "y", "a", "al", "por", "segun", "con", "su"}


def _candidatos(texto):
    """Valores que puede representar un texto numérico, con coma o punto decimal."""
    m = NUMERO.match(texto)
    if not m:
        return set()
    r = set()
    for decimal, miles in ((",", "."), (".", ",")):
        t = m[1].replace(miles, "").replace(decimal, ".")
        if t.count(".") <= 1:
            r.add(round(float(t), 6))
    return r


def _numeros_del_html(codigo, territorial):
    """Textos numéricos de la hoja, ocultos incluidos, sin la primera columna ni filas de años."""
    doc = lh.fromstring((HTM / f"{codigo}.htm").read_bytes(), parser=lh.HTMLParser(encoding="utf-8"))
    r = []
    for tr in doc.iter("tr"):
        textos = [limpiar(td.text_content()) for td in tr if td.tag in ("td", "th")]
        llenos = [t for t in textos if t]
        if llenos and sum(bool(ANIO.search(t)) for t in llenos) >= max(2, 0.6 * (len(llenos) - 1)):
            continue
        # Los totales territoriales que suman se retiran a propósito.
        if territorial and llenos:
            rotulo = slug(llenos[0])
            if re.match(r"^(total|bolivia|nacional|sub_?total)", rotulo) or rotulo in DEPARTAMENTOS:
                continue
        for t in textos[1:]:
            if ANIO.fullmatch(t) or re.fullmatch(r"\(\d{1,2}\)", t):
                continue
            if _candidatos(t):
                r.append(t)
    return r


def revisar(fila):
    codigo, carpeta = fila["codigo"], RAIZ / fila["paquete"]
    s = []

    def anotar(prueba, gravedad, evidencia):
        s.append(
            {"codigo": codigo, "paquete": fila["paquete"], "prueba": prueba, "gravedad": gravedad,
             "evidencia": str(evidencia)[:300]}
        )  # fmt: skip

    paquete = json.loads((carpeta / "datapackage.json").read_text(encoding="utf-8"))
    if paquete.get("x-modelo"):
        # Cuadro contable: codigo/modelo.py comprueba cada fila de la hoja y cada identidad.
        return s, (codigo, fila["paquete"], None, 0)
    nombres = [c["name"] for c in paquete["resources"][0]["schema"]["fields"]]
    repetidas = [n for n, k in collections.Counter(nombres).items() if k > 1]
    if repetidas:
        anotar("columnas_repetidas", "alta", repetidas)
    # ParquetFile admite nombres repetidos, que es uno de los errores a detectar.
    tabla = pq.ParquetFile(carpeta / "datos.parquet").read()
    nombres_pq = tabla.column_names
    if len(set(nombres_pq)) < len(nombres_pq):
        tabla = tabla.rename_columns([f"{n}_{i}" if n in nombres_pq[:i] else n for i, n in enumerate(nombres_pq)])
    filas = tabla.to_pylist()
    vista = json.loads((TRABAJO / "navegador" / f"{codigo}.json").read_text(encoding="utf-8"))
    valores = [f["valor"] for f in filas if f["valor"] is not None]

    # --- datos omitidos ---
    presentes = {round(float(v), 6) for v in valores}
    presentes |= {abs(v) for v in presentes}
    es_suma = None
    if "departamento" in nombres:
        # Un total retirado es la suma de sus departamentos.
        sumas = collections.defaultdict(float)
        otras = [c for c in nombres_pq if c not in ("departamento", "provincia", "municipio", "valor", "notas",
                 "dato_faltante", "preliminar", "es_agregado", "nivel", "oculta_en_fuente")]  # fmt: skip
        for f in filas:
            if f["departamento"] is not None and f["valor"] is not None:
                sumas[tuple(f[c] for c in otras)] += f["valor"]
                if f.get("municipio") is not None:
                    sumas[(f["departamento"], *(f[c] for c in otras))] += f["valor"]
        retirados = sorted(sumas.values())

        def es_suma(textos):
            for v in _candidatos(textos):
                for x in (v, -v):
                    k = bisect.bisect_left(retirados, x - 0.6)
                    if k < len(retirados) and retirados[k] <= x + 0.6:
                        return True
            return False
    ausentes = [
        t
        for t in _numeros_del_html(codigo, "departamento" in nombres)
        if not (_candidatos(t) & presentes) and not ("departamento" in nombres and es_suma(t))
    ]
    if ausentes:
        anotar("numeros_ausentes", "alta" if len(ausentes) > 3 else "baja", f"{len(ausentes)}: {ausentes[:8]}")

    # --- años ---
    en_encabezados = set()
    for f in vista:
        celdas = [c[2] for c in f]
        anios = [m[1] for t in celdas if len(t) < 40 and (m := ANIO.search(t))]
        if len(anios) >= 3 and len(anios) >= 0.6 * (len(celdas) - 1):
            en_encabezados.update(int(a) for a in anios)
    if "anio" in nombres:
        con = {f["anio"] for f in filas if f["anio"] is not None}
        for periodo in {f.get("periodo") for f in filas} - {None}:
            tramo = [int(a) for a in ANIO.findall(periodo)]
            if tramo:
                con |= set(range(min(tramo), max(tramo) + 1))
        faltan = sorted(en_encabezados - con)
        if faltan:
            anotar("anios_de_la_hoja_sin_datos", "alta", faltan)
    elif en_encabezados:
        anotar("anios_de_la_hoja_sin_datos", "alta", f"no hay columna anio; la hoja muestra {sorted(en_encabezados)[:8]}")
    textuales = [c for c in ("periodo", "medida", "seccion", "concepto") if c in nombres]
    sin = [f for f in filas if f.get("anio") is None]
    con_anio_escrito = [
        v for f in sin for c in textuales if (v := f.get(c)) and len(ANIO.findall(v)) == 1 and "-20" not in v
    ]
    if len(con_anio_escrito) > 0.02 * len(filas):
        anotar("sin_anio_con_anio_escrito", "alta",
               f"{len(con_anio_escrito)} filas: {list(dict.fromkeys(con_anio_escrito))[:4]}")  # fmt: skip
    if "anio" in nombres:
        otros = {
            f"anio={f['anio']} {c}={f[c]}"
            for f in filas
            for c in ("medida", "periodo")
            if c in nombres and f[c] and f["anio"] is not None and len(a := ANIO.findall(f[c])) == 1
            and int(a[0]) != f["anio"] and not re.search(r"base|desde|ref|adeudado|=|\d+/\d+/\d{4}", f[c], re.I)
        }  # fmt: skip
        if otros:
            anotar("anio_contradice_rotulo", "alta", sorted(otros)[:4])
    raros = [f["valor"] for f in filas if f["valor"] is not None and -2035 <= f["valor"] <= -1950
             and float(f["valor"]).is_integer()]  # fmt: skip
    if len(raros) >= 3:
        anotar("valores_que_parecen_anios", "alta", raros[:8])

    # --- rótulos ---
    for c in nombres:
        if c.endswith("_ruta") or c in ("concepto", "medida"):
            primeros = collections.Counter(
                (f.get(c) or "").split(" > ")[0] for f in filas if " > " in (f.get(c) or "")
            )
            malos = [p for p in primeros if ENCABEZADOS.match(slug(p))]
            if malos:
                anotar("encabezado_como_categoria", "alta", f"{c}: {malos[:4]}")
                break
    if "departamento" in nombres and "es_agregado" in nombres:
        deptos = [f for f in filas if f["departamento"] not in (None, "Nacional sin departamento")]
        if deptos and all(f["es_agregado"] for f in deptos):
            anotar("todo_departamento_es_agregado", "alta", f"{len(deptos)} filas")
    if "municipio" in nombres:
        m = {slug(f["municipio"]) for f in filas if f["municipio"]}
        faltan = [c for c in CAPITALES if m and not any(c in x for x in m)]
        if faltan:
            anotar("capital_ausente_en_municipios", "alta", faltan)
    if "medida" in nombres and any("Grupo de columnas" in (f["medida"] or "") for f in filas):
        anotar("grupo_de_columnas", "media", "medida contiene «Grupo de columnas»")
    if pendientes := paquete.get("x-jerarquia-por-revisar"):
        anotar("jerarquia_por_revisar", "media", f"{len(pendientes)}: {pendientes[:4]}")
    llave = [c for c in nombres_pq if c not in ("valor", "dato_faltante", "preliminar", "es_agregado", "notas", "nivel")]
    cuenta = collections.Counter(tuple(f.get(c) for c in llave) + (f.get("es_agregado"),) for f in filas)
    duplicadas = sum(k - 1 for k in cuenta.values() if k > 1)
    if duplicadas:
        anotar("filas_ambiguas", "alta", f"{duplicadas}: {next(k for k, n in cuenta.items() if n > 1)}")

    # --- título ---
    def palabras(t):
        return {p[:6] for p in slug(t).split("_") if p not in VACIAS and not p.isdigit() and len(p) > 2}

    lineas = [" ".join(c[2] for c in f) for f in vista[:8]]
    lineas = [x for x in lineas if not re.match(r"^[ÁA]REA ", x)][:3]
    api = palabras(fila["titulo"])
    if api and len(api & palabras(" ".join(lineas))) / len(api) < 0.6:
        anotar("titulo_distinto", "alta", f"API: {fila['titulo']} / hoja: {lineas[0] if lineas else ''}")

    # --- unidad ---
    if not paquete.get("x-unidades") and re.search(r"\((en|valores|volumen|base|bolivianos)\b", " ".join(lineas[:2]), re.I):
        anotar("unidad_en_la_hoja_no_capturada", "media", lineas[:3])

    firma = hashlib.sha256(
        repr(sorted((f.get("anio") or 0, round(f["valor"], 6)) for f in filas if f["valor"] is not None)).encode()
    ).hexdigest()
    return s, (codigo, fila["paquete"], firma, len(valores))


def main():
    with (DESCARGA / "cuadros.csv").open(encoding="utf-8") as f:
        cuadros = list(csv.DictReader(f))
    with ProcessPoolExecutor() as p:
        resultados = list(p.map(revisar, cuadros))
    sospechas = [x for s, _ in resultados for x in s]
    firmas = collections.defaultdict(list)
    for _, (codigo, paquete, firma, n) in resultados:
        if n >= 20:
            firmas[firma].append((codigo, paquete))
    for grupo in firmas.values():
        if len(grupo) > 1:
            for codigo, paquete in grupo:
                sospechas.append(
                    {"codigo": codigo, "paquete": paquete, "prueba": "datos_repetidos", "gravedad": "alta",
                     "evidencia": "mismos años y valores: " + ", ".join(c for c, _ in grupo)}
                )  # fmt: skip
    sospechas.sort(key=lambda x: (x["codigo"], x["prueba"]))
    # Lista versionada de lo que queda para revisión manual.
    with (TRABAJO.parent / "revision_manual.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["codigo", "paquete", "pendiente"])
        for x in sospechas:
            if x["prueba"] in ("jerarquia_por_revisar", "filas_ambiguas"):
                w.writerow([x["codigo"], x["paquete"], f"{x['prueba']}: {x['evidencia']}"])
    with (TRABAJO / "sospechas.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["codigo", "paquete", "prueba", "gravedad", "evidencia"], lineterminator="\n")
        w.writeheader()
        w.writerows(sospechas)
    for (g, p), n in sorted(collections.Counter((x["gravedad"], x["prueba"]) for x in sospechas).items()):
        print(f"{g:5} {p:34} {n}")
    graves = {x["codigo"] for x in sospechas if x["gravedad"] == "alta"}
    print(f"cuadros con alguna sospecha alta: {len(graves)} de {len(cuadros)}")


if __name__ == "__main__":
    main()
