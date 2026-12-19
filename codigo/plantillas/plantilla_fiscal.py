"""Borrador de modelo para los cuadros de operaciones fiscales con la plantilla del TGN.

Uso: python codigo/plantillas/plantilla_fiscal.py c01030104 > codigo/modelos/c01030104.yaml

La sangría de estas hojas no es fiable (la coparticipación o las empresas públicas
cambian de nivel). El árbol se arma por el significado del rótulo: rango 1 (ingresos y
egresos totales), 2 (corrientes, capital), 3 (rubros), 4 (contrapartes) y 5 (detalle
de una contraparte). Las identidades se buscan con signos sobre ese árbol y se
comprueban después con codigo/modelo.py. Revise el resultado contra el HTML.
"""

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "extraccion"))
from borrador import cuadra, leer_filas, legible, nombre  # noqa: E402
from modelo import normalizar  # noqa: E402

NOMBRES = {
    "ingresos y donaciones": ("ingresos_donaciones", 1),
    "ingresos totales": ("ingresos_totales", 1),
    "egresos totales": ("egresos_totales", 1),
    "ingresos corrientes": ("ingresos_corrientes", 2),
    "ingresos de capital": ("ingresos_capital", 2),
    "egresos corrientes": ("egresos_corrientes", 2),
    "egresos de capital": ("egresos_capital", 2),
    "concesion de prestamos al sector privado": ("concesion_prestamos", 2),
    "concesiones de prestamo al sector privado": ("concesion_prestamos", 2),
    "recaudacion de impuestos": ("recaudacion_impuestos", 3),
    "ingresos no-tributarios": ("ingresos_no_tributarios", 3),
    "ingresos financieros": ("ingresos_financieros", 3),
    "ingresos de operacion": ("ingresos_operacion", 3),
    "donaciones del exterior": ("donaciones_exterior", 3),
    "otros ingresos de capital": ("otros_ingresos_capital", 3),
    "sueldos y salarios": ("sueldos_salarios", 3),
    "bienes y servicios": ("bienes_servicios", 3),
    "operaciones de mayoreo": ("operaciones_mayoreo", 3),
    "intereses": ("intereses", 3),
    "pago de impuestos y reg.hidroc.": ("pago_impuestos_regalias", 3),
    "pago de impuestos y reg. hidroc.": ("pago_impuestos_regalias", 3),
    "pagos fiscales no tributarios": ("pagos_fiscales_no_tributarios", 3),
    "otros egresos corrientes": ("otros_egresos_corrientes", 3),
    "formacion bruta de capital": ("formacion_bruta_capital", 3),
    "otros egresos de capital": ("otros_egresos_capital", 3),
    "impuestos nacionales": ("impuestos_nacionales", 4),
    "renta aduanera": ("renta_aduanera", 4),
    "ventas mercado interno": ("ventas_mercado_interno", 4),
    "ventas mercado externo": ("ventas_mercado_externo", 4),
    "renta interna": ("renta_interna", 5),
    "impuestos sobre hidrocarburos": ("impuestos_hidrocarburos", 5),
    "impto. directo a los hidroc. (idh)": ("impuesto_directo_hidrocarburos", 5),
}
CONTRAPARTES = {
    "sector privado": "sector_privado",
    "t.g.n.": "tgn",
    "tesoro general de la nacion": "tgn",
    "resto del gobierno central": "resto_gobierno_central",
    "resto del gobierno general": "resto_gobierno_general",
    "empresas publicas": "empresas_publicas",
    "sector publico": "sector_publico",
}
LEGIBLE_CP = {
    "sector_privado": "el sector privado", "tgn": "el TGN", "resto_gobierno_central": "el resto del gobierno central",
    "resto_gobierno_general": "el resto del gobierno general", "empresas_publicas": "empresas públicas",
    "sector_publico": "el sector público",
}
SALDO = re.compile(r"^(sup|super[aá]vit)", re.I)


def main(codigo):
    bloques = leer_filas(codigo)
    filas = max(bloques, key=lambda b: len(b["filas"]))["filas"]
    seccion = grupo = cp = None
    rango_grupo = 3
    nivel2 = next((f["s"] for f in filas if normalizar(f["rotulo"]) == "ingresos corrientes"), 8)
    nodos = []
    for f in filas:
        if f["rotulo"].startswith("(oculta)"):
            continue
        clave = normalizar(f["rotulo"])
        if clave.startswith("ingresos y donaciones") or clave.startswith("ingresos totales"):
            seccion = "ingresos"
        elif clave.startswith("egresos totales"):
            seccion = "egresos"
        n = {"f": f, "fuente": f["rotulo"]}
        if SALDO.match(clave):
            n.update(var="sup_def_corriente" if "corriente" in clave else "sup_def_global", rango=1, saldo=True,
                     legible="Superávit (déficit) " + ("corriente" if "corriente" in clave else "global"))
        elif clave in ("transferencias corrientes", "transferencias de capital"):
            grupo = "tc" if "corrientes" in clave else "tk"
            tipo = "corrientes" if grupo == "tc" else "de capital"
            rango_grupo = 2 if f["s"] <= nivel2 + 2 else 3
            n.update(var=f"{seccion}_{grupo}", rango=rango_grupo,
                     legible=f"Transferencias {tipo} {'recibidas' if seccion == 'ingresos' else 'otorgadas'}")
        elif clave.removeprefix("del cual ") == "coparticipacion":
            n.update(var=f"{seccion}_{grupo}_{cp}_coparticipacion", rango=rango_grupo + 2, parte=f"{seccion}_{grupo}_{cp}",
                     legible=f"Coparticipación transferida a {LEGIBLE_CP[cp]}")
        elif clave in CONTRAPARTES and grupo:
            cp = CONTRAPARTES[clave]
            tipo = "corrientes" if grupo == "tc" else "de capital"
            verbo = "recibidas de" if seccion == "ingresos" else "a"
            n.update(var=f"{seccion}_{grupo}_{cp}", rango=rango_grupo + 1, legible=f"Transferencias {tipo} {verbo} {LEGIBLE_CP[cp]}")
        else:
            grupo = None
            var, rango = NOMBRES.get(clave, (nombre(f["rotulo"]), 3))
            if var == "donaciones_exterior" and f["s"] <= nivel2 + 2:
                rango = 2
            n.update(var=var, rango=rango, legible=legible(f["rotulo"]), desconocida=clave not in NOMBRES)
        nodos.append(n)

    # Árbol por rango, en orden de la hoja.
    for i, n in enumerate(nodos):
        n["hijos"] = []
        if n.get("saldo"):
            continue
        for m in nodos[i + 1:]:
            if m.get("saldo") or m["rango"] <= n["rango"]:
                break
            if m["rango"] == n["rango"] + 1 and not (m.get("parte") and n["rango"] != m["rango"] - 1):
                n["hijos"].append(m)

    print(f"# Operaciones fiscales {codigo}: borrador de codigo/plantillas/plantilla_fiscal.py, revisado contra el HTML.")
    import csv
    from comun import DESCARGA
    titulo = next(r["titulo"] for r in csv.DictReader((DESCARGA / "cuadros.csv").open(encoding="utf-8")) if r["codigo"] == codigo)
    titulo = titulo[:1] + titulo[1:].lower()
    print(f"\ntablas:\n  - nombre: operaciones\n    titulo: {titulo}\n    descripcion: >-")
    print("      Ingresos, egresos y resultado fiscal. Ingresos y egresos se publican en positivo; los")
    print("      resultados restan los egresos de los ingresos.")
    print(f"    anios: [{min(b['anios'][0] for b in bloques)}, 2100]\n    filas:")
    for n in nodos:
        marca = "  # TODO rótulo no reconocido" if n.get("desconocida") else ""
        print(f'      - ["{n["fuente"]}", {n["var"]}, "{n["legible"]}"]{marca}')
    print("    identidades:")
    por_var = {n["var"]: n for n in nodos}
    tk = por_var.get("ingresos_tk")
    # Las transferencias de capital recibidas cuelgan, según el cuadro, de los ingresos corrientes,
    # de los de capital o de ninguno: se elige lo que menos años deja sin cuadrar.
    if tk and tk["rango"] == 3:
        for n in nodos:
            n["hijos"] = [h for h in n["hijos"] if h is not tk]
        opciones = [None] + [por_var[v] for v in ("ingresos_corrientes", "ingresos_capital") if v in por_var]

        def fallas(destino):
            total = 0
            for v in ("ingresos_corrientes", "ingresos_capital"):
                if v in por_var:
                    n = por_var[v]
                    hijos = [h for h in n["hijos"] if not h.get("parte")] + ([tk] if n is destino else [])
                    total += cuadra(n["f"], [h["f"] for h in hijos], [1] * len(hijos), 1)[1]
            return total

        destino = min(opciones, key=fallas)
        if destino is not None:
            destino["hijos"].append(tk)
        else:
            print("      # ingresos_tk no forma parte de ningún total")
    for n in nodos:
        hijos = [h for h in n["hijos"] if not h.get("parte")]
        if hijos:
            n_, mal = cuadra(n["f"], [h["f"] for h in hijos], [1] * len(hijos), 1)
            aviso = f"  # no cuadra en {mal} de {n_} años" if mal else ""
            print(f"      - {n['var']} = {' + '.join(h['var'] for h in hijos)}{aviso}")
    sin_desglose = []
    for n in nodos:
        hijos = [h for h in n["hijos"] if not h.get("parte")]
        partes = [h for h in n["hijos"] if h.get("parte")]
        if len(hijos) < 2:
            continue
        anios = sorted(a for a, v in n["f"]["v"].items()
                       if v and all(not h["f"]["v"].get(a) for h in hijos))
        if anios:
            tramos, ini = [], anios[0]
            for x, y in zip(anios, anios[1:] + [None]):
                if y != x + 1:
                    tramos.append((ini, x))
                    ini = y
            for a0, a1 in tramos:
                sin_desglose.append((n, [h["var"] for h in hijos + partes], a0, a1))
    nombres = {n["var"] for n in nodos}
    total = "ingresos_donaciones" if "ingresos_donaciones" in nombres else "ingresos_totales"
    if "sup_def_corriente" in nombres:
        print("      - sup_def_corriente = ingresos_corrientes - egresos_corrientes")
    print(f"      - sup_def_global = {total} - egresos_totales")
    partes = [n for n in nodos if n.get("parte")]
    if partes:
        print("    partes:")
        for n in partes:
            print(f"      - {{parte: {n['var']}, de: {n['parte']}}}")
    if sin_desglose:
        print("    sin_desglose:")
        ultimo = max(max(b["anios"]) for b in bloques)
        for n, vs, a0, a1 in sin_desglose:
            fin = 2100 if a1 == ultimo else a1
            texto = f"en {a0}" if a0 == a1 else (f"desde {a0}" if fin == 2100 else f"de {a0} a {a1}")
            print(f"      - variables: [{', '.join(vs)}]\n        anios: [{a0}, {fin}]")
            print(f"        motivo: {texto[0].upper() + texto[1:]} la fuente publica «{n['legible'].lower()}» con su detalle en 0.")


if __name__ == "__main__":
    main(sys.argv[1])
