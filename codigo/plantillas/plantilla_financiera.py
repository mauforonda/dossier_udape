"""Borrador de modelo para estados financieros (bancos, mutuales, cooperativas, FFP, IFD).

Uso: python codigo/plantillas/plantilla_financiera.py c01060201 > codigo/modelos/c01060201.yaml

Une las filas de todos los bloques de la hoja (el balance y el estado de resultados
suelen ir en bloques distintos, y el plan de cuentas cambia entre décadas) y arma:

  situacion_patrimonial  rango 1: activo, pasivo, patrimonio; rango 2: sus rubros;
                         rango 3: componentes de cartera, de obligaciones con el público y
                         de resultados acumulados; rango 4: detalle de los componentes de cartera;
  fuera_de_balance       cuentas contingentes y de orden con su detalle;
  estado_resultados      cada resultado (=) es el resultado anterior más las filas entre ambos,
                         con el signo publicado.

La sangría solo se usa dentro de la cartera. Revise el resultado contra el HTML y
compruébelo con codigo/modelo.py.
"""

import csv
import json
import itertools
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ / "codigo" / "plantillas"))
sys.path.insert(0, str(RAIZ / "codigo" / "extraccion"))
import yaml  # noqa: E402

from borrador import leer_filas, legible, nombre  # noqa: E402
from comun import DESCARGA  # noqa: E402
from modelo import normalizar  # noqa: E402

RANGO1 = {"activo": "activo", "pasivo": "pasivo", "patrimonio": "patrimonio", "total activo": "activo",
          "total pasivo": "pasivo", "total patrimonio": "patrimonio"}
PASIVO_PATRIMONIO = re.compile(r"^(total )?(del )?pasivo (y|\+|mas) patrimonio|^total del pasivo y patrimonio")
FUERA = re.compile(r"^cuentas (contingentes|de orden)")
RESULTADOS = re.compile(r"^estado de (ganancias|resultados)")
ENCADENA = re.compile(r"^\(\s*=\s*\)|^resultado|^utilidad|^perdida|^margen")
CARTERA_FIN = re.compile(r"^(otras cuentas por cobrar|bienes realizables|inversiones permanentes|bienes de uso|otros activos)")


def vocabulario():
    """Rótulo de la fuente -> (variable, rótulo legible) de los modelos financieros ya escritos."""
    v = {}
    for ruta in (RAIZ / "codigo" / "modelos").glob("c0106*.yaml"):
        m = yaml.safe_load(ruta.read_text(encoding="utf-8"))
        if not m:
            continue
        for t in m["tablas"]:
            for f in t["filas"]:
                if f[2]:
                    v.setdefault(normalizar(f[0].removeprefix("(oculta) ")), (f[1], f[2]))
    return v


def union(bloques):
    """Secuencia de rótulos que contiene, en orden, las filas de cada bloque."""
    r = []
    for b in bloques:
        i = None  # posición tras la última fila reconocida; sin ninguna, se agrega al final
        for f in b["filas"]:
            if f["rotulo"].startswith("(oculta)"):
                continue
            clave = normalizar(f["rotulo"])
            k = next((k for k in range(i or 0, len(r)) if r[k]["clave"] == clave), None)
            if k is None and i is None:
                # El bloque empieza en otro punto de la secuencia: se busca en toda la lista.
                k = next((k for k in range(len(r)) if r[k]["clave"] == clave), None)
            if k is None:
                k = len(r) if i is None else i
                r.insert(k, {"rotulo": f["rotulo"], "clave": normalizar(f["rotulo"]), "s": f["s"], "secuencias": []})
            r[k]["secuencias"].append(id(b))
            i = k + 1
    return r


def mejores_signos(total, previos, entre, der, por_clave):
    """Signos de las partidas de un eslabón que más periodos cumplen (el resultado previo suma)."""
    if not entre or len(entre) > 5:
        return der
    vt = por_clave.get(total["clave"], {})
    vp = [por_clave.get(x["clave"], {}) for x in previos]
    ve = [por_clave.get(x["clave"], {}) for x in entre]

    def aciertos(signos):
        n = 0
        for k, v in vt.items():
            partes = [d.get(k) for d in vp + ve]
            if v is None or any(x is None for x in partes):
                continue
            suma = sum(x for x in partes[: len(vp)]) + sum(s * x for s, x in zip(signos, partes[len(vp):]))
            n += abs(suma - v) <= 0.5 * (len(partes) + 1) + 1e-6 * abs(v)
        return n

    actual = [1 if s == "+" else -1 for s, _ in der[len(previos):]]
    mejor = max(itertools.product((1, -1), repeat=len(entre)), key=lambda sg: (aciertos(sg), sg == tuple(actual)))
    if aciertos(mejor) <= aciertos(tuple(actual)):
        return der
    return der[: len(previos)] + [("+" if s > 0 else "-", x["var"]) for s, x in zip(mejor, entre)]


def main(codigo, bloques=None, sufijo="", fin=2100, cabecera=True, columnas=None):
    bloques = bloques or leer_filas(codigo, columnas)
    filas = union(bloques)
    # Signo de cada fila según sus datos: «(-)» o «()» con valores positivos, o una previsión
    # positiva, se restan.
    valores, por_clave = {}, {}
    for bl in bloques:
        for f in bl["filas"]:
            valores.setdefault(normalizar(f["rotulo"]), []).extend(v for v in f["v"].values() if v)
            por_clave.setdefault(normalizar(f["rotulo"]), {}).update(f["v"])
    voc = vocabulario()
    seccion, rango2 = "balance", None
    for f in filas:
        c = f["clave"]
        if FUERA.match(c):
            seccion = "fuera"
        elif RESULTADOS.match(c) or re.match(r"^\(\s*[-+]", c) or c.startswith("ingresos financieros"):
            seccion = "resultados"
        f["tabla"] = {"balance": "situacion_patrimonial", "fuera": "fuera_de_balance", "resultados": "estado_resultados"}[seccion]
        if seccion == "balance":
            if c in RANGO1:
                f["rango"], rango2 = 1, None
            elif PASIVO_PATRIMONIO.match(c):
                f["rango"] = 1
                f["var"] = "pasivo_patrimonio"
            elif rango2 == "cartera" and not CARTERA_FIN.match(c):
                f["rango"] = 3
            elif rango2 == "obligaciones_publico" and (c.startswith("obligaciones con el publico") or c.startswith("cargos devengados")):
                f["rango"] = 3
            elif rango2 == "resultados_acumulados" and c.startswith("utilidad"):
                f["rango"] = 3
            else:
                f["rango"] = 2
                rango2 = "cartera" if c == "cartera" else "obligaciones_publico" if c == "obligaciones con el publico" else (
                    "resultados_acumulados" if c == "resultados acumulados" else None)
        elif seccion == "fuera":
            f["rango"] = 1 if FUERA.match(c) else 2
        else:
            # Resultado (=) rango 1; partida con signo rango 2; fila sin signo tras una partida: su detalle.
            if ENCADENA.match(re.sub(r"^\(\s*[-+=/ ]*\s*\)\s*", "", c)) or c.startswith("(=)"):
                f["rango"] = 1
            else:
                f["rango"] = None  # partida o detalle: se decide al ver toda la sección
    for f in filas:
        vs = sorted(valores.get(f["clave"], []))
        positiva = bool(vs) and vs[len(vs) // 2] > 0
        resta = (re.match(r"^\(\s*-?\s*\)", f["clave"]) and not f["clave"].startswith("(+")) or (
            f.get("tabla") == "estado_resultados" and re.match(r"^(gastos|cargos|impuesto)", f["clave"]))
        prevision_cartera = "prevision" in f["clave"] and ("incobrab" in f["clave"] or f["clave"].startswith("("))
        f["signo"] = "-" if positiva and (resta or prevision_cartera) else "+"
    # Si el estado de resultados marca sus partidas con (+) y (-), una fila sin signo tras una
    # partida es su detalle; si no usa signos, todas son partidas.
    resultados = [f for f in filas if f["tabla"] == "estado_resultados"]
    con_signo = any(re.match(r"^\(\s*[-+]", f["clave"]) for f in resultados)
    vista_partida = False
    for f in resultados:
        if f["rango"] is None:
            f["rango"] = 3 if con_signo and vista_partida and not re.match(r"^\(", f["clave"]) else 2
            vista_partida = vista_partida or f["rango"] == 2
    # Dentro de la cartera, los componentes con más sangría son detalle (rango 4); los productos
    # devengados y la previsión son siempre componentes directos.
    for i, f in enumerate(filas):
        if f["clave"] == "cartera":
            grupo = []
            for g in filas[i + 1:]:
                if g["rango"] != 3:
                    break
                grupo.append(g)
            if grupo:
                base = min(g["s"] for g in grupo)
                for g in grupo:
                    if g["s"] > base + 3 and not re.search(r"devengados|prevision", g["clave"]):
                        g["rango"] = 4
    # Nombres.
    usados = {}
    for i, f in enumerate(filas):
        c = f["clave"]
        if "var" not in f:
            if f["rango"] == 3 and f["tabla"] == "situacion_patrimonial" and re.match(r"^cartera", c) and re.search(
                r"vigente|vencida|ejecuc", c) and any(g["rango"] == 4 for g in filas[i + 1:i + 2]):
                estado = "vigente" if "vigente" in c else "vencida" if "vencida" in c else "ejecucion"
                f["var"], f["legible"] = f"cartera_{estado}_total", f"Cartera {estado.replace('ejecucion', 'en ejecución')} total"
            elif c in voc:
                f["var"], f["legible"] = voc[c]
            elif c in RANGO1:
                f["var"] = RANGO1[c]
            else:
                f["var"] = nombre(f["rotulo"])
        f.setdefault("legible", legible(f["rotulo"]))
        if f["var"] in usados and usados[f["var"]] is not f:
            n = 2
            while f"{f['var']}_{n}" in usados:
                n += 1
            f["var"] = f"{f['var']}_{n}"
        usados[f["var"]] = f

    titulo = next(r["titulo"] for r in csv.DictReader((DESCARGA / "cuadros.csv").open(encoding="utf-8")) if r["codigo"] == codigo)
    if cabecera:
        print(f"# {titulo[:1] + titulo[1:].lower()} ({codigo}): borrador de codigo/plantillas/plantilla_financiera.py,")
        print("# revisado contra el HTML.")
        if columnas:
            print("\ncolumnas:\n" + "".join(f"  {k}: {json.dumps(v, ensure_ascii=False)}\n" for k, v in columnas.items()).rstrip("\n"))
        print("\ntablas:")
    textos = {
        "situacion_patrimonial": ("Estado de situación patrimonial", "Activo, pasivo y patrimonio al cierre de cada año. La previsión para incobrabilidad se publica con signo negativo y se suma."),
        "fuera_de_balance": ("Cuentas contingentes y de orden", "Cuentas fuera de balance: compromisos contingentes y valores de terceros que la entidad registra pero que no son activo ni pasivo propios."),
        "estado_resultados": ("Estado de resultados", "Resultados de la gestión en cadena: cada resultado es el anterior más los ingresos y menos los gastos. Los gastos se publican con signo negativo, así que las fórmulas suman."),
    }
    inicio = min(b["anios"][0] for b in bloques)
    for tabla in ("situacion_patrimonial", "fuera_de_balance", "estado_resultados"):
        propias = [f for f in filas if f["tabla"] == tabla]
        if not propias:
            continue
        periodo = f" ({inicio}–{fin})" if sufijo and fin != 2100 else (f" (desde {inicio})" if sufijo else "")
        print(f"  - nombre: {tabla}{sufijo}\n    titulo: {textos[tabla][0]}{periodo}\n    descripcion: >-\n      {textos[tabla][1]}")
        print(f"    anios: [{inicio}, {fin}]\n    filas:")
        for f in propias:
            print(f'      - ["{f["rotulo"]}", {f["var"]}, "{f["legible"]}"]  # rango {f["rango"]}')
        print("    identidades:")
        if tabla == "estado_resultados":
            # Cadena por bloque: cada resultado = resultado anterior + filas entre ambos.
            vistas, cadenas = set(), {}
            for b in bloques:
                claves = [normalizar(f["rotulo"]) for f in b["filas"] if not f["rotulo"].startswith("(oculta)")]
                seq = [g for k in claves for g in propias if g["clave"] == k][: len(claves)]
                previo, entre = None, []
                for g in seq:
                    if g["rango"] == 3:
                        continue
                    if g["rango"] == 1:
                        der = ([("+", previo["var"])] if previo else []) + [(x["signo"], x["var"]) for x in entre]
                        der = mejores_signos(g, ([previo] if previo else []), entre, der, por_clave)
                        if der:
                            linea = f"{g['var']} = " + " ".join(f"{sg} {v}" for sg, v in der).lstrip("+ ")
                            # Cada versión de un eslabón vale en los años de los bloques que la publican.
                            cadenas.setdefault(linea, set()).update(b["anios"])
                        previo, entre = g, []
                    else:
                        entre.append(g)
            todos = {a for bl in bloques for a in bl["anios"]}
            por_lhs = {}
            for linea, anios_l in cadenas.items():
                por_lhs.setdefault(linea.split(" = ")[0], []).append((linea, anios_l))
            for lhs, versiones in por_lhs.items():
                for linea, anios_l in versiones:
                    if len(versiones) == 1 or anios_l == todos:
                        print(f"      - {linea}")
                    else:
                        fin_l = 2100 if max(anios_l) == max(todos) and fin == 2100 else max(anios_l)
                        print(f"      - formula: {linea}\n        anios: [{min(anios_l)}, {fin_l}]")
            for i, g in enumerate(propias):
                if g["rango"] == 2:
                    hijos = []
                    for h in propias[i + 1:]:
                        if h["rango"] != 3:
                            break
                        hijos.append(h)
                    if hijos:
                        print(f"      - {g['var']} = " + " + ".join(h["var"] for h in hijos))
            continue
        for i, f in enumerate(propias):
            hijos = []
            if f["rango"] == 1 and f["clave"].startswith("total") and f["var"] != "pasivo_patrimonio":
                # Total al pie: su detalle son las filas anteriores hasta el total previo.
                for g in reversed(propias[:i]):
                    if g["rango"] <= f["rango"]:
                        break
                    if g["rango"] == f["rango"] + 1:
                        hijos.insert(0, g)
            for g in propias[i + 1:] if not hijos else []:
                if g["rango"] <= f["rango"] or g["var"] == "pasivo_patrimonio":
                    break
                if g["rango"] == f["rango"] + 1:
                    hijos.append(g)
            if hijos and f["var"] != "pasivo_patrimonio":
                print(f"      - {f['var']} = " + " ".join(f"{h['signo']} {h['var']}" for h in hijos).lstrip("+ "))
        nombres = {f["var"] for f in propias}
        if {"pasivo_patrimonio", "pasivo", "patrimonio"} <= nombres:
            print("      - pasivo_patrimonio = pasivo + patrimonio\n      - activo = pasivo_patrimonio")


if __name__ == "__main__":
    # --cortes 2021[,2030]: una tabla por periodo cuando el plan de cuentas cambia.
    codigo = sys.argv[1]
    # --columnas mes | entidad:banco
    columnas = None
    if "--columnas" in sys.argv:
        tipo, _, nombre_col = sys.argv[sys.argv.index("--columnas") + 1].partition(":")
        columnas = {"tipo": tipo, **({"nombre": nombre_col} if nombre_col else {})}
        if "--patron" in sys.argv:
            columnas["patron"] = sys.argv[sys.argv.index("--patron") + 1]
    if "--cortes" in sys.argv:
        cortes = [int(x) for x in sys.argv[sys.argv.index("--cortes") + 1].split(",")]
        todos = leer_filas(codigo, columnas)
        limites = [min(b["anios"][0] for b in todos), *cortes, 2101]
        for k, (a0, a1) in enumerate(zip(limites, limites[1:])):
            parte = [b for b in todos if a0 <= b["anios"][0] < a1]
            fin = 2100 if a1 == 2101 else a1 - 1
            main(codigo, parte, f"_{a0}" if fin == 2100 else f"_{a0}_{fin}", fin, cabecera=k == 0, columnas=columnas)
    else:
        main(codigo, columnas=columnas)
