# Índice general de transporte por modalidad según año y trimestre

## Qué es

Datos trimestrales de 1990 a 2025, en base 1990=100; base 2017=100, por área urbana o rural. Las categorías del cuadro están en `medida`.

|  |  |
| --- | --- |
| Periodo | 1990–2025, trimestral |
| Unidad | Base 1990=100; Base 2017=100 |
| Territorio más detallado | nacional |
| Filas | 1145 |
| Tema | sectorial / transporte / actividad transporte |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `trimestre` | integer | Trimestre (1 a 4). Nulo: la fila no es de un trimestre en particular. |
| `area_geografica` | string | Área geográfica: Urbana o Rural. |
| `medida` | string | Encabezado de columna del cuadro: qué mide el valor. Los niveles se separan con ' > '. |
| `unidad` | string | Unidad del valor de la fila. |
| `valor` | number | Valor publicado. Nulo si la fuente no da un número. |
| `preliminar` | boolean | Verdadero si la fuente marca el dato como preliminar y puede revisarlo. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |

- Cada fila es un valor del cuadro, identificado por: `anio`, `trimestre`, `area_geografica`, `medida`, `unidad`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- La unidad es relativa (porcentaje, índice, tasa, precio o promedio): no sume los valores entre filas.
- El cuadro mezcla unidades: filtre por `unidad` antes de comparar o sumar.
- `area_geografica` nulo: la fila no se desglosa por esa dimensión; es total solo si `es_agregado = true`.
- Una fila con `trimestre` nulo es el valor del año (total, promedio o cierre, según el cuadro).

### Definiciones y notas generales

- Nota: El índice de transporte ferroviario fue ajustado a partir del año 2019, debido a la complementación de la información en el registro.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «AÉREO»:

```sql
select anio, trimestre, valor, preliminar
from 'datos/sectorial/transporte/indice_general_transporte_modalidad_ano_trimestre__base_1990_100/datos.parquet'
where area_geografica is null
  and medida = 'AÉREO'
  and unidad = 'Base 1990=100'
  and es_agregado = false
  and trimestre is not null
order by anio, trimestre;
```

Comparar por `medida` en 2024, trimestre 4:

```sql
select medida, valor
from 'datos/sectorial/transporte/indice_general_transporte_modalidad_ano_trimestre__base_1990_100/datos.parquet'
where area_geografica is null
  and unidad = 'Base 1990=100'
  and es_agregado = false
  and medida is not null
  and anio = 2024
  and trimestre = 4
order by valor desc;
```

## Categorías

### `medida`

- FÉRREO
- CARRETERO
- AÉREO
- DUCTOS
- ÍNDICE GENERAL

### `unidad`

- Base 1990=100
- Base 2017=100

## De dónde viene

Cuadro `c02070101` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c02070101.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Instituto Nacional de Estadística (INE).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
