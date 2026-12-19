# Número de universidades privadas y número de docentes, por departamento

## Qué es

Datos anuales de 2001 a 2016, en número (según el título), por departamento. Las categorías del cuadro están en `concepto`.

|  |  |
| --- | --- |
| Periodo | 2001–2016, anual |
| Unidad | Número (según el título) |
| Territorio más detallado | departamento |
| Filas | 160 |
| Tema | social / educación / educación superior |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `departamento` | string | Departamento de Bolivia. |
| `concepto` | string | Categoría o concepto de la fila. |
| `valor` | integer | Valor publicado (número (según el título)). Nulo si la fuente no da un número. |
| `preliminar` | boolean | Verdadero si la fuente marca el dato como preliminar y puede revisarlo. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |

- Cada fila es un valor del cuadro, identificado por: `anio`, `departamento`, `concepto`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Para sumar, filtre `es_agregado = false`.
- Las filas con `departamento` nulo son del ámbito nacional (total o promedio publicado por la fuente); no las sume con las de los departamentos.

### Definiciones y notas generales

- Nota: Datos actualizados a junio de 2017.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Número de universidades privadas»:

```sql
select anio, valor, preliminar
from 'datos/social/educacion/numero_universidades_privadas_numero_docentes_departamento/datos.parquet'
where departamento is null
  and concepto = 'Número de universidades privadas'
  and es_agregado = true
order by anio;
```

Listar valores de `concepto`:

```sql
select distinct concepto
from 'datos/social/educacion/numero_universidades_privadas_numero_docentes_departamento/datos.parquet'
order by 1;
```

## Categorías

### `concepto`

- Número de universidades privadas
- Número de docentes

## De dónde viene

Cuadro `c03030510` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03030510.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Ministerio de Educación (ME).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
