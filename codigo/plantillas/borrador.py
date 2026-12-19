"""Borrador del modelo de un cuadro contable, para revisar a mano.

Uso: python codigo/plantillas/borrador.py c01030102 > codigo/modelos/c01030102.yaml

Propone un nombre por fila y, para cada fila con detalle sangrado debajo, la
combinación con signos (+1, -1, 0) de su detalle directo que reproduce su valor en
todos los años. También prueba resultados en cadena y saldos entre filas de primer
nivel. Las propuestas son hipótesis: compruébelas contra el HTML y corrija el modelo.
"""

import collections
import itertools
import re
import sys
import unicodedata
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "extraccion"))
from comun import HTM, limpiar  # noqa: E402
from modelo import ANIO_TITULO, MARCA, ROTULO_ENCABEZADO, encabezado_de_anios, encabezado_de_columnas, normalizar  # noqa: E402
from rejilla import leer  # noqa: E402
from valores import numero  # noqa: E402

VACIAS = {"de", "del", "la", "el", "los", "las", "y", "e", "en", "con", "por", "para", "a", "al", "o", "sus", "su"}
PREFIJO = re.compile(r"^\s*(?:\(\s*[-+=/ ]+\s*\)|[ivxlc]+\.|[ivxlc]+\)|\d+(?:\.\d+)*\.?|[a-z]\)|[a-z]\.)\s*", re.I)


def nombre(rotulo, largo=45):
    t = limpiar(rotulo)
    while MARCA.search(t):
        t = MARCA.sub("", t)
    for _ in range(3):
        t = PREFIJO.sub("", t)
    t = unicodedata.normalize("NFKD", t).encode("ascii", "ignore").decode().lower()
    palabras = [p for p in re.split(r"[^a-z0-9]+", t) if p and p not in VACIAS]
    r = ""
    for p in palabras:
        if len(r) + len(p) + 1 > largo:
            break
        r = f"{r}_{p}" if r else p
    return r or "fila"


SIGLAS = {"tgn", "iva", "it", "idh", "iehd", "afp", "afps", "bcb", "hipc", "sac", "difem", "ypfb", "ende", "comibol",
          "enaf", "mdri", "rin", "fob", "cif", "pib", "ue", "eeuu", "spnf", "bt", "lt", "ice", "iue", "rc", "ufv", "me", "mn"}


def legible(rotulo):
    t = limpiar(rotulo.removeprefix("(oculta) "))
    while MARCA.search(t):
        t = MARCA.sub("", t)
    t = PREFIJO.sub("", t)
    if t.upper() == t:
        t = t.lower()
    palabras = [w.upper() if w.strip(".,()'").lower() in SIGLAS else w for w in t.split()]
    t = " ".join(palabras)
    return t[:1].upper() + t[1:]


def leer_filas(codigo, columnas=None):
    """Bloques {anios, filas}; cada fila {rotulo, s, b, v}. `v` va por año, o por (año, preliminar,
    extra) si las columnas no son años (vea `columnas` en codigo/modelo.py)."""
    tablas, _ = leer(HTM / f"{codigo}.htm")
    bloques, anios, previa, rotulo_previo, anio_titulo = [], None, False, False, None
    celdas_previas = []
    for t in tablas:
        for f in t:
            previas, celdas = celdas_previas, sorted((j, c) for j, c in f.items() if c.texto)
            if not celdas:
                continue
            celdas_previas = celdas
            if len(celdas) == 1 and (m := ANIO_TITULO.search(celdas[0][1].texto)):
                anio_titulo = (int(m[1]), bool(m[2]))
            if columnas:
                enc = encabezado_de_columnas(celdas, columnas, anio_titulo, previas)
                if enc:
                    anios = dict(enc)
                    bloques.append({"anios": sorted({k[0] for k in enc.values()}), "filas": []})
                    continue
                if anios is None:
                    continue
                enc = {}
            else:
                enc = encabezado_de_anios(celdas)
            solo = len(celdas) == 1 and bool(enc)
            if enc and (len(enc) >= 2 or previa or rotulo_previo or (anios is None and not solo)
                        or ROTULO_ENCABEZADO.match(celdas[0][1].texto)):
                rotulo_previo = False
                if previa:
                    anios.update(enc)
                    bloques[-1]["anios"] = sorted({k[0] for k in anios.values()})
                else:
                    anios = dict(enc)
                    bloques.append({"anios": sorted({k[0] for k in enc.values()}), "filas": []})
                previa = True
                continue
            previa = False
            rotulo_previo = len(celdas) == 1 and bool(ROTULO_ENCABEZADO.match(celdas[0][1].texto))
            if anios is None:
                continue
            j0, c0 = celdas[0]
            if j0 in anios or numero(c0.texto, ",") is not None:
                continue
            v = {}
            for j, c in celdas[1:]:
                if j in anios and (c0.oculta or not c.oculta) and (n := numero(c.texto, ",")) is not None:
                    v[anios[j] if columnas else anios[j][0]] = n[0]
            if v:
                bloques[-1]["filas"].append({"rotulo": ("(oculta) " if c0.oculta else "") + limpiar(c0.texto),
                                             "s": c0.sangria, "b": c0.negrita, "v": v})
    return bloques


def cuadra(p, hijos, signos, decimales):
    n = mal = 0
    for a, v in p["v"].items():
        partes = [s * h["v"][a] for s, h in zip(signos, hijos) if s and a in h["v"]]
        if not partes:
            continue
        n += 1
        if abs(sum(partes) - v) > 0.5 * 10**-decimales * (len(partes) + 1) + 1e-9:
            mal += 1
    return n, mal


def mejor_combinacion(p, hijos, decimales, pocas=False):
    if len(hijos) < 1 or len(hijos) > 12:
        return None
    opciones = itertools.product((1, -1, 0), repeat=len(hijos)) if len(hijos) <= 9 else [
        s for k in range(len(hijos) + 1) for s in [tuple([1] * (len(hijos) - k) + [0] * k)]
    ]
    mejor = None
    for sg in opciones:
        if not any(sg):
            continue
        n, mal = cuadra(p, hijos, sg, decimales)
        if n >= 2 and mal <= max(0, int(0.1 * n)):
            nnz = sum(map(abs, sg))
            if pocas and nnz > 3:
                continue
            clave = (mal, nnz if pocas else -nnz, sum(1 for s in sg if s < 0))
            if mejor is None or clave < mejor[0]:
                mejor = (clave, sg)
    return mejor[1] if mejor else None


def main(codigo):
    bloques = leer_filas(codigo)
    decimales = 1
    base = max(bloques, key=lambda b: len(b["filas"]))
    filas = base["filas"]
    # Nombres únicos: si se repite, se antepone el del grupo que lo contiene.
    padres = []
    for i, f in enumerate(filas):
        f["padre"] = next((j for j in range(i - 1, -1, -1) if filas[j]["s"] < f["s"] - 2), None)
        f["n"] = nombre(f["rotulo"].removeprefix("(oculta) "))
    cuenta = collections.Counter(f["n"] for f in filas)
    for f in filas:
        if cuenta[f["n"]] > 1 and f["padre"] is not None:
            f["n"] = f"{nombre(filas[f['padre']]['rotulo'].removeprefix('(oculta) '), 25)}_{f['n']}"
    vistos = collections.Counter()
    for f in filas:
        vistos[f["n"]] += 1
        if vistos[f["n"]] > 1:
            f["n"] = f"{f['n']}_{vistos[f['n']]}"
    # Decimales con que se publica: el más frecuente entre las filas visibles.
    cuenta_dec = collections.Counter(
        len(f"{v:.6f}".rstrip("0").split(".")[1]) for f in filas if not f["rotulo"].startswith("(oculta)")
        for v in f["v"].values() if v
    )
    decimales = min(cuenta_dec.most_common(1)[0][0] if cuenta_dec else 1, 3)

    print(f"# Borrador de {codigo}: revise cada fila e identidad contra el HTML.")
    for b in bloques:
        marca = "" if b is base else ("  (misma secuencia)" if [f["rotulo"] for f in b["filas"]] == [f["rotulo"] for f in filas] else "  (SECUENCIA DISTINTA: revise)")
        print(f"# bloque {b['anios'][0]}–{b['anios'][-1]}: {len(b['filas'])} filas{marca}")
    print("\ntablas:\n  - nombre: TODO\n    titulo: TODO\n    descripcion: >-\n      TODO")
    print(f"    anios: [{min(b['anios'][0] for b in bloques)}, 2100]\n    filas:")
    for f in filas:
        rot = f["rotulo"].replace('"', '\\"')
        sangria = "  " * int(f["s"] // 8)
        legible_ = legible(f["rotulo"]).replace('"', '\\"')
        print(f'      - ["{rot}", {f["n"]}, "{legible_}"]  # {sangria}{"*" if f["b"] else ""}s{int(f["s"])}')
    print("    identidades:")
    explicadas = set()
    for i, p in enumerate(filas):
        dentro = []
        for f in filas[i + 1:]:
            if f["s"] <= p["s"] + 2:
                break
            dentro.append(f)
        if not dentro:
            continue
        sg = None
        for conjunto in ([f for f in dentro if not f["rotulo"].startswith("(oculta)")], dentro):
            if not conjunto:
                continue
            nivel = min(f["s"] for f in conjunto)
            hijos = [f for f in conjunto if f["s"] <= nivel + 3]
            sg = mejor_combinacion(p, hijos, decimales)
            if sg:
                break
        if sg:
            explicadas.add(i)
            der = " ".join(f"{'+' if s > 0 else '-'} {h['n']}" for s, h in zip(sg, hijos) if s).lstrip("+ ")
            fuera = [h["n"] for s, h in zip(sg, hijos) if not s]
            print(f"      - {p['n']} = {der}" + (f"  # no entran: {', '.join(fuera)}" if fuera else ""))
        else:
            print(f"      # TODO {p['n']}: su detalle sangrado no la reproduce")
    # Filas de primer nivel sin detalle: resultados o saldos entre otras filas de primer nivel.
    nivel1 = min(f["s"] for f in filas)
    raiz = [i for i, f in enumerate(filas) if f["s"] <= nivel1 + 3]
    for k, i in enumerate(raiz):
        if i in explicadas or k < 2:
            continue
        previas = [filas[j] for j in raiz[:k]][-8:]
        sg = mejor_combinacion(filas[i], previas, decimales, pocas=True)
        if sg:
            der = " ".join(f"{'+' if s > 0 else '-'} {h['n']}" for s, h in zip(sg, previas) if s).lstrip("+ ")
            print(f"      - {filas[i]['n']} = {der}  # saldo entre filas de primer nivel")


if __name__ == "__main__":
    main(sys.argv[1])
