# Recaudación por actividad y tipo de impuesto del sector hidrocarburos

## Qué es

Datos anuales de 2000 a 2025, en millones de bolivianos. Las categorías del cuadro están en `concepto`, `medida`.

|  |  |
| --- | --- |
| Periodo | 2000–2025, anual |
| Unidad | En millones de bolivianos |
| Territorio más detallado | nacional |
| Filas | 2530 |
| Tema | macroeconómico / fiscal / recaudaciones renta interna |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `concepto` | string | Categoría o concepto de la fila. |
| `concepto_ruta` | string | Ruta completa de `concepto` con los grupos que la contienen, separados por ' > '. Identifica la categoría sin ambigüedad cuando el nombre se repite. |
| `nivel` | integer | Nivel de profundidad en la jerarquía (1 = más general). |
| `medida` | string | Encabezado de columna del cuadro: qué mide el valor. Los niveles se separan con ' > '. |
| `valor` | number | Valor publicado (en millones de bolivianos). Nulo si la fuente no da un número. |
| `preliminar` | boolean | Verdadero si la fuente marca el dato como preliminar y puede revisarlo. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |

- Cada fila es un valor del cuadro, identificado por: `anio`, `concepto`, `concepto_ruta`, `medida`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Use `concepto_ruta` para filtrar sin ambigüedad cuando `concepto` se repite en distintos grupos.
- Para sumar, filtre `es_agregado = false`.

### Advertencias

- Las filas «TOTAL UPSTREAM», «TOTAL DOWNSTREAM» y «TOTAL RECAUDACIÓN» son la suma de todos los años publicados (2000 a 2025) y por eso no tienen año. Para el total de un año, sume las actividades de ese año.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «REFINACIÓN» (Efectivo):

```sql
select anio, valor, preliminar
from 'datos/macroeconomico/fiscal/recaudacion_actividad_tipo_impuesto_sector_hidrocarburos/datos.parquet'
where concepto_ruta = 'DOWNSTREAM > REFINACIÓN'
  and medida = 'Efectivo'
  and es_agregado = true
order by anio;
```

Listar valores de `concepto_ruta`:

```sql
select distinct concepto_ruta, nivel
from 'datos/macroeconomico/fiscal/recaudacion_actividad_tipo_impuesto_sector_hidrocarburos/datos.parquet'
order by 1;
```

## Categorías

### `concepto` y su jerarquía (`concepto_ruta`)

12 categorías.

- UPSTREAM
  - EXPLORACIÓN Y/O EXPLOTACIÓN
- TOTALUPSTREAM
- DOWNSTREAM
  - REFINACIÓN
  - SUB-TOTAL REFINACIÓN
  - SERVICIOS
  - SUB-TOTAL SERVICIOS
  - TRANSPORTE
  - SUB-TOTAL TRANSPORTE
- TOTAL DOWNSTREAM
- TOTAL RECAUDACIÓN

### `medida`

- IVA > Efectivo
- IVA > Valores
- IT > Efectivo
- IT > Valores
- IUE > Efectivo
- IUE > Valores
- IUE-REMESAS > Efectivo
- IUE-REMESAS > Valores
- RC-IVA > Efectivo
- RC-IVA > Valores
- IDH Efectivo
- IEHD > Efectivo
- IEHD > Valores
- SURTAX > Efectivo
- SURTAX > Valores
- CONCEPTOS VARIOS > Efectivo
- CONCEPTOS VARIOS > Valores
- FACILIDADES DE PAGO > Efectivo
- FACILIDADES DE PAGO > Valores
- IMPUESTO AUXILIAR > Efectivo
- IMPUESTO AUXILIAR > Valores
- Efectivo
- Valores

## De dónde viene

Cuadro `c01030403` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01030403.htm). Actualizado en la fuente el 2026-10-23; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Elaborado por UDAPE con datos del Servicio de Impuestos Nacionales (SIN).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
