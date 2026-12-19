"""Escribe el paquete de un cuadro: datos.parquet, datapackage.json y readme.md.

Uso: python codigo/paquete.py c01010101 [c...]

El datapackage reúne todo lo que se sabe del cuadro; el readme se genera solo a
partir de él (codigo/readme.py), así que no pueden contradecirse.
"""

import collections
import csv
import hashlib
import json
import re
import sys
from functools import cache

import duckdb
import pyarrow as pa
import pyarrow.parquet as pq

import modelo
from ajustes import ajustes_de
from comun import DESCARGA, RAIZ, limpiar, slug
from readme import readme
from jerarquia import RESTA
from tabla import SEP, construir

ORDEN_MESES = "1 = enero, 12 = diciembre"


@cache
def catalogo():
    with (DESCARGA / "cuadros.csv").open(encoding="utf-8") as f:
        return {r["codigo"]: r for r in csv.DictReader(f)}


@cache
def manifiesto():
    with (DESCARGA / "manifiesto.csv").open(encoding="utf-8") as f:
        return {r["codigocuadro"]: r for r in csv.DictReader(f)}


PROPIOS = [
    "Bolivia", "Chuquisaca", "La Paz", "Cochabamba", "Oruro", "Potosí", "Tarija", "Santa Cruz", "Beni", "Pando",
    "Sucre", "El Alto", "Trinidad", "Cobija", "Juancito Pinto", "Juana Azurduy", "Mi Salud", "Renta Dignidad",
    "América", "Europa", "Asia", "Mercosur",
]  # fmt: skip
SIGLAS = (
    "PIB VAB TGN SPNF IPC AFP IDH IEHD HIPC MDRI YPFB BCB INE CIIU GLP NBI UFV DEG ECU SIP SOAT SAFCI ASFI "
    "COMIBOL ENDE UDAPE CNPV TIOC AIOC IFD FFP BBA VIH SIDA TIC IVA ICE IT RUDE UNIBOL LGBTI CPS ODS INVOFIM EDSA "
    "ENDSA MERCOSUR CAN ALADI CEDEIM GAM BBVA SAFI FCI FOB CIF"
).split()


def titulo_legible(titulo):
    """El título de la fuente en mayúsculas, a mayúscula inicial con nombres propios y siglas."""
    t = limpiar(titulo)
    letras = [c for c in t if c.isalpha()]
    if not letras or sum(c.isupper() for c in letras) < 0.8 * len(letras):
        return t
    t = t.lower()
    t = t[:1].upper() + t[1:]
    for nombre in PROPIOS:
        t = re.sub(rf"(?<!\w){re.escape(nombre)}(?!\w)", nombre, t, flags=re.I)
    for sigla in SIGLAS:
        # "can", "it" o "ice" en minúscula son palabras corrientes salvo entre paréntesis.
        patron = rf"(?<=\(){sigla}(?=\))" if sigla in ("CAN", "IT", "ICE", "TIC", "FCI") else rf"(?<!\w){sigla}(?!\w)"
        t = re.sub(patron, sigla, t, flags=re.I)
    return t


# --- datos -------------------------------------------------------------------------


def _tipo(nombre, valores):
    presentes = [v for v in valores if v is not None]
    if nombre in ("anio", "mes", "trimestre", "semestre", "nivel"):
        return "integer", pa.int16()
    if nombre in ("preliminar", "es_agregado", "oculta_en_fuente"):
        return "boolean", pa.bool_()
    if nombre == "valor":
        if presentes and all(float(v).is_integer() and abs(v) < 2**62 for v in presentes):
            return "integer", pa.int64()
        return "number", pa.float64()
    return "string", pa.string()


def escribir_parquet(tabla, ruta):
    campos, columnas, tipos = [], [], {}
    for c in tabla.columnas:
        valores = [f.get(c) for f in tabla.filas]
        tipo, arrow = _tipo(c, valores)
        if tipo == "integer":
            valores = [None if v is None else int(v) for v in valores]
        tipos[c] = tipo
        campos.append(pa.field(c, arrow))
        columnas.append(pa.array(valores, type=arrow))
    pq.write_table(pa.Table.from_arrays(columnas, schema=pa.schema(campos)), ruta, compression="zstd")
    return tipos


# --- metadatos ---------------------------------------------------------------------


def unidad_legible(texto):
    t = re.sub(r"\s+", " ", texto or "").strip(" ;")
    return t[:1].upper() + t[1:] if t else ""


_CANTIDAD = re.compile(
    r"\b(en miles|en millones|miles de|millones de|n[uú]mero|toneladas|hect[aá]reas|metros c|personas)\b", re.I
)
_RELATIVA = re.compile(r"porcent|%|[ií]ndice|tasa|por cada|bolivianos por|promedio|cotizaci|raz[oó]n|relaci", re.I)


def clase_de_unidad(unidades):
    """'relativa' si los valores no se pueden sumar (porcentajes, índices, precios, tasas)."""
    t = " ".join(unidades).lower()
    # "Base 2017; en millones de bolivianos" son cantidades a precios de una base.
    if _CANTIDAD.search(t) and not _RELATIVA.search(t):
        return "cantidad"
    if re.search(r"porcent|%|índice|indice|base |tasa|por cada|bolivianos por|promedio|cotizaci|razón|relaci", t):
        return "relativa"
    return "cantidad" if t else "desconocida"


def _valores(filas, c):
    return list(dict.fromkeys(f[c] for f in filas if f.get(c) is not None))


def periodo_de(filas):
    anios = _valores(filas, "anio")
    if not anios:
        return {}
    r = {"inicio": min(anios), "fin": max(anios)}
    if any(f.get("mes") for f in filas):
        r["frecuencia"] = "mensual"
    elif any(f.get("trimestre") for f in filas):
        r["frecuencia"] = "trimestral"
    elif any(f.get("semestre") for f in filas):
        r["frecuencia"] = "semestral"
    else:
        r["frecuencia"] = "anual"
    faltan = sorted(set(range(r["inicio"], r["fin"] + 1)) - set(anios))
    if faltan:
        r["anios_sin_datos"] = faltan
    preliminares = sorted({f["anio"] for f in filas if f.get("preliminar") and f.get("anio")})
    if preliminares:
        r["anios_preliminares"] = preliminares
    return r


def territorio_de(columnas, filas, titulo):
    if "ciudad" in columnas:
        return "ciudad"
    if "municipio" in columnas or re.search(r"municipi", titulo, re.I):
        return "municipio"
    if "departamento" in columnas:
        return "departamento"
    if re.search(r"ciudad", titulo, re.I):
        return "ciudad"
    if re.search(r"\bpa[ií]s(es)?\b", titulo, re.I):
        return "país"
    return "nacional"


def descripciones(tabla, concepto, unidades, series):
    """Descripción de cada columna posible."""
    unidad = unidades[0] if len(unidades) == 1 and unidades[0] else ""
    d = {
        "seccion": "Sección de la hoja a la que pertenece la fila. Filtre por una sección en cada consulta.",
        "serie": "Serie con cifras distintas para los mismos periodos (cambio de base o metodología). Elija una sola serie. "
        + "; ".join(f"serie {k}: bloques de {v}" for k, v in sorted(series.items()) if v) + ".",
        "anio": "Año (gestión).",
        "mes": f"Mes ({ORDEN_MESES}). Nulo: la fila no es de un mes en particular.",
        "trimestre": "Trimestre (1 a 4). Nulo: la fila no es de un trimestre en particular.",
        "semestre": "Semestre (1 o 2). Nulo: la fila no es de un semestre en particular.",
        "periodo": "Periodo tal como lo escribe la fuente cuando no es un año, mes o trimestre simple.",
        "departamento": "Departamento de Bolivia.",
        "area_geografica": "Área geográfica: Urbana o Rural.",
        "provincia": "Provincia, con el nombre que usa la fuente.",
        "municipio": "Municipio o autonomía indígena, con el nombre que usa la fuente.",
        "ciudad": "Ciudad a la que se refieren los datos (figura en el título del cuadro).",
        "sexo": "Sexo: Hombres o Mujeres.",
        "medida": "Encabezado de columna del cuadro: qué mide el valor. Los niveles se separan con ' > '.",
        "unidad": "Unidad del valor de la fila.",
        "valor": f"Valor publicado{f' ({unidad[:1].lower() + unidad[1:]})' if unidad else ''}. Nulo si la fuente no da un número.",
        "dato_faltante": "Por qué no hay número (según el símbolo de la fuente). Nulo cuando hay valor.",
        "preliminar": "Verdadero si la fuente marca el dato como preliminar y puede revisarlo.",
        "es_agregado": "Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»).",
        "oculta_en_fuente": "Verdadero si la fila existe en el archivo pero la web no la muestra; compruébela antes de sumarla.",
        "notas": "Identificadores de las notas al pie que se aplican a la fila, separados por comas.",
    }
    if concepto:
        base = {
            "concepto": "Categoría o concepto de la fila.",
        }.get(concepto, f"{concepto.replace('_', ' ').capitalize()} de la fila.")
        d[concepto] = base
        d[f"{concepto}_ruta"] = (
            f"Ruta completa de `{concepto}` con los grupos que la contienen, separados por ' > '. "
            "Identifica la categoría sin ambigüedad cuando el nombre se repite."
        )
        d["nivel"] = "Nivel de profundidad en la jerarquía (1 = más general)."
    return d


def reglas(tabla, campos, filas, unidades, concepto):
    r = []
    nombres = [c["name"] for c in campos]
    dimensiones = [c for c in nombres if c not in ("valor", "dato_faltante", "preliminar", "es_agregado", "notas", "nivel", "oculta_en_fuente")]
    r.append(
        "Cada fila es un valor del cuadro, identificado por: " + ", ".join(f"`{c}`" for c in dimensiones) + ". "
        "Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos."
    )
    ruta = f"{concepto}_ruta"
    if ruta in nombres:
        r.append(f"Use `{ruta}` para filtrar sin ambigüedad cuando `{concepto}` se repite en distintos grupos.")
    relativa = (unidades and not sumable(unidades)) or getattr(tabla, "no_sumable", None)
    if "es_agregado" in nombres and not relativa:
        r.append("Para sumar, filtre `es_agregado = false`.")
    if relativa:
        r.append("La unidad es relativa (porcentaje, índice, tasa, precio o promedio): no sume los valores entre filas.")
    if "unidad" in nombres:
        r.append("El cuadro mezcla unidades: filtre por `unidad` antes de comparar o sumar.")
    if f"{concepto}_ruta" in nombres:
        # Subtítulos sin fila propia en el primer nivel: cada uno desglosa el mismo conjunto.
        propias = {f.get(f"{concepto}_ruta") for f in filas}
        grupos = {p.split(SEP)[0] for p in propias if p and SEP in p} - propias
        sumas = collections.defaultdict(float)
        for f in filas:
            p = f.get(f"{concepto}_ruta")
            if p and p.split(SEP)[0] in grupos and not f.get("es_agregado") and f["valor"] is not None:
                llave = tuple(f.get(c) for c in dimensiones if c not in (concepto, ruta))
                sumas[(llave, p.split(SEP)[0])] += f["valor"]
        por_llave = collections.defaultdict(list)
        for (llave, _), s in sumas.items():
            por_llave[llave].append(s)
        comparables = [s for s in por_llave.values() if len(s) >= 3 and max(s) > 0]
        # La mayoría de los grupos reparte un total parecido.
        repiten = comparables and sum(
            sum(abs(x - sorted(s)[len(s) // 2]) <= 0.05 * abs(sorted(s)[len(s) // 2]) for x in s) >= 0.6 * len(s)
            for s in comparables
        ) >= 0.6 * len(comparables)
        if len(grupos) >= 3 and repiten:
            r.append(
                f"El primer nivel de `{ruta}` son grupos sin cifra propia ({', '.join(f'«{g}»' for g in sorted(grupos)[:4])}"
                f"{'…' if len(grupos) > 4 else ''}). Reparten un mismo total de formas distintas: sume dentro de un solo "
                "grupo."
            )
    if "departamento" in nombres:
        v = tabla.verificacion
        nulos = any(f.get("departamento") is None for f in filas)
        sin_agregar = any(f.get("departamento") is None and not f.get("es_agregado") for f in filas)
        if v["totales_departamentales_retirados"] and not nulos:
            r.append(
                "Las filas de total de la fuente que coinciden con la suma de los departamentos se retiraron: obtenga "
                "el total sumando."
            )
        elif nulos and sin_agregar:
            r.append(
                "`departamento` nulo: con `es_agregado = true` es un total o promedio; con `es_agregado = false` es una "
                "partida sin departamento asignado, que forma parte de las sumas."
            )
        elif nulos:
            r.append(
                "Las filas con `departamento` nulo son del ámbito nacional (total o promedio publicado por la fuente); "
                "no las sume con las de los departamentos."
            )
    if "municipio" in nombres and tabla.verificacion["totales_departamentales_retirados"]:
        if not any(f.get("municipio") is None and f.get("departamento") for f in filas):
            r.append("No hay filas de total departamental: se obtienen sumando los municipios.")
        else:
            r.append(
                "Algunos departamentos tienen fila de total (`municipio` nulo, `es_agregado = true`) porque la fuente "
                "no coincide con la suma de sus municipios; los demás se obtienen sumando."
            )
    for d in ("area_geografica", "sexo"):
        if d in nombres and any(f.get(d) is None for f in filas):
            if any(f.get(d) is None and not f.get("es_agregado") for f in filas):
                r.append(f"`{d}` nulo: la fila no se desglosa por esa dimensión; es total solo si `es_agregado = true`.")
            else:
                r.append(f"Una fila con `{d}` nulo no distingue esa dimensión: es el total o el promedio de sus categorías.")
    for d, nombre in (("mes", "mes"), ("trimestre", "trimestre")):
        if d in nombres and any(f.get(d) is None for f in filas):
            r.append(f"Una fila con `{d}` nulo es el valor del año (total, promedio o cierre, según el cuadro).")
    return r


UMBRAL_FUENTE = 0.75


def sumable(unidades):
    """Falso solo si todas las unidades del cuadro son relativas."""
    return not unidades or not all(clase_de_unidad([u]) == "relativa" for u in unidades)


def ruta_relativa(ruta):
    """Un grupo de índices, tasas o porcentajes no se suma aunque el cuadro tenga también cantidades."""
    return bool(_RELATIVA.search(ruta))


def jerarquia_por_revisar(tabla, unidades):
    if not sumable(unidades) or getattr(tabla, "no_sumable", None):
        return []
    revisada = getattr(tabla, "jerarquia_revisada", {})
    return [k for k, p in tabla.verificacion["sumas_de_detalle"].items()
            if p < UMBRAL_FUENTE and not ruta_relativa(k) and k not in revisada]


def advertencias(tabla, ajustes, unidades):
    v = tabla.verificacion
    r = list(ajustes.get("advertencias", []))
    restan = sorted({
        parte for f in tabla.filas for c, parte in f.items()
        if isinstance(parte, str) and c == v["nombre_concepto"] and RESTA.match(parte) and (f["valor"] or 0) > 0
    })  # fmt: skip
    if restan:
        r.append(
            "Se publican con signo positivo pero se restan: " + "; ".join(f"«{t}»" for t in restan[:8])
            + ". Al sumar el detalle, cambie su signo."
        )
    if getattr(tabla, "no_sumable", None):
        r.append(tabla.no_sumable)
    r.extend(dict.fromkeys(getattr(tabla, "jerarquia_revisada", {}).values()))
    if sumable(unidades) and not getattr(tabla, "no_sumable", None):
        # Pocas excepciones: la fuente no cuadra en esos periodos.
        for ruta, periodos in v["periodos_que_no_cuadran"].items():
            revisada = ruta in getattr(tabla, "jerarquia_revisada", {})
            if v["sumas_de_detalle"][ruta] >= UMBRAL_FUENTE and len(r) < 8 and not ruta_relativa(ruta) and not revisada:
                r.append(
                    f"En «{ruta}» el valor publicado difiere de la suma de su detalle en: {', '.join(periodos[:10])}"
                    f"{'…' if len(periodos) > 10 else ''}."
                )
        pendientes = jerarquia_por_revisar(tabla, unidades)
        if pendientes:
            r.append(
                "Jerarquía pendiente de revisión: bajo " + "; ".join(f"«{k}»" for k in pendientes[:8])
                + (f" y {len(pendientes) - 8} más" if len(pendientes) > 8 else "")
                + " el detalle no suma el valor de la categoría. Puede estar mal anidado o ser un detalle parcial: compruebe "
                "con la fuente antes de sumar ese grupo."
            )
    if v["claves_duplicadas"]:
        r.append(
            f"{v['claves_duplicadas']} filas comparten todas sus dimensiones con otra fila y tienen otro valor: el cuadro "
            "tiene etiquetas repetidas que no se pudieron distinguir. Revise la fuente antes de usar esas filas."
        )
    if v["valores_sin_encabezado"]:
        r.append(f"{v['valores_sin_encabezado']} números de la hoja no tienen encabezado de columna y no se incluyen.")
    if v["totales_departamentales_que_no_suman"] and v["totales_departamentales_retirados"]:
        r.append(
            "Algunos totales nacionales no coinciden con la suma de los departamentos; esos se conservan como filas "
            "con `departamento` nulo."
        )
    return r


def consultas(ruta_datos, relativa, campos, unidades, concepto):
    """Consultas de ejemplo. Solo se publican si dan una fila por periodo o por elemento."""
    nombres = [c["name"] for c in campos]
    con = duckdb.connect()
    t = f"'{ruta_datos}'"

    def lit(v):
        if isinstance(v, bool):
            return "true" if v else "false"
        return "'" + str(v).replace("'", "''") + "'" if isinstance(v, str) else str(v)

    def condicion(c, v):
        return f"{c} is null" if v is None else f"{c} = {lit(v)}"

    tiempo = [d for d in ("anio", "semestre", "trimestre", "mes", "periodo") if d in nombres]
    clave = f"{concepto}_ruta" if f"{concepto}_ruta" in nombres else concepto
    fijas = [
        c for c in nombres
        if c not in (*tiempo, "valor", "dato_faltante", "preliminar", "notas", "nivel")
        and not (c == concepto and clave != concepto)
    ]
    r = []

    def agregar(titulo, sql, unicas):
        resultado = con.execute(sql.replace(f"'{relativa}'", t))
        columnas = [x[0] for x in resultado.description]
        filas = resultado.fetchall()
        llave = [columnas.index(c) for c in unicas if c in columnas]
        if filas and len({tuple(f[i] for i in llave) for f in filas}) == len(filas):
            r.append({"titulo": titulo, "sql": sql})
            return True
        return False

    # La serie con más periodos; entre ellas, la más general.
    orden = ["count(distinct (" + ", ".join(tiempo) + ")) desc"] if tiempo else []
    if "es_agregado" in nombres:
        orden.append("es_agregado desc")
    if "nivel" in nombres:
        orden.append("min(nivel) nulls first")
    orden += [f"{c} nulls first" for c in fijas]
    ref = {}
    if fijas:
        sub = [d for d in ("mes", "trimestre", "semestre") if d in nombres]
        grupo = fijas + [f"{d} is null" for d in sub]
        cursor = con.execute(
            f"select {', '.join(grupo)} from {t} where valor is not null group by {', '.join(grupo)} "
            f"order by {', '.join(orden[:1] + [f'{d} is null desc' for d in sub] + orden[1:])} limit 1"
        )
        fila = cursor.fetchone()
        if fila:
            ref = dict(zip(fijas, fila[: len(fijas)]))
            ref_nulos = dict(zip(sub, fila[len(fijas) :]))
    filtros = [condicion(c, ref[c]) for c in fijas] if ref else []

    def _titulo_serie():
        partes = []
        for c in (clave, "medida", "departamento", "municipio", "ciudad", "sexo", "area_geografica", "seccion"):
            if c and ref.get(c) is not None:
                val = str(ref[c])
                if SEP in val:
                    val = val.split(SEP)[-1]
                if len(val) > 65:
                    val = val[:62].rsplit(" ", 1)[0] + "…"
                if val not in partes:
                    partes.append(val)
                if len(partes) == 2:
                    break
        if partes:
            return f"Serie de «{partes[0]}»" + (f" ({partes[1]})" if len(partes) > 1 else "")
        if "departamento" in nombres and ref.get("departamento") is None:
            return "Serie del total nacional"
        return "Serie temporal"

    def _etiqueta_periodo(ultimo):
        if not ultimo:
            return "el periodo disponible"
        partes = [str(v) if d == "anio" else f"{d} {v}" for d, v in zip(tiempo, ultimo) if v is not None]
        return ", ".join(partes) if partes else "el periodo disponible"

    # 1. Serie temporal de un ejemplo concreto.
    if tiempo:
        extra = [f"{d} is {'' if nulo else 'not '}null" for d, nulo in (ref_nulos.items() if ref else [])]
        todos = filtros + extra
        donde = "\nwhere " + "\n  and ".join(todos) if todos else ""
        cols = ", ".join([*tiempo, "valor"] + (["preliminar"] if "preliminar" in nombres else []))
        agregar(
            _titulo_serie(),
            f"select {cols}\nfrom '{relativa}'{donde}\norder by {', '.join(tiempo)};",
            tiempo,
        )
    # 2. Comparar categorías en el último periodo.
    compara = next((c for c in ("municipio", "departamento", clave, "medida") if c and c in nombres), None)
    if compara == "municipio" and "departamento" in nombres:
        compara = "departamento"
    if compara and ref:
        libres = {compara}
        if compara == clave:
            libres |= {concepto, "es_agregado"}
        if compara == "departamento":
            libres |= {"es_agregado"}
        base = [condicion(c, ref[c]) for c in fijas if c not in libres and not (
            compara == "departamento" and c in ("provincia", "municipio"))]
        if compara == "departamento":
            base += [f"{c} is null" for c in ("provincia", "municipio") if c in nombres]
        if compara == clave and "es_agregado" in nombres:
            base.append("not es_agregado")
        base.append(f"{compara} is not null")
        donde = " and ".join(base)
        ultimo = None
        if tiempo:
            ultimo = con.execute(
                f"select {', '.join(tiempo)} from {t} where {donde} and valor is not null "
                f"order by {', '.join(f'{d} desc nulls last' for d in tiempo)} limit 1"
            ).fetchone()
        periodo = [condicion(d, v) for d, v in zip(tiempo, ultimo)] if ultimo else []
        publicada = agregar(
            f"Comparar por `{compara}` en {_etiqueta_periodo(ultimo)}",
            f"select {compara}, valor\nfrom '{relativa}'\nwhere " + "\n  and ".join(base + periodo)
            + "\norder by valor desc;",
            [compara],
        )
        # Sin filas departamentales: el total se obtiene sumando los municipios.
        if not publicada and compara == "departamento" and "municipio" in nombres and sumable(unidades):
            base = [condicion(c, ref[c]) for c in fijas if c not in ("departamento", "provincia", "municipio", "es_agregado")]
            base.append("municipio is not null")
            ultimo = con.execute(
                f"select {', '.join(tiempo)} from {t} where {' and '.join(base)} "
                f"order by {', '.join(f'{d} desc nulls last' for d in tiempo)} limit 1"
            ).fetchone() if tiempo else None
            periodo = [condicion(d, v) for d, v in zip(tiempo, ultimo)] if ultimo else []
            agregar(
                f"Total por departamento en {_etiqueta_periodo(ultimo)} (suma de municipios)",
                f"select departamento, sum(valor) as valor\nfrom '{relativa}'\nwhere " + "\n  and ".join(base + periodo)
                + "\ngroup by departamento\norder by valor desc;",
                ["departamento"],
            )
    # 3. Listar categorías disponibles.
    if clave:
        extra = ", nivel" if "nivel" in nombres else ""
        agregar(f"Listar valores de `{clave}`", f"select distinct {clave}{extra}\nfrom '{relativa}'\norder by 1;", [clave, "nivel"])
    return r


def generar(codigo):
    aj = ajustes_de(codigo)
    fila = catalogo()[codigo]
    descarga = manifiesto()[codigo]
    tabla = construir(codigo)
    carpeta = RAIZ / fila["paquete"]
    carpeta.mkdir(parents=True, exist_ok=True)
    m = modelo.cargar(codigo)
    if m:
        return tabla, _paquete_contable(codigo, m, aj, fila, descarga, tabla, carpeta)
    ruta_datos = carpeta / "datos.parquet"
    tipos = escribir_parquet(tabla, ruta_datos)

    filas, columnas = tabla.filas, tabla.columnas
    v = tabla.verificacion
    tabla.no_sumable = aj.get("no_sumable")
    tabla.jerarquia_revisada = aj.get("jerarquia_revisada", {})
    concepto = v["nombre_concepto"]
    for viejo, nuevo in aj.get("renombrar", {}).items():
        concepto = nuevo if concepto == viejo else concepto
    unidades = list(dict.fromkeys(unidad_legible(u) for u in tabla.unidades))
    if "unidad" in columnas:
        unidades = [unidad_legible(u) for u in _valores(filas, "unidad")]
    unidades = [u for u in unidades if u]
    if not unidades and re.match(r"\s*n[uú]mero\b", fila["titulo"], re.I):
        unidades = ["Número (según el título)"]
    desc = descripciones(tabla, concepto, unidades, v["series"])
    desc.update(aj.get("descripciones", {}))

    campos = []
    for c in columnas:
        campo = {"name": c, "type": tipos[c], "description": desc.get(c, c)}
        distintos = _valores(filas, c)
        if tipos[c] == "string" and c != "notas" and 0 < len(distintos) <= 400:
            campo["categories"] = distintos
        campos.append(campo)

    titulo = aj.get("titulo") or fila["titulo"]
    periodo = periodo_de(filas)
    territorio = territorio_de(columnas, filas, titulo)
    titulo = titulo_legible(titulo)
    partes_desc = []
    if periodo:
        frec = periodo["frecuencia"]
        datos_txt = "Datos anuales" if frec == "anual" else f"Datos {frec}es" if frec in ("mensual", "trimestral", "semestral") else f"Datos ({frec})"
        partes_desc.append(f"{datos_txt} de {periodo['inicio']} a {periodo['fin']}" if periodo["fin"] != periodo["inicio"] else f"Datos de {periodo['inicio']}")
    if unidades and len(unidades) <= 3:
        partes_desc.append("en " + "; ".join(u[:1].lower() + u[1:] for u in unidades).removeprefix("en ").replace("en en ", "en "))
    desgloses = [c for c in ("departamento", "provincia", "municipio", "area_geografica", "sexo", concepto, "medida") if c in columnas]
    descripcion = (", ".join(partes_desc) + ".") if partes_desc else _frase(titulo)
    if desgloses:
        descripcion += " Desagregado por " + ", ".join(f"`{c}`" for c in dict.fromkeys(desgloses)) + "."

    usadas = {i for f in filas if f.get("notas") for i in f["notas"].split(",")}
    notas = [
        {"id": n["id"], "texto": n["texto"], "marca_filas": n["id"] in usadas}
        for n in tabla.notas
    ]

    paquete = {
        "$schema": "https://datapackage.org/profiles/2.0/datapackage.json",
        "name": carpeta.name,
        "title": titulo,
        "description": descripcion,
        "keywords": [fila["area"], fila["subarea"], slug(fila["actividad"])],
        "sources": [{"title": "UDAPE, Dossier de Estadísticas Sociales y Económicas", "path": fila["url"]}],
        "x-cuadro": {
            "codigo": codigo,
            "area": fila["area"],
            "subarea": fila["subarea"],
            "actividad": fila["actividad"],
            "titulo_fuente": fila["titulo"],
            "detalle_fuente": fila["detalle"],
            "actualizado_en_fuente": fila["actualizado"],
            "descargado": descarga["descargado"],
            "sha256_htm": descarga["sha256"],
        },
        "x-periodo": periodo,
        "x-territorio": territorio,
        "x-unidades": unidades,
        "x-encabezado-unico": v["medida_unica"],
        "x-filas": len(filas),
        "x-reglas": [],
        "x-consultas": [],
        "x-fuentes-citadas": tabla.fuentes,
        "x-notas": notas,
        "x-notas-generales": tabla.generales,
        "x-advertencias": advertencias(tabla, aj, unidades),
        "x-jerarquia-por-revisar": jerarquia_por_revisar(tabla, unidades),
        "resources": [
            {
                "name": "datos",
                "path": "datos.parquet",
                "format": "parquet",
                "mediatype": "application/vnd.apache.parquet",
                "bytes": ruta_datos.stat().st_size,
                "hash": "sha256:" + hashlib.sha256(ruta_datos.read_bytes()).hexdigest(),
                "schema": {"fields": campos},
            }
        ],
    }
    relativa = f"{fila['paquete']}/datos.parquet"
    paquete["x-reglas"] = reglas(tabla, campos, filas, unidades, concepto)
    paquete["x-consultas"] = consultas(ruta_datos, relativa, campos, unidades, concepto)
    paquete = {k: v for k, v in paquete.items() if v not in (None, [], {})}

    (carpeta / "datapackage.json").write_text(
        json.dumps(paquete, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    (carpeta / "readme.md").write_text(
        readme(json.loads((carpeta / "datapackage.json").read_text(encoding="utf-8"))), encoding="utf-8"
    )
    return tabla, paquete


def _cabecera(codigo, aj, fila, descarga, tabla, carpeta):
    unidades = [u for u in dict.fromkeys(unidad_legible(x) for x in tabla.unidades) if u]
    titulo = titulo_legible(aj.get("titulo") or fila["titulo"])
    return {
        "$schema": "https://datapackage.org/profiles/2.0/datapackage.json",
        "name": carpeta.name,
        "title": titulo,
        "keywords": [fila["area"], fila["subarea"], slug(fila["actividad"])],
        "sources": [{"title": "UDAPE, Dossier de Estadísticas Sociales y Económicas", "path": fila["url"]}],
        "x-cuadro": {
            "codigo": codigo,
            "area": fila["area"],
            "subarea": fila["subarea"],
            "actividad": fila["actividad"],
            "titulo_fuente": fila["titulo"],
            "detalle_fuente": fila["detalle"],
            "actualizado_en_fuente": fila["actualizado"],
            "descargado": descarga["descargado"],
            "sha256_htm": descarga["sha256"],
        },
        "x-territorio": "nacional",
        "x-unidades": unidades,
        "x-fuentes-citadas": tabla.fuentes,
        "x-notas-generales": tabla.generales,
    }


def _paquete_contable(codigo, m, aj, fila, descarga, tabla, carpeta):
    for viejo in ("datos.parquet",):
        (carpeta / viejo).unlink(missing_ok=True)
    cabecera = _cabecera(codigo, aj, fila, descarga, tabla, carpeta)
    p = modelo.generar_paquete(codigo, m, carpeta, cabecera)
    n = len(p["resources"])
    unidad = "; ".join(p.get("x-unidades", []))
    unidad = f", en {unidad[:1].lower() + unidad[1:]}".replace(", en en ", ", en ") if unidad else ""
    periodo = p["x-periodo"]
    tablas_txt = ["una tabla", "dos tablas", "tres tablas", "cuatro tablas", "cinco tablas", "seis tablas"][n - 1] if n <= 6 else f"{n} tablas"
    p["description"] = (f"Datos de {periodo['inicio']} a {periodo['fin']}{unidad}. "
                        f"Cuadro contable en {tablas_txt}, con partidas y relaciones comprobadas con los valores publicados.")
    orden = ["$schema", "name", "title", "description"]
    p = {**{k: p[k] for k in orden}, **{k: v for k, v in p.items() if k not in orden}}
    (carpeta / "datapackage.json").write_text(json.dumps(p, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (carpeta / "readme.md").write_text(
        readme(json.loads((carpeta / "datapackage.json").read_text(encoding="utf-8"))), encoding="utf-8"
    )
    return p


def _frase(t):
    t = limpiar(t).rstrip(".")
    return t + "."


if __name__ == "__main__":
    for codigo in sys.argv[1:]:
        _, p = generar(codigo)
        print(catalogo()[codigo]["paquete"], p["x-filas"], "filas")
