# Hogares y déficit habitacional según área geográfica

## Qué es

Datos anuales de 2012 a 2024, en porcentaje, por área urbana o rural. Las categorías del cuadro están en `concepto`.

|  |  |
| --- | --- |
| Periodo | 2012–2024, anual (sin datos: 2020) |
| Unidad | En porcentaje |
| Territorio más detallado | nacional |
| Filas | 216 |
| Tema | social / vivienda / vivienda y servicios básicos |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `area_geografica` | string | Área geográfica: Urbana o Rural. |
| `concepto` | string | Categoría o concepto de la fila. |
| `concepto_ruta` | string | Ruta completa de `concepto` con los grupos que la contienen, separados por ' > '. Identifica la categoría sin ambigüedad cuando el nombre se repite. |
| `nivel` | integer | Nivel de profundidad en la jerarquía (1 = más general). |
| `valor` | number | Valor publicado (en porcentaje). Nulo si la fuente no da un número. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |

- Cada fila es un valor del cuadro, identificado por: `anio`, `area_geografica`, `concepto`, `concepto_ruta`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Use `concepto_ruta` para filtrar sin ambigüedad cuando `concepto` se repite en distintos grupos.
- La unidad es relativa (porcentaje, índice, tasa, precio o promedio): no sume los valores entre filas.
- Una fila con `area_geografica` nulo no distingue esa dimensión: es el total o el promedio de sus categorías.

### Definiciones y notas generales

- Nota: El año 2020 la Boleta de la Encuesta de Hogares no incorporaba las preguntas para poder calcular el déficit habitacional.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Rural»:

```sql
select anio, valor
from 'datos/social/vivienda/hogares_deficit_habitacional_area_geografica/datos.parquet'
where area_geografica = 'Rural'
  and concepto_ruta is null
  and es_agregado = true
order by anio;
```

Comparar por `concepto_ruta` en 2024:

```sql
select concepto_ruta, valor
from 'datos/social/vivienda/hogares_deficit_habitacional_area_geografica/datos.parquet'
where area_geografica = 'Rural'
  and not es_agregado
  and concepto_ruta is not null
  and anio = 2024
order by valor desc;
```

Listar valores de `concepto_ruta`:

```sql
select distinct concepto_ruta, nivel
from 'datos/social/vivienda/hogares_deficit_habitacional_area_geografica/datos.parquet'
order by 1;
```

## Categorías

### `concepto` y su jerarquía (`concepto_ruta`)

6 categorías.

- Total
- Déficit Total
  - Déficit Cuantitativo
  - Déficit Cualitativo
- Viviendas recuperables
- Sin déficit

## De dónde viene

Cuadro `c03050106` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03050106.htm). Actualizado en la fuente el 2026-10-01; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Instituto Nacional de Estadística (INE).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
