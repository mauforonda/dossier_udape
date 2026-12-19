"""Verticaliza un cuadro: una fila por valor, con sus dimensiones en columnas.

Uso para revisar un cuadro: python codigo/extraer.py c01010101 [--filas 30]
"""

import argparse
import collections
import re
from dataclasses import dataclass, field, replace

from ajustes import ajustes_de
from bloques import dividir, es_rotulo_ancho, es_valor, textos, visibles
from comun import HTM, limpiar, slug
from rejilla import leer
from valores import categoria, es_total, faltante, numero, quitar_marcas, separador_decimal, tiempo

TIEMPO = ["anio", "mes", "trimestre", "semestre", "periodo"]
TERRITORIO = ["departamento"]
TIPIFICADAS = TIEMPO + TERRITORIO + ["area_geografica", "sexo"]


@dataclass
class Registro:
    dims: dict
    filas: list  # ruta de rótulos de fila (conceptos)
    columnas: list  # ruta de encabezados de columna (medidas)
    valor: float | None
    faltante: str | None
    es_pct: bool
    marcas: set
    unidad: str
    seccion: str
    total: bool
    nacional: bool
    origen: tuple  # (bloque, fila, columna) en la rejilla
    # columna de cada rótulo de fila (-1: rótulo ancho; MUNICIPIO: municipio con nombre de departamento)
    cols: list = field(default_factory=list)
    oculta: bool = False  # la fila existe en el HTML pero la web no la muestra
    propio: bool = False  # el último rótulo de fila es de esta fila y no de un grupo que la contiene
    negrita: bool = False
    sangria: float = 0


@dataclass
class Extraccion:
    registros: list
    notas: list
    titulos: list
    avisos: list = field(default_factory=list)
    numeros_sin_usar: int = 0
    numeros_usados: int = 0
    rotulos: dict = field(default_factory=dict)  # texto de encabezado de las columnas de rótulos
    decimal: str = ","
    rutas_previas: dict = field(default_factory=dict)  # encabezados del bloque anterior
    estados: dict = field(default_factory=dict)  # bloque -> estado contable que lo rotula
    al_pie: bool = False  # municipios cuyo departamento sale del total que cierra cada grupo


# --- título y unidad -----------------------------------------------------------

_PARENTESIS = re.compile(r"\(((?:[^()]|\([^()]*\))*)\)")
_UNIDAD = re.compile(
    r"^(?:en\b|base\b|volumen\b|bolivianos|porcentaje|[ií]ndice|valores|número|n[uú]mero|miles|millones|promedios?\b|"
    r"toneladas|kilos|d[oó]lares|por cada|tasa|variaci|estructura|a precios|año base|expresado|\$us|bs\b|%)",
    re.I,
)


def analizar_titulo(lineas):
    """Separa el título de un bloque en nombre, unidad y periodo."""
    texto = limpiar(" ".join(lineas))
    grupos = [limpiar(g) for g in _PARENTESIS.findall(texto)]
    unidades = [g for g in grupos if _UNIDAD.match(g)]
    anios = []
    for g in grupos:
        if m := re.fullmatch(r"(?:censo|cnpv|cpv)\D{0,30}?((?:19|20)\d\d)\s*(?:\(p\))?", g, re.I):
            anios = [m[1]]
        elif not _UNIDAD.match(g) and re.fullmatch(r"[\s\d\-–—aypPe().]*(?:19|20)\d\d[\s\d\-–—aypPe().]*", g):
            anios = re.findall(r"(?:19|20)\d\d", g)
    nombre = limpiar(_PARENTESIS.sub(" ", texto))
    final = re.search(r"[:,]?\s*((?:19|20)\d\d)\s*(?:[-–—]\s*((?:19|20)\d\d))?\s*$", nombre)
    if final:
        nombre = nombre[: final.start()]
        anios = anios or [a for a in final.groups() if a]
    return limpiar(nombre), "; ".join(dict.fromkeys(unidades)), anios


# --- encabezados -----------------------------------------------------------------


def repartir_rotulos_centrados(encabezado):
    """Un rótulo escrito en medio de un grupo de columnas ("1998" sobre Capital, Interés, Total)
    se extiende a todo el grupo. Los grupos se reconocen porque otra fila repite su secuencia.
    """
    if len(encabezado) < 2:
        return encabezado
    for n, fila in enumerate(encabezado):
        celdas = [(j, c) for j, c in textos(fila) if c.texto]
        cols = [j for j, _ in celdas]
        if len(celdas) < 4:
            continue
        t = [c.texto for _, c in celdas]
        anios = [tiempo(x).get("anio") if tiempo(x) else None for x in t]
        if all(anios):
            cortes = [0] + [i for i in range(1, len(t)) if anios[i] <= anios[i - 1]]
        else:
            k = next((k for k in range(2, len(t) // 2 + 1) if t[k] == t[0] and t[k + 1 : k + 2] == t[1:2]), None)
            if not k:
                continue
            cortes = list(range(0, len(t), k))
        if len(cortes) < 2:
            continue
        grupos = [(cols[a], cols[b - 1]) for a, b in zip(cortes, cortes[1:] + [len(t)])]
        nuevo = list(encabezado)
        for m, otra in enumerate(encabezado):
            if m == n:
                continue
            arriba = [(j, c) for j, c in textos(otra) if c.texto and j >= cols[0]]
            if len(arriba) != len(grupos) or any(c.ancho > 1 for _, c in arriba):
                continue
            if all(a <= j <= b for (j, _), (a, b) in zip(arriba, grupos)):
                fila_nueva = {j: c for j, c in otra.items() if j < cols[0]}
                for (_, c), (a, b) in zip(arriba, grupos):
                    fila_nueva[a] = replace(c, col=a, ancho=b - a + 1)
                nuevo[m] = fila_nueva
        encabezado = nuevo
    return encabezado


def rutas_de_columna(encabezado):
    """Para cada columna, la lista de rótulos del encabezado de arriba hacia abajo."""
    encabezado = repartir_rotulos_centrados(encabezado)
    cubre = collections.defaultdict(list)
    activas = []  # celdas combinadas hacia abajo
    for n, fila in enumerate(encabezado):
        for j, c in textos(fila):
            if not c.texto:
                continue
            for k in range(j, j + c.ancho):
                cubre[k].append((n, c))
    grupos = _grupos_repetidos(encabezado)
    rutas = {}
    for k, celdas in cubre.items():
        ruta = []
        previa = None
        for _, c in celdas:
            partes = c.texto
            marcas = list(c.sup)
            if (
                previa is not None
                and (previa.col, previa.ancho) == (c.col, c.ancho)
                and not tiempo(previa.texto)
                and not tiempo(c.texto)
                and not categoria(previa.texto)
                and not categoria(c.texto)
                and not es_total(c.texto)
            ):
                # Rótulo partido en dos filas de la hoja.
                t, m = ruta[-1]
                union = t[:-1] + partes if t.endswith("-") else f"{t} {partes}"
                ruta[-1] = (union, m + marcas)
            elif not ruta or ruta[-1][0] != partes:
                ruta.append((partes, marcas))
            previa = c
        if k in grupos:
            ruta.insert(0, (f"Grupo de columnas {grupos[k]}", []))
        rutas[k] = ruta
    iguales = collections.defaultdict(set)
    for k, ruta in rutas.items():
        iguales[tuple(quitar_marcas(t)[0] for t, _ in ruta)].add(tuple(t for t, _ in ruta))
    for k, ruta in rutas.items():
        if len(iguales[tuple(quitar_marcas(t)[0] for t, _ in ruta)]) > 1 and ruta and not tiempo(ruta[-1][0]):
            t, m = ruta[-1]
            limpio, marcas = quitar_marcas(t)
            if marcas:
                ruta[-1] = (f"{limpio} [nota {', '.join(marcas)}]", m + marcas)
    # "Hombres (En número)": la unidad se separa del rótulo.
    for k, ruta in rutas.items():
        for i, (t, m) in reversed(list(enumerate(ruta))):
            if x := re.fullmatch(r"(.+?)\s*(\(\s*en\s+(?:n[uú]mero|porcentaje)\s*\))", t, re.I):
                ruta[i : i + 1] = [(x[1], m), (x[2], [])]
    columnas_de = collections.defaultdict(set)
    for k, ruta in rutas.items():
        columnas_de[tuple(quitar_marcas(t)[0] for t, _ in ruta)].add(tuple(t for t, _ in ruta))
    for k, ruta in rutas.items():
        if ruta and tiempo(ruta[-1][0]) and len(columnas_de[tuple(quitar_marcas(t)[0] for t, _ in ruta)]) > 1:
            marcas = quitar_marcas(ruta[-1][0])[1]
            if marcas and all(x.isdigit() for x in marcas):
                ruta.append((f"columna con nota {', '.join(marcas)}", marcas))
    return rutas


def _grupos_repetidos(encabezado):
    """Columnas cuyos años vuelven a empezar sin un rótulo que distinga los grupos.

    Devuelve {columna: número de grupo}, o vacío si los años no se repiten.
    """
    for n, fila in enumerate(encabezado):
        anios = [(j, c, tiempo(c.texto)["anio"]) for j, c in textos(fila) if tiempo(c.texto) and "anio" in tiempo(c.texto)]
        if len(anios) < 4:
            continue
        grupo, previo, r, vistos, repetidos = 1, None, {}, set(), 0
        for j, c, anio in anios:
            if previo is not None and anio < previo:
                grupo += 1
            previo = anio
            for k in range(j, j + c.ancho):
                r[k] = grupo
        if grupo == 1:
            continue
        # Con un rótulo propio encima, los grupos ya se distinguen.
        arriba = {
            k: c.texto
            for f in encabezado[:n]
            for j, c in textos(f)
            if c.ancho > 1
            for k in range(j, j + c.ancho)
        }
        rotulos = {(g, arriba.get(k)) for k, g in r.items()}
        if len({t for _, t in rotulos}) >= grupo and all(t for _, t in rotulos):
            continue
        return r
    return {}


# --- rótulos de fila ---------------------------------------------------------------


MUNICIPIO = -3
# Rótulos que solo titulan la columna: no agrupan filas.
TITULO_DE_COLUMNA = re.compile(
    r"^(?:detalle|conceptos?|descripci[oó]n|departamentos?|municipios?|provincias?|productos?|minerale?s?|"
    r"pa[ií]s(?:es)?|partidas?|indicador(?:es)?|periodo|gesti[oó]n|(?:ramas?|detalle|concepto|actividad(?:es)?|"
    r"sectores?)\s*/\s*a[ñn]os?)\s*:?$",
    re.I,
)
PREFIJO_DETALLE = re.compile(r"^(?:[a-z]\)|\.|-|•)\s*\S")


def _nivel(c):
    """Jerarquía de un rótulo: columna, negrita antes que normal, sangría."""
    negrita = c.negrita and not PREFIJO_DETALLE.match(c.texto)
    sangria = c.sangria
    if c.texto.startswith((". ", "- ")):
        sangria += 12
    return (c.col, 0 if negrita else 1, sangria)


def _no_contiene(a, b, tolerancia):
    """El rótulo de nivel a no puede contener al de nivel b. Sangrías casi iguales son el mismo nivel."""
    return a[:2] > b[:2] or (a[:2] == b[:2] and a[2] >= b[2] - tolerancia)


def _es_banda(c, v):
    """Rótulo que cruza las columnas de valores y encabeza una parte del cuadro."""
    return c.col < v and c.col + c.ancho > v + 1


def totales_al_pie(cuerpo, v):
    """Listas de municipios sin rótulo de departamento, cerradas por "TOTAL MUNICIPIOS X".

    Devuelve {índice de fila del cuerpo: departamento}.
    """
    marcas = []
    for n, f in enumerate(cuerpo):
        t = [c for j, c in textos(f) if j < v and c.texto]
        if t:
            m = re.fullmatch(r"total\s+(?:gobiernos\s+)?municipi(?:os|o|ales)\s+(?:de\s+|del\s+)?(.+)", t[0].texto, re.I)
            if m and (c := categoria(m[1])) and c[0] == "departamento":
                marcas.append((n, c[1]))
    if len(marcas) < 3:
        return {}
    r, inicio = {}, 0
    for n, departamento in marcas:
        # Las filas de detalle que siguen al total pertenecen al mismo departamento.
        fin = n + 1
        while fin < len(cuerpo):
            t = [c for j, c in textos(cuerpo[fin]) if j < v and c.texto]
            if t and not PREFIJO_DETALLE.match(t[0].texto):
                break
            fin += 1
        for k in range(inicio, fin):
            r[k] = departamento
        inicio = fin
    return r


_CONTINUA = re.compile(r"(?:,|\s(?:y|de|del|la|las|los|en|e|con|por|para|a)|[-/])$", re.I)


def extraer(codigo, tolerancia=3):
    aj = ajustes_de(codigo)
    tablas, _ = leer(HTM / f"{codigo}.htm")
    filas = visibles([f for t in tablas for f in [t]])
    filas = [f for i, f in enumerate(filas) if i not in aj.get("omitir_filas", [])]
    if aj.get("columnas_omitidas"):
        filas = [{j: c for j, c in f.items() if j not in aj["columnas_omitidas"]} for f in filas]
    for patron, puntos in aj.get("sangrias", {}).items():
        for f in filas:
            for c in f.values():
                if re.search(patron, c.texto):
                    c.sangria = puntos
    decimal = aj.get("decimal") or separador_decimal(
        c.texto for f in filas for c in f.values() if c.texto
    )
    bloques, notas, avisos = dividir(filas, aj.get("primera_columna_valores"))
    ex = Extraccion([], notas, [], avisos, decimal=decimal)

    nombres = []
    for nb, b in enumerate(bloques):
        nombre, unidad, anios = analizar_titulo(b.titulo)
        if not nombre and nombres:
            nombre = nombres[-1]
        if not unidad and nb:
            if m := re.search(r"\sEN\s([A-ZÁÉÍÓÚ0-9$]{2,12})\b\s*(?:\(\W*\))?\s*$", nombre):
                unidad = f"En {m[1]}"
            else:
                # La unidad se declara una vez y vale para las partes siguientes.
                unidad = next((u for _, u, *_ in reversed(ex.titulos) if u and not u.endswith("MPC")), "")
        nombres.append(nombre)
        ex.titulos.append((nombre, unidad, anios, limpiar(" ".join(b.titulo))))
        _bloque(ex, nb, b, nombre, unidad, anios, decimal, aj, tolerancia)
    return ex


def unir_rotulos_partidos(cuerpo, v):
    """"GASTO DE CONSUMO DE LA" con valores, completado en la fila siguiente sin valores."""
    r = []
    for f in cuerpo:
        propios = [c for j, c in textos(f) if j < v and c.texto]
        solo = len(propios) == 1 and not any(j >= v for j, c in textos(f) if c.texto)
        if r and solo:
            previos = [c for j, c in textos(r[-1]) if j < v and c.texto]
            con_valor = any(j >= v and es_valor(c.texto) for j, c in textos(r[-1]))
            c = propios[0]
            if (
                con_valor
                and previos
                and previos[-1].col == c.col
                and abs(previos[-1].sangria - c.sangria) < 3
                and re.search(r"(?:\s(?:de|del|la|las|los|el|y|e)|,)$", previos[-1].texto, re.I)
                and not re.match(r"[-.•]|\d|[a-z]\)", c.texto)
            ):
                k = previos[-1].col
                r[-1] = {**r[-1], k: _copia(r[-1][k], f"{r[-1][k].texto} {c.texto}", [])}
                continue
        r.append(f)
    return r


def _bloque(ex, nb, b, nombre, unidad, anios, decimal, aj, tolerancia):
    v = b.v
    # Una columna que el encabezado nuevo no rotula conserva el rótulo anterior.
    rutas = {**ex.rutas_previas, **rutas_de_columna(b.encabezado)}
    ex.rutas_previas = rutas
    b.cuerpo = unir_rotulos_partidos(b.cuerpo, v)

    # Columnas de texto entre los rótulos (abreviaturas) que no aportan.
    omitidas = {k for k, r in rutas.items() if r and re.match(r"^abrev", r[-1][0], re.I)}
    for k in range(v):
        if k in rutas:
            ex.rotulos.setdefault(k, " ".join(t for t, _ in rutas[k]))
    estado = re.compile(r"estado de (?:situaci[oó]n patrimonial|ganancias y p[eé]rdidas)", re.I)
    rotulado = " ".join(t for t, _ in rutas.get(0, []))
    if m := estado.search(rotulado) or estado.search(" ".join(b.titulo)):
        ex.estados[nb] = m[0].strip().upper()

    # La columna de municipios se lee literal: "Tarija" o "Potosí" ahí son municipios.
    literales = {k for k, t in ex.rotulos.items() if re.match(r"municipio", t, re.I)}
    pila = []  # [(nivel, texto, marcas, es_seccion)]
    bandas, pendientes = [], []  # rótulos anchos vigentes y los aún sin aplicar
    anio_de_banda = None
    total_previo = detalle_previo = False
    area_vigente = None
    al_pie = totales_al_pie(b.cuerpo, v)
    ex.al_pie = ex.al_pie or bool(al_pie)
    heredadas = {}  # col -> (celda, filas restantes) por combinación vertical
    unidad_actual = unidad
    # Si los años aparecen como subtítulos pero falta el del primer grupo, es el inicial del título.
    filas_anio = [
        n
        for n, f in enumerate(b.cuerpo)
        if len(t := textos(f)) and t[0][0] == 0 and (x := tiempo(t[0][1].texto)) and "anio" in x
        and (len(anios) < 2 or x["anio"] == int(anios[0]) + 1)
    ]
    primer_anio = filas_anio[0] if filas_anio and len(anios) > 1 else -1
    for nf, fila in enumerate(b.cuerpo):
        celdas = textos(fila)
        valores = [(j, c) for j, c in celdas if j >= v and c.texto and j not in omitidas]
        datos = [(j, c) for j, c in valores if es_valor(c.texto)]
        if es_rotulo_ancho(fila):
            valores, datos = [], []
        # "(2016) (2020) (2025)" debajo de las cifras: el año de cada una.
        if valores and all(re.fullmatch(r"\(\s?(?:19|20)\d\d\s?(?:\(?p\)?)?\s?\)", c.texto) for _, c in valores):
            por_columna = {j: int(re.search(r"\d{4}", c.texto)[0]) for j, c in valores}
            previas = [r for r in ex.registros if r.origen[0] == nb and r.origen[1] == nf - 1]
            for r in previas:
                if r.origen[2] in por_columna:
                    r.dims["anio"] = por_columna[r.origen[2]]
                    r.dims.pop("periodo", None)
            continue
        # Filas de relleno con una misma letra bajo cada columna.
        if valores and len({c.texto for _, c in valores}) == 1 and re.fullmatch(r"[a-z]", valores[0][1].texto):
            if not any(j < v for j, c in celdas if c.texto):
                continue
        propios = [c for j, c in celdas if j < v and c.texto and j not in omitidas]

        # Una fila de datos puede ser de años (conteos): ya se clasificó como cuerpo.
        if not datos:
            if not propios and len(celdas) == 1 and (es_rotulo_ancho(fila) or celdas[0][0] >= v):
                c = celdas[0][1]
                # Una franja de año o de periodo («AÑOS: 2003-2004») reemplaza a la anterior.
                if tiempo(c.texto) and ("anio" in tiempo(c.texto) or "periodo" in tiempo(c.texto)):
                    anio_de_banda = (c.texto, list(c.sup))
                else:
                    pendientes.append((c.texto, list(c.sup), c.sangria))
                pila = []
                continue
            if not propios:
                continue
            # Un subtítulo en negrita tras un total abre un grupo hermano del que ese total cerró.
            if total_previo and len(propios) == 1 and propios[0].negrita and bandas and not pendientes:
                c = propios[0]
                if bandas and c.col == 0:
                    bandas = bandas[:-1] + [(c.texto, list(c.sup), c.sangria)]
                    pila, total_previo = [], False
                    continue
            linea = " ".join(c.texto for c in propios)
            # Título de la columna de rótulos escrito en su propia fila.
            if len(propios) == 1 and TITULO_DE_COLUMNA.match(linea):
                ex.rotulos.setdefault(propios[0].col, linea)
                continue
            # «(En millones de $us.) (1)»: la marca de nota no es parte de la unidad.
            sin_nota = re.sub(r"\)\s*\(\s*(?:\d{1,2}|[a-z]|\*+)\s*\)\s*$", ")", linea)
            if re.fullmatch(r"\(\s*(?:en|base|bs|miles|millones|porcentaje)\b[^()]*\)", sin_nota, re.I):
                unidad_actual = sin_nota.strip("() ")
                continue
            if re.fullmatch(r"\(\s*(?:en|base|bs|miles|millones|porcentaje)\b.*\)", linea, re.I):
                unidad_actual = linea.strip("() ")
                continue
            if len(propios) == 1:
                c = propios[0]
                t = tiempo(c.texto)
                if t and "anio" in t:
                    area_vigente = None
                if t and ("anio" in t or "periodo" in t) and c.col == 0:
                    anio_de_banda = (c.texto, list(c.sup))
                    pila = []
                    continue
                if _es_banda(c, v):
                    pendientes.append((c.texto, list(c.sup), c.sangria))
                    pila = []
                    continue
        # Rótulos de la fila: los propios más los heredados de celdas combinadas.
        partes = {c.col: c for c in propios}
        primera_propia = min(partes, default=v)
        for col, (c, hasta) in list(heredadas.items()):
            if nf > hasta:
                del heredadas[col]
            elif col < primera_propia:
                partes[col] = c
        for c in propios:
            if c.alto > 1:
                # La combinación cuenta filas de la hoja, incluidas las vacías.
                heredadas[c.col] = (c, _ultima_fila(b.cuerpo, nf, c))
        orden = [partes[k] for k in sorted(partes)]
        # En una columna "Departamento / Municipio", un nombre de departamento sin negrita
        # ni mayúsculas, bajo departamentos que sí las llevan, es la ciudad capital.
        mixta = any(
            re.search(r"departamento", t, re.I) and re.search(r"municipio", t, re.I) for t in ex.rotulos.values()
        )
        municipales = {
            c.texto
            for c in orden
            if mixta and not c.negrita and not c.texto.isupper() and (x := categoria(c.texto)) and x[0] == "departamento"
        }
        # Un rótulo sin cifras del mismo nivel que la fila siguiente no es su hermano: la engloba.
        if (
            len(orden) >= 1
            and pila
            and pila[-1][3]
            and orden[0].negrita
            # Tras un total, el grupo anterior ya terminó: el nuevo es su hermano.
            and not total_previo
            and orden[0].alto == 1
            and _nivel(orden[0]) == pila[-1][0]
            and not _CONTINUA.search(pila[-1][1])
            and not re.match(r"\d{1,2}\.\s", pila[-1][1])
            and not (datos and es_total(orden[0].texto))
        ):
            previo = pila.pop()
            pendientes.append((previo[1], previo[2], previo[0][2]))
        # "AÑO: 1999" en una fila con cifras: abre el año y es su fila de total.
        if datos and len(orden) == 1 and re.match(r"años?\s?:", orden[0].texto, re.I) and tiempo(orden[0].texto):
            anio_de_banda = (orden[0].texto, list(orden[0].sup))
            pila, orden, area_vigente = [], [], None

        if orden:
            primero = _nivel(orden[0])
            suelto = any(re.search(p, orden[0].texto) for p in aj.get("rotulos_raiz", []))
            if suelto:
                primero = (orden[0].col, -1, 0)
            continuacion = (
                pila
                and pila[-1][3]
                and pila[-1][0][0] == primero[0]
                and (
                    _CONTINUA.search(pila[-1][1])
                    # "8. TÍTULO LARGO" sin valores, completado en la línea siguiente.
                    or (
                        re.match(r"\d{1,2}\.\s", pila[-1][1])
                        and not re.match(r"\d|[-.•]", orden[0].texto)
                        and orden[0].texto.isupper()
                        and orden[0].sangria > pila[-1][0][2]
                    )
                )
                and orden[0].alto == 1
            )
            if continuacion:
                texto = pila[-1][1]
                union = texto[:-1] + orden[0].texto if texto.endswith("-") else f"{texto} {orden[0].texto}"
                previo = pila.pop()
                nivel_previo = previo[0]
                orden[0] = _copia(orden[0], union, previo[2])
                primero = nivel_previo
            while pila and _no_contiene(pila[-1][0], primero, tolerancia):
                # El total de una sección no la cierra; un segundo total seguido sí (es el general).
                if datos and es_total(orden[0].texto) and pila[-1][3]:
                    if categoria(pila[-1][1]) or orden[0].alto > 1 or not total_previo:
                        break
                pila.pop()
            nuevas = []
            for c in orden:
                t, marcas = quitar_marcas(c.texto)
                nuevas.append([_nivel(c), c.texto, list(c.sup), not datos])
            # Un rótulo suelto no cuelga de nada ni contiene a los siguientes.
            nuevas[0][0] = (orden[0].col, 2, 999) if suelto else primero
            pila.extend(nuevas)
        if not datos:
            continue
        # Filas de relleno: sin rótulo y solo con guiones o ceros.
        if not orden and all(faltante(c.texto) or c.texto.strip() in ("0", "0,0", "0.0") for _, c in datos):
            continue
        if pendientes:
            bandas = _reemplazar_bandas(bandas, pendientes)
            pendientes = []

        ruta = [(t, m, MUNICIPIO if t in municipales else n[0]) for n, t, m, _ in pila]
        previas = [(t, m, -1) for t, m, _ in bandas]
        if anio_de_banda:
            previas.append((*anio_de_banda, -1))
        elif anios and nf < primer_anio:
            previas.append((anios[0], [], -1))
        ruta = previas + ruta
        departamento = al_pie.get(nf)
        if departamento:
            ruta = [(departamento, [], -1)] + [
                x for x in ruta if not re.match(r"total\s+(?:gobiernos\s+)?municipi", x[0], re.I)
            ]
        # Un total con valores no agrupa las filas siguientes salvo que estén sangradas.
        if orden and es_total(orden[-1].texto):
            # Un total al pie de su detalle, seguido de otro subtítulo, cierra el grupo.
            al_pie_de_grupo = detalle_previo and _sigue_subtitulo(b.cuerpo, nf, orden[-1], v)
            if al_pie_de_grupo or not _siguiente_depende(b.cuerpo, nf, orden[-1], v):
                pila.pop()
            # El subtítulo de ese grupo no contiene al siguiente, aunque tenga menos sangría.
            if al_pie_de_grupo and pila and pila[-1][3] and pila[-1][0][:2] == (orden[-1].col, 0):
                pila.pop()
        detalle_previo = not (orden and es_total(orden[-1].texto))

        total_previo = bool(orden) and es_total(orden[0].texto)
        if len(orden) == 1 and orden[0].negrita:
            x = categoria(orden[0].texto)
            if x and x[0] == "area_geografica" and re.match(r"[áa]rea\b", orden[0].texto, re.I):
                area_vigente = x[1]
            elif x and x[0] == "nacional" or es_total(orden[0].texto):
                # El ámbito nacional cierra el área anterior.
                area_vigente = None
        for j, c in valores:
            t = c.texto
            falta = faltante(t)
            n = None if falta else numero(t, decimal)
            if n is None and not falta:
                ex.avisos.append(f"texto en columna de valores: «{t[:60]}» (columna {j})")
                continue
            columnas = rutas.get(j, [])
            if not columnas:
                ex.avisos.append(f"valor sin encabezado en la columna {j}: «{t}»")
                ex.numeros_sin_usar += 1
                continue
            marcas = set(c.sup)
            if n and n[2]:
                marcas.add(n[2].strip("()"))
            r = _registro(ruta, columnas, anios, marcas, literales | ({0} if departamento else set()))
            if r is None:
                continue
            if area_vigente:
                r.dims.setdefault("area_geografica", area_vigente)
            r.valor = None if falta else n[0]
            r.faltante = falta
            r.es_pct = bool(n and n[1])
            r.unidad = unidad_actual
            r.seccion = nombre
            r.origen = (nb, nf, j)
            r.oculta = c.oculta
            if orden:
                etiqueta = quitar_marcas(orden[-1].texto)[0]
                r.propio = bool(r.filas) and r.filas[-1] in (etiqueta, orden[-1].texto)
                r.negrita = orden[-1].negrita or c.negrita
                r.sangria = orden[-1].sangria
            else:
                r.negrita = c.negrita
            ex.registros.append(r)
            ex.numeros_usados += 1


def _reemplazar_bandas(bandas, nuevas):
    """Subtítulos vigentes tras aparecer otros. Cada banda es (texto, marcas, sangría)."""
    sangria = nuevas[0][2]
    if bandas and sangria > bandas[-1][2] + 5:
        return bandas + nuevas
    if bandas and sangria < bandas[-1][2] - 5:
        bandas = [b for b in bandas if b[2] < sangria - 5]
        return bandas + nuevas
    # Al mismo nivel, n subtítulos nuevos reemplazan a los n más interiores.
    return bandas[: max(0, len(bandas) - len(nuevas))] + nuevas


def _copia(c, texto, marcas):
    return replace(c, texto=texto, sup=list(marcas) + list(c.sup))


def _ultima_fila(cuerpo, nf, celda):
    """Índice en el cuerpo de la última fila que cubre una celda combinada."""
    fin = celda.fila + celda.alto - 1
    ultimo = nf
    for k in range(nf, len(cuerpo)):
        fs = [x.fila for x in cuerpo[k].values()]
        if fs and fs[0] <= fin:
            ultimo = k
        elif fs:
            break
    return ultimo


def _sigue_subtitulo(cuerpo, nf, celda, v):
    """¿La siguiente fila con rótulo es un subtítulo en negrita, sin cifras, en la misma columna?"""
    for f in cuerpo[nf + 1 :]:
        celdas = textos(f)
        propios = [c for j, c in celdas if j < v and c.texto]
        if propios:
            c = propios[0]
            sin_cifras = not any(j >= v and c.texto and es_valor(c.texto) for j, c in celdas)
            return sin_cifras and c.col == celda.col and c.negrita and not es_total(c.texto)
    return False


def _siguiente_depende(cuerpo, nf, celda, v):
    for f in cuerpo[nf + 1 :]:
        propios = [c for j, c in textos(f) if j < v and c.texto]
        if propios:
            c = propios[0]
            if c.col > celda.col or (c.col == celda.col and c.sangria > celda.sangria + 5):
                return True
            return c.col == celda.col and celda.negrita and not c.negrita and not es_total(c.texto)
    return False


_CENSO = re.compile(r"\(?(?:censo|cnpv|cpv)[^0-9()]{0,45}?((?:19|20)\d\d)\)?", re.I)


def _registro(ruta_filas, ruta_columnas, anios, marcas, literales=frozenset()):
    literales = set(literales) | {MUNICIPIO}
    dims, conceptos, medidas, cols = {}, [], [], []
    total = nacional = False
    marcas = set(marcas)
    columnas_ = [(t, m, None) for t, m in ruta_columnas]
    for ruta, destino in ((columnas_, medidas), (ruta_filas, conceptos)):
        for orden, (texto, sups, col) in enumerate(ruta):
            # Un total que encabeza un grupo no vuelve totales a sus filas.
            propio = destino is medidas or orden == len(ruta) - 1
            marcas.update(s.strip("() ") for s in sups)
            if col in literales:
                limpio, m = quitar_marcas(texto)
                marcas.update(m)
                if es_total(texto):
                    total = total or propio
                else:
                    conceptos.append(limpio)
                    cols.append(col)
                continue
            # "Población ... CNPV- 2001": el año pasa a su columna y el rótulo queda igual entre censos.
            if destino is medidas and len(censos := list(_CENSO.finditer(texto))) == 1 and not tiempo(texto):
                if not re.search(r"censos\b|\d{4}\s*(?:,|y|-)\s*\d{4}", texto, re.I):
                    dims.setdefault("anio", int(censos[0][1]))
                    texto = limpiar(texto[: censos[0].start()] + " " + texto[censos[0].end() :])
            sin_marcas, marcas_fin = quitar_marcas(texto)
            if (destino is medidas and (fin := re.search(r",\s*((?:19|20)\d\d)$", sin_marcas)) and "anio" not in dims
                    and len(re.findall(r"(?:19|20)\d\d", sin_marcas)) == 1):
                dims["anio"] = int(fin[1])
                texto = sin_marcas[: fin.start()] + "".join(f" ({x})" for x in marcas_fin)
            limpio, m = quitar_marcas(texto)
            t = tiempo(texto)
            if t:
                marcas.update(t.pop("marcas"))
                # Una fecha de corte posterior al año de la fila solo se conserva como texto.
                if "periodo" in t and dims.get("anio") not in (None, t.get("anio")):
                    dims.setdefault("periodo", t["periodo"])
                    continue
                for k, val in t.items():
                    # La fila precisa a la columna (un mes bajo un año); un año ya puesto no cambia.
                    if k not in dims:
                        dims[k] = val
                    elif dims[k] != val:
                        destino.append(limpio)
                        if destino is conceptos:
                            cols.append(col)
                continue
            # "Gestión 2008, cobertura ..." como subtítulo de un grupo de filas.
            if destino is conceptos and (gestion := re.match(r"gesti[oó]n\s+((?:19|20)\d\d)\s*,", texto, re.I)):
                dims.setdefault("anio", int(gestion[1]))
                continue
            c = categoria(texto)
            if c:
                dim, val, m2 = c
                marcas.update(m2)
                if dim == "nacional":
                    nacional = True
                    continue
                if dim not in dims:
                    dims[dim] = val
                    continue
                if dims[dim] == val:
                    continue
            if es_total(texto):
                total = total or propio
                if not re.match(r"sub", limpio, re.I):
                    marcas.update(m)
                    continue
            # Año suelto dentro de un rótulo: "1990 (p) Total".
            marcas.update(x for x in m if x in ("p", "e") or x.isdigit() or x.startswith("*"))
            definitivo = limpio if all(x in ("p", "e") or x.isdigit() or x.startswith("*") for x in m) else texto
            if definitivo:
                destino.append(limpio if destino is medidas or m else definitivo)
                if destino is conceptos:
                    cols.append(col)
    # Las ponderaciones del índice no son un dato de ningún periodo.
    if any(re.match(r"pondera", t, re.I) for t in conceptos):
        for d in ("anio", "mes", "trimestre"):
            dims.pop(d, None)
        anios = []
    if "anio" not in dims and len(anios) == 1:
        dims["anio"] = int(anios[0])
    return Registro(dims, conceptos, medidas, None, None, False, marcas, "", "", total, nacional, (), cols)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("codigo")
    ap.add_argument("--filas", type=int, default=30)
    a = ap.parse_args()
    ex = extraer(a.codigo)
    for t in ex.titulos[:8]:
        print("titulo:", t[:3])
    print(f"{len(ex.registros)} registros; sin usar: {ex.numeros_sin_usar}; decimal {ex.decimal!r}")
    for av in list(dict.fromkeys(ex.avisos))[:10]:
        print("aviso:", av)
    paso = max(1, len(ex.registros) // a.filas)
    for r in ex.registros[::paso]:
        print(r.dims, " > ".join(r.filas), "|", " > ".join(r.columnas), "=", r.valor, r.faltante or "",
              sorted(r.marcas) or "", "T" if r.total else "")  # fmt: skip
    for n in ex.notas[:25]:
        print("nota:", n[1][:150])


if __name__ == "__main__":
    main()
