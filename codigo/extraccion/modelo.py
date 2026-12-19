"""Paquetes de cuadros contables a partir de un modelo escrito a mano.

Un cuadro contable (balanza de pagos, operaciones fiscales, estados financieros) no es
un árbol de sumas: tiene saldos con signo, resultados en cadena, detalles parciales y
varias descomposiciones del mismo total. Para estos cuadros, `codigo/modelos/<codigo>.yaml`
declara, después de leer el HTML:

  tablas       una o más tablas simples, cada una con su rango de años;
  filas        en orden de la hoja: [rótulo en la fuente, variable, rótulo legible, asiento];
               `~` en el rótulo legible reutiliza el de la primera fila de la variable;
               «(oculta) rótulo» incluye una fila que la web no muestra (las demás ocultas se omiten);
               «rótulo A | rótulo B» acepta cualquiera de los dos (la fuente cambia el rótulo entre años);
  dimensiones  columnas además de `variable` (p. ej. `asiento`) y sus valores;
  identidades  fórmulas `a = b + c - d` sobre variables, o sobre otra dimensión con `entre`;
               `p = 100 * a / b` define un indicador (tipo `indicador`);
               `donde` limita la identidad a valores de otras dimensiones; `anios: [desde, hasta]`,
               a un periodo (cuando la fuente cambia la composición del total);
  partes       detalles «del cual» que no suman su total;
  sin_desglose {variables, anios: [desde, hasta], motivo}: ceros que la fuente publica donde no
               desagrega; no se guardan como datos y el motivo queda en el datapackage;
  cambio_signo {variables, anios, motivo}: periodos en que la fuente usa la convención de signo
               contraria; se invierte el signo para que la serie sea homogénea y queda documentado;
  notas        texto, o {texto, variables} para notas de variables concretas.

Por defecto cada columna de la hoja es un año. `columnas` (al nivel del modelo) cambia eso:
  {tipo: mes}                             columnas «dic/2000», «jun/2001»: año y mes;
  {tipo: entidad, nombre: banco,          una columna por entidad; el año sale del título
   etiquetas: {BNB: Banco Nacional...},   del bloque, «(2014)»; `renombrar` cambia el rótulo
   renombrar: {TOTAL BANCOS: TOTAL}}      de una columna (para usarlo en una identidad); con
                                          `tambien_anios: true` acepta además bloques con años;
  {tipo: anio_y_dimension, nombre: area}  una fila de años y, debajo, una fila con el valor de
                                          la dimensión de cada columna (Nacional, Urbana, Rural);
  {tipo: posiciones, nombre: concepto,    encabezado de varias filas que empieza con el rótulo
   encabezado: ACREEDOR,                  `encabezado`; cada columna (por posición) tiene su valor;
   posiciones: {1: saldo_inicial, ...}}   el año sale del título del bloque.
`indicadores: [variable, ...]` (en una tabla): variables que no se suman y no tienen fórmula dentro
del periodo, como una tasa de crecimiento respecto al año anterior.
En `{tipo: entidad}`, `anio_en_franja: 'diciembre de (\\d{4})'` toma el año de una fila suelta debajo del encabezado.
En `{tipo: entidad}`, `encabezado` es la expresión regular del rótulo de la primera celda del
encabezado (por omisión: Estado, Balance, Concepto...) y `patrones: {expresión: valor}` renombra
las columnas cuyo texto coincide (después de `renombrar`, que compara el texto exacto).
`metas: {desgloses: {...}}` (al nivel del modelo): hoja de metas con indicadores numerados, línea base, dato actual y
meta, y el año de cada cifra debajo (vea `leer_metas`). Cada indicador es una variable `iNNN`.
`rotulos_numericos: true` (al nivel del modelo): acepta rótulos de fila que son números, como edades («0», «1»).
`avisos: [texto, ...]` (en una tabla): decisiones de lectura o errores de la fuente que el paquete
explica en sus advertencias. `notas` es solo para las notas que publica la fuente.
`columnas_cambiadas: [{anios: [2013, 2014], columnas: {'3': '1', ...}}]` (en una tabla traspuesta) lee,
en esos años, la columna de la derecha para la fila cuyo rótulo es la columna de la izquierda.
`transpuesta: {encabezado: A fin de}` (al nivel del modelo) lee un cuadro con periodos en las
filas y partidas en las columnas: cada «fila» del modelo es [posición de la columna, variable,
rótulo, dimensiones...]; las filas de la hoja son años, meses o «PROMEDIO».
`paneles: [0, 15]` (al nivel del modelo): la hoja tiene paneles lado a lado que empiezan en esas
columnas; se lee cada panel completo, uno tras otro.
`bloque_por: {nombre: departamento, valores: {BOLIVIA: total, ...}}` (al nivel del modelo): el
título de cada bloque (una fila con solo ese rótulo) es el valor de una dimensión.
Una tabla con `columnas_por_anio: true` no usa `columnas`: sus bloques tienen un año por columna.
Una tabla con `orden_libre: true` reconoce sus filas en cualquier orden (la fuente reordena
las filas entre bloques).

Uso para revisar: python codigo/modelo.py c01020501
"""

import datetime
import hashlib
import re
import sys
import unicodedata

import pyarrow as pa
import pyarrow.parquet as pq
import yaml

from comun import HTM, RAIZ, limpiar
from rejilla import leer
from valores import numero

MODELOS = RAIZ / "codigo" / "modelos"
ANIO = re.compile(r"^((?:19|20)\d\d)\s*(\(\s*p\s*\)|p)?(?:\(\d{1,2}\)|\(\*+\))*(?:\(\s*p\s*\))?$", re.I)
MARCA = re.compile(r"\s*\(\s*(?:\d{1,2}|[a-z]|\*+)\s*\)\s*$", re.I)
TERMINO = re.compile(r"([+-])?\s*([A-Za-z_][A-Za-z0-9_]*)")


class ErrorModelo(Exception):
    pass


def cargar(codigo):
    ruta = MODELOS / f"{codigo}.yaml"
    if not ruta.exists():
        return None
    m = yaml.safe_load(ruta.read_text(encoding="utf-8"))
    for t in (m or {}).get("tablas", []):
        for f in t.get("filas", []):
            if not isinstance(f, list) or not all(isinstance(x, str) or x is None for x in f):
                raise ErrorModelo(f"{codigo}: fila mal escrita (¿falta poner comillas a un rótulo con «:» o «,»?): {f}")
    col = (m or {}).get("columnas")
    for t in (m or {}).get("tablas", []):
        if col and col["tipo"] == "mes":
            t["_columna"] = {"mes": None}
        elif col and col["tipo"] == "periodo":
            t["_columna"] = {"periodo": None}
        elif col and col["tipo"] in ("entidad", "anio_y_dimension", "posiciones"):
            t["_columna"] = {col["nombre"]: col.get("etiquetas", {})}
        if t.get("columnas_por_anio"):
            t.pop("_columna", None)  # esta tabla viene de bloques con un año por columna
        if (m or {}).get("bloque_por"):
            b = m["bloque_por"]
            t["_columna"] = {**t.get("_columna", {}), b["nombre"]: b.get("etiquetas", {})}
        if (m or {}).get("transpuesta", {}).get("periodo") == "fechas":
            t["_columna"] = {"inicio": None, "fin": None}
        elif (m or {}).get("transpuesta"):
            t["_columna"] = {"mes": None, "dato": {"saldo": "Saldo a fin de periodo", "promedio": "Promedio del año"}}
        if (m or {}).get("metas"):
            t["_columna"] = {"referencia": {"linea_base": "Línea base", "dato_actual": "Dato actual",
                                            "meta_2030": "Meta al año indicado (2030 si la hoja no dice otro)"}}
        if t.get("trimestral"):
            t["_columna"] = {"trimestre": None, **t.get("_columna", {})}
    return m


def dimensiones(tabla):
    """Dimensiones además de `variable` y `anio`: las de las filas y la de las columnas."""
    return [*tabla.get("dimensiones", {}), *tabla.get("_columna", {})]


def normalizar(t):
    t = limpiar(t).strip("\"“”")
    while MARCA.search(t):
        t = MARCA.sub("", t)
    t = unicodedata.normalize("NFKD", t).encode("ascii", "ignore").decode().lower()
    return " ".join(t.split())


def decimales(texto, valor):
    """Cifras decimales con que se escribe un número (1.234,5 -> 1; 1,789.6 -> 1; 136.033.482 -> 0)."""
    m = re.search(r"([.,])(\d+)\D*$", texto.strip())
    if not m:
        return 0
    sep, cola = m[1], m[2]
    if len(cola) != 3:
        return len(cola)
    # Tres cifras: decimales si hay parte fraccionaria o si el otro separador aparece antes.
    otro = "," if sep == "." else "."
    return 3 if (abs(valor - round(valor)) > 1e-9 or otro in texto[: m.start()]) else 0


ROTULO_ENCABEZADO = re.compile(r"^\s*(estado|balance|detalle|concepto|partidas|cuenta)", re.I)


def texto_de_anio(texto):
    """«1.990» -> «1990»: algunas hojas escriben el año con separador de miles."""
    return re.sub(r"^([12])\.(\d{3})(?!\d)", r"\1\2", texto.replace(" ", ""))


def encabezado_de_anios(celdas):
    """{columna: (año, preliminar)} si todas las celdas con número de la fila son años."""
    r = {}
    for j, c in celdas:
        m = ANIO.match(texto_de_anio(c.texto))
        if m:
            r[j] = (int(m[1]), "p" in c.texto.lower(), ())
        elif j != celdas[0][0] and numero(c.texto, ",") is not None:
            return {}
    # Un año con separador de miles solo cuenta si la fila tiene también años escritos sin él.
    if r and all("." in c.texto for j, c in celdas if j in r):
        return {}
    return {j: v for j, v in r.items() if j != celdas[0][0] or len(r) > 1 or len(celdas) == 1}


# --- Lectura de la hoja ---------------------------------------------------------------


MESES = {m: i for i, m in enumerate(("ene", "feb", "mar", "abr", "may", "jun", "jul", "ago", "sep", "oct", "nov", "dic"), 1)}
MES_ANIO = re.compile(r"^([a-z]{3})[a-z]*\.?\s*[/\-]?\s*((?:19|20)\d\d|\d\d(?!\d))", re.I)
TOTAL_ANIO = re.compile(r"^total\s*[/\-]?\s*((?:19|20)\d\d|\d\d)(?!\d)", re.I)


def _preliminar(texto):
    """«dic-24(p)», «2024p»: cifra preliminar («sep» o «sept» no cuentan)."""
    return bool(re.search(r"\(\s*p\s*\)|\dp\s*$", texto, re.I))


def _anio_corto(texto):
    a = int(texto)
    return a if a > 1000 else (1900 + a if a > 50 else 2000 + a)
ANIO_TITULO = re.compile(r"\(\s*((?:19|20)\d\d)\s*(\(?\s*p\s*\)?)?\s*\)\s*(\(\s*p\s*\))?\s*$", re.I)


def encabezado_de_columnas(celdas, columnas, anio_titulo, previas=()):
    """Encabezado cuando las columnas no son años: {columna: (año, preliminar, ((dimensión, valor),))}."""
    if columnas["tipo"] == "mes":
        r = {}
        for j, c in celdas[1:]:
            m = MES_ANIO.match(c.texto.strip())
            if m and m[1].lower() in MESES:
                r[j] = (_anio_corto(m[2]), _preliminar(c.texto), (("mes", MESES[m[1].lower()]),))
            elif m := TOTAL_ANIO.match(c.texto.strip()):
                # «TOTAL-05»: total del año; queda con `mes` vacío.
                r[j] = (_anio_corto(m[1]), _preliminar(c.texto), (("mes", None),))
        return r if len(r) >= 1 and len(r) == len(celdas) - 1 else {}
    if columnas["tipo"] == "periodo":
        # Columnas que son periodos de encuesta («May. 96», «Nov03-Abr. 04», «2016»): el año es el último
        # número del rótulo y el rótulo completo queda en la columna `periodo`.
        if not normalizar(celdas[0][1].texto).startswith(normalizar(columnas["encabezado"])):
            return {}
        r = {}
        for j, c in celdas[1:]:
            t = MARCA.sub("", limpiar(c.texto)).strip()
            nums = re.findall(r"(?<!\d)(\d{4}|\d{2})(?!\d)", t)
            if not nums:
                return {}
            a = int(nums[-1])
            a = a if a > 1000 else (1900 + a if a > 50 else 2000 + a)
            r[j] = (a, "p" in c.texto.lower().replace("sept", ""), (("periodo", t),))
        return r
    if columnas["tipo"] == "posiciones":
        # Encabezado de varias filas: se reconoce por el rótulo de su primera celda y cada
        # columna tiene su valor declarado en el modelo.
        if anio_titulo is None or not normalizar(celdas[0][1].texto).startswith(normalizar(columnas["encabezado"])):
            return {}
        anio, prel = anio_titulo
        return {int(j): (anio, prel, ((columnas["nombre"], v),)) for j, v in columnas["posiciones"].items()}
    rotulo = re.compile(columnas["encabezado"], re.I) if columnas.get("encabezado") else ROTULO_ENCABEZADO
    if anio_titulo is None and columnas.get("anio_en_franja"):
        anio_titulo = (0, False)  # el año llega después, en la franja
    if not rotulo.match(celdas[0][1].texto) or anio_titulo is None:
        return {}
    otras = celdas[1:]
    if columnas.get("patron"):
        # Los códigos de las entidades pueden estar en la fila del rótulo o en la anterior.
        patron = re.compile(columnas["patron"])
        otras = sorted({j: c for j, c in [*previas, *celdas[1:]] if j > 0 and patron.fullmatch(MARCA.sub("", limpiar(c.texto)))}.items())
    if len(otras) < 2 or any(numero(c.texto, ",") is not None for _, c in otras):
        return {}
    renombrar = columnas.get("renombrar", {})
    patrones = [(re.compile(k, re.I), v) for k, v in columnas.get("patrones", {}).items()]

    def valor(texto):
        t = MARCA.sub("", limpiar(texto))
        if t in renombrar:
            return renombrar[t]
        return next((v for k, v in patrones if k.search(t)), t)
    anio, prel = anio_titulo
    return {j: (anio, prel, ((columnas["nombre"], valor(c.texto)),)) for j, c in otras}


PERIODO_TRIMESTRE = re.compile(r"^(primer|segundo|tercer|cuarto)\s+trimestre\s*-?\s*((?:19|20)\d\d)", re.I)
TRIMESTRES = {"primer": 1, "segundo": 2, "tercer": 3, "cuarto": 4}
ENTEROS = {"mes": "Mes (1 = enero, 12 = diciembre).", "trimestre": "Trimestre del año (1 a 4)."}
FECHAS = {"inicio": "Primer día del periodo.", "fin": "Último día del periodo."}
FECHA_CORTA = re.compile(r"^(\d{1,2})\s*-?\s*([a-záéíóú]{3})[a-z]*\.?$", re.I)


def _fecha_del_periodo(texto, anio, desde=None):
    """«19 Jun», «2-sept» -> date en `anio`; con `desde`, la primera fecha con ese día y mes desde `desde`."""
    m = FECHA_CORTA.match(limpiar(texto))
    if not m or m[2].lower() not in MESES:
        return None
    dia, mes = int(m[1]), MESES[m[2].lower()]
    if desde is None:
        return datetime.date(anio, mes, dia)
    d = datetime.date(desde.year, mes, dia)
    return d if d >= desde else datetime.date(desde.year + 1, mes, dia)


def columnas_de_dos_filas(fila_anios, fila_dim, columnas):
    """Año de cada columna según la celda de años que la cubre (o la más cercana) y valor de la dimensión."""
    anios = []
    for j, c in fila_anios:
        m = ANIO.match(c.texto.replace(" ", ""))
        t = PERIODO_TRIMESTRE.match(limpiar(c.texto))
        if m:
            anios.append((j, j + max(c.ancho, 1) - 1, int(m[1]), "p" in c.texto.lower(), ()))
        elif t:
            anios.append((j, j + max(c.ancho, 1) - 1, int(t[2]), "p" in c.texto.lower()[len(t[0]):],
                          (("trimestre", TRIMESTRES[t[1].lower()]),)))
    renombrar = columnas.get("renombrar", {})
    r = {}
    for j, c in fila_dim:
        if not anios:
            break
        cubre = [a for a in anios if a[0] <= j <= a[1]]
        j0, j1, anio, prel, extra = cubre[0] if cubre else min(anios, key=lambda a: (min(abs(j - a[0]), abs(j - a[1])), a[0]))
        texto = MARCA.sub("", limpiar(c.texto))
        r[j] = (anio, prel, (*extra, (columnas["nombre"], renombrar.get(texto, texto))))
    return r


def _paneles(tablas, paneles):
    """Las filas de la hoja; con paneles lado a lado, primero todo el primer panel, luego el segundo."""
    if not paneles:
        return [f for t in tablas for f in t]
    limites = [*paneles, 10**6]
    return [{j - a: c for j, c in f.items() if a <= j < b} for a, b in zip(limites, limites[1:]) for t in tablas for f in t]


def filas_de_la_hoja(codigo, columnas=None, bloque_por=None, paneles=None, rotulos_numericos=False):
    """Bloques: [({columna: (año, preliminar, extra)}, [(rótulo, {(año, preliminar, extra): (valor, decimales)})])]."""
    tablas, _ = leer(HTM / f"{codigo}.htm")
    tablas = [_paneles(tablas, paneles)]
    bloques, anios, previa_encabezado, rotulo_previo, anio_titulo, pendiente, seccion = [], None, False, False, None, None, None
    celdas_previas = []
    for t in tablas:
        for f in t:
            previas, celdas = celdas_previas, sorted((j, c) for j, c in f.items() if c.texto)
            if not celdas:
                continue
            celdas_previas = celdas
            if bloque_por and len(celdas) == 1:
                valores_bloque = {normalizar(k): v for k, v in bloque_por["valores"].items()}
                if normalizar(celdas[0][1].texto) in valores_bloque:
                    seccion = valores_bloque[normalizar(celdas[0][1].texto)]
                    continue
            if len(celdas) == 1 and (m := ANIO_TITULO.search(celdas[0][1].texto)):
                anio_titulo = (int(m[1]), bool(m[2] or m[3]))
            if (columnas and columnas.get("anio_en_franja") and len(celdas) == 1
                    and (m := re.search(columnas["anio_en_franja"], limpiar(celdas[0][1].texto), re.I))):
                # Franja con el año del bloque debajo del encabezado: mismas columnas, otro año.
                if anios is not None:
                    anios = {j: (int(m[1]), pr, ex) for j, (_, pr, ex) in anios.items()}
                    bloques.append((anios, []))
                continue
            if columnas and columnas["tipo"] == "anio_y_dimension":
                def es_periodo(c):
                    return bool(ANIO.match(c.texto.replace(" ", "")) or PERIODO_TRIMESTRE.match(limpiar(c.texto)))
                fila_anios = [x for x in celdas if es_periodo(x[1])]
                if fila_anios and all(es_periodo(c) or j == celdas[0][0] for j, c in celdas):
                    pendiente = fila_anios
                    continue
                if pendiente and all(numero(c.texto, ",") is None for _, c in celdas):
                    anios = columnas_de_dos_filas(pendiente, [x for x in celdas if x[0] > min(j for j, _ in pendiente) - 2], columnas)
                    bloques.append((anios, []))
                    pendiente = None
                    continue
                pendiente = None
                encabezado = {}
            elif columnas:
                if (columnas["tipo"] == "entidad" and columnas.get("patron") and anios and bloques and not bloques[-1][1]
                        and celdas[0][0] > 0 and all(re.fullmatch(columnas["patron"], MARCA.sub("", limpiar(c.texto)))
                                                     for _, c in celdas)):
                    # Encabezado partido: una entidad («TOTAL») escrita en la fila de abajo.
                    a, pr, _ = next(iter(anios.values()))
                    nuevas = {j: (a, pr, ((columnas["nombre"], columnas.get("renombrar", {}).get(t, t)),))
                              for j, c in celdas if j not in anios for t in [MARCA.sub("", limpiar(c.texto))]}
                    anios.update(nuevas)
                    continue
                encabezado = encabezado_de_columnas(celdas, columnas, anio_titulo, previas)
                if encabezado:
                    anios = dict(encabezado)
                    bloques.append((anios, []))
                    continue
                # Un bloque con años en las columnas también se acepta (p. ej. una serie anual inicial).
                encabezado = encabezado_de_anios(celdas) if columnas.get("tambien_anios") else {}
            else:
                encabezado = encabezado_de_anios(celdas)
            solo_anio = len(celdas) == 1 and bool(encabezado)
            # Un encabezado puede ocupar dos filas seguidas; uno de un solo año solo abre un bloque.
            if encabezado and (len(encabezado) >= 2 or previa_encabezado or rotulo_previo
                               or (anios is None and not solo_anio) or ROTULO_ENCABEZADO.match(celdas[0][1].texto)):
                rotulo_previo = False
                if bloque_por and seccion is not None:
                    encabezado = {j: (a, pr, (*ex, (bloque_por["nombre"], seccion))) for j, (a, pr, ex) in encabezado.items()}
                if previa_encabezado:
                    anios.update(encabezado)
                else:
                    anios = dict(encabezado)
                    bloques.append((anios, []))
                previa_encabezado = True
                continue
            previa_encabezado = False
            # Rótulo de encabezado sin cifras: la fila siguiente puede traer solo el año.
            rotulo_previo = len(celdas) == 1 and bool(ROTULO_ENCABEZADO.match(celdas[0][1].texto))
            if anios is None:
                continue
            j0, c0 = celdas[0]
            if j0 in anios or (numero(c0.texto, ",") is not None and not (rotulos_numericos and j0 == 0)):
                continue
            valores = {}
            for j, c in celdas[1:]:
                if j not in anios or (c.oculta and not c0.oculta):
                    continue
                n = numero(c.texto, ",")
                if n is None:
                    continue
                valores[anios[j]] = (n[0], decimales(c.texto, n[0]))
            if valores:
                bloques[-1][1].append((("(oculta) " if c0.oculta else "") + c0.texto, valores))
    return bloques


# --- Asignación de filas a variables --------------------------------------------------


def _filas_del_modelo(tabla):
    dims = list(tabla.get("dimensiones", {}))
    r = []
    for f in tabla["filas"]:
        rotulo, variable, legible, *resto = f
        oculta = rotulo.startswith("(oculta) ")
        r.append({"fuente": rotulo.removeprefix("(oculta) "), "clave": normalizar(rotulo),
                  "claves": [normalizar(("(oculta) " if oculta else "") + x.strip().removeprefix("(oculta) ")) for x in rotulo.split(" | ")],
                  "variable": variable,
                  "legible": legible, "oculta": oculta, "dims": dict(zip(dims, resto))})
    return r


def _coincide(clave, fuente):
    return fuente == clave or (len(clave) >= 40 and fuente.startswith(clave))


MES_NOMBRE = re.compile(r"^(ene|feb|mar|abr|may|jun|jul|ago|sep|oct|nov|dic)[a-z]*$", re.I)


def asignar_transpuesta(codigo, modelo):
    """Registros de un cuadro con periodos en las filas y partidas en las columnas."""
    tablas, _ = leer(HTM / f"{codigo}.htm")
    clave_enc = normalizar(modelo["transpuesta"]["encabezado"])
    registros, tabla, anio, prel, ultima, vistos = [], None, None, False, None, set()
    for t in tablas:
        for f in t:
            celdas = sorted((j, c) for j, c in f.items() if c.texto)
            if not celdas:
                continue
            j0, c0 = celdas[0]
            if j0 != 0:
                continue
            if normalizar(c0.texto).startswith(clave_enc):
                tabla = "pendiente"
                continue
            if tabla is None:
                continue
            texto = limpiar(c0.texto)
            if not modelo["transpuesta"].get("periodo"):
                texto = MARCA.sub("", texto)  # «Junio (3)»: la marca de nota no es parte del mes
            if modelo["transpuesta"].get("periodo") == "fechas":
                # Periodos de varias semanas: primera y última fecha en las dos primeras columnas.
                if re.fullmatch(r"(?:19|20)\d\d", texto.replace(" ", "")):
                    anio, ultima = int(texto.replace(" ", "")), None
                    continue
                if anio is None or len(celdas) < 2 or celdas[1][0] != 1:
                    continue
                # El inicio cae en el año de la sección, salvo un diciembre en la primera fila (empieza el año anterior).
                inicio = _fecha_del_periodo(texto, anio)
                if inicio and inicio.month == 12 and ultima is None:
                    inicio = inicio.replace(year=anio - 1)
                fin = inicio and _fecha_del_periodo(celdas[1][1].texto, anio, inicio)
                if fin and (fin - inicio).days > 31:
                    # Mes mal escrito en la última fecha: el primer día con ese número después del inicio.
                    d = fin.day
                    fin = next(inicio + datetime.timedelta(k) for k in range(1, 32) if (inicio + datetime.timedelta(k)).day == d)
                valores = {j: c for j, c in celdas[2:] if numero(c.texto, ",") is not None}
                if not fin or not valores:
                    continue
                ultima = fin
                if (inicio, fin) in vistos:
                    continue  # la fuente repite el periodo
                vistos.add((inicio, fin))
                t_mod = next((x for x in modelo["tablas"] if x["anios"][0] <= anio <= x["anios"][1]), None)
                for fila in _filas_del_modelo(t_mod) if t_mod else []:
                    c = valores.get(int(fila["fuente"]))
                    if c is None:
                        continue
                    n = numero(c.texto, ",")
                    registros.append({"tabla": t_mod["nombre"], "anio": anio, "variable": fila["variable"], **fila["dims"],
                                      "inicio": inicio, "fin": fin, "valor": n[0], "preliminar": False,
                                      "decimales": decimales(c.texto, n[0]), "omitido": False})
                continue
            valores = {j: c for j, c in celdas[1:] if numero(c.texto, ",") is not None}
            m = re.match(r"^((?:19|20)\d\d)", texto.replace(" ", ""))
            mes, dato = None, "saldo"
            if m:
                anio, prel = int(m[1]), "p" in texto.lower()[4:]
                if not valores:
                    continue
            elif MES_NOMBRE.match(texto):
                mes = MESES[texto[:3].lower()]
            elif normalizar(texto).startswith("promedio"):
                dato = "promedio"
            else:
                continue
            if anio is None or not valores:
                continue
            t_mod = next((x for x in modelo["tablas"] if x["anios"][0] <= anio <= x["anios"][1]), None)
            if t_mod is None:
                continue
            # Años en que la fuente publica las columnas en otro orden bajo el mismo encabezado.
            mapa = next((x["columnas"] for x in t_mod.get("columnas_cambiadas", []) if x["anios"][0] <= anio <= x["anios"][1]), {})
            for fila in _filas_del_modelo(t_mod):
                c = valores.get(int(mapa.get(fila["fuente"], fila["fuente"])))
                if c is None:
                    continue
                n = numero(c.texto, ",")
                registros.append({"tabla": t_mod["nombre"], "anio": anio, "variable": fila["variable"], **fila["dims"],
                                  "mes": mes, "dato": dato, "valor": n[0], "preliminar": prel,
                                  "decimales": decimales(c.texto, n[0]), "omitido": False})
    return registros


REFERENCIAS = {2: "linea_base", 3: "dato_actual", 4: "meta_2030"}
NUMERO_INDICADOR = re.compile(r"^(\d+)\s*\.\s*(.+)$")


def _numero_meta(texto):
    """Cifra de una hoja de metas; acepta punto decimal («17.1») y unidades pegadas («3.125 Km»)."""
    t = limpiar(texto).replace(" Km", "").strip()
    if re.fullmatch(r"-?\d+\.\d{1,2}", t):
        return float(t), len(t.split(".")[1])
    n = numero(t, ",")
    return (n[0], decimales(t, n[0])) if n and n[0] is not None else None


def leer_metas(codigo, inicio="Objetivo / Meta"):
    """Filas de una hoja de metas: indicador numerado en la columna 1 (con desgloses debajo), línea base,
    dato actual y meta en las columnas 2 a 4, y el año de cada cifra en una fila «(2015)» debajo.
    Devuelve [(numero, rotulo, desglose, referencia, anio, valor, decimales)] y los textos no numéricos."""
    tablas, _ = leer(HTM / f"{codigo}.htm")
    filas, pendientes, textos, num, rotulo, activo = [], [], [], None, None, False
    for f in tablas[0]:
        celdas = {j: c for j, c in f.items() if c.texto}
        if not celdas:
            continue
        if 0 in celdas and normalizar(celdas[0].texto).startswith(normalizar(inicio)):
            activo = True
            continue
        if not activo:
            continue
        anios = {j: int(m[1]) for j, c in celdas.items() if j >= 2 and (m := re.fullmatch(r"\(?((?:19|20)\d\d)\)?", c.texto.strip()))}
        if anios and set(celdas) <= set(anios) | {0}:
            for k, (n, r, d, j, v, dec) in enumerate(pendientes):
                filas.append((n, r, d, REFERENCIAS[j], anios.get(j, 2030 if j == 4 else None), v, dec))
            pendientes = []
            continue
        if 1 in celdas:
            t = limpiar(celdas[1].texto)
            m = NUMERO_INDICADOR.match(t)
            if m:
                num, rotulo, desglose = int(m[1]), m[2], "total"
            elif num is not None:
                desglose = t.lstrip("- ").strip()
            else:
                continue
            for j in (2, 3, 4):
                if j in celdas:
                    v = _numero_meta(celdas[j].texto)
                    if v is not None:
                        pendientes.append((num, rotulo, desglose, j, v[0], v[1]))
                    elif celdas[j].texto.strip() not in ("-", "--"):
                        textos.append((num, desglose, REFERENCIAS[j], limpiar(celdas[j].texto)))
    for n, r, d, j, v, dec in pendientes:
        filas.append((n, r, d, REFERENCIAS[j], 2030 if j == 4 else None, v, dec))
    return filas, textos


def asignar_metas(codigo, modelo):
    t = modelo["tablas"][0]
    clave = {(f["variable"], f["dims"].get("desglose")) for f in _filas_del_modelo(t)}
    registros = []
    for n, _, d, ref, anio, v, dec in leer_metas(codigo)[0]:
        var, des = f"i{n:03d}", modelo["metas"].get("desgloses", {}).get(d, d)
        if (var, des) not in clave:
            raise ErrorModelo(f"{codigo}: el indicador {n} con desglose «{d}» no está en el modelo")
        if anio is None:
            continue
        registros.append({"tabla": t["nombre"], "anio": anio, "variable": var, "desglose": des, "referencia": ref,
                          "valor": v, "preliminar": False, "decimales": dec, "omitido": False})
    return registros


def asignar(codigo, modelo):
    """Registros {tabla, anio, variable, dims..., valor, preliminar, decimales}."""
    if modelo.get("transpuesta"):
        return asignar_transpuesta(codigo, modelo)
    if modelo.get("metas"):
        return asignar_metas(codigo, modelo)
    registros, sin_asignar, usadas = [], [], set()
    for anios, filas in filas_de_la_hoja(codigo, modelo.get("columnas"), modelo.get("bloque_por"), modelo.get("paneles"),
                                         modelo.get("rotulos_numericos", False)):
        if not filas:
            continue  # encabezado sin filas (p. ej. antes de la franja con el año)
        rango = {k[0] for k in anios.values()}
        tablas = [t for t in modelo["tablas"] if all(t["anios"][0] <= a <= t["anios"][1] for a in rango)]
        if not tablas:
            sin_asignar.append(f"bloque {min(rango)}–{max(rango)}: ninguna tabla cubre esos años")
            continue
        # Cada tabla avanza por sus filas en orden; las tablas pueden aparecer en otro orden en cada bloque.
        esperadas = {t["nombre"]: (t, _filas_del_modelo(t)) for t in tablas}
        punteros = dict.fromkeys(esperadas, 0)
        usadas_bloque = {n: set() for n in esperadas}
        actual = tablas[0]["nombre"]
        for rotulo, valores in filas:
            clave = normalizar(rotulo)
            hallada = None
            for nombre in [actual, *(n for n in esperadas if n != actual)]:
                lista = esperadas[nombre][1]
                if esperadas[nombre][0].get("orden_libre"):
                    # Filas en cualquier orden: la primera aún no usada en este bloque.
                    k = next((k for k in range(len(lista)) if k not in usadas_bloque[nombre]
                              and any(_coincide(x, clave) for x in lista[k]["claves"])), None)
                else:
                    k = next((k for k in range(punteros[nombre], len(lista)) if any(_coincide(x, clave) for x in lista[k]["claves"])), None)
                if k is not None:
                    hallada = (nombre, k)
                    break
            if hallada is None and rotulo.startswith("(oculta) "):
                continue  # fila oculta que el modelo no usa
            if hallada is None:
                sin_asignar.append(f"bloque {min(rango)}–{max(rango)}: «{rotulo}»")
                continue
            actual, k = hallada
            punteros[actual] = k + 1
            usadas_bloque[actual].add(k)
            t, f = esperadas[actual][0], esperadas[actual][1][k]
            usadas.add((t["nombre"], f["clave"], f["variable"], tuple(f["dims"].items())))
            for (anio, prel, extra), (valor, dec) in valores.items():
                registros.append({"tabla": t["nombre"], "anio": anio, "variable": f["variable"], **f["dims"], **dict(extra),
                                  "valor": valor, "preliminar": prel, "decimales": dec})
            # Celdas vacías de una fila que existe: dato desconocido (no es 0).
            for anio, prel, extra in set(anios.values()) - set(valores):
                registros.append({"tabla": t["nombre"], "anio": anio, "variable": f["variable"], **f["dims"], **dict(extra),
                                  "valor": None, "preliminar": prel, "decimales": 0, "vacia": True})
    for t in modelo["tablas"]:
        for f in _filas_del_modelo(t):
            if (t["nombre"], f["clave"], f["variable"], tuple(f["dims"].items())) not in usadas:
                sin_asignar.append(f"{t['nombre']}: la fila del modelo «{f['fuente']}» ({f['variable']}) no aparece en la hoja")
    quitar = {}
    for t in modelo["tablas"]:
        nombres = {f["variable"] for f in _filas_del_modelo(t)}
        for x in t.get("sin_desglose", []):
            for v in x["variables"]:
                if v not in nombres:
                    raise ErrorModelo(f"{codigo}: sin_desglose nombra una variable que no existe: {v}")
                quitar.setdefault((t["nombre"], v), []).append(x["anios"])
    invertir = {}
    for t in modelo["tablas"]:
        nombres = {f["variable"] for f in _filas_del_modelo(t)}
        for x in t.get("cambio_signo", []):
            for v in x["variables"]:
                if v not in nombres:
                    raise ErrorModelo(f"{codigo}: cambio_signo nombra una variable que no existe: {v}")
                invertir.setdefault((t["nombre"], v), []).append(x["anios"])
    for r in registros:
        if any(a <= r["anio"] <= b for a, b in invertir.get((r["tabla"], r["variable"]), [])):
            r["valor"] = -r["valor"] if r["valor"] else r["valor"]

    def omitida(r):
        return any(a <= r["anio"] <= b for a, b in quitar.get((r["tabla"], r["variable"]), []))
    for r in registros:
        r["omitido"] = omitida(r) or r.get("vacia", False)
    if sin_asignar:
        raise ErrorModelo(f"{codigo}: filas sin correspondencia entre la hoja y el modelo:\n  " + "\n  ".join(sin_asignar))
    vistos = {}
    for r in registros:
        k = tuple((c, v) for c, v in r.items() if c not in ("valor", "preliminar", "decimales", "omitido", "vacia"))
        if r.get("vacia"):
            continue
        if k in vistos and vistos[k] != r["valor"]:
            raise ErrorModelo(f"{codigo}: dos valores para {dict(k)}: {vistos[k]} y {r['valor']}")
        vistos[k] = r["valor"]
    return registros


# --- Identidades ----------------------------------------------------------------------


def analizar(formula):
    """'a = b - c' -> ('a', [(1, 'b'), (-1, 'c')])."""
    izq, der = (x.strip() for x in formula.split("="))
    if not re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*", izq):
        raise ErrorModelo(f"lado izquierdo no es una variable: {formula}")
    terminos, resto = [], der
    while resto.strip():
        m = TERMINO.match(resto.strip())
        if not m or (terminos and not m[1]):
            raise ErrorModelo(f"fórmula no reconocida: {formula}")
        terminos.append((-1 if m[1] == "-" else 1, m[2]))
        resto = resto.strip()[m.end():]
    return izq, terminos


NO_LINEAL = re.compile(r"[*/()]|(?<![A-Za-z_])\d")


def es_lineal(formula):
    return not NO_LINEAL.search(formula.split("=", 1)[1])


def evaluar(formula, valores):
    """Valor del lado derecho de una fórmula no lineal (+ - * / paréntesis, números y variables)."""
    import ast
    arbol = ast.parse(formula.split("=", 1)[1].strip(), mode="eval")
    permitidos = (ast.Expression, ast.BinOp, ast.UnaryOp, ast.Name, ast.Load, ast.Constant,
                  ast.Add, ast.Sub, ast.Mult, ast.Div, ast.USub, ast.UAdd)
    for nodo in ast.walk(arbol):
        if not isinstance(nodo, permitidos):
            raise ErrorModelo(f"fórmula no admitida: {formula}")
    return eval(compile(arbol, "<formula>", "eval"), {"__builtins__": {}}, valores)


def nombres_de(formula):
    izq, der = (x.strip() for x in formula.split("=", 1))
    return izq, sorted(set(re.findall(r"[A-Za-z_][A-Za-z0-9_]*", der)))


def _normalizar_identidad(x):
    return x if isinstance(x, dict) else {"formula": x}


def comprobar(tabla, registros):
    """Comprueba cada identidad en cada periodo; devuelve la lista para el datapackage."""
    dims = ["variable", *dimensiones(tabla)]
    propios = [r for r in registros if r["tabla"] == tabla["nombre"]]
    nombres = {d: {r[d] for r in propios if r.get(d) is not None} for d in dims}
    r = []
    subtotales = {analizar(x["formula"])[0] for x in map(_normalizar_identidad, tabla.get("identidades") or [])
                  if x.get("entre", "variable") == "variable" and es_lineal(x["formula"])}
    for x in map(_normalizar_identidad, tabla.get("identidades") or []):
        entre, donde = x.get("entre", "variable"), x.get("donde", {})
        lineal = es_lineal(x["formula"])
        if lineal:
            izq, terminos = analizar(x["formula"])
        else:
            izq, usados = nombres_de(x["formula"])
            terminos = [(1, n) for n in usados]
        declarados = nombres[entre] | ({f["variable"] for f in _filas_del_modelo(tabla)} if entre == "variable"
                                       else set((tabla.get("dimensiones", {}).get(entre) or tabla.get("_columna", {}).get(entre) or {})))
        for n in [izq, *(t for _, t in terminos)]:
            if n not in declarados:
                raise ErrorModelo(f"{tabla['nombre']}: «{n}» no es un valor de `{entre}` ({x['formula']})")
        grupos = {}
        desde, hasta = x.get("anios", [0, 9999])
        for reg in propios:
            if any(reg.get(d) != v for d, v in donde.items()) or not desde <= reg["anio"] <= hasta:
                continue
            clave = (reg["anio"], *((d, reg.get(d)) for d in dims if d != entre))
            grupos.setdefault(clave, {})[reg[entre]] = reg
        comprobadas, fallas = 0, []
        for clave, g in sorted(grupos.items(), key=lambda kv: str(kv[0])):
            presentes = [(s, g[t]) for s, t in terminos if t in g]
            # Un término sin fila en ese periodo vale 0 si es una partida básica; si es un subtotal
            # (tiene su propia identidad), no se publicó y no se puede comprobar. Una celda vacía
            # o un valor omitido también impiden comprobar.
            if any(t not in g and t in subtotales for _, t in terminos):
                continue
            if izq not in g or not presentes or any(reg["omitido"] for reg in [g[izq], *(x for _, x in presentes)]):
                continue
            if lineal:
                calculado = sum(s * reg["valor"] for s, reg in presentes)
            else:
                if len(presentes) < len(terminos):
                    continue
                try:
                    calculado = evaluar(x["formula"], {t: g[t]["valor"] for _, t in terminos})
                    # Intervalo por el redondeo de los insumos: la fórmula en los extremos de cada uno.
                    import itertools
                    extremos = [evaluar(x["formula"], {t: g[t]["valor"] + s * 0.5 * 10.0**-g[t]["decimales"]
                                                       for s, (_, t) in zip(signos, terminos)})
                                for signos in itertools.product((-1, 1), repeat=len(terminos))]
                except ZeroDivisionError:
                    continue
            publicado = g[izq]["valor"]
            dec = min(reg["decimales"] for reg in [g[izq], *(reg for _, reg in presentes)])
            tolerancia = (0.5 * 10.0**-dec * (len(presentes) + 1) if lineal else 0.5 * 10.0**-g[izq]["decimales"] * 1.01) + 1e-9
            comprobadas += 1
            fuera = (abs(calculado - publicado) > tolerancia if lineal else
                     not min(extremos) - tolerancia <= publicado <= max(extremos) + tolerancia)
            if fuera:
                falla = {"anio": clave[0], **{d: v for d, v in clave[1:] if d not in donde and v is not None}}
                falla.update(publicado=publicado, calculado=round(calculado, dec), diferencia=round(publicado - calculado, dec))
                fallas.append(falla)
        if not comprobadas and not x.get("sin_comprobar"):
            raise ErrorModelo(f"{tabla['nombre']}: la identidad no se puede comprobar en ningún periodo: {x['formula']} "
                              "(si es correcta pero la hoja nunca publica todos sus términos, márquela `sin_comprobar: true`)")
        r.append({"formula": x["formula"], **({"entre": entre} if entre != "variable" else {}),
                  **({"donde": donde} if donde else {}), **({"anios": x["anios"]} if "anios" in x else {}),
                  "comprobada_en": comprobadas, "no_cumple": fallas})
    return r


# --- Salida ---------------------------------------------------------------------------


def variables(tabla, registros):
    """Metadatos de cada variable en el orden de la hoja."""
    identidades = [x for x in map(_normalizar_identidad, tabla.get("identidades") or []) if x.get("entre", "variable") == "variable"]
    compuestas = {analizar(x["formula"])[0] for x in identidades if es_lineal(x["formula"])}
    indicadores = {nombres_de(x["formula"])[0] for x in identidades if not es_lineal(x["formula"])}
    indicadores |= set(tabla.get("indicadores", []))  # tasas o índices sin fórmula dentro del periodo
    parciales = {p["parte"]: p for p in tabla.get("partes", [])}
    notas = {}
    for n in tabla.get("notas", []):
        if isinstance(n, dict):
            for v in n["variables"]:
                notas.setdefault(v, []).append(limpiar(n["texto"]))
    presentes = {r["variable"] for r in registros if r["tabla"] == tabla["nombre"] and not r["omitido"]}
    r = {}
    for f in _filas_del_modelo(tabla):
        v = f["variable"]
        if v not in presentes:
            continue
        if v not in r:
            if not f["legible"]:
                raise ErrorModelo(f"{tabla['nombre']}: la primera fila de «{v}» necesita rótulo legible")
            tipo = ("compuesta" if v in compuestas else "indicador" if v in indicadores
                    else "parcial" if v in parciales else "basica")
            r[v] = {"nombre": v, "rotulo": f["legible"], "rotulo_fuente": f["fuente"], "tipo": tipo}
            if f["oculta"]:
                r[v]["oculta_en_fuente"] = True
            if v in parciales:
                r[v]["parte_de"] = parciales[v]["de"]
            if v in notas:
                r[v]["notas"] = notas[v]
        for d, valor in f["dims"].items():
            r[v].setdefault(f"valores_{d}", [])
            if valor not in r[v][f"valores_{d}"]:
                r[v][f"valores_{d}"].append(valor)
    return list(r.values())


def escribir(tabla, registros, ruta):
    dims = dimensiones(tabla)
    propios = [r for r in registros if r["tabla"] == tabla["nombre"] and not r["omitido"]]
    orden = {f["variable"]: i for i, f in reversed(list(enumerate(_filas_del_modelo(tabla))))}
    propios.sort(key=lambda r: (r["anio"], str(r.get("inicio") or ""), r.get("mes") or 0, r.get("trimestre") or 0, orden[r["variable"]],
                                *(str(r.get(d)) for d in dims)))
    columnas = {
        "anio": pa.array([r["anio"] for r in propios], pa.int16()),
        "variable": pa.array([r["variable"] for r in propios], pa.string()),
        **{d: pa.array([r.get(d) for r in propios], pa.int8() if d in ENTEROS else pa.date32() if d in FECHAS else pa.string())
           for d in dims},
        "valor": pa.array([r["valor"] for r in propios], pa.float64()),
        "preliminar": pa.array([r["preliminar"] for r in propios], pa.bool_()),
    }
    pq.write_table(pa.table(columnas), ruta, compression="zstd")
    return len(propios)


def lista_de_anios(anios):
    """[2019, 2023, 2024, 2025] -> 'en 2019 y de 2023 a 2025'."""
    anios = sorted(set(anios))
    tramos, ini = [], anios[0]
    for x, y in zip(anios, anios[1:] + [None]):
        if y != x + 1:
            tramos.append((ini, x))
            ini = y
    partes, sueltos = [], []
    for a0, a1 in tramos:
        if a1 - a0 >= 2:
            partes.append(f"de {a0} a {a1}")
        else:
            sueltos += [a0] if a0 == a1 else [a0, a1]
    if sueltos:
        partes.insert(0, "en " + (str(sueltos[0]) if len(sueltos) == 1 else ", ".join(map(str, sueltos[:-1])) + f" y {sueltos[-1]}"))
    return partes[0] if len(partes) == 1 else ", ".join(partes[:-1]) + " y " + partes[-1]


def en_rotulos(formula, tabla, vars_, entre="variable"):
    """La fórmula con los rótulos legibles: «a = b - c» -> «Total = Parte uno − Parte dos»."""
    if entre == "variable":
        rotulos = {v["nombre"]: v["rotulo"] for v in vars_}
    else:
        rotulos = dict(tabla.get("dimensiones", {}).get(entre) or tabla.get("_columna", {}).get(entre) or {})
    texto = re.sub(r"[A-Za-z_][A-Za-z0-9_]*", lambda m: rotulos.get(m[0], m[0]), formula)
    texto = re.sub(r"\s*\*\s*", " × ", texto)
    return re.sub(r"(?<=\s)-(?=\s)", "−", texto)


def _sql_identidad(ruta, tabla, x, presentes=None):
    """Consulta que compara el total publicado con el calculado. Los términos sin datos en la tabla valen 0
    (no hay columna con su nombre después del pivot)."""
    dims = ["variable", *dimensiones(tabla)]
    entre, donde = x.get("entre", "variable"), dict(x.get("donde", {}))
    izq = x["formula"].split("=", 1)[0].strip()
    otras = [d for d in dims if d != entre]
    # En el ejemplo se fija un valor de cada otra dimensión para que la salida sea corta.
    if entre == "variable" and "asiento" in otras and "asiento" not in donde:
        donde["asiento"] = "neto"
    filtro = " and ".join(f"{d} = '{v}'" for d, v in donde.items())
    libres = [d for d in otras if d not in donde]
    der = x["formula"].split("=", 1)[1].strip()
    if presentes is not None:
        der = re.sub(r"\b[a-z_][a-z0-9_]*\b", lambda m: m[0] if m[0] in presentes else "0", der)
        der = re.sub(r"\s*[+-]\s*0\b(?!\.)", "", der).strip() or "0"
    columnas = ", ".join(["anio", *libres])
    return (
        f"with t as (\n  pivot (select {columnas}, {entre}, valor\n         from '{ruta}'"
        + (f"\n         where {filtro}" if filtro else "")
        + f")\n  on {entre} using first(valor)\n)\nselect {columnas}, {izq} as publicado, {der} as calculado\n"
        f"from t\norder by {columnas};"
    )


def frecuencia(tabla):
    columna = tabla.get("_columna", {})
    if "inicio" in columna:
        return "por periodos de dos semanas"
    if "mes" in columna:
        return "mensual"
    if "trimestre" in columna:
        return "trimestral"
    return "anual"


def _territorio(modelo, por_omision):
    """El desglose territorial más fino que tienen las tablas del modelo."""
    dims = {d for t in modelo["tablas"] for d in dimensiones(t)}
    if modelo.get("bloque_por"):
        dims.add(modelo["bloque_por"]["nombre"])
    if (modelo.get("columnas") or {}).get("nombre"):
        dims.add(modelo["columnas"]["nombre"])
    for d, nombre in (("ciudad", "ciudad"), ("municipio", "municipio"), ("departamento", "departamento")):
        if d in dims:
            return nombre
    return por_omision


def _separar_anuales(modelo, registros):
    """Tablas a escribir. Si una tabla mensual tiene además cifras del año (promedio, saldo a fin de año
    o total), esas cifras van a una tabla `<nombre>_anual` sin columna `mes`: así ninguna columna de la
    clave queda nula y las cifras anuales no se mezclan con las de los meses."""
    tablas = []
    for t in modelo["tablas"]:
        tablas.append(t)
        if "mes" not in t.get("_columna", {}):
            continue
        propios = [r for r in registros if r["tabla"] == t["nombre"] and not r["omitido"]]
        anuales = [r for r in propios if r.get("mes") is None]
        if not anuales:
            continue
        anual = {**t, "nombre": f"{t['nombre']}_anual", "titulo": f"{t['titulo']}: cifras anuales",
                 "_columna": {k: v for k, v in t["_columna"].items() if k != "mes"}}
        explicacion = t.get("anual") or (
            "Una cifra por año: el saldo a fin de año o el promedio del año, según la columna `dato`."
            if "dato" in t["_columna"] else "Una cifra por año, la que publica la fuente.")
        anual["descripcion"] = f"{limpiar(t.get('descripcion', ''))} {explicacion}".strip()
        anual["avisos"] = []
        if len(anuales) < len(propios):
            t = tablas[-1] = {**t, "descripcion": f"{limpiar(t.get('descripcion', ''))} "
                              f"Las cifras anuales están en la tabla `{anual['nombre']}`.".strip()}
        else:
            tablas.pop()
        for r in [r for r in registros if r["tabla"] == t["nombre"] and r.get("mes") is None]:
            r["tabla"] = anual["nombre"]
            r.pop("mes", None)
        tablas.append(anual)
    return tablas


def generar_paquete(codigo, modelo, carpeta, cabecera):
    """Escribe un parquet por tabla y devuelve el datapackage. `cabecera`: campos comunes del paquete."""
    for viejo in carpeta.glob("*.parquet"):
        viejo.unlink()
    registros = asignar(codigo, modelo)
    recursos, consultas, advertencias, total = [], [], [], 0
    for t in _separar_anuales(modelo, registros):
        ruta = carpeta / f"{t['nombre']}.parquet"
        n = escribir(t, registros, ruta)
        total += n
        relativa = f"{carpeta.relative_to(RAIZ)}/{ruta.name}"
        dims = t.get("dimensiones", {})
        columna = t.get("_columna", {})
        anios = sorted({r["anio"] for r in registros if r["tabla"] == t["nombre"]})
        prelim = sorted({r["anio"] for r in registros if r["tabla"] == t["nombre"] and r["preliminar"]})
        vars_ = variables(t, registros)
        identidades = comprobar(t, registros)
        rotulo = {v["nombre"]: v["rotulo"] for v in vars_}
        for x in identidades:
            x["texto"] = en_rotulos(x["formula"], t, vars_, x.get("entre", "variable"))
        partes = [{**x, "texto": f"«{rotulo.get(x['parte'], x['parte'])}» es parte de «{rotulo.get(x['de'], x['de'])}»"}
                  for x in t.get("partes", [])]
        campos = [
            {"name": "anio", "type": "integer", "description": "Año."},
            {"name": "variable", "type": "string", "description": "Partida del cuadro. Su nombre y tipo están en la lista de partidas (`x-variables`).",
             "categories": [v["nombre"] for v in vars_]},
            *({"name": d, "type": "string", "description": f"Desglose de la partida por `{d}`. Sus valores se listan debajo.",
               "categories": [{"value": k, "label": e} for k, e in valores.items()]} for d, valores in dims.items()),
            *({"name": d, "type": "integer", "description": ENTEROS[d]}
              if d in ENTEROS else {"name": d, "type": "date", "description": FECHAS[d]} if d in FECHAS else
              {"name": d, "type": "string", "description": f"Desglose por `{d}`, que en la hoja va en las columnas. Sus valores se listan debajo.",
               "categories": [{"value": k, "label": etiquetas.get(k, k)} for k in
                              sorted({r[d] for r in registros if r["tabla"] == t["nombre"] and not r["omitido"]})]}
              for d, etiquetas in ((d, e or {}) for d, e in columna.items())),
            {"name": "valor", "type": "number", "description": "Valor publicado en la unidad del paquete."},
            {"name": "preliminar", "type": "boolean", "description": "La fuente marca el año como preliminar."},
        ]
        recurso = {
            "name": t["nombre"],
            "title": t["titulo"],
            "description": limpiar(t.get("descripcion", "")),
            "path": ruta.name,
            "format": "parquet",
            "mediatype": "application/vnd.apache.parquet",
            "bytes": ruta.stat().st_size,
            "hash": "sha256:" + hashlib.sha256(ruta.read_bytes()).hexdigest(),
            "schema": {"fields": campos, "primaryKey": ["anio", *(d for d in columna if d in ENTEROS or d in FECHAS), "variable",
                                                        *dims, *(d for d in columna if d not in ENTEROS and d not in FECHAS)]},
            "x-periodo": {"inicio": anios[0], "fin": anios[-1], "frecuencia": frecuencia(t),
                          **({"anios_preliminares": prelim} if prelim else {})},
            "x-filas": n,
            "x-notas": [limpiar(x) for x in t.get("notas", []) if isinstance(x, str)],
            "x-variables": vars_,
            "x-identidades": identidades,
            "x-partes": partes,
            "x-sin-desglose": t.get("sin_desglose", []),
            "x-cambio-signo": t.get("cambio_signo", []),
        }
        recursos.append({k: v for k, v in recurso.items() if v not in (None, [], {}, "")})
        primera = next(iter(vars_))["nombre"]
        consultas.append({"titulo": f"Serie de «{vars_[0]['rotulo']}» en la tabla «{t['titulo']}»",
                          "sql": f"select anio, {''.join(d + ', ' for d in dimensiones(t))}valor, preliminar\n"
                                 f"from '{relativa}'\nwhere variable = '{primera}'\norder by all;"})
        ejemplo = next((x for x in identidades if x.get("entre", "variable") == "variable"), None)
        ejemplo = ejemplo or next(iter(identidades), None)
        if ejemplo:
            consultas.append({"titulo": f"Comprobar la relación {ejemplo['texto']}",
                              "sql": _sql_identidad(relativa, t, ejemplo, {
                                  r.get(ejemplo.get("entre", "variable")) for r in registros if r["tabla"] == t["nombre"]
                                  and not r.get("omitido") and r.get("valor") is not None
                                  and all(r.get(d) == v for d, v in ejemplo.get("donde", {}).items())})})
        # Avisos del modelo: decisiones de lectura o errores de la fuente que el usuario debe conocer.
        advertencias.extend(f"En «{t['titulo']}»: {limpiar(x)}" for x in t.get("avisos", []))
        for x in identidades:
            if x["no_cumple"]:
                anios_mal = lista_de_anios([f["anio"] for f in x["no_cumple"]])
                advertencias.append(f"En «{t['titulo']}», la relación {x['texto']} no se cumple {anios_mal}. "
                                    "Es una diferencia de la fuente; el paquete conserva los valores publicados.")
    anios = [r["x-periodo"] for r in recursos]
    p = {
        **cabecera,
        "x-modelo": f"codigo/modelos/{codigo}.yaml",
        "x-territorio": _territorio(modelo, cabecera.get("x-territorio", "nacional")),
        "x-periodo": {"inicio": min(a["inicio"] for a in anios), "fin": max(a["fin"] for a in anios),
                      "frecuencia": " y ".join(dict.fromkeys(frecuencia(t) for t in modelo["tablas"]))},
        "x-filas": total,
        "x-reglas": REGLAS,
        "x-advertencias": advertencias,
        "x-consultas": consultas,
        "resources": recursos,
    }
    return {k: v for k, v in p.items() if v not in (None, [], {})}


REGLAS = [
    "Cuadro contable: sus partidas no forman un árbol de sumas. Hay saldos con signo, resultados en cadena y detalles parciales; use las relaciones declaradas en cada tabla.",
    "Cada tabla tiene su propio archivo parquet. No combine tablas distintas: usan metodologías o estructuras diferentes.",
    "Cada fila es un valor identificado por `anio`, `variable` y las demás columnas de `primaryKey`. Fije o agrupe todas esas columnas en cada consulta.",
    "Para sumar o descomponer, use las relaciones de la tabla (expresiones SQL válidas sobre la tabla pivotada por `variable`, como muestran las consultas de ejemplo).",
    "Tipo de cada variable: «partida» no se descompone en el cuadro; «total o saldo» se obtiene de otras partidas (el paquete guarda el valor publicado); «detalle parcial» cubre solo parte de su total; «indicador» es un cociente o porcentaje y no se suma.",
]


if __name__ == "__main__":
    for codigo in sys.argv[1:]:
        m = cargar(codigo)
        regs = asignar(codigo, m)
        for t in m["tablas"]:
            print(f"== {t['nombre']}: {sum(1 for r in regs if r['tabla'] == t['nombre'] and not r['omitido'])} valores")
            for x in comprobar(t, regs):
                estado = "ok" if not x["no_cumple"] else f"{len(x['no_cumple'])} de {x['comprobada_en']} no cumplen"
                print(f"  {x['formula']}  {x.get('donde', '')}  → {estado}")
                for f in x["no_cumple"][:3]:
                    print("     ", f)
