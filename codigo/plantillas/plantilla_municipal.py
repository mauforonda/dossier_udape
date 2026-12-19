"""Borrador de modelo para cuadros de transferencias por gobierno municipal con subtotal departamental al pie.

Uso: python codigo/plantillas/plantilla_municipal.py c01030805 > codigo/modelos/c01030805.yaml

Cada bloque lista los municipios de un departamento y cierra con su subtotal
(«Gobiernos autónomos municipales de Oruro», «Municipalidades Oruro»...); al final va el
total de Bolivia. El departamento de cada municipio sale de la posición, no del nombre:
hay municipios homónimos en departamentos distintos (Totora). Revise el resultado.
"""

import json
import re
import sys
import unicodedata
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "extraccion"))
from modelo import filas_de_la_hoja, normalizar  # noqa: E402

DEPARTAMENTOS = {"chuquisaca": "Chuquisaca", "la_paz": "La Paz", "cochabamba": "Cochabamba", "oruro": "Oruro",
                 "potosi": "Potosí", "tarija": "Tarija", "santa_cruz": "Santa Cruz", "beni": "Beni", "pando": "Pando"}
SUBTOTAL = re.compile(r"^(?:gobiernos autonomos municipales|municipalidades)\s+(?:de\s+)?(.+)$")
TOTAL = re.compile(r"^total\b")
PREFIJO = re.compile(r"^(?:gobierno autonomo municipal|municipalidad|municipio)\s+(?:de\s+)?", re.I)
VACIAS = {"de", "del", "la", "el", "los", "las", "y"}
CLAVE_DEPTO = {"paz": "la_paz", **{k: k for k in DEPARTAMENTOS}}
# Nombres que cambian entre bloques: {clave antigua o «departamento:clave»: clave actual}.
ALIAS = {
    "choque_cota": "choquecota",
    "alto_chua_cocani": "chua_cocani",
    "alto_huatajata": "huatajata",
    "munucipalidad_huarina": "huarina",
    "chuquiuta_ayllu_jucumani": "chuquihuta_ayllu_jucumani",
    "cuchumuela_villa_gualberto_villar": "villa_gualberto_villarroel",
    "cuchumuela_villa_gualberto_villarroel": "villa_gualberto_villarroel",
    "licoma_pampa": "villa_libertad_licoma",
    "san_benito_villa_jose_quintin": "san_benito_villa_jose_quintin_mendoza",
    "ayopaya_villa_independencia": "independencia",
    "potosi:san_pedro": "san_pedro_buena_vista",
}


def sin_tildes(t):
    return unicodedata.normalize("NFKD", t).encode("ascii", "ignore").decode().lower()


def clave(nombre):
    return "_".join(p for p in re.split(r"[^a-z0-9]+", sin_tildes(nombre)) if p and p not in VACIAS)[:45].rstrip("_")


def bonito(nombre):
    t = PREFIJO.sub("", nombre.strip())
    return " ".join(p if p.lower() in VACIAS and i else p.capitalize() for i, p in enumerate(t.lower().split()))


def main(codigo, columnas):
    por_depto = {d: {} for d in DEPARTAMENTOS}
    subtotales = {d: [] for d in DEPARTAMENTOS}
    totales = []
    for _, filas in filas_de_la_hoja(codigo, columnas):
        pendientes = []
        for rotulo, _ in filas:
            n = sin_tildes(normalizar(rotulo))
            if TOTAL.match(n):
                totales.append(rotulo) if rotulo not in totales else None
                pendientes = []
                continue
            m = SUBTOTAL.match(n)
            if m and clave(m[1]) in CLAVE_DEPTO:
                d = CLAVE_DEPTO[clave(m[1])]
                if rotulo not in subtotales[d]:
                    subtotales[d].append(rotulo)
                for r in pendientes:
                    k = clave(PREFIJO.sub("", sin_tildes(normalizar(r))))
                    k = ALIAS.get(f"{d}:{k}", ALIAS.get(k, k))
                    por_depto[d].setdefault(k, []).append(r)
                pendientes = []
                continue
            pendientes.append(rotulo)
        if pendientes:
            raise SystemExit(f"rótulos sin subtotal: {pendientes[:5]}")
    municipios = {}
    filas = []
    for d, munis in por_depto.items():
        for k, rotulos in munis.items():
            alternativas = list(dict.fromkeys(rotulos))
            municipios.setdefault(k, bonito(alternativas[-1]))
            filas.append([" | ".join(alternativas), "transferencia", None, d, k])
        filas.append([" | ".join(subtotales[d]), "transferencia", None, d, "total"])
    filas.append([" | ".join(totales), "transferencia", None, "total", "total"])
    q = lambda t: json.dumps(t, ensure_ascii=False)  # noqa: E731
    L = [f"# {codigo}: borrador de codigo/plantillas/plantilla_municipal.py. Revíselo contra descarga/htm/{codigo}.htm.",
         "# El departamento de cada municipio sale de su posición en la hoja (hay homónimos).", ""]
    if columnas:
        L += ["columnas:", *(f"  {k}: {v}" for k, v in columnas.items()), ""]
    L += ["tablas:", "- nombre: transferencias", "  titulo: TÍTULO", "  descripcion: 'DESCRIPCIÓN'",
          "  anios: [AÑO, 2100]", "  orden_libre: true", "  dimensiones:", "    departamento:",
          *(f"      {k}: {v}" for k, v in DEPARTAMENTOS.items()), "      total: Total Bolivia",
          "    municipio:", "      total: Todos los municipios del departamento",
          *(f"      {k}: {q(v)}" for k, v in sorted(municipios.items())), "  filas:"]
    L += [f"  - [{q(r)}, {v}, null, {d}, {m}]" for r, v, _, d, m in filas]
    L += ["  identidades:",
          "  - formula: total = " + " + ".join(DEPARTAMENTOS),
          "    entre: departamento", "    donde: {municipio: total}"]
    print("\n".join(L))


if __name__ == "__main__":
    main(sys.argv[1], json.loads(sys.argv[2]) if len(sys.argv) > 2 else None)
