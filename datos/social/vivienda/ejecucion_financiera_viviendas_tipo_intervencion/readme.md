# Ejecución financiera en viviendas, por tipo de intervención

## Qué es

Datos anuales de 2007 a 2025, en millones de bolivianos, por departamento. Las categorías del cuadro están en `concepto`.

|  |  |
| --- | --- |
| Periodo | 2007–2025, anual |
| Unidad | En millones de bolivianos |
| Territorio más detallado | departamento |
| Filas | 513 |
| Tema | social / vivienda / vivienda y servicios básicos |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `departamento` | string | Departamento de Bolivia. |
| `concepto` | string | Categoría o concepto de la fila. |
| `valor` | number | Valor publicado (en millones de bolivianos). Nulo si la fuente no da un número. |
| `preliminar` | boolean | Verdadero si la fuente marca el dato como preliminar y puede revisarlo. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |
| `notas` | string | Identificadores de las notas al pie que se aplican a la fila, separados por comas. |

- Cada fila es un valor del cuadro, identificado por: `anio`, `departamento`, `concepto`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Para sumar, filtre `es_agregado = false`.
- Las filas de total de la fuente que coinciden con la suma de los departamentos se retiraron: obtenga el total sumando.

### Notas al pie

La columna `notas` indica las filas que llevan cada nota marcada; las demás valen para todo el cuadro.

- Incluye información de:
- (2) Incluye desembolsos del PVS que se incorporaron como parte de la ejecución de viviendas cualitativas.

### Definiciones y notas generales

- PVS - Programa de Vivienda Social y Solidaria ejecutó proyectos desde 2006 a 2014.
- UEVE - Unidad Ejecutora de Viviendas de Emergencia ejecutó proyectos entre 2012 y 2014.
- AEVIVIENDA - Agencia Estatal de Vivienda ejecutó proyectos entre 2013 y 2024.
- Nota: Vivienda nueva incluye viviendas construidas y reposición de viviendas por emergencia provocadas por desastres y comunidades urbanas.
- Vivienda cualitativa incluye mejoramiento, ampliación y renovación de viviendas.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Beni»:

```sql
select anio, valor, preliminar
from 'datos/social/vivienda/ejecucion_financiera_viviendas_tipo_intervencion/datos.parquet'
where departamento = 'Beni'
  and concepto is null
  and es_agregado = true
order by anio;
```

Comparar por `departamento` en 2025:

```sql
select departamento, valor
from 'datos/social/vivienda/ejecucion_financiera_viviendas_tipo_intervencion/datos.parquet'
where concepto is null
  and departamento is not null
  and anio = 2025
order by valor desc;
```

Listar valores de `concepto`:

```sql
select distinct concepto
from 'datos/social/vivienda/ejecucion_financiera_viviendas_tipo_intervencion/datos.parquet'
order by 1;
```

## Categorías

### `concepto`

- Viviendas Nuevas
- Viviendas Cualitativas

## De dónde viene

Cuadro `c03050108` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03050108.htm). Actualizado en la fuente el 2026-10-01; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Ministerio de Obras Públicas, Servicios y Vivienda (MOPSV).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
