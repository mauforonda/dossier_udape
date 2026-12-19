# Indicadores de fecundidad, según departamento

## Qué es

Datos anuales de 2024 a 2026, por departamento. Las categorías del cuadro están en `concepto`.

|  |  |
| --- | --- |
| Periodo | 2024–2026, anual |
| Unidad | No declarada por la fuente; vea el título |
| Territorio más detallado | departamento |
| Filas | 90 |
| Tema | social / demografía / censos y proyecciones de población |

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

### Definiciones y notas generales

- Definiciones:
- Tasa Bruta de Natalidad. Indica el número de nacidos vivos por cada 1.000 habitantes durante un año determinado.
- Tasa Global de Fecundidad. Es el número promedio de hijos que tendría una mujer a lo largo de sus años reproductivos.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Nacimientos»:

```sql
select anio, valor
from 'datos/social/demografia/indicadores_fecundidad_departamento/datos.parquet'
where departamento is null
  and concepto = 'Nacimientos'
  and es_agregado = true
order by anio;
```

Comparar por `departamento` en 2026:

```sql
select departamento, valor
from 'datos/social/demografia/indicadores_fecundidad_departamento/datos.parquet'
where concepto = 'Nacimientos'
  and departamento is not null
  and anio = 2026
order by valor desc;
```

Listar valores de `concepto`:

```sql
select distinct concepto
from 'datos/social/demografia/indicadores_fecundidad_departamento/datos.parquet'
order by 1;
```

## Categorías

### `concepto`

- Nacimientos
- Tasa Bruta de Natalidad (Por 1.000)
- Tasa Global de Fecundidad (Hijos por mujer)

## De dónde viene

Cuadro `c03010113` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03010113.htm). Actualizado en la fuente el 2024-10-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Instituto Nacional de Estadística (INE)

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
