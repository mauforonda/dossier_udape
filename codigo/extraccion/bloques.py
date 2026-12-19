"""Divide la rejilla de un cuadro en bloques: título, encabezado y cuerpo; y separa las notas.

Una hoja suele repetir título y encabezado cada diez años. Cada repetición es un bloque.
"""

import collections
import re
from dataclasses import dataclass, field

from comun import limpiar, slug
from valores import faltante, parece_numero, tiempo

ES_AREA = re.compile(r"^[ÁA]REA\s+(?:MACROECON|SECTORIAL|SOCIAL)", re.I)
ES_NOTA = re.compile(
    r"^(?:fuentes?\b|nota(?:s)?\b|elaboraci|definici|\(\s*(?:\d{1,2}|[a-zA-Z]{1,2}|\*+)\s*\)\s*[:.\-]?\s*\S|"
    r"\*+|n\.?\s?[de]\.?\s*:|\d{1,2}/\s|[a-z]/\s|p/|\(p\)|-\s?datos|s/d\s*[:=])",
    re.I,
)


ES_CODIGO = re.compile(r"^(?:ciiu|c[oó]digo|n[°º]\.?$|nro\.?$)", re.I)
ROTULO_DE_PANEL = re.compile(r"^(?:per[ií]odo|periodo|a[ñn]os?|mes(?:es)?|fecha|detalle)$", re.I)


@dataclass
class Bloque:
    titulo: list = field(default_factory=list)  # líneas de título
    encabezado: list = field(default_factory=list)  # filas (dict col -> Celda)
    cuerpo: list = field(default_factory=list)
    v: int = 1  # primera columna de valores


def textos(fila):
    return [(j, c) for j, c in sorted(fila.items()) if c.texto or c.sup]


def es_valor(texto):
    return parece_numero(texto.strip()) or faltante(texto) is not None


def es_anio(texto):
    t = tiempo(texto)
    return bool(t) and bool(re.search(r"(19|20)\d\d", texto))


def visibles(tablas):
    """Filas de todas las tablas. Las ocultas se incluyen y quedan marcadas en cada celda."""
    filas = []
    for t in tablas:
        for f in t:
            fila = dict(f)
            # Filas de marcas de control: la misma letra suelta en cada columna.
            marcas = [c.texto for c in fila.values() if c.texto]
            if len(marcas) >= 3 and len(set(marcas)) == 1 and re.fullmatch(r"[a-z]", marcas[0]):
                fila = {}
            filas.append(fila)
    return filas


def primera_columna_de_valores(filas):
    """Columna donde empiezan los valores: la primera con suficientes números que no son años."""
    num = collections.Counter()
    txt = collections.Counter()
    # Columnas de códigos: son rótulos aunque contengan números.
    codigos = {j for f in filas for j, c in textos(f) if ES_CODIGO.match(c.texto)}
    for f in filas:
        for j, c in textos(f):
            if j in codigos:
                continue
            t = c.texto
            if es_valor(t) and not es_anio(t):
                num[j] += 1
            elif t and not es_anio(t):
                txt[j] += 1
    if not num:
        return None
    tope = max(num.values())
    for j in sorted(num):
        if j == 0 and txt[j] >= num[j] * 0.5:
            continue
        if num[j] >= max(2, 0.2 * tope) and num[j] > txt[j] * 0.7:
            return j
    return max(1, min(num))


def es_rotulo_ancho(fila):
    """Fila con un único texto que cruza el cuadro (combinado o centrado en medio de la hoja)."""
    t = textos(fila)
    if len(t) != 1:
        return False
    c = t[0][1]
    if es_anio(c.texto):
        # Un año solo en medio de la hoja separa los grupos de filas.
        return c.col >= 1
    centrado = c.negrita and c.col > 2 and len(c.texto) > 15
    return (c.ancho >= 3 or centrado) and not es_valor(c.texto)


def _con_anios(encabezado, v):
    return any(sum(es_anio(c.texto) for j, c in textos(f) if j >= v) >= 2 for f in encabezado)


def _tipo(fila, v):
    """vacia | datos | encabezado | etiqueta | nota"""
    t = textos(fila)
    if not t:
        return "vacia"
    valores = [c for j, c in t if j >= v and c.texto]
    izquierda = [c for j, c in t if j < v]
    primero = t[0][1].texto
    numericos = [c for c in valores if es_valor(c.texto)]
    # "(2)" suelto entre rótulos es una llamada a nota, no un número negativo.
    if numericos and len(valores) > len(numericos) and all(re.fullmatch(r"\(\d{1,2}\)", c.texto) for c in numericos):
        numericos = []
    if numericos:
        anios = [c for c in valores if es_anio(c.texto)]
        # Una fila de años en las columnas de valores es un encabezado.
        if len(anios) == len(valores):
            nums = [int(re.search(r"(19|20)\d\d", c.texto)[0]) for c in anios]
            en_serie = all(0 <= b - a <= 25 for a, b in zip(nums, nums[1:])) and (
                len(nums) > 1 or not izquierda or any(c.negrita for c in izquierda)
            )
            # Grupos que repiten los años ("1ra. dosis 2016-2023, 2da. dosis 2016-2023").
            if en_serie or (len(nums) > 2 and all(c.negrita for c in anios)):
                return "encabezado"
        # "2015 | Total | 2016" : encabezado que mezcla años y texto.
        if anios and len(anios) == len(numericos) and len(valores) > len(numericos) and all(
            c.negrita for c in valores
        ):
            return "encabezado"
        return "datos"
    if ES_NOTA.match(primero) and (t[0][0] < v):
        return "nota"
    if valores:
        return "encabezado"
    return "etiqueta"


def corregir_anios(filas):
    """Encabezados de años con formato numérico ("1.990", "1984,000") a su forma simple."""
    for f in filas:
        celdas = [c for j, c in textos(f) if j > 0 and c.texto]
        partes = [re.fullmatch(r"((?:19|20)\d\d|[12]\.\d{3})(?:,0+)?(\s*\(p\))?", c.texto) for c in celdas]
        if len(celdas) < 3 or not all(partes):
            continue
        anios = [int(m[1].replace(".", "")) for m in partes]
        if all(b - a == 1 for a, b in zip(anios, anios[1:])) and 1900 <= anios[0] <= 2035:
            for c, m, a in zip(celdas, partes, anios):
                c.texto = f"{a}{m[2] or ''}"


def corregir_anios_sueltos(filas):
    """Resuelve filas con un único número que parece un año.

    Encima de un encabezado de años es una cifra suelta y se quita. En otro lugar,
    "2.012" separa los grupos de filas de ese año.
    """
    llenas = [(n, textos(f)) for n, f in enumerate(filas) if textos(f)]
    for k, (n, t) in enumerate(llenas):
        if len(t) != 1 or t[0][0] == 0 or not re.fullmatch(r"(?:19|20)\d\d|2\.0\d\d", t[0][1].texto):
            continue
        siguientes = [x for _, x in llenas[k + 1 : k + 3]]
        if any(sum(es_anio(c.texto) for _, c in x) >= 3 for x in siguientes):
            filas[n] = {}
        else:
            t[0][1].texto = t[0][1].texto.replace(".", "")


def separar_paneles(tramo):
    """Un cuadro impreso en dos mitades lado a lado repite la columna de rótulos."""
    for f in tramo:
        t = textos(f)
        if not t or t[0][0] != 0 or not ROTULO_DE_PANEL.match(t[0][1].texto):
            continue
        cortes = [j for j, c in t[1:] if c.texto.lower() == t[0][1].texto.lower() and j >= 2]
        if cortes:
            limites = [0, *cortes, 10**6]
            paneles = []
            for a, b in zip(limites, limites[1:]):
                panel = []
                for fila in tramo:
                    t_fila = textos(fila)
                    ancha = len(t_fila) == 1 and t_fila[0][1].ancho > cortes[0]
                    if ancha:
                        # Títulos y notas valen para todos los paneles.
                        panel.append(fila)
                    else:
                        panel.append({j - a: c for j, c in fila.items() if a <= j < b})
                paneles.append(panel)
            return paneles
    return [tramo]


def dividir(filas, v_fijo=None):
    """Devuelve (bloques, lineas_de_nota, avisos)."""
    corregir_anios(filas)
    corregir_anios_sueltos(filas)
    v_global = v_fijo or primera_columna_de_valores(filas)
    if v_global is None:
        return [], [], ["el cuadro no tiene valores numéricos"]

    # 1. Tramos separados por la línea "ÁREA ...", que repite cada bloque.
    tramos, actual = [], []
    for f in filas:
        t = textos(f)
        if t and ES_AREA.match(t[0][1].texto):
            if actual:
                tramos.append(actual)
            actual = []
            continue
        actual.append(f)
    tramos.append(actual)
    tramos = [p for t in tramos for p in separar_paneles(t)]

    bloques, notas, avisos = [], [], []
    for tramo in tramos:
        v = primera_columna_de_valores(tramo)
        if v is not None and v_fijo:
            v = v_fijo
        if v is None:
            # Tramo sin valores: solo texto (notas o un título suelto).
            for f in tramo:
                if textos(f):
                    notas.append((len(bloques), " ".join(c.texto for _, c in textos(f))))
            continue
        estado, b, pendientes = "titulo", Bloque(v=v), []
        for f in tramo:
            tipo = _tipo(f, b.v)
            if tipo == "vacia":
                continue
            # Dentro del cuerpo, un texto solo nunca cambia las columnas: es un subtítulo.
            if tipo == "encabezado" and estado == "cuerpo" and len(textos(f)) == 1:
                tipo = "etiqueta"
            linea = " ".join(c.texto for _, c in textos(f))
            # Bajo un encabezado de años, un texto ancho es un subtítulo del cuerpo.
            if tipo in ("encabezado", "datos") and es_rotulo_ancho(f) and (
                estado == "cuerpo"
                or (
                    estado == "encabezado"
                    and _con_anios(b.encabezado, b.v)
                    # Un año suelto bajo años completa un hueco del encabezado.
                    and not es_anio(textos(f)[0][1].texto)
                )
                or (
                    estado == "encabezado"
                    and es_anio(textos(f)[0][1].texto)
                    and not _con_anios(b.encabezado, b.v)
                    and any(len(textos(x)) >= 3 for x in b.encabezado)
                )
            ):
                tipo = "etiqueta"
            if estado == "titulo":
                if tipo == "datos":
                    b.cuerpo.append(f)
                    estado = "cuerpo"
                elif tipo == "encabezado":
                    b.encabezado.append(f)
                    estado = "encabezado"
                else:
                    b.titulo.append(linea)
            elif estado == "encabezado":
                if tipo == "datos":
                    b.cuerpo.append(f)
                    estado = "cuerpo"
                elif tipo == "encabezado":
                    b.encabezado.append(f)
                elif tipo == "nota":
                    # "(En porcentaje)" bajo el encabezado.
                    b.cuerpo.append(f) if linea.startswith("(En") else notas.append((len(bloques), linea))
                else:
                    b.cuerpo.append(f)
            elif estado == "cuerpo":
                if tipo == "datos":
                    b.cuerpo.append(f)
                elif tipo == "nota":
                    notas.append((len(bloques), linea))
                    estado = "notas"
                    pendientes = []
                elif tipo == "encabezado":
                    # Cambian las columnas: bloque nuevo con el mismo título.
                    bloques.append(b)
                    previas = []
                    anteriores = b.encabezado
                    # Las etiquetas finales (p. ej. un nuevo subtítulo) pasan al bloque nuevo.
                    while b.cuerpo and _tipo(b.cuerpo[-1], b.v) == "etiqueta":
                        previas.insert(0, b.cuerpo.pop())
                    nuevo = [" ".join(c.texto for _, c in textos(x)) for x in previas]
                    b = Bloque(titulo=(b.titulo + nuevo) if nuevo else list(b.titulo), v=b.v)
                    # Un subencabezado sin años (Madres, Padres) conserva los años de arriba.
                    if not _con_anios([f], b.v) and len(textos(f)) >= 2:
                        con_anios = [x for x in anteriores if _con_anios([x], b.v)]
                        cubiertas = {k for x in con_anios for j, c in textos(x) for k in range(j, j + c.ancho)}
                        grupos = any(c.ancho > 1 for x in con_anios for _, c in textos(x)) or all(
                            c.ancho >= 3 for j, c in textos(f) if j >= b.v
                        )
                        if con_anios and grupos and all(j in cubiertas for j, _ in textos(f) if j >= b.v):
                            b.encabezado.extend(con_anios)
                    b.encabezado.append(f)
                    estado = "encabezado"
                else:
                    b.cuerpo.append(f)
            elif estado == "notas":
                if tipo == "datos":
                    if pendientes:
                        b.cuerpo.extend(pendientes)
                        pendientes = []
                    b.cuerpo.append(f)
                    estado = "cuerpo"
                elif tipo == "encabezado" and len([1 for j, c in textos(f) if j >= b.v]) >= 2:
                    # Segundo cuadro en la misma hoja, sin línea "ÁREA".
                    bloques.append(b)
                    titulo = [" ".join(c.texto for _, c in textos(x)) for x in pendientes]
                    notas = [(k, n) for k, n in notas if n not in titulo]
                    b = Bloque(titulo=titulo or list(b.titulo), v=b.v)
                    b.encabezado.append(f)
                    pendientes = []
                    estado = "encabezado"
                else:
                    notas.append((len(bloques), linea))
                    primera = textos(f)[0][1]
                    if tipo == "etiqueta" and primera.negrita and not ES_NOTA.match(linea):
                        pendientes.append(f)
                    elif ES_NOTA.match(linea):
                        pendientes = []
        if b.cuerpo:
            bloques.append(b)
        else:
            notas.extend((len(bloques), t) for t in b.titulo)

    # Un bloque sin encabezado continúa el anterior.
    for anterior, b in zip(bloques, bloques[1:]):
        if not b.encabezado:
            b.encabezado = anterior.encabezado
            if not b.titulo:
                b.titulo = anterior.titulo
    return bloques, [(k, limpiar(n)) for k, n in notas if slug(n)], avisos

