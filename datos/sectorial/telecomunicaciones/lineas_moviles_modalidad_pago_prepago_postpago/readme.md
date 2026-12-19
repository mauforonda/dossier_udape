# Líneas móviles según modalidad de pago (prepago y postpago)

## Qué es

Datos anuales de 2006 a 2025, en número de líneas móviles. Las categorías del cuadro están en `concepto`.

|  |  |
| --- | --- |
| Periodo | 2006–2025, anual |
| Unidad | En número de líneas móviles |
| Territorio más detallado | nacional |
| Filas | 60 |
| Tema | sectorial / telecomunicaciones / actividad telecomunicaciones |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `concepto` | string | Categoría o concepto de la fila. |
| `valor` | integer | Valor publicado (en número de líneas móviles). Nulo si la fuente no da un número. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |

- Cada fila es un valor del cuadro, identificado por: `anio`, `concepto`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Para sumar, filtre `es_agregado = false`.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Total»:

```sql
select anio, valor
from 'datos/sectorial/telecomunicaciones/lineas_moviles_modalidad_pago_prepago_postpago/datos.parquet'
where concepto = 'Total'
  and es_agregado = true
order by anio;
```

Comparar por `concepto` en 2025:

```sql
select concepto, valor
from 'datos/sectorial/telecomunicaciones/lineas_moviles_modalidad_pago_prepago_postpago/datos.parquet'
where not es_agregado
  and concepto is not null
  and anio = 2025
order by valor desc;
```

Listar valores de `concepto`:

```sql
select distinct concepto
from 'datos/sectorial/telecomunicaciones/lineas_moviles_modalidad_pago_prepago_postpago/datos.parquet'
order by 1;
```

## Categorías

### `concepto`

- Prepago
- Postpago
- Total

## De dónde viene

Cuadro `c02050105` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c02050105.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Autoridad de Regulación y Fiscalización de Telecomunicaciones y Transportes (ATT).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
