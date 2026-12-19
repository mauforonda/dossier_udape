# Número de viviendas concluidas, por tipo de intervención

## Qué es

Datos anuales de 2006 a 2025, en número (según el título), por departamento. Las categorías del cuadro están en `concepto`.

|  |  |
| --- | --- |
| Periodo | 2006–2025, anual |
| Unidad | Número (según el título) |
| Territorio más detallado | departamento |
| Filas | 540 |
| Tema | social / vivienda / vivienda y servicios básicos |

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
- Las filas de total de la fuente que coinciden con la suma de los departamentos se retiraron: obtenga el total sumando.

### Notas al pie

Valen para todo el cuadro o para sus columnas.

- Incluye información de:

### Definiciones y notas generales

- PVS - Programa de Vivienda Social y Solidaria ejecutó proyectos desde 2006 a 2014.
- UEVE - Unidad Ejecutora de Viviendas de Emergencia ejecutó proyectos entre 2012 y 2014.
- AEVIVIENDA - Agencia Estatal de Vivienda ejecutó proyectos entre 2013 y 2024.
- Vivienda nueva incluye viviendas construidas y reposición de viviendas por emergencia provocadas por desastres y comunidades urbanas.
- Vivienda cualitativa incluye mejoramiento, ampliación y renovación de viviendas.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Beni»:

```sql
select anio, valor, preliminar
from 'datos/social/vivienda/numero_viviendas_concluidas_tipo_intervencion/datos.parquet'
where departamento = 'Beni'
  and concepto is null
  and es_agregado = true
order by anio;
```

Comparar por `departamento` en 2025:

```sql
select departamento, valor
from 'datos/social/vivienda/numero_viviendas_concluidas_tipo_intervencion/datos.parquet'
where concepto is null
  and departamento is not null
  and anio = 2025
order by valor desc;
```

Listar valores de `concepto`:

```sql
select distinct concepto
from 'datos/social/vivienda/numero_viviendas_concluidas_tipo_intervencion/datos.parquet'
order by 1;
```

## Categorías

### `concepto`

- Viviendas Nuevas
- Viviendas Cualitativas

## De dónde viene

Cuadro `c03050107` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03050107.htm). Actualizado en la fuente el 2026-10-01; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Ministerio de Obras Públicas, Servicios y Vivienda (MOPSV).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
