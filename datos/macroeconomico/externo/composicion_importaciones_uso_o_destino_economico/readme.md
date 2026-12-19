# Composición de las importaciones según uso o destino económico

## Qué es

Datos anuales de 1980 a 2025, en valores oficiales en millones de dólares. Las categorías del cuadro están en `concepto`.

|  |  |
| --- | --- |
| Periodo | 1980–2025, anual (sin datos: 1986, 1987, 1988, 1989, 1996, 1997, 1998, 1999, 2006, 2007, 2008, 2009, 2016, 2017, 2018…) |
| Unidad | Valores oficiales en millones de dólares |
| Territorio más detallado | nacional |
| Filas | 450 |
| Tema | macroeconómico / externo / balanza comercial |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `concepto` | string | Categoría o concepto de la fila. |
| `concepto_ruta` | string | Ruta completa de `concepto` con los grupos que la contienen, separados por ' > '. Identifica la categoría sin ambigüedad cuando el nombre se repite. |
| `nivel` | integer | Nivel de profundidad en la jerarquía (1 = más general). |
| `valor` | number | Valor publicado (valores oficiales en millones de dólares). Nulo si la fuente no da un número. |
| `preliminar` | boolean | Verdadero si la fuente marca el dato como preliminar y puede revisarlo. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |
| `notas` | string | Identificadores de las notas al pie que se aplican a la fila, separados por comas. |

- Cada fila es un valor del cuadro, identificado por: `anio`, `concepto`, `concepto_ruta`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Use `concepto_ruta` para filtrar sin ambigüedad cuando `concepto` se repite en distintos grupos.
- Para sumar, filtre `es_agregado = false`.

### Notas al pie

La columna `notas` indica las filas que llevan cada nota marcada; las demás valen para todo el cuadro.

- (*) Incluye efectos personales.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «BIENES DE CAPITAL»:

```sql
select anio, valor, preliminar
from 'datos/macroeconomico/externo/composicion_importaciones_uso_o_destino_economico/datos.parquet'
where concepto_ruta = 'BIENES DE CAPITAL'
  and es_agregado = true
order by anio;
```

Comparar por `concepto_ruta` en 2025:

```sql
select concepto_ruta, valor
from 'datos/macroeconomico/externo/composicion_importaciones_uso_o_destino_economico/datos.parquet'
where not es_agregado
  and concepto_ruta is not null
  and anio = 2025
order by valor desc;
```

Listar valores de `concepto_ruta`:

```sql
select distinct concepto_ruta, nivel
from 'datos/macroeconomico/externo/composicion_importaciones_uso_o_destino_economico/datos.parquet'
order by 1;
```

## Categorías

### `concepto` y su jerarquía (`concepto_ruta`)

15 categorías.

- BIENES DE CONSUMO
  - Bienes de Consumo no Duradero
  - Bienes de Consumo Duradero
- MATERIAS PRIMAS Y PRODUCTOS INTERMEDIOS
  - Combustibles, Lubricantes y Productos Conexos
  - Materias Primas y Productos Intermedios para la Agricultura
  - Materias Primas y Productos Intermedios para la Industria
  - Materiales de Construcción
  - Partes y Accesorios de Equipo de Transporte
- BIENES DE CAPITAL
  - Bienes de Capital para la Agricultura
  - Bienes de Capital para la Industria
  - Equipo de Transporte
- DIVERSOS
- TOTAL VALOR OFICIAL CIF

## De dónde viene

Cuadro `c01020202` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01020202.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Instituto Nacional de Estadística (INE).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
