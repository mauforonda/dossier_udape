"""Convierte los registros de un cuadro en columnas, marca agregados y ordena las notas."""

import collections
import math
import re
import unicodedata
from dataclasses import dataclass

from ajustes import ajustes_de
from comun import limpiar, slug
from extraer import MUNICIPIO, PREFIJO_DETALLE, extraer
from jerarquia import PARCIAL, Fila, resolver
from valores import categoria, es_total, quitar_marcas

SEP = " > "
DIMENSIONES = [
    "anio", "mes", "trimestre", "semestre", "periodo", "departamento", "provincia", "municipio", "ciudad", "area_geografica",
    "sexo",
]  # fmt: skip
# Dimensiones en las que la fila sin valor es la suma o el resumen de las que sí lo tienen.
CON_RESUMEN = ["mes", "trimestre", "semestre", "departamento", "municipio", "area_geografica", "sexo"]

# Encabezado de la columna de rótulos -> nombre de la columna de datos.
PISTAS = [
    (r"^ramas?(_de_actividad|_anos|_ano)?(_economica)?$", "rama_actividad"),
    (r"^actividad(es)?_economica(s)?$", "actividad_economica"),
    (r"^ramos?$", "ramo"),
    (r"^productos?$", "producto"),
    (r"^pais(es)?(_ano)?$", "pais"),
    (r"municipio", "municipio"),
    (r"^indicador(es)?$", "indicador"),
    (r"^acreedor(es)?", "acreedor"),
    (r"^sector(es)?$", "sector"),
    (r"^(institucion|entidad)(es)?$", "entidad"),
    (r"^(tipo_de_)?delitos?$", "delito"),
    (r"^nivel$", "nivel_educativo"),
    (r"^instrumentos?$", "instrumento"),
    (r"^aduanas?$", "aduana"),
]


@dataclass
class Tabla:
    columnas: list  # nombres en orden
    filas: list  # dicts
    notas: list  # dicts {id, texto}
    fuentes: list
    generales: list
    seccion_titulo: str
    unidades: list
    titulos: list
    verificacion: dict
    avisos: list


# --- notas ------------------------------------------------------------------------

_ID = re.compile(
    r"^(?:\(\s*(\d{1,2}|[a-zA-Z]{1,2}|\*{1,4})\s*\)|(\*{1,4})|(\d{1,2}|[a-z])/(?=\s))\s*[:.\-–=]*\s*(.*)$"
)


def ordenar_notas(lineas):
    """Separa fuentes, notas con marca y notas generales.

    Devuelve (fuentes, marcadas, generales); marcadas es {marca: [(bloque, texto)]}.
    """
    fuentes, generales, marcadas = {}, {}, collections.defaultdict(list)
    ultimo = None  # (tipo, clave)
    unidas = []
    for bloque, linea in lineas:
        linea = limpiar(re.sub(r"\s*Contin[uú]a\s*(?:\.{2,}|…)?\s*$", "", linea))
        if not linea or re.fullmatch(r"Contin[uú]a.*", linea) or re.fullmatch(r"notas?\s*[:.]?", linea, re.I):
            continue
        continua = (
            unidas
            and unidas[-1][0] == bloque
            and not re.search(r"[.:;]$", unidas[-1][1])
            and (linea[0].islower())
        )
        if continua:
            unidas[-1][1] += " " + linea
        else:
            unidas.append([bloque, linea])
    for bloque, linea in unidas:
        m = _ID.match(linea)
        if re.match(r"^fuentes?\b", linea, re.I) or re.match(r"^elaboraci", linea, re.I):
            fuentes[linea] = None
        elif m and m[4]:
            marca = (m[1] or m[2] or m[3]).lower()
            if (bloque, m[4]) not in marcadas[marca]:
                marcadas[marca].append((bloque, m[4]))
        else:
            generales[linea] = None
    return list(fuentes), marcadas, list(generales)


def asignar_ids(marcadas):
    """Un id por cada texto distinto: la marca, con sufijo si cambia entre periodos."""
    notas, por_marca = [], {}
    for marca, usos in marcadas.items():
        textos = collections.defaultdict(list)
        for bloque, texto in usos:
            textos[slug(texto)].append((bloque, texto))
        variantes = list(textos.values())
        for k, grupo in enumerate(variantes):
            ident = marca if len(variantes) == 1 else f"{marca}.{k + 1}"
            notas.append({"id": ident, "marca": marca, "texto": grupo[-1][1]})
            for bloque, _ in grupo:
                por_marca.setdefault(marca, []).append((bloque, ident))
    return notas, por_marca


def nota_de(por_marca, marca, bloque):
    """La definición de la marca en el bloque o, si falta, la del bloque siguiente más cercano."""
    usos = por_marca.get(marca)
    if not usos:
        return None
    despues = sorted((b, i) for b, i in usos if b >= bloque)
    return despues[0][1] if despues else max(usos)[1]


# --- tabla ------------------------------------------------------------------------


def _canonico(registros, atributo):
    """Una sola grafía por rótulo: la más reciente de las que solo cambian en tildes o mayúsculas."""
    forma = {}
    for r in registros:
        for t in getattr(r, atributo):
            forma[slug(t) or t] = t
    for r in registros:
        setattr(r, atributo, [forma[slug(t) or t] for t in getattr(r, atributo)])


def _es_nombre_total(texto):
    return es_total(texto) or bool(re.match(r"^(sub[\s-]*total|t ?o ?t ?a ?l\b)", texto.strip(), re.I))


def _decimales(valores):
    d = 0
    for v in valores:
        s = f"{v:.8f}".rstrip("0")
        d = max(d, len(s.split(".")[1]))
    return d


def construir(codigo):
    """Elige, entre dos lecturas de las sangrías, la que mejor cuadra con las sumas del cuadro."""
    mejor = _construir(codigo, 3)
    if _fallos(mejor):
        otra = _construir(codigo, 5)
        if (otra.verificacion["claves_duplicadas"], _fallos(otra)) < (
            mejor.verificacion["claves_duplicadas"], _fallos(mejor)
        ):
            mejor = otra
    return mejor


_NO_ADITIVA = re.compile(r"porcent|%|índice|indice|base \d|tasa|por cada|bolivianos por|promedio|cotizaci", re.I)


def _ordenar_jerarquia(regs):
    """Corrige las rutas de las filas con las relaciones de suma. Devuelve las filas que son total.

    Los bloques que repiten las mismas filas (un tramo de años cada uno) se resuelven
    juntos, así cada relación se comprueba con todas las columnas.
    """
    por_bloque = collections.defaultdict(lambda: collections.defaultdict(list))
    for r in regs:
        por_bloque[r.origen[0]][r.origen[1]].append(r)
    grupos = collections.defaultdict(list)  # firma de las filas -> [(bloque, [filas])]
    for nb, filas in por_bloque.items():
        # Las dimensiones que cambian dentro de una fila vienen de las columnas.
        de_columna = {
            d for rs in filas.values() for d in DIMENSIONES if len({r.dims.get(d) for r in rs}) > 1
        }
        partes = collections.defaultdict(list)
        for nf in sorted(filas):
            rs = filas[nf]
            contexto = tuple(
                (d, rs[0].dims.get(d)) for d in DIMENSIONES if d not in de_columna and d != "departamento"
            )
            partes[contexto].append(nf)
        for contexto, nfs in partes.items():
            if len(nfs) < 3 or any(
                r.es_pct or _NO_ADITIVA.search(r.unidad or "") or MUNICIPIO in r.cols
                for nf in nfs
                for r in filas[nf]
            ):
                continue
            firma = (contexto, tuple((tuple(filas[nf][0].filas), filas[nf][0].dims.get("departamento")) for nf in nfs))
            grupos[firma].append((nb, nfs))

    derivadas = set()
    for bloques in grupos.values():
        nb0, nfs0 = bloques[0]
        filas, por_ruta = [], {}
        for i, nf in enumerate(nfs0):
            muestra = por_bloque[nb0][nf][0]
            valores = {
                (nb, r.origen[2]): r.valor
                for nb, nfs in bloques
                for r in por_bloque[nb][nfs[i]]
                if r.valor is not None
            }
            ruta = tuple(muestra.filas)
            antecesores = ruta[:-1] if muestra.propio else ruta
            visual = next(
                (por_ruta[antecesores[:k]] for k in range(len(antecesores), 0, -1) if antecesores[:k] in por_ruta),
                None,
            )
            secciones = [a for k, a in enumerate(antecesores) if antecesores[: k + 1] not in por_ruta]
            fila = Fila(
                (i,), secciones, ruta[-1] if muestra.propio else None, valores, muestra.negrita,
                muestra.sangria, muestra.total, visual,
            )  # fmt: skip
            filas.append(fila)
            if muestra.propio:
                por_ruta[ruta] = fila
        resultado = resolver(filas)
        if resultado is None:
            continue
        for nb, nfs in bloques:
            for i, nf in enumerate(nfs):
                for r in por_bloque[nb][nf]:
                    # Cada rótulo conserva su columna de origen (p. ej. la del municipio); los nuevos van a la 0.
                    # Se recorren en orden: una provincia y su municipio pueden tener el mismo nombre.
                    pendientes = list(zip(r.filas, r.cols))
                    r.filas = list(resultado.rutas[(i,)])
                    cols = []
                    for t in r.filas:
                        k = next((k for k, (x, _) in enumerate(pendientes) if x == t), None)
                        cols.append(pendientes.pop(k)[1] if k is not None else 0)
                    r.cols = cols
                if (i,) in resultado.agregados:
                    derivadas.add((nb, nf))
    return derivadas


def _departamento_final(titulo):
    """Departamento (o Bolivia) con que termina un título, o None."""
    palabras = titulo.split()
    for n in (2, 1):
        c = categoria(" ".join(palabras[-n:]))
        if c and c[0] in ("departamento", "nacional"):
            return c[1]
    return None


def _partes_sueltas(filas, eje, clave):
    """Filas que son solo una parte de la que las contiene: un "del cual" sin esas palabras.

    Es el único detalle de su padre, nunca lo supera y a menudo no lo iguala.
    """
    hijos = collections.defaultdict(set)
    for f in filas:
        for n in range(1, len(f[eje])):
            hijos[f[eje][:n]].add(f[eje][: n + 1])
    unicos = {next(iter(h)): p for p, h in hijos.items() if len(h) == 1}
    unicos = {h: p for h, p in unicos.items() if h not in hijos}
    if not unicos:
        return set()
    valores = {(clave(f, (eje,)), f[eje]): f["valor"] for f in filas if f["valor"] is not None and f[eje]}
    partes = set()
    for hijo, padre in unicos.items():
        pares = [(v, valores[k, padre]) for (k, ruta), v in valores.items() if ruta == hijo and (k, padre) in valores]
        dentro = sum(abs(h) <= abs(p) * 1.001 + 0.5 for h, p in pares)
        distintos = sum(abs(h - p) > abs(p) * 0.005 + 0.5 for h, p in pares)
        if len(pares) >= 5 and dentro >= 0.95 * len(pares) and distintos >= 0.3 * len(pares):
            partes.add(hijo)
    return partes


def _fallos(t):
    s = t.verificacion["sumas_de_detalle"].values()
    return sum(1 - p for p in s)


def _construir(codigo, tolerancia):
    ex = extraer(codigo, tolerancia)
    aj = ajustes_de(codigo)
    regs = ex.registros
    avisos = list(dict.fromkeys(ex.avisos))
    if not regs:
        raise ValueError("sin registros: " + "; ".join(avisos))
    _canonico(regs, "filas")
    _canonico(regs, "columnas")
    derivadas = _ordenar_jerarquia(regs)

    fuentes, marcadas, generales = ordenar_notas(ex.notas)
    notas, por_marca = asignar_ids(marcadas)

    ciudad = re.match(
        r"\s*(?:ciudad(?:es)? de )?(sucre|la paz|el alto|cochabamba|oruro|potos[ií]|tarija|santa cruz|trinidad|cobija|"
        r"conurbaci[oó]n [^:]+?)\s*:", ex.titulos[0][3], re.I)  # fmt: skip
    if ciudad:
        for r in regs:
            r.dims.setdefault("ciudad", ciudad[1].title())

    # Cuadros en paralelo cuyo título solo cambia en el departamento: es una dimensión.
    finales = [_departamento_final(t[0]) for t in ex.titulos]
    if len(set(finales)) > 2 and all(finales):
        for r in regs:
            d = finales[r.origen[0]]
            if d != "Bolivia":
                r.dims["departamento"] = d
        ex.titulos = [(re.split(r"\s(?=BOLIVIA\b)", t[0])[0], *t[1:]) for t in ex.titulos]
        ex.titulos = [(ex.titulos[0][0], *t[1:]) for t in ex.titulos]
        for r in regs:
            r.seccion = ex.titulos[0][0]

    # Si la columna de cuentas cambia de estado contable, esa es la sección.
    if len(set(ex.estados.values())) > 1:
        vigente = next(iter(ex.estados.values()))
        for nb, t in enumerate(ex.titulos):
            vigente = ex.estados.get(nb, vigente)
            ex.titulos[nb] = (vigente, *t[1:])
        for r in regs:
            r.seccion = ex.titulos[r.origen[0]][0]

    # Secciones: títulos distintos dentro de la misma hoja.
    claves_titulo = {}
    for nombre, *_ in ex.titulos:
        limpio = quitar_marcas(nombre)[0]
        claves_titulo.setdefault(slug(limpio), limpio)
    varias_secciones = len(claves_titulo) > 1
    unidades = list(dict.fromkeys(r.unidad for r in regs))

    col_municipio = next((k for k, t in ex.rotulos.items() if re.match(r"municipio", t, re.I)), None)
    col_provincia = next((k for k, t in ex.rotulos.items() if re.match(r"provincia", t, re.I)), None)

    filas = []
    sin_definir = collections.Counter()
    for r in regs:
        f = {d: r.dims.get(d) for d in DIMENSIONES}
        f.pop("provincia"), f.pop("municipio")
        if varias_secciones:
            f["seccion"] = claves_titulo[slug(quitar_marcas(r.seccion)[0])]
        ruta = list(r.filas)
        if col_municipio is not None:
            f["municipio"] = next((t for t, c in zip(r.filas, r.cols) if c == col_municipio), None)
            f["provincia"] = None
            otros = []
            for t, c in zip(r.filas, r.cols):
                if c == col_municipio:
                    continue
                if c == col_provincia or 0 <= c < col_municipio:
                    f["provincia"] = t
                else:
                    otros.append(t)
            ruta = otros
        elif ex.al_pie:
            # Listas por municipio: el primer rótulo tras el departamento es el municipio.
            ruta = [t for t in ruta if not re.match(r"total\s+(gobiernos\s+)?municipi", t, re.I)]
            f["municipio"] = None
            if ruta and r.dims.get("departamento") and not PREFIJO_DETALLE.match(ruta[0]):
                f["municipio"] = ruta.pop(0)
        if MUNICIPIO in r.cols:
            f["municipio"] = r.filas[r.cols.index(MUNICIPIO)]
            ruta = [t for t, c in zip(r.filas, r.cols) if c != MUNICIPIO]
        f["_ruta"] = tuple(ruta)
        f["oculta_en_fuente"] = r.oculta
        f["_medida"] = tuple(r.columnas)
        f["unidad"] = "porcentaje" if r.es_pct else r.unidad
        f["valor"] = r.valor
        f["dato_faltante"] = r.faltante
        f["preliminar"] = bool(r.marcas & {"p", "pr"})
        ids = []
        for m in sorted(r.marcas):
            if m in ("p", "pr"):
                continue
            ident = nota_de(por_marca, m, r.origen[0])
            if ident:
                ids.append(ident)
            else:
                sin_definir[m] += 1
        f["notas"] = ",".join(ids) or None
        f["_derivado"] = (r.origen[0], r.origen[1]) in derivadas
        f["_total"] = r.total or any(_es_nombre_total(t) for t in r.filas[-1:] + r.columnas)
        f["_nacional"] = r.nacional
        f["_origen"] = r.origen
        filas.append(f)
    if sin_definir:
        avisos.append(f"marcas sin definición: {dict(sin_definir)}")

    if any(f["mes"] for f in filas):
        rotulos = {f["_ruta"] for f in filas if f["_ruta"]}
        anuales = [f for f in filas if f["mes"] is None]
        if rotulos == {("PROMEDIO",)} and all(f["_ruta"] for f in anuales) and all(f["mes"] is None for f in filas if f["_ruta"]):
            for f in filas:
                f["_ruta"] = ()

    # Sin ninguna fecha en la hoja, vale el periodo del título del bloque.
    if not any(f["anio"] or f["periodo"] or f["mes"] for f in filas):
        for f in filas:
            anios = ex.titulos[f["_origen"][0]][2]
            if anios:
                f["periodo" if len(set(anios)) > 1 else "anio"] = (
                    f"{min(anios)}-{max(anios)}" if len(set(anios)) > 1 else int(anios[0])
                )

    if col_municipio is not None or any(f.get("municipio") for f in filas):
        for f in filas:
            if f.get("municipio") is None and f.get("provincia") and re.search(r"territorio ind[ií]gena", f["provincia"], re.I):
                f["municipio"], f["provincia"] = f["provincia"], None
    if any(f.get("departamento") for f in filas):
        for f in filas:
            if f.get("departamento") is None and len(f["_ruta"]) == 1 and re.fullmatch(r"otros|exterior|en el exterior", f["_ruta"][0], re.I):
                f["departamento"], f["_ruta"] = f["_ruta"][0].capitalize(), ()
    if any(f.get("sexo") for f in filas):
        for f in filas:
            for eje in ("_medida", "_ruta"):
                sin_sexo = [t for t in f[eje] if re.fullmatch(r"sin especificar(?: sexo)?", t, re.I)]
                if sin_sexo and f.get("sexo") is None:
                    f["sexo"] = "Sin especificar"
                    f[eje] = tuple(t for t in f[eje] if t not in sin_sexo)
    # La unidad escrita en el encabezado de la columna ("Total (En número)") manda sobre la del cuadro.
    for f in filas:
        for eje in ("_medida", "_ruta"):
            for t in f[eje]:
                if m := re.fullmatch(r"\(\s*(en\s+(?:n[uú]mero|porcentaje))\s*\)", t, re.I):
                    f["unidad"] = m[1].capitalize()
                    f[eje] = tuple(x for x in f[eje] if x != t)

    # La misma unidad escrita de varias formas («En Hectáreas», «periodo»/«período», «... (1)»)
    # queda con una sola grafía: la más frecuente.
    grafias = collections.defaultdict(collections.Counter)
    for f in filas:
        if f.get("unidad"):
            f["unidad"] = _sin_nota(f["unidad"])
            grafias[_clave_unidad(f["unidad"])][f["unidad"]] += 1
    canonica = {k: c.most_common(1)[0][0] for k, c in grafias.items()}
    # «En personas y porcentaje» cuando los porcentajes ya tienen su unidad: el resto son personas.
    if "porcentaje" in grafias:
        for k, u in canonica.items():
            if m := re.fullmatch(r"(en .+?) y porcentaje", u, re.I):
                canonica[k] = m[1]
    for f in filas:
        if f.get("unidad"):
            f["unidad"] = canonica[_clave_unidad(f["unidad"])]
    unidades = list(dict.fromkeys(
        canonica.get(_clave_unidad(_sin_nota(u)), _sin_nota(u)) if u else u for u in unidades
    ))

    def clave(f, sin=()):
        return tuple(
            f.get(c) for c in (*DIMENSIONES, "seccion", "serie", "_ruta", "_medida", "unidad") if c not in sin
        )

    # "Nacional" junto a "Total" no es el total: es lo no asignado a un departamento.
    totales = collections.defaultdict(set)
    for f in filas:
        if f["_total"] and not f["_nacional"]:
            totales[clave(f)].add(f["valor"])
    sueltas = [
        f
        for f in filas
        if f["_nacional"] and not f["_total"] and f["departamento"] is None
        and totales.get(clave(f)) and f["valor"] not in totales[clave(f)]
    ]
    for f in sueltas:
        f["departamento"] = "Nacional sin departamento"

    # Bloques que dan valores distintos para las mismas dimensiones son series distintas.
    serie_de = _series(filas, clave)
    periodos_serie = {}
    for b, s in serie_de.items():
        periodos_serie.setdefault(s, []).extend(ex.titulos[b][2])
    for f in filas:
        if serie_de:
            f["serie"] = serie_de[f["_origen"][0]]

    # Filas repetidas (periodos que se traslapan entre bloques).
    vistas, unicas, conflictos = {}, [], []
    for f in filas:
        k = (clave(f), f["_total"])
        if k in vistas:
            if vistas[k]["valor"] != f["valor"]:
                conflictos.append((f, vistas[k]))
                unicas.append(f)
            continue
        vistas[k] = f
        unicas.append(f)
    repetidas = len(filas) - len(unicas)
    filas = unicas

    # --- agregados ---
    for f in filas:
        f["es_agregado"] = f["_total"] or f["_derivado"]
    # 1. Rótulos o encabezados que tienen detalle debajo.
    for f in filas:
        if any(PARCIAL.match(t) for t in f["_ruta"]):
            f["es_agregado"] = True
    aditivo = not any(r.es_pct or _NO_ADITIVA.search(r.unidad or "") for r in regs)
    for eje in ("_ruta", "_medida"):
        partes = _partes_sueltas(filas, eje, clave) if aditivo else set()
        enteros = {h[:-1] for h in partes}
        for f in filas:
            if f[eje] in partes:
                f["es_agregado"] = True
            elif f[eje] in enteros:
                f["es_agregado"] = f["_total"]
        # Un "del cual" o una parte suelta no convierten en total a la fila que los contiene.
        padres = {
            (clave(f, (eje,)), f[eje][:n])
            for f in filas
            if f["valor"] is not None
            for n in range(1, len(f[eje]))
            if f[eje] not in partes and not any(PARCIAL.match(t) for t in f[eje][n:])
        }
        for f in filas:
            if (clave(f, (eje,)), f[eje]) in padres:
                f["es_agregado"] = True
    # Fila sin rótulo cuando otras equivalentes lo tienen: es el total del grupo.
    for eje in ("_ruta", "_medida"):
        # Un promedio no es detalle de la fila sin rótulo (el saldo a fin de periodo).
        detalle = {clave(f, (eje,)) for f in filas if f[eje] and f["valor"] is not None and f[eje] != ("PROMEDIO",)}
        for f in filas:
            if not f[eje] and clave(f, (eje,)) in detalle:
                f["es_agregado"] = True
    # 2. Fila sin valor en una dimensión que otras filas equivalentes sí detallan.
    for d in CON_RESUMEN:
        # Al comparar territorios se ignoran también los niveles que acompañan al buscado.
        sin = {"departamento": ("departamento", "provincia", "municipio"), "municipio": ("provincia", "municipio")}.get(d, (d,))
        resto = (lambda f: (clave(f, sin), f.get("departamento"))) if d == "municipio" else (lambda f: clave(f, sin))
        detalle = {resto(f) for f in filas if f.get(d) is not None and f["valor"] is not None}
        if not detalle:
            continue
        for f in filas:
            if d == "municipio" and f.get("departamento") is None:
                continue
            if f.get(d) is None and resto(f) in detalle:
                f["es_agregado"] = True
                f.setdefault("_resume", set()).add(d)

    # --- agregados territoriales que se pueden recalcular: se retiran ---
    retiradas, no_suman = _retirar(filas, clave, "departamento", ("departamento", "provincia", "municipio"))
    if col_municipio is not None or ex.al_pie:
        r2, n2 = _retirar(filas, clave, "municipio", ("provincia", "municipio"))
        retiradas, no_suman = retiradas + r2, no_suman + n2

    # --- comprobación de sumas en la jerarquía de rótulos ---
    sumas, no_cuadran = _sumas(filas, clave)

    # --- columnas de salida ---
    hay_ruta = any(f["_ruta"] for f in filas)
    hay_medida = any(f["_medida"] for f in filas)
    nombre_concepto = _nombre_concepto(ex, filas)
    prof_ruta = max((len(f["_ruta"]) for f in filas), default=0)
    # Un primer nivel común a todos los encabezados pasa a la descripción.
    comun = []
    while (
        filas
        and any(len(f["_medida"]) > 1 for f in filas)
        and all(
            f["_medida"][:1] == filas[0]["_medida"][:1] and (len(f["_medida"]) > 1 or f["_total"]) for f in filas
        )
    ):
        comun.append(filas[0]["_medida"][0])
        for f in filas:
            f["_medida"] = f["_medida"][1:]
    restos = collections.defaultdict(set)
    for f in filas:
        if f["_medida"] and f["_medida"][0].startswith("Grupo de columnas"):
            restos[f["_medida"][0]].add(f["_medida"][1:])
    grupos_ = list(restos.values())
    if len(grupos_) > 1 and all(() not in g for g in grupos_) and sum(map(len, grupos_)) == len(set().union(*grupos_)):
        for f in filas:
            if f["_medida"] and f["_medida"][0] in restos:
                f["_medida"] = f["_medida"][1:]
    # Los rótulos que son municipios van a su columna, no a una columna de rótulos aparte.
    if nombre_concepto == "municipio":
        for f in filas:
            if f.get("municipio") is None and f["departamento"] and len(f["_ruta"]) == 1:
                f["municipio"], f["_ruta"] = f["_ruta"][0], ()
        nombre_concepto = "concepto"
        hay_ruta = any(f["_ruta"] for f in filas)
        prof_ruta = max((len(f["_ruta"]) for f in filas), default=0)
    for eje, hay in (("_ruta", hay_ruta), ("_medida", hay_medida)):
        if hay:
            for f in filas:
                if f["_total"] and not f[eje]:
                    f[eje] = ("Total",)
    prof_ruta = max((len(f["_ruta"]) for f in filas), default=0)
    for f in filas:
        ruta, medida = f.pop("_ruta"), f.pop("_medida")
        if hay_ruta:
            f[nombre_concepto] = ruta[-1] if ruta else None
            if prof_ruta > 1:
                f[f"{nombre_concepto}_ruta"] = SEP.join(ruta) or None
                f["nivel"] = len(ruta) or None
        if hay_medida:
            f["medida"] = SEP.join(medida) or None

    orden = ["seccion", "serie", *DIMENSIONES]
    if hay_ruta:
        orden.append(nombre_concepto)
        if prof_ruta > 1:
            orden += [f"{nombre_concepto}_ruta", "nivel"]
    if hay_medida:
        orden.append("medida")
    orden += ["unidad", "valor", "dato_faltante", "preliminar", "es_agregado", "oculta_en_fuente", "notas"]
    obligatorias = {"valor"}
    columnas = []
    for c in orden:
        distintos = {f.get(c) for f in filas}
        if c in obligatorias:
            columnas.append(c)
        elif c == "unidad":
            if len(distintos) > 1:
                columnas.append(c)
        elif c in ("preliminar", "es_agregado", "oculta_en_fuente"):
            if True in distintos:
                columnas.append(c)
        elif distintos - {None}:
            columnas.append(c)
    # Un solo encabezado para todas las filas no distingue nada: pasa a la descripción.
    medida_unica = None
    if "medida" in columnas and len({f.get("medida") for f in filas}) == 1:
        medida_unica = filas[0]["medida"]
        columnas.remove("medida")
        for f in filas:
            f.pop("medida")
    # Secciones de la forma "... PRODUCTO: X" son en realidad una dimensión.
    nombre_seccion = None
    if "seccion" in columnas:
        partes = [re.search(r"\b(PRODUCTO|MONEDA|SECTOR|ENTIDAD)\s*:\s*(.+?)\s*(?:\(\*+\))?$", f["seccion"]) for f in filas]
        if all(partes) and len({m[1] for m in partes}) == 1:
            nombre_seccion = partes[0][1].lower()
            if nombre_seccion not in columnas:
                columnas[columnas.index("seccion")] = nombre_seccion
                for f, m in zip(filas, partes):
                    f.pop("seccion")
                    f[nombre_seccion] = m[2]
    for viejo, nuevo in aj.get("renombrar", {}).items():
        if viejo in columnas:
            columnas[columnas.index(viejo)] = nuevo
            for f in filas:
                f[nuevo] = f.pop(viejo, None)

    # Dos filas con las mismas dimensiones y distinto valor señalan un error de lectura.
    llave = [c for c in columnas if c not in ("valor", "dato_faltante", "preliminar", "es_agregado", "notas", "nivel", "oculta_en_fuente")]
    cuenta = collections.Counter((tuple(f.get(c) for c in llave), f.get("es_agregado")) for f in filas)
    duplicadas = sum(k - 1 for k in cuenta.values() if k > 1)
    ejemplos = [str(k[0])[:200] for k, n in cuenta.items() if n > 1][:3]

    verificacion = {
        "medida_unica": " > ".join(comun + ([medida_unica] if medida_unica else [])) or None,
        "nombre_concepto": nombre_concepto if hay_ruta else None,
        "valores_leidos": ex.numeros_usados,
        "valores_sin_encabezado": ex.numeros_sin_usar,
        "filas_repetidas_en_la_hoja": repetidas,
        "claves_duplicadas": duplicadas,
        "ejemplos_duplicadas": ejemplos,
        "totales_departamentales_retirados": retiradas,
        "totales_departamentales_que_no_suman": no_suman,
        "sumas_de_detalle": sumas,
        "periodos_que_no_cuadran": no_cuadran,
        "series": {s: f"{min(a)}-{max(a)}" if a else "" for s, a in periodos_serie.items()},
    }
    return Tabla(
        columnas, filas, notas, fuentes, generales, next(iter(claves_titulo.values())),
        unidades, ex.titulos, verificacion, avisos,
    )  # fmt: skip


def _retirar(filas, clave, detalle, niveles):
    """Quita las filas sin `detalle` que son la suma de las filas que sí lo tienen.

    Modifica la lista. Solo retira si la suma coincide en casi todos los casos.
    """
    grupos = collections.defaultdict(list)
    for f in filas:
        if f.get(detalle) is not None and f["valor"] is not None:
            grupos[clave(f, niveles) + ((f.get("departamento"),) if detalle != "departamento" else ())].append(f["valor"])

    def llave(f):
        return clave(f, niveles) + ((f.get("departamento"),) if detalle != "departamento" else ())

    candidatas = [
        f
        for f in filas
        if all(f.get(n) is None for n in niveles[niveles.index(detalle) :])
        and (detalle == "departamento" or f.get("departamento") is not None)
        and f["valor"] is not None
        and llave(f) in grupos
    ]
    if not candidatas:
        return 0, 0
    decimales = _decimales([f["valor"] for f in filas if f["valor"] is not None][:5000])
    # Los conteos enteros deben sumar exacto; las cifras con decimales admiten su redondeo.
    paso = 10**-decimales if decimales else 0
    suman = [
        f
        for f in candidatas
        if math.isclose(sum(grupos[llave(f)]), f["valor"], abs_tol=paso * (len(grupos[llave(f)]) + 1) / 2 + 1e-6)
    ]
    if len(suman) < 0.9 * len(candidatas):
        return 0, len(candidatas) - len(suman)
    quitar = {id(f) for f in suman}
    filas[:] = [f for f in filas if id(f) not in quitar]
    return len(quitar), len(candidatas) - len(suman)


def _series(filas, clave):
    """Reparte los bloques en series sin contradicciones. Devuelve {bloque: serie} o {}."""
    por_bloque = collections.defaultdict(dict)
    for f in filas:
        por_bloque[f["_origen"][0]][(clave(f), f["_total"])] = f["valor"]
    series = []  # [(valores, bloques)]
    for b in sorted(por_bloque):
        propios = por_bloque[b]
        for valores, bloques in series:
            comunes = propios.keys() & valores.keys()
            distintos = sum(propios[k] != valores[k] for k in comunes)
            # Unas pocas diferencias son correcciones puntuales, no otra serie.
            if distintos <= max(2, 0.2 * len(comunes)):
                valores.update(propios)
                bloques.append(b)
                break
        else:
            series.append((dict(propios), [b]))
    if len(series) < 2:
        return {}
    return {b: str(n + 1) for n, (_, bloques) in enumerate(series) for b in bloques}


def _sin_nota(unidad):
    return re.sub(r"\s*\(\s*(?:\d{1,2}|[a-z]|\*+)\s*\)\s*$", "", unidad).strip()


def _clave_unidad(unidad):
    """Forma de comparar unidades: sin tildes, mayúsculas, puntuación final ni «estadounidenses»."""
    t = unicodedata.normalize("NFKD", unidad).encode("ascii", "ignore").decode().lower()
    t = re.sub(r"\bdolares estadounidenses\b", "dolares", t)
    return re.sub(r"\s+", " ", t).strip(" .;")


def _media_unidad(valor):
    """Media unidad del último decimal con que se publicó un valor (0,5 para enteros)."""
    for d in range(7):
        if abs(valor * 10**d - round(valor * 10**d)) < 1e-6:
            return 0.5 * 10.0**-d
    return 0.0


def _sumas(filas, clave):
    """Para cada rótulo con detalle, en qué proporción de casos el detalle suma su valor."""
    hijos = collections.defaultdict(float)
    # Tolerancia por redondeo: media unidad del último decimal publicado por cada sumando y el total.
    redondeo = collections.defaultdict(float)
    # Un detalle no disponible («n.d.», «s/d») no permite comprobar el total; el guion vale cero.
    incompletos = set()
    for f in filas:
        r = f["_ruta"]
        if len(r) > 1 and f["valor"] is not None:
            hijos[(clave(f, ("_ruta",)), r[:-1])] += f["valor"]
            redondeo[(clave(f, ("_ruta",)), r[:-1])] += _media_unidad(f["valor"])
        elif len(r) > 1 and f.get("dato_faltante") in ("no disponible", "sin datos", "sin información"):
            incompletos.add((clave(f, ("_ruta",)), r[:-1]))
    for k in incompletos:
        hijos.pop(k, None)
    cuenta = collections.defaultdict(lambda: [0, 0])
    fallos = collections.defaultdict(set)
    for f in filas:
        k = (clave(f, ("_ruta",)), f["_ruta"])
        if k in hijos and f["valor"] is not None:
            c = cuenta[SEP.join(f["_ruta"])]
            c[1] += 1
            tolerancia = max(0.6, redondeo[k] + _media_unidad(f["valor"]))
            bien = math.isclose(hijos[k], f["valor"], rel_tol=0.002, abs_tol=tolerancia)
            c[0] += bien
            if not bien and (periodo := f.get("anio") or f.get("periodo")):
                fallos[SEP.join(f["_ruta"])].add(str(periodo))
    return (
        {r: round(ok / n, 3) for r, (ok, n) in cuenta.items()},
        {r: sorted(p) for r, p in fallos.items()},
    )


def _nombre_concepto(ex, filas):
    rutas = [f["_ruta"] for f in filas if f["_ruta"]]
    rotulo = slug(ex.rotulos.get(0, ""))
    if ex.al_pie or any(re.match(r"municipio", t, re.I) for t in ex.rotulos.values()):
        return "concepto"
    for patron, nombre in PISTAS:
        if re.search(patron, rotulo) and (nombre == "municipio" or nombre not in DIMENSIONES):
            return nombre
    titulo = slug(ex.titulos[0][0]) if ex.titulos else ""
    con_departamento = sum(1 for f in filas if f["departamento"] and f["_ruta"])
    if "municipio" in titulo and rutas and con_departamento > 0.8 * len(rutas) and max(map(len, rutas)) == 1:
        return "municipio"
    return "concepto"
