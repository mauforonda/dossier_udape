"""Reconoce números, periodos, territorios y otras categorías escritas en los cuadros."""

import re

from comun import limpiar, slug

# --- números ---------------------------------------------------------------

FALTANTES = {
    "n.d.": "no disponible",
    "n.d": "no disponible",
    "nd": "no disponible",
    "n/d": "no disponible",
    "s/d": "sin datos",
    "s.d.": "sin datos",
    "s/i": "sin información",
    "n.a.": "no aplica",
    "n.a": "no aplica",
    "n/a": "no aplica",
    "-": "guion",
    "–": "guion",
    "—": "guion",
    "--": "guion",
    "a.n.e.": "área no endémica",
    "a.e.": "área endémica (según la fuente)",
    "a": "área endémica sin cifra (según la fuente)",
    "na": "no aplica",
    "s.m.": "sin movimiento",
    "s.m": "sin movimiento",
    "#¡div/0!": "error de cálculo en la fuente",
    "s.i.": "sin información",
    "...": "puntos suspensivos",
    "…": "puntos suspensivos",
    "..": "puntos suspensivos",
}

_NUM = re.compile(
    r"^(?P<signo>[-–−+]\s?)?(?P<abre>\()?\s?(?P<signo2>[-–−]\s?)?"
    r"(?:(?:Bs|\$us|US\$)\.?\s?)?"
    r"(?P<num>\d{1,3}(?:[.,\s]\d{3})*(?:[.,]\d+)?|\d+(?:[.,]\d+)?|[.,]\d+)"
    r"\s?(?P<cierra>\))?\s?(?P<pct>%)?(?:\s?(?P<marca>\((?:\d{1,2}|[a-z*]{1,3})\)|\*{1,4}))?(?:\.|\s/)?$"
)


def faltante(texto):
    """Motivo por el que una celda no tiene número, o None si no es un símbolo de dato faltante."""
    t = texto.strip()
    if t in ("A", "NA", "Na"):
        return None
    if re.match(r"[<>]\s?\d", t):
        return f"{'menor' if t[0] == '<' else 'mayor'} que {t[1:].strip()}"
    return FALTANTES.get(t.lower())


def parece_numero(texto):
    return bool(_NUM.match(texto.strip()))


def _decimal_de(num, preferido):
    """Qué carácter es el separador decimal en este número."""
    num = num.replace(" ", "")
    if "." in num and "," in num:
        return "." if num.rfind(".") > num.rfind(",") else ","
    for sep in ".,":
        if sep in num:
            if num.count(sep) > 1:
                return "," if sep == "." else "."
            entero, resto = num.split(sep)
            if len(resto) != 3 or entero in ("", "0"):
                return sep
            return preferido
    return preferido


def separador_decimal(textos):
    """Separador decimal predominante de un cuadro, según sus números sin ambigüedad."""
    votos = {".": 0, ",": 0}
    for t in textos:
        m = _NUM.match(t.strip())
        if not m:
            continue
        num = m["num"].replace(" ", "")
        a, b = _decimal_de(num, "."), _decimal_de(num, ",")
        if a == b and ("." in num or "," in num):
            votos[a] += 1
    return "." if votos["."] > votos[","] else ","


def numero(texto, decimal):
    """Devuelve (valor, es_porcentaje, marca) o None si no es un número."""
    m = _NUM.match(texto.strip())
    if not m or bool(m["abre"]) != bool(m["cierra"]):
        # "12 (1" o "(1" no son números.
        return None
    num = m["num"].replace(" ", "")
    d = _decimal_de(num, decimal)
    num = num.replace("," if d == "." else ".", "").replace(d, ".")
    v = float(num)
    negativo = (m["signo"] or "").strip() in ("-", "–", "−") or bool(m["signo2"]) or bool(m["abre"])
    return (-v if negativo else v), bool(m["pct"]), m["marca"]


# --- tiempo ----------------------------------------------------------------

MESES = {
    "ene": 1, "enero": 1, "jan": 1,
    "feb": 2, "febrero": 2,
    "mar": 3, "marzo": 3,
    "abr": 4, "abril": 4, "apr": 4,
    "may": 5, "mayo": 5,
    "jun": 6, "junio": 6,
    "jul": 7, "julio": 7,
    "ago": 8, "agosto": 8, "aug": 8,
    "sep": 9, "sept": 9, "set": 9, "septiembre": 9, "setiembre": 9,
    "oct": 10, "octubre": 10,
    "nov": 11, "noviembre": 11,
    "dic": 12, "diciembre": 12, "dec": 12,
}  # fmt: skip

ORDINALES = {"primer": 1, "primero": 1, "segundo": 2, "tercer": 3, "tercero": 3, "cuarto": 4}

ROMANOS = {"i": 1, "ii": 2, "iii": 3, "iv": 4, "1er": 1, "1ro": 1, "1": 1, "2do": 2, "2": 2,
           "3er": 3, "3ro": 3, "3": 3, "4to": 4, "4": 4}  # fmt: skip

_MARCA = r"(?:\s?\(\s?(?:p|e|pr|\d{1,2}|[a-z]|\*{1,4})\s?\)|\s?\*{1,4}|\s?p/)"
_ANIO = r"((?:19|20)\d\d)"


def quitar_marcas(texto):
    """Separa las marcas finales de nota: 'Enero (p) (2)' -> ('Enero', ['p', '2'])."""
    marcas = []
    t = texto.strip()
    while True:
        m = re.search(r"(?:\s?\(\s?(p|e|pr|\d{1,2}|[a-zA-Z]|\*{1,6})\s?\)|\s?(\*{1,6})|\s(p)/?)$", t)
        if not m or m.start() == 0:
            break
        marca = next(g for g in m.groups() if g)
        # "p" suelta solo se acepta tras un año ("2024 p").
        if m.group(3) and not re.search(r"\d{4}$", t[: m.start()]):
            break
        marcas.insert(0, marca.lower())
        t = t[: m.start()].rstrip()
    return t, marcas


def tiempo(texto):
    """Interpreta un rótulo temporal. Devuelve dict con las partes, o None.

    Claves posibles: anio, mes, trimestre, semestre, periodo (texto original
    cuando no se puede descomponer sin perder información).
    """
    t, marcas = quitar_marcas(limpiar(texto))
    b = t.lower().strip(" .:")
    r = None
    if m := re.fullmatch(_ANIO + r"(p)?", b):
        r = {"anio": int(m[1])}
        if m[2]:
            marcas.append("p")
    elif m := re.fullmatch(r"años?\s?:\s?" + _ANIO + r"\s?[-–]\s?" + _ANIO, b):
        r = {"periodo": f"{m[1]}-{m[2]}"}
    elif m := re.fullmatch(r"(?:gesti[oó]n|año)\s?:?\s?" + _ANIO, b):
        r = {"anio": int(m[1])}
    elif m := re.fullmatch(r"(primero?|segundo|tercero?|cuarto)\s?trimestre(?:\s?(?:[-–]\s?|de\s)?" + _ANIO + ")?", b):
        r = {"trimestre": ORDINALES[m[1]]}
        if m[2]:
            r["anio"] = int(m[2])
    elif m := re.fullmatch(r"(\d{1,2})[/.-](\d{1,2})[/.-]((?:19|20)\d\d)", b):
        # Una fecha de corte: su año y mes, y la fecha tal como se escribe.
        r = {"anio": int(m[3]), "periodo": t}
        if 1 <= int(m[2]) <= 12:
            r["mes"] = int(m[2])
    elif m := re.fullmatch(r"(censo|cnpv|cpv|eh|ece|endsa|edsa)(?:\.|\snacional de población(?: y vivienda)?|\sde población)?[\s-]*" + _ANIO, b):
        r = {"anio": int(m[2]), "periodo": t}
    elif m := re.fullmatch(r"total\s?[-–]?\s?((?:19|20)?\d\d)", b):
        # «TOTAL-05», «Total 2006»: el total del año, sin mes.
        a = int(m[1])
        r = {"anio": a if a > 1000 else (2000 + a if a < 50 else 1900 + a)}
    elif b in MESES:
        r = {"mes": MESES[b]}
    elif m := re.fullmatch(r"([a-z]+)\.?\s?(?:[-/.']|de)?\s?((?:19|20)?\d\d)", b):
        if m[1] in MESES:
            a = int(m[2])
            a = a if a > 100 else (1900 + a if a >= 50 else 2000 + a)
            r = {"anio": a, "mes": MESES[m[1]]}
    elif m := re.fullmatch(r"(i{1,3}|iv|1er|1ro|2do|3er|3ro|4to|[1-4])[°º]?\.?\s?(?:trim(?:estre|estral|\.)?)(?:\s(?:de\s)?" + _ANIO + ")?", b):
        r = {"trimestre": ROMANOS[m[1]]}
        if m[2]:
            r["anio"] = int(m[2])
    elif m := re.fullmatch(r"(?:trim(?:estre|\.)?)\s(i{1,3}|iv|[1-4])", b):
        r = {"trimestre": ROMANOS[m[1]]}
    elif m := re.fullmatch(r"(i{1,2}|1er|2do|[12])[°º]?\.?\ssem(?:estre|\.)?(?:\s(?:de\s)?" + _ANIO + ")?", b):
        r = {"semestre": ROMANOS[m[1]]}
        if m[2]:
            r["anio"] = int(m[2])
    elif m := re.fullmatch(_ANIO + r"\s?[-/–]\s?" + _ANIO, b):
        r = {"periodo": t}
    elif m := re.fullmatch(r"([a-z]+)\.?\s?[-–a]+\s?([a-z]+)\.?\s?[-/.]?\s?((?:19|20)?\d\d)", b):
        if m[1] in MESES and m[2] in MESES:
            a = int(m[3])
            a = a if a > 100 else (1900 + a if a >= 50 else 2000 + a)
            r = {"anio": a, "periodo": t}
    elif m := re.fullmatch(r"([a-z]+)\.?\s?((?:19|20)?\d\d)\s?[-–]\s?([a-z]+)\.?\s?[-/.]?\s?((?:19|20)?\d\d)", b):
        # Periodo de encuesta entre dos meses de años distintos: «Nov03- Oct. 04».
        if m[1][:3] in MESES and m[3][:3] in MESES:
            a = int(m[4])
            a = a if a > 100 else (1900 + a if a >= 50 else 2000 + a)
            r = {"anio": a, "periodo": t}
    elif re.fullmatch(r"(?:del?\s)?\d{1,2}[/.-]\d{1,2}[/.-]\d{2,4}(?:\s(?:al?|-)\s\d{1,2}[/.-]\d{1,2}[/.-]\d{2,4})?", b):
        r = {"periodo": t}
    if r is not None:
        r["marcas"] = marcas
    return r


# --- territorio, área y sexo ------------------------------------------------

DEPARTAMENTOS = {
    "chuquisaca": "Chuquisaca",
    "la_paz": "La Paz",
    "cochabamba": "Cochabamba",
    "oruro": "Oruro",
    "potosi": "Potosí",
    "tarija": "Tarija",
    "santa_cruz": "Santa Cruz",
    "beni": "Beni",
    "el_beni": "Beni",
    "pando": "Pando",
}
NACIONAL = {"bolivia", "nacional", "total_nacional", "total_bolivia", "total_pais", "total_pais_bolivia", "a_nivel_nacional"}
AREAS = {
    "urbana": "Urbana", "urbano": "Urbana", "area_urbana": "Urbana", "area_urbano": "Urbana",
    "rural": "Rural", "area_rural": "Rural",
}  # fmt: skip
SEXOS = {
    "hombre": "Hombres", "hombres": "Hombres", "varones": "Hombres", "masculino": "Hombres",
    "mujer": "Mujeres", "mujeres": "Mujeres", "femenino": "Mujeres",
}  # fmt: skip
TOTALES = re.compile(r"^(?:sub[\s-]*)?(?:t\s?o\s?t\s?a\s?l(?:es)?)\b(?:\s(?:general|nacional|país|pais|bolivia))?$", re.I)


def es_total(texto):
    t, _ = quitar_marcas(limpiar(texto))
    return bool(TOTALES.match(t.strip(" :.")))


def categoria(texto):
    """Devuelve (dimensión, valor normalizado) para un rótulo reconocido, o None."""
    t, marcas = quitar_marcas(limpiar(texto))
    # "BENI: 2/3": departamento con la proporción que le corresponde.
    t = re.sub(r":\s*\d/\d$", "", t)
    s = slug(t)
    if s in DEPARTAMENTOS:
        return "departamento", DEPARTAMENTOS[s], marcas
    m = re.fullmatch(r"(?:departamento|dpto)_(?:de_|del_)?(.+)", s)
    if m and m[1] in DEPARTAMENTOS:
        return "departamento", DEPARTAMENTOS[m[1]], marcas
    if s in NACIONAL:
        return "nacional", "Bolivia", marcas
    if s in AREAS:
        return "area_geografica", AREAS[s], marcas
    if s in SEXOS:
        return "sexo", SEXOS[s], marcas
    return None
