# Índices de valor, volumen y precios de las importaciones, según clasificación de uso o destino económico (cuode)

## Qué es

Datos anuales de 2000 a 2013, en base 2006. Las categorías del cuadro están en `concepto`, `medida`.

|  |  |
| --- | --- |
| Periodo | 2000–2013, anual |
| Unidad | Base 2006 |
| Territorio más detallado | nacional |
| Filas | 630 |
| Tema | macroeconómico / externo / comercio exterior |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `concepto` | string | Categoría o concepto de la fila. |
| `concepto_ruta` | string | Ruta completa de `concepto` con los grupos que la contienen, separados por ' > '. Identifica la categoría sin ambigüedad cuando el nombre se repite. |
| `nivel` | integer | Nivel de profundidad en la jerarquía (1 = más general). |
| `medida` | string | Encabezado de columna del cuadro: qué mide el valor. Los niveles se separan con ' > '. |
| `valor` | number | Valor publicado (base 2006). Nulo si la fuente no da un número. |
| `preliminar` | boolean | Verdadero si la fuente marca el dato como preliminar y puede revisarlo. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |

- Cada fila es un valor del cuadro, identificado por: `anio`, `concepto`, `concepto_ruta`, `medida`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Use `concepto_ruta` para filtrar sin ambigüedad cuando `concepto` se repite en distintos grupos.
- La unidad es relativa (porcentaje, índice, tasa, precio o promedio): no sume los valores entre filas.

### Definiciones y notas generales

- Nota: A partir del año 2008, el INE realizó el cambio de año base para el cálculo éstos índices de 1990 a 2006.
- Nota: A partir del año 2008, el INE realizó el cambio de año base para el cálculo de estos índices de 1990=100 a 2006=100. Los índices de los años 2012 y 2013, corresponden a los calculados por el Instituto Nacional de Estadística con información preliminar. Estos índices no fueron recalculados por el INE con las últimas estadísticas oficiales para los años 2012 y 2013.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «ÍNDICE GENERAL» (PRECIO):

```sql
select anio, valor, preliminar
from 'datos/macroeconomico/externo/indices_valor_volumen_precios_importaciones_clasificacion_uso_o__base_2006/datos.parquet'
where concepto_ruta = 'ÍNDICE GENERAL'
  and medida = 'PRECIO'
  and es_agregado = true
order by anio;
```

Comparar por `concepto_ruta` en 2013:

```sql
select concepto_ruta, valor
from 'datos/macroeconomico/externo/indices_valor_volumen_precios_importaciones_clasificacion_uso_o__base_2006/datos.parquet'
where medida = 'PRECIO'
  and not es_agregado
  and concepto_ruta is not null
  and anio = 2013
order by valor desc;
```

Listar valores de `concepto_ruta`:

```sql
select distinct concepto_ruta, nivel
from 'datos/macroeconomico/externo/indices_valor_volumen_precios_importaciones_clasificacion_uso_o__base_2006/datos.parquet'
order by 1;
```

## Categorías

### `concepto` y su jerarquía (`concepto_ruta`)

15 categorías.

- ÍNDICE GENERAL
  - Bienes de Consumo
    - Bienes de Consumo no Duradero
    - Bienes de Consumo Duradero
  - Materias Primas y Productos Intermedios
    - Combustibles, Lubricantes y Productos Conexos.
    - Materias Primas y Productos Intermedios para la Agricultura
    - Materias Primas y Productos Intermedios para la Industria
    - Materiales de Construcción
    - Partes y Accesorios de Equipo de Transporte
  - Bienes de Capital
    - Bienes de Capital para la Agricultura
    - Bienes de Capital para la Industria
    - Equipo de Transporte
  - Diversos

### `medida`

- VALOR
- VOLUMEN
- PRECIO

## De dónde viene

Cuadro `c01020603` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01020603.htm). Actualizado en la fuente el 2025-02-03; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Instituto Nacional de Estadística (INE).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
