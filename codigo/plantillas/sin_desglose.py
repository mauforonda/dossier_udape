"""Agrega a un modelo los años en que la fuente publica un total con todo su detalle en 0.

Uso: python codigo/plantillas/sin_desglose.py c01060201 [--escribir]

Para cada identidad de suma entre variables, busca los años en que el total es distinto
de 0 y todos sus términos son 0. Sin --escribir solo los muestra. Con --escribir los
agrega como `sin_desglose` al final de la tabla en el yaml. Compruebe en el HTML que
se trata de detalle no publicado y no de un error de la fuente.
"""

import collections
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ / "codigo" / "extraccion"))
import modelo  # noqa: E402


def agregar_a_tabla(codigo, tabla, clave, entradas):
    """Agrega entradas a la lista `clave` de una tabla. Modelos generados (sin comentarios dentro de las
    tablas) se editan cargando el YAML; los escritos a mano, como texto, para no perder sus comentarios."""
    import yaml
    ruta = modelo.MODELOS / f"{codigo}.yaml"
    texto = ruta.read_text(encoding="utf-8")
    cuerpo = [l for l in texto.splitlines() if not l.startswith("#")]
    if not any("#" in l for l in cuerpo) and "\n  - nombre: " not in texto:
        class SinAnclas(yaml.SafeDumper):
            def ignore_aliases(self, data):
                return True
        m = yaml.safe_load(texto)
        t = next(x for x in m["tablas"] if x["nombre"] == tabla)
        t.setdefault(clave, []).extend(entradas)
        cabecera = "".join(l + "\n" for l in texto.splitlines() if l.startswith("#")) + "\n"
        ruta.write_text(cabecera + yaml.dump(m, Dumper=SinAnclas, allow_unicode=True, sort_keys=False, width=200), encoding="utf-8")
        return True
    return False


def tramos(anios):
    r, ini = [], anios[0]
    for x, y in zip(anios, anios[1:] + [None]):
        if y != x + 1:
            r.append((ini, x))
            ini = y
    return r


def proponer(codigo):
    m = modelo.cargar(codigo)
    registros = modelo.asignar(codigo, m)
    ultimo = max(r["anio"] for r in registros)
    r = collections.defaultdict(list)
    for t in m["tablas"]:
        dims = list(t.get("dimensiones", {}))
        valores = collections.defaultdict(dict)
        for x in registros:
            if x["tabla"] == t["nombre"] and not x["omitido"]:
                valores[(x["anio"], *(x.get(d) for d in dims))][x["variable"]] = x["valor"]
        ya = {v for s in t.get("sin_desglose", []) for v in s["variables"]}
        for ident in t.get("identidades") or []:
            ident = ident if isinstance(ident, dict) else {"formula": ident}
            if ident.get("entre", "variable") != "variable" or not modelo.es_lineal(ident["formula"]):
                continue
            izq, terminos = modelo.analizar(ident["formula"])
            nombres = [n for _, n in terminos]
            if len(nombres) < 2 or set(nombres) <= ya:
                continue
            anios = sorted({k[0] for k, g in valores.items() if g.get(izq) and all(n in g and not g[n] for n in nombres)})
            for a0, a1 in tramos(anios) if anios else []:
                fin = 2100 if a1 == ultimo else a1
                r[t["nombre"]].append((izq, nombres, a0, fin))
    return m, r


def main(codigo, escribir):
    m, r = proponer(codigo)
    ruta = modelo.MODELOS / f"{codigo}.yaml"
    texto = ruta.read_text(encoding="utf-8")
    rotulos = {v["nombre"]: v for t in m["tablas"] for v in []}
    for tabla, lista in r.items():
        legibles = {f[1]: f[2] for t in m["tablas"] if t["nombre"] == tabla for f in t["filas"] if f[2]}
        bloque = []
        for izq, nombres, a0, a1 in lista:
            cuando = f"En {a0}" if a0 == a1 else (f"Desde {a0}" if a1 == 2100 else f"De {a0} a {a1}")
            bloque.append(
                f"      - variables: [{', '.join(nombres)}]\n        anios: [{a0}, {a1}]\n"
                f"        motivo: {cuando} la fuente publica «{legibles.get(izq, izq).lower()}» con su detalle en 0."
            )
            print(f"{tabla}: {izq} {a0}–{a1}")
        if not escribir or not bloque:
            continue
        entradas = []
        for izq, nombres, a0, a1 in lista:
            cuando = f"En {a0}" if a0 == a1 else (f"Desde {a0}" if a1 == 2100 else f"De {a0} a {a1}")
            entradas.append({"variables": nombres, "anios": [a0, a1],
                             "motivo": f"{cuando} la fuente publica «{legibles.get(izq, izq).lower()}» con su detalle en 0."})
        if agregar_a_tabla(codigo, tabla, "sin_desglose", entradas):
            texto = (modelo.MODELOS / f"{codigo}.yaml").read_text(encoding="utf-8")
            continue
        # Fin de la tabla: la siguiente «  - nombre:» o el final del archivo.
        inicio = texto.index(f"  - nombre: {tabla}\n")
        siguiente = texto.find("\n  - nombre: ", inicio + 1)
        fin = len(texto.rstrip("\n")) if siguiente < 0 else siguiente
        cabeza = "" if re.search(r"^    sin_desglose:", texto[inicio:fin], re.M) else "\n    sin_desglose:"
        texto = texto[:fin] + cabeza + "\n" + "\n".join(bloque) + texto[fin:]
    if escribir:
        ruta.write_text(texto.rstrip("\n") + "\n", encoding="utf-8")
        modelo.cargar(codigo)


if __name__ == "__main__":
    main(sys.argv[1], "--escribir" in sys.argv)
