"""Correcciones por cuadro para los casos que las reglas generales no resuelven.

codigo/ajustes.json: {"<codigocuadro>" o "<prefijo>*": {clave: valor}}. Claves admitidas:
  motivo                  por qué existe el ajuste (obligatorio)
  decimal                 "," o "."
  primera_columna_valores índice de la primera columna con valores
  omitir_filas            índices de fila de la rejilla que no se leen
  columnas_omitidas       índices de columna que no se leen
  renombrar               {columna de salida: nombre nuevo}
  rotulos_raiz            expresiones regulares de rótulos que no cuelgan de ninguno
  sangrias                {expresión regular: puntos} para rótulos con la sangría mal puesta
  titulo                  título que reemplaza al del catálogo
  paquete                 nombre de carpeta del paquete
  descripciones           {columna: descripción}
  advertencias            lista de textos que se agregan a las advertencias del paquete
  no_sumable              texto: los valores son promedios, tasas o umbrales; no se comprueban sumas
  jerarquia_revisada      {ruta: explicación}: total cuyo detalle no suma, revisado contra el HTML
  corregir_celdas         [{tabla, fila, col, de, a}]: erratas de la fuente, o rótulos que impiden leer la
                          estructura (p. ej. «Total nuevas» por «Total»); `de` debe coincidir y `motivo` dice cuál es el caso.
                          {tabla, insertar_antes, texto} agrega una fila con ese rótulo (p. ej. un año)
  revisado                texto: el cuadro se revisó a mano contra el HTML y las señales de
                          codigo/evaluacion/evaluacion.py (totales que no cuadran, cifras sin leer) están
                          explicadas; no cambia el paquete
"""

import json
from functools import cache

from comun import CODIGO


@cache
def _todos():
    ruta = CODIGO / "ajustes.json"
    return json.loads(ruta.read_text(encoding="utf-8")) if ruta.exists() else {}


def ajustes_de(codigo):
    """Une los ajustes por prefijo ("c010101*") con los del cuadro, que mandan."""
    r = {}
    for clave, valor in _todos().items():
        if clave.endswith("*") and codigo.startswith(clave[:-1]):
            r.update(valor)
    r.update(_todos().get(codigo, {}))
    return r
