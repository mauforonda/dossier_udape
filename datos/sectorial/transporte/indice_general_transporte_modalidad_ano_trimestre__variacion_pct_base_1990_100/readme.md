# Índice general de transporte por modalidad según año y trimestre

## Qué es

Datos trimestrales de 1991 a 2025, en variación porcentual con relación al período anterior, por área urbana o rural. Las categorías del cuadro están en `medida`.

|  |  |
| --- | --- |
| Periodo | 1991–2025, trimestral |
| Unidad | Variación porcentual con relación al período anterior |
| Territorio más detallado | nacional |
| Filas | 1090 |
| Tema | sectorial / transporte / actividad transporte |
| Detalle que declara la fuente | (Variación porcentual con relación al periodo anterior) (Base 1990 = 100) (1991 - 2025) |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `serie` | string | Serie con cifras distintas para los mismos periodos (cambio de base o metodología). Elija una sola serie. serie 1: bloques de 1991-2024; serie 2: bloques de 2018-2025. |
| `anio` | integer | Año (gestión). |
| `trimestre` | integer | Trimestre (1 a 4). Nulo: la fila no es de un trimestre en particular. |
| `area_geografica` | string | Área geográfica: Urbana o Rural. |
| `medida` | string | Encabezado de columna del cuadro: qué mide el valor. Los niveles se separan con ' > '. |
| `valor` | number | Valor publicado (variación porcentual con relación al período anterior). Nulo si la fuente no da un número. |
| `preliminar` | boolean | Verdadero si la fuente marca el dato como preliminar y puede revisarlo. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |

- Cada fila es un valor del cuadro, identificado por: `serie`, `anio`, `trimestre`, `area_geografica`, `medida`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- La unidad es relativa (porcentaje, índice, tasa, precio o promedio): no sume los valores entre filas.
- `area_geografica` nulo: la fila no se desglosa por esa dimensión; es total solo si `es_agregado = true`.
- Una fila con `trimestre` nulo es el valor del año (total, promedio o cierre, según el cuadro).

### Definiciones y notas generales

- Nota: El índice de transporte ferroviario fue ajustado a partir del año 2019, debido a la complementación de la información en el registro.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «AÉREO»:

```sql
select anio, trimestre, valor, preliminar
from 'datos/sectorial/transporte/indice_general_transporte_modalidad_ano_trimestre__variacion_pct_base_1990_100/datos.parquet'
where serie = '1'
  and area_geografica is null
  and medida = 'AÉREO'
  and es_agregado = false
  and trimestre is not null
order by anio, trimestre;
```

Comparar por `medida` en 2024, trimestre 4:

```sql
select medida, valor
from 'datos/sectorial/transporte/indice_general_transporte_modalidad_ano_trimestre__variacion_pct_base_1990_100/datos.parquet'
where serie = '1'
  and area_geografica is null
  and es_agregado = false
  and medida is not null
  and anio = 2024
  and trimestre = 4
order by valor desc;
```

## Categorías

### `serie`

- 1
- 2

### `medida`

- FÉRREO
- CARRETERO
- AÉREO
- DUCTOS
- ÍNDICE GENERAL

## De dónde viene

Cuadro `c02070103` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c02070103.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Instituto Nacional de Estadística (INE).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
