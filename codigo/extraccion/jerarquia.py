"""Reconstruye la jerarquía implícita de las filas de un cuadro a partir de sus sumas.

La forma de la hoja (sangría, negrita, subtítulos) no siempre dice qué fila contiene
a cuál: hay totales debajo de su detalle ("A. Total" tras los departamentos),
totales encima sin sangría (un balance) y resultados que se acumulan (un estado
de ganancias). Las cifras sí lo dicen: con decenas de columnas, que una fila sea
la suma exacta de otras vecinas no es casualidad.

Relaciones que se reconocen, solo para filas con aspecto de total:
  abajo    total = suma de las filas contiguas anteriores
  arriba   total = suma de las filas contiguas siguientes
  cadena   total = total anterior + las filas entre ambos (no anida)
"""

import collections
import re
from dataclasses import dataclass, field

TOTAL = re.compile(r"\b(total|sub-?total|resultado|saldo|super[aá]vit|d[eé]ficit|balance)\b", re.I)
# Límites de la búsqueda: las listas muy largas son territoriales y no necesitan sumas.
MAX_FILAS, MAX_SUMANDOS = 400, 60

# Resultados y saldos: se calculan con otras filas, no son detalle de un total.
RESULTADO = re.compile(r"^\W*(?:sup\b|sup[\s.(]|super[aá]vit|d[eé]ficit|resultado|saldo)", re.I)
PARCIAL = re.compile(r"^\W*(?:del cual|de los cuales|de la cual|de las cuales)\b", re.I)

RESTA = re.compile(r"^\s*(?:\(\s*-\s*\)|menos\b)", re.I)


@dataclass
class Fila:
    clave: tuple  # (bloque, fila)
    secciones: list  # rótulos sin cifras que la contienen
    rotulo: str | None  # None: el rótulo pasó a una dimensión o era "Total"
    valores: dict  # columna -> valor
    negrita: bool
    sangria: float
    total: bool
    visual: "Fila | None" = None  # fila con cifras bajo la que aparece
    hijos: list = field(default_factory=list)
    derivado: bool = False  # total de cadena

    @property
    def parece_total(self):
        return self.negrita or self.total or bool(self.rotulo and TOTAL.search(self.rotulo)) or bool(self.hijos)


@dataclass
class Resultado:
    rutas: dict  # clave -> rótulos
    agregados: set  # claves de filas que son total de otras
    sin_resolver: list  # (rótulo, columnas donde no cuadra, proporción que cuadra)
    relaciones: int = 0


def _decimales(valores):
    d = 0
    for v in valores:
        s = f"{v:.8f}".rstrip("0")
        d = max(d, len(s.split(".")[1]))
    return d


class Sumas:
    """Comparaciones con la tolerancia del redondeo con que la hoja escribe cada total."""

    def __init__(self):
        self._paso = {}

    def paso(self, fila):
        if id(fila) not in self._paso:
            self._paso[id(fila)] = 10.0 ** -_decimales(fila.valores.values())
        return self._paso[id(fila)]

    def comparar(self, padre, hijos, signos=None):
        """(columnas comparables, columnas que cuadran, columnas que no cuadran)."""
        signos = signos or [1] * len(hijos)
        n, bien, mal = 0, 0, []
        for col, v in padre.valores.items():
            partes = [s * h.valores[col] for s, h in zip(signos, hijos) if col in h.valores]
            if not partes:
                continue
            n += 1
            tol = self.paso(padre) * (len(partes) + 1) / 2 + max(abs(v) * 1e-9, 1e-9)
            if abs(sum(partes) - v) <= tol:
                bien += 1
            else:
                mal.append(col)
        return n, bien, mal

    def cuadra(self, padre, hijos, estricta=False):
        """¿Es el padre la suma de los hijos? Prueba restar los rótulos "Menos ..." o "(-) ...".

        `estricta`: para filas sin aspecto de total, exige muchas columnas y ninguna excepción.
        """
        opciones = [[1] * len(hijos)]
        if any(h.rotulo and RESTA.match(h.rotulo) for h in hijos):
            opciones.append([-1 if h.rotulo and RESTA.match(h.rotulo) else 1 for h in hijos])
        informativas = sum(1 for v in padre.valores.values() if v)
        if not informativas:
            return False
        for signos in opciones:
            n, bien, _ = self.comparar(padre, hijos, signos)
            if estricta:
                if bien == n and sum(1 for v in padre.valores.values() if v) >= 8:
                    if sum(1 for h in hijos if any(h.valores.values())) >= 2:
                        return True
                continue
            # Se admite que la propia fuente no cuadre en una columna (o en pocas de ellas).
            admitidas = max(int(0.15 * n), 1 if n >= 5 else 0)
            if not n or n - bien > admitidas:
                continue
            con_cifra = sum(
                1 for c, v in padre.valores.items() if v and any(h.valores.get(c) for h in hijos)
            )
            # Con pocas columnas se exige que cuadren todas y que haya varios sumandos.
            if con_cifra >= 3 or (bien == n and con_cifra >= 1 and len(hijos) >= 3):
                return True
        return False


def _abajo(raices, sumas, estricta):
    for j, padre in enumerate(raices):
        if padre.hijos or not (estricta or padre.parece_total) or not any(padre.valores.values()):
            continue
        for i in range(j - 2, max(-1, j - MAX_SUMANDOS), -1):
            hijos = raices[i:j]
            if any(hijos[0].valores.values()) and sumas.cuadra(padre, hijos, estricta):
                return padre, hijos
    return None


def _arriba(raices, sumas, estricta):
    for i in range(len(raices) - 3, -1, -1):
        padre = raices[i]
        if padre.hijos or not (estricta or padre.parece_total) or not any(padre.valores.values()):
            continue
        mejor, primera = None, raices[i + 1].sangria
        for j in range(i + 2, min(len(raices), i + MAX_SUMANDOS) + 1):
            ultimo = raices[j - 1]
            # El detalle sangrado termina donde la sangría vuelve atrás.
            if primera > padre.sangria + 3 and ultimo.sangria < primera - 3:
                break
            if any(ultimo.valores.values()) and sumas.cuadra(padre, raices[i + 1 : j], estricta):
                mejor = raices[i + 1 : j]
        if mejor:
            return padre, mejor
    return None


def _cadena(raices, sumas):
    """Marca los resultados que suman el resultado anterior y las filas intermedias."""
    derivados, previo = 0, None
    for j, fila in enumerate(raices):
        if not fila.parece_total:
            continue
        if previo is not None and j - previo >= 2 and not fila.hijos:
            if sumas.cuadra(fila, raices[previo:j]):
                fila.derivado = True
                derivados += 1
        previo = j
    return derivados


def resolver(filas):
    """Jerarquía de las filas de un grupo (mismas columnas), en el orden de la hoja."""
    if len(filas) > MAX_FILAS:
        return None
    sumas = Sumas()
    visuales = collections.defaultdict(list)
    for f in filas:
        if f.visual is not None:
            visuales[id(f.visual)].append(f)
    por_id = {id(f): f for f in filas}
    sacadas = 0
    for p, hijos in list(visuales.items()):
        ajenas = [h for h in hijos if h.rotulo and RESULTADO.match(h.rotulo)]
        resto = [h for h in hijos if h not in ajenas]
        if ajenas and resto and not sumas.cuadra(por_id[p], hijos) and sumas.cuadra(por_id[p], resto):
            for h in ajenas:
                h.visual = None
            visuales[p] = resto
            sacadas += len(ajenas)
    cuadran = {p for p, hijos in visuales.items() if sumas.cuadra(por_id[p], hijos)}
    fallan = set(visuales) - cuadran
    sueltos = any(f.total and id(f) not in visuales and f.visual is None and f.secciones for f in filas)
    if not fallan and not sueltos and not sacadas and not any(f.total and id(f) not in visuales for f in filas):
        return None

    # 1. Se conservan las relaciones visuales que cuadran.
    for p in cuadran:
        por_id[p].hijos = list(visuales[p])
    asignadas = {id(h) for p in cuadran for h in visuales[p]}
    relaciones = 0
    # 2. Entre las demás se buscan totales debajo, encima y en cadena.
    while True:
        raices = [f for f in filas if id(f) not in asignadas]
        # Primero las filas con aspecto de total; después, solo las relaciones muy claras.
        hallada = (
            _abajo(raices, sumas, False)
            or _arriba(raices, sumas, False)
            or _arriba(raices, sumas, True)
            or _abajo(raices, sumas, True)
        )
        if not hallada:
            break
        padre, hijos = hallada
        padre.hijos = list(hijos)
        asignadas |= {id(h) for h in hijos}
        relaciones += 1
    derivados = _cadena([f for f in filas if id(f) not in asignadas], sumas)
    if not relaciones and not derivados and not sacadas:
        return None

    explicadas = {id(f) for f in filas if f.hijos or f.derivado} | asignadas
    # 3. Una relación visual que no cuadra se conserva si las cifras no proponen otra.
    for p in fallan:
        grupo = [por_id[p], *visuales[p]]
        # Si solo se separaron resultados, no hay otra propuesta: se conservan todas.
        sin_otra = not relaciones and not derivados
        if sin_otra or not any(id(x) in explicadas for x in grupo):
            por_id[p].hijos = list(visuales[p])
            asignadas |= {id(h) for h in visuales[p]}

    # 4. Rutas: de las raíces hacia las hojas.
    rutas = {}

    def comun(hijos):
        prefijo = hijos[0].secciones
        for h in hijos[1:]:
            n = 0
            while n < min(len(prefijo), len(h.secciones)) and prefijo[n] == h.secciones[n]:
                n += 1
            prefijo = prefijo[:n]
        return list(prefijo)

    def bajar(fila, base):
        if fila.hijos:
            # Un total no queda dentro de un subtítulo que solo cubre parte de su detalle.
            dentro = comun(fila.hijos)
            secciones = fila.secciones if fila.secciones == dentro[: len(fila.secciones)] else dentro
        else:
            secciones = fila.secciones
        propia = base if base is not None else list(secciones)
        ruta = propia + ([fila.rotulo] if fila.rotulo else [])
        rutas[fila.clave] = ruta
        for h in fila.hijos:
            # Los subtítulos entre el total y la fila se mantienen.
            intermedias = [s for s in h.secciones if s not in ruta and s not in secciones]
            bajar(h, ruta + intermedias)

    for f in filas:
        if id(f) not in asignadas:
            bajar(f, None)

    sin_resolver = []
    for f in filas:
        if f.hijos:
            n, bien, mal = sumas.comparar(f, f.hijos)
            if mal and not sumas.cuadra(f, f.hijos):
                sin_resolver.append((f.rotulo or "Total", mal, bien / n))
    agregados = {f.clave for f in filas if f.hijos or f.derivado}
    return Resultado(rutas, agregados, sin_resolver, relaciones + derivados)
