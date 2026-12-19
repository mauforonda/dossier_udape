# Casos atendidos en conciliación extrajudicial por los servicios integrales de justicia plurinacional

## Qué es

Datos anuales de 2012 a 2024, por departamento. Las categorías del cuadro están en `concepto`.

|  |  |
| --- | --- |
| Periodo | 2012–2024, anual |
| Unidad | No declarada por la fuente; vea el título |
| Territorio más detallado | departamento |
| Filas | 130 |
| Tema | social / justicia y seguridad / justicia |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `departamento` | string | Departamento de Bolivia. |
| `concepto` | string | Categoría o concepto de la fila. |
| `valor` | integer | Valor publicado. Nulo si la fuente no da un número. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |

- Cada fila es un valor del cuadro, identificado por: `anio`, `departamento`, `concepto`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Para sumar, filtre `es_agregado = false`.
- Las filas con `departamento` nulo son del ámbito nacional (total o promedio publicado por la fuente); no las sume con las de los departamentos.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Total»:

```sql
select anio, valor
from 'datos/social/justicia_y_seguridad/casos_atendidos_conciliacion_extrajudicial_servicios_integrales/datos.parquet'
where departamento is null
  and concepto = 'Total'
  and es_agregado = true
order by anio;
```

Listar valores de `concepto`:

```sql
select distinct concepto
from 'datos/social/justicia_y_seguridad/casos_atendidos_conciliacion_extrajudicial_servicios_integrales/datos.parquet'
order by 1;
```

## Categorías

### `concepto`

- Tarija
- Santa Cruz
- Beni
- Pando
- Total

## De dónde viene

Cuadro `c03080108` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03080108.htm). Actualizado en la fuente el 2026-10-01; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Ministerio de Justicia y Transparencia Institucional (MJTI).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
