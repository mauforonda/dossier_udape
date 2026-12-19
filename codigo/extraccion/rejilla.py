"""Convierte el HTML que exporta Excel en una rejilla de celdas con su estilo.

Uso para inspeccionar: python codigo/rejilla.py c01010101 [--filas 40]
"""

import argparse
import re
from pathlib import Path
from dataclasses import dataclass, field

from lxml import html as lh

from comun import HTM, limpiar


@dataclass
class Celda:
    fila: int
    col: int
    texto: str = ""
    sup: list = field(default_factory=list)  # textos en superíndice
    negrita: bool = False
    cursiva: bool = False
    sangria: float = 0
    alinea: str = ""
    formato: str = ""
    ancho: int = 1  # colspan
    alto: int = 1  # rowspan
    borde_sup: bool = False
    borde_inf: bool = False
    oculta: bool = False


def _estilo(texto):
    r = {}
    for parte in (texto or "").split(";"):
        if ":" in parte:
            k, v = parte.split(":", 1)
            r[k.strip().lower()] = v.strip()
    return r


def _clases(doc):
    css = "".join(doc.xpath("//style/text()"))
    css = css.replace("<!--", "").replace("-->", "")
    r = {}
    for selector, cuerpo in re.findall(r"([^{}]+)\{([^{}]*)\}", css):
        for s in selector.split(","):
            s = s.strip()
            if s.startswith(".") or s in ("td", "col", "tr"):
                r.setdefault(s.lstrip("."), {}).update(_estilo(cuerpo))
    return r


def _puntos(v):
    m = re.match(r"(-?[\d.]+)", v or "")
    return float(m.group(1)) if m else 0


def _texto(td, clases):
    """Texto de la celda y superíndices. <br> y saltos de línea son espacios."""
    partes, sups = [], []

    def recorrer(e, en_sup):
        es_sup = e.tag == "sup" or "vertical-align:super" in (e.get("style") or "").replace(" ", "")
        if e.tag == "font":
            c = clases.get(e.get("class", ""), {})
            es_sup = es_sup or c.get("vertical-align") == "super"
        dentro = en_sup or es_sup
        if e.tag == "br":
            partes.append(" ")
        if e.text and isinstance(e.tag, str):
            (sups if dentro else partes).append(e.text)
        for h in e:
            recorrer(h, dentro)
            if h.tail:
                (sups if dentro else partes).append(h.tail)

    recorrer(td, False)
    texto = limpiar("".join(partes))
    # Rótulos con las letras separadas: "T O T A L".
    if re.fullmatch(r"(?:[A-ZÁÉÍÓÚÑ] ){3,}[A-ZÁÉÍÓÚÑ]", texto):
        texto = texto.replace(" ", "")
    return texto, [limpiar(s) for s in sups if limpiar(s)]


def leer(ruta):
    """Devuelve (tablas, doc). Cada tabla es una lista de filas; cada fila, {col: Celda}.

    Solo la celda de origen de un rango combinado aparece en la rejilla.
    """
    doc = lh.fromstring(ruta.read_bytes(), parser=lh.HTMLParser(encoding="utf-8"))
    clases = _clases(doc)
    tablas = []
    for t in doc.xpath("//table"):
        filas, ocupadas = [], set()
        for i, tr in enumerate(t.xpath("./tr|./tbody/tr|./thead/tr")):
            fila_oculta = _estilo(tr.get("style")).get("display") == "none"
            fila, col = {}, 0
            for td in tr.xpath("./td|./th"):
                while (i, col) in ocupadas:
                    col += 1
                ancho = int(td.get("colspan", 1))
                alto = int(td.get("rowspan", 1))
                est = {}
                est.update(clases.get("td", {}))
                est.update(clases.get(td.get("class") or tr.get("class") or "", {}))
                est.update(_estilo(td.get("style")))
                texto, sups = _texto(td, clases)
                negrita = est.get("font-weight") in ("700", "800", "900", "bold")
                cursiva = est.get("font-style") == "italic"
                # Negrita aplicada dentro de la celda y no a la celda.
                if texto and not negrita:
                    marcados = "".join(
                        "".join(b.itertext()) for b in td.xpath(".//b|.//strong")
                    ) + "".join(
                        "".join(f.itertext())
                        for f in td.xpath(".//font")
                        if clases.get(f.get("class", ""), {}).get("font-weight") == "700"
                    )
                    negrita = len(limpiar(marcados)) >= 0.7 * len(texto)
                sangria = _puntos(est.get("padding-left"))
                sangria = sangria if sangria > 1 else 0
                sangria = max(sangria, 9 * _puntos(est.get("mso-char-indent-count")))
                # Algunos cuadros sangran con espacios al inicio del texto.
                crudo = "".join(td.itertext()).replace("\r", "").replace("\n", "")
                espacios = len(crudo) - len(crudo.lstrip(" \xa0"))
                if texto and espacios and est.get("text-align") not in ("center", "right"):
                    sangria += 4 * espacios
                borde = lambda lado: est.get(f"border-{lado}", "none") not in ("none", "")
                fila[col] = Celda(
                    i, col, texto, sups, negrita, cursiva, sangria,
                    td.get("align") or est.get("text-align", ""),
                    est.get("mso-number-format", ""), ancho, alto,
                    borde("top") or "border" in est, borde("bottom") or "border" in est,
                    # Las columnas con <col style="display:none"> sí se ven en el navegador.
                    fila_oculta or est.get("display") == "none",
                )
                for di in range(alto):
                    for dj in range(ancho):
                        ocupadas.add((i + di, col + dj))
                col += ancho
            filas.append(fila)
        tablas.append(filas)
    # Erratas de la fuente corregidas en codigo/ajustes.json («corregir_celdas»).
    from ajustes import ajustes_de
    correcciones = ajustes_de(Path(ruta).stem).get("corregir_celdas", [])
    for x in correcciones:
        if "insertar_antes" in x:
            continue
        c = tablas[x.get("tabla", 0)][x["fila"]].get(x["col"])
        if c is None or c.texto != x["de"]:
            raise ValueError(f"{ruta}: corregir_celdas no encuentra «{x['de']}» en {x}")
        c.texto = x["a"]
    # Filas nuevas (una franja de año que la hoja pone dentro del encabezado), de abajo hacia arriba.
    for x in sorted((x for x in correcciones if "insertar_antes" in x), key=lambda x: -x["insertar_antes"]):
        i = x["insertar_antes"]
        tablas[x.get("tabla", 0)].insert(i, {0: Celda(fila=i, col=0, texto=x["texto"], negrita=True)})
    return tablas, doc


def volcar(tabla, limite=None):
    """Representación en texto: una línea por fila no vacía."""
    lineas = []
    for i, fila in enumerate(tabla):
        partes = []
        for j, c in sorted(fila.items()):
            if not c.texto and not c.sup:
                continue
            marca = ("*" if c.negrita else "") + (f">{c.sangria:.0f}" if c.sangria else "")
            span = f"[{c.ancho}x{c.alto}]" if c.ancho > 1 or c.alto > 1 else ""
            oc = "(oculta)" if c.oculta else ""
            sup = "^" + ",".join(c.sup) if c.sup else ""
            partes.append(f"{j}{marca}{span}{oc}:{c.texto[:60]}{sup}")
        if partes:
            lineas.append(f"{i:>4} | " + " ¦ ".join(partes))
    if limite and len(lineas) > limite:
        mitad = limite // 2
        lineas = lineas[:mitad] + [f"     ... ({len(lineas) - limite} filas)"] + lineas[-mitad:]
    return "\n".join(lineas)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("codigos", nargs="+")
    ap.add_argument("--filas", type=int, default=60)
    ap.add_argument("--cols", type=int, default=12)
    a = ap.parse_args()
    for codigo in a.codigos:
        tablas, _ = leer(HTM / f"{codigo}.htm")
        for k, t in enumerate(tablas):
            t = [{j: c for j, c in f.items() if j < a.cols} for f in t]
            print(f"=== {codigo} tabla {k}: {len(t)} filas")
            print(volcar(t, a.filas))
