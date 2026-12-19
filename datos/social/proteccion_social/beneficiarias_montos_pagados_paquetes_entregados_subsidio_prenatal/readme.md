# Beneficiarias, montos pagados y paquetes entregados del subsidio prenatal universal por la vida, según departamento

## Qué es

Datos anuales de 2015 a 2025, por departamento. Las categorías del cuadro están en `concepto`.

|  |  |
| --- | --- |
| Periodo | 2015–2025, anual |
| Unidad | No declarada por la fuente; vea el título |
| Territorio más detallado | departamento |
| Filas | 300 |
| Tema | social / protección social / indicadores de protección social |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `departamento` | string | Departamento de Bolivia. |
| `concepto` | string | Categoría o concepto de la fila. |
| `valor` | number | Valor publicado. Nulo si la fuente no da un número. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |

- Cada fila es un valor del cuadro, identificado por: `anio`, `departamento`, `concepto`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Para sumar, filtre `es_agregado = false`.
- Las filas con `departamento` nulo son del ámbito nacional (total o promedio publicado por la fuente); no las sume con las de los departamentos.

### Advertencias

- Algunos totales nacionales no coinciden con la suma de los departamentos; esos se conservan como filas con `departamento` nulo.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «BENEFICIARIAS» (Beni):

```sql
select anio, valor
from 'datos/social/proteccion_social/beneficiarias_montos_pagados_paquetes_entregados_subsidio_prenatal/datos.parquet'
where departamento = 'Beni'
  and concepto = 'BENEFICIARIAS'
  and es_agregado = false
order by anio;
```

Comparar por `departamento` en 2025:

```sql
select departamento, valor
from 'datos/social/proteccion_social/beneficiarias_montos_pagados_paquetes_entregados_subsidio_prenatal/datos.parquet'
where concepto = 'BENEFICIARIAS'
  and departamento is not null
  and anio = 2025
order by valor desc;
```

Listar valores de `concepto`:

```sql
select distinct concepto
from 'datos/social/proteccion_social/beneficiarias_montos_pagados_paquetes_entregados_subsidio_prenatal/datos.parquet'
order by 1;
```

## Categorías

### `concepto`

- BENEFICIARIAS
- MONTOS PAGADOS (En millones de Bs)
- PAQUETES ENTREGADOS

## De dónde viene

Cuadro `c03070106` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03070106.htm). Actualizado en la fuente el 2026-10-01; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Ministerio de Salud y Deportes (MSD).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
