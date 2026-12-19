"""Prepara la tabla de todos los cuadros que publica el dossier (descarga/cuadros.csv).

Uso: python codigo/catalogo.py

Une las respuestas de la API y asigna a cada cuadro su carpeta de paquete:
datos/<area>/<subarea>/<paquete>/. La carpeta sale del título y, cuando varios
cuadros de la subárea comparten título, de la unidad o base y del código.
"""

import collections
import csv
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / "extraccion"))

from ajustes import ajustes_de
from comun import API, DESCARGA, limpiar, slug

SALIDA = DESCARGA / "cuadros.csv"

SUBAREAS = {
    "0210": None,
}


def nombre_subarea(sector):
    s = slug(sector)
    s = re.sub(r"^sector_", "", s)
    return {
        "gasto_social_y_objetivos_de_desarrollo_sostenible": "gasto_social",
        "justicia_y_seguridad_ciudadana": "justicia_y_seguridad",
    }.get(s, s)


# Abreviaturas que acortan nombres de carpeta sin perder el sentido.
ABREVIAR = [
    (r"producto_interno_bruto", "pib"),
    (r"valor_agregado_bruto", "vab"),
    (r"sector_publico_no_financiero", "spnf"),
    (r"indice_de_precios_al_consumidor", "ipc"),
    (r"indices_de_precios_al_consumidor", "ipc"),
    (r"tesoro_general_de_la_nacion", "tgn"),
    (r"administradoras_de_fondos_de_pensiones", "afp"),
]
VACIAS = {"de", "del", "la", "las", "el", "los", "en", "y", "a", "al", "por", "segun", "con", "su", "sus"}


def nombre_paquete(texto, largo=70):
    s = slug(texto)
    for patron, corto in ABREVIAR:
        s = re.sub(patron, corto, s)
    palabras = [p for p in s.split("_") if p not in VACIAS]
    r = ""
    for p in palabras:
        if r and len(r) + len(p) + 1 > largo:
            break
        r = f"{r}_{p}" if r else p
    return r


def calificador(detalle):
    """Unidad, base o criterio que distingue dos cuadros del mismo título."""
    partes = re.findall(r"\(([^()]*(?:\([^()]*\))?[^()]*)\)", detalle)
    utiles = [p for p in partes if not re.fullmatch(r"[\s\d\-–—a-zA-Z.]{0,3}\d{4}[\s\d\-–—(p)]*", p.strip())]
    s = nombre_paquete(" ".join(utiles), 60)
    s = s.replace("variacion_porcentual_relacion_periodo_anterior", "variacion_pct")
    s = s.replace("estructura_porcentual", "estructura_pct").replace("porcentaje", "pct")
    s = s.replace("bolivianos", "bs").replace("dolares_estadounidenses", "usd").replace("dolares", "usd")
    return re.sub(r"^(base_ref_)", "base_", s)


def main():
    cuadros = json.loads((API / "cuadrossa.json").read_text(encoding="utf-8"))
    filas = []
    for c in sorted(cuadros, key=lambda c: c["codigocuadro"]):
        # La API escribe "BANC0" con cero en un título.
        titulo = limpiar(c["cuadro"]).replace("BANC0", "BANCO")
        detalle = limpiar(c["detalle"])
        titulo = ajustes_de(c["codigocuadro"]).get("titulo", titulo)
        periodo = re.findall(r"(?:19|20)\d\d", detalle)
        filas.append(
            {
                "codigo": c["codigocuadro"],
                "area": slug(c["area"]),
                "subarea": nombre_subarea(c["sector"]),
                "actividad": limpiar(c["actividad"]),
                "titulo": titulo,
                "detalle": detalle,
                "anio_inicial_declarado": min(periodo) if periodo else "",
                "anio_final_declarado": max(periodo) if periodo else "",
                "descriptor": limpiar(c.get("descriptor")),
                "actualizado": (c.get("fechaactualizacion") or "")[:10],
                "url": f"https://dossier.udape.gob.bo/assets/htms/{c['codigocuadro']}.htm",
            }
        )

    # Nombre de paquete: título; si se repite, título + calificador; si aún se repite, + código.
    base = {f["codigo"]: nombre_paquete(f["titulo"]) for f in filas}
    cuenta = collections.Counter((f["subarea"], base[f["codigo"]]) for f in filas)
    nombres = {}
    for f in filas:
        n = base[f["codigo"]]
        if cuenta[(f["subarea"], n)] > 1:
            q = calificador(f["detalle"])
            n = f"{n}__{q}" if q else n
        nombres[f["codigo"]] = n
    cuenta = collections.Counter((f["subarea"], nombres[f["codigo"]]) for f in filas)
    vistos = collections.Counter()
    for f in filas:
        n = nombres[f["codigo"]]
        if cuenta[(f["subarea"], n)] > 1:
            # Mismo título y unidad: suelen ser cortes por periodo o por entidad.
            anios = f"{f['anio_inicial_declarado']}_{f['anio_final_declarado']}".strip("_")
            n = f"{n}__{anios}" if anios else n
            vistos[(f["subarea"], n)] += 1
            if vistos[(f["subarea"], n)] > 1:
                n = f"{n}_{vistos[(f['subarea'], n)]}"
        n = ajustes_de(f["codigo"]).get("paquete", n)
        f["paquete"] = f"datos/{f['area']}/{f['subarea']}/{n}"

    repetidos = [p for p, k in collections.Counter(f["paquete"] for f in filas).items() if k > 1]
    assert not repetidos, repetidos

    with SALIDA.open("w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(filas[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(filas)
    print(f"{len(filas)} cuadros en {SALIDA}")


if __name__ == "__main__":
    main()
