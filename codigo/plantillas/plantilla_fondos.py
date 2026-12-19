"""Modelo de las hojas de inversiones de los fondos del SIP por instrumento (c01060913 a c01060915).

Uso: python codigo/plantillas/plantilla_fondos.py c01060913 "AFP Futuro de Bolivia" > codigo/modelos/c01060913.yaml

Cada año es un bloque (franja «Al 31 de diciembre de 2014» o «2006»). Las filas son instrumentos y, después de
su detalle, los totales del mercado local, del extranjero, de la cartera y el valor del fondo. El mercado de cada
instrumento es el del total que lo sigue en la mayoría de los años.
"""

import collections
import json
import re
import sys
import unicodedata
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "extraccion"))
import modelo  # noqa: E402

COLUMNAS = {
    "tipo": "entidad", "nombre": "medida", "encabezado": "inversiones",
    "anio_en_franja": r"^(?:al 31 de diciembre de\s*)?((?:19|20)\d\d)$",
    "patrones": {
        "^Valor Nominal": "valor_nominal", "^Valorado": "valor_mercado", "^Porcentaje": "porcentaje_fondo",
        "^Rentabilidad a Tasa Rendimiento": "rentabilidad_nominal", "^Rentabilidad a Tasa Mercado": "rentabilidad_mercado",
        "^Plazo Nominal": "plazo_nominal", "^Plazo a Vencimiento": "plazo_vencimiento", "^Plazo Econ": "plazo_economico",
    },
    "etiquetas": {
        "valor_nominal": "Valor nominal (dólares)", "valor_mercado": "Valorado a precio de mercado (dólares)",
        "porcentaje_fondo": "Porcentaje del fondo (valorado a precios de mercado)",
        "rentabilidad_nominal": "Rentabilidad a tasa de rendimiento (%)", "rentabilidad_mercado": "Rentabilidad a tasa de mercado (%)",
        "plazo_nominal": "Plazo nominal (días)", "plazo_vencimiento": "Plazo a vencimiento (días)", "plazo_economico": "Plazo económico (días)",
    },
}
TOTALES = [
    (r"^total cartera (fci|fondos del sip|de los fondos del sip) mercado local", "total_mercado_local", "Total de la cartera, mercado local"),
    (r"^total cartera (del fci|de los? fondos del sip) mercado extranjero|^total cartera fci mercado extranjero", "total_mercado_extranjero", "Total de la cartera, mercado extranjero"),
    (r"^total cartera (fci|del fci|de los fondos del sip)$", "total_cartera", "Total de la cartera"),
    (r"^recursos de alta liquidez", "recursos_alta_liquidez", "Recursos de alta liquidez"),
    (r"^valor (del fci|de los fondos del sip)", "valor_fondo", "Valor del fondo"),
]
ADITIVAS = ["valor_nominal", "valor_mercado", "porcentaje_fondo"]


def q(x):
    return "null" if x is None else json.dumps(x, ensure_ascii=False)


def slug(t):
    t = unicodedata.normalize("NFKD", t).encode("ascii", "ignore").decode().lower().replace("$us", "usd")
    return re.sub(r"[^a-z0-9]+", "_", t).strip("_")


def total_de(n):
    return next(((v, l) for p, v, l in TOTALES if re.search(p, n)), None)


def main(codigo, afp):
    bloques = modelo.filas_de_la_hoja(codigo, COLUMNAS)
    rotulos, mercado = {}, collections.defaultdict(collections.Counter)
    for _, filas in bloques:
        pendientes = []
        for r, _ in filas:
            n = modelo.normalizar(r)
            rotulos.setdefault(n, modelo.limpiar(r))
            t = total_de(n)
            if t and t[0] in ("total_mercado_local", "total_mercado_extranjero"):
                for p in pendientes:
                    mercado[p][t[0].removeprefix("total_mercado_")] += 1
                pendientes = []
            elif t:
                pendientes = []
            else:
                pendientes.append(n)
    instrumentos = {}
    for n, r in rotulos.items():
        if total_de(n):
            continue
        k = slug(n)
        instrumentos.setdefault(k, {"rotulos": [], "mercado": None})
        instrumentos[k]["rotulos"].append(r)
        if mercado[n]:
            instrumentos[k]["mercado"] = mercado[n].most_common(1)[0][0]
    filas = []
    for k, x in instrumentos.items():
        filas.append(f"  - [{q(' | '.join(x['rotulos']))}, inversion, {q('Inversión' if not filas else None)}, {k}]")
    totales_rot = collections.defaultdict(list)
    for n, r in rotulos.items():
        if t := total_de(n):
            totales_rot[t[0]].append(r)
    for _, v, _ in TOTALES:
        if totales_rot[v]:
            filas.append(f"  - [{q(' | '.join(totales_rot[v]))}, inversion, null, {v}]")
    locales = [k for k, x in instrumentos.items() if x["mercado"] == "local"]
    extranjeros = [k for k, x in instrumentos.items() if x["mercado"] == "extranjero"]
    ids = []
    for m in ADITIVAS:
        for f in (f"total_mercado_local = {' + '.join(locales)}", f"total_mercado_extranjero = {' + '.join(extranjeros)}",
                  "total_cartera = total_mercado_local + total_mercado_extranjero", "valor_fondo = total_cartera + recursos_alta_liquidez"):
            ids.append(f"  - formula: {f}\n    entre: instrumento\n    donde: {{medida: {m}}}")
    etq = {k: x["rotulos"][0] for k, x in instrumentos.items()} | {v: l for _, v, l in TOTALES}
    sin = [k for k, x in instrumentos.items() if not x["mercado"]]
    print(f"""# Inversiones y valor de los fondos del SIP por tipo de instrumento, {afp} ({codigo}).
# Generado con codigo/plantillas/plantilla_fondos.py y revisado contra descarga/htm/{codigo}.htm.
# Instrumentos sin mercado asignado (solo aparecen en años sin el desglose local/extranjero): {', '.join(sin) or 'ninguno'}.

columnas:
""" + "".join(f"  {k}: {q(v)}\n" if not isinstance(v, dict) else f"  {k}:\n" + "".join(f"    {q(a)}: {q(b)}\n" for a, b in v.items()) for k, v in COLUMNAS.items()) + f"""tablas:
- nombre: inversiones
  titulo: Inversiones y valor de los fondos del SIP por tipo de instrumento, {afp}
  descripcion: 'Cartera de inversiones de los fondos del Sistema Integral de Pensiones administrados por {afp}, al 31 de diciembre de cada año, por tipo de instrumento: valor nominal y a precios de mercado, rentabilidad, plazos y porcentaje del fondo. Los totales separan el mercado local del extranjero.'
  anios: [2001, 2100]
  orden_libre: true
  dimensiones:
    instrumento:
""" + "".join(f"      {k}: {q(v)}\n" for k, v in etq.items()) + """  avisos:
  - 'Las rentabilidades y los plazos de los totales son promedios ponderados: no son la suma de los instrumentos. Las relaciones entre totales valen solo para el valor nominal, el valor de mercado y el porcentaje del fondo.'
  - 'Los nombres de los instrumentos cambian entre años (mayúsculas, moneda entre paréntesis). El paquete une los que tienen el mismo nombre; los que cambian de nombre quedan como instrumentos distintos.'
  filas:
""" + "\n".join(filas) + "\n  identidades:\n" + "\n".join(ids))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
