# Deflactor implícito de la oferta y demanda final

## Qué es

Datos anuales de 1980 a 2024, en base 1990; estructura porcentual. Las categorías del cuadro están en `concepto`.

|  |  |
| --- | --- |
| Periodo | 1980–2024, anual |
| Unidad | Base 1990; Estructura porcentual |
| Territorio más detallado | nacional |
| Filas | 450 |
| Tema | macroeconómico / real / producto interno bruto |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `concepto` | string | Categoría o concepto de la fila. |
| `concepto_ruta` | string | Ruta completa de `concepto` con los grupos que la contienen, separados por ' > '. Identifica la categoría sin ambigüedad cuando el nombre se repite. |
| `nivel` | integer | Nivel de profundidad en la jerarquía (1 = más general). |
| `unidad` | string | Unidad del valor de la fila. |
| `valor` | number | Valor publicado. Nulo si la fuente no da un número. |
| `preliminar` | boolean | Verdadero si la fuente marca el dato como preliminar y puede revisarlo. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |

- Cada fila es un valor del cuadro, identificado por: `anio`, `concepto`, `concepto_ruta`, `unidad`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Use `concepto_ruta` para filtrar sin ambigüedad cuando `concepto` se repite en distintos grupos.
- La unidad es relativa (porcentaje, índice, tasa, precio o promedio): no sume los valores entre filas.
- El cuadro mezcla unidades: filtre por `unidad` antes de comparar o sumar.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «DEMANDA FINAL»:

```sql
select anio, valor, preliminar
from 'datos/macroeconomico/real/deflactor_implicito_oferta_demanda_final/datos.parquet'
where concepto_ruta = 'DEMANDA FINAL'
  and unidad = 'Base 1990'
  and es_agregado = true
order by anio;
```

Comparar por `concepto_ruta` en 2019:

```sql
select concepto_ruta, valor
from 'datos/macroeconomico/real/deflactor_implicito_oferta_demanda_final/datos.parquet'
where unidad = 'Base 1990'
  and not es_agregado
  and concepto_ruta is not null
  and anio = 2019
order by valor desc;
```

Listar valores de `concepto_ruta`:

```sql
select distinct concepto_ruta, nivel
from 'datos/macroeconomico/real/deflactor_implicito_oferta_demanda_final/datos.parquet'
order by 1;
```

## Categorías

### `concepto` y su jerarquía (`concepto_ruta`)

10 categorías.

- OFERTA FINAL
  - PRODUCTO INTERNO BRUTO
  - IMPORTACIONES DE BIENES Y SERVICIOS
- DEMANDA FINAL
  - CONSUMO FINAL
  - GASTO DE CONSUMO PÚBLICO
  - GASTO DE CONSUMO PRIVADO
  - VAR. DE EXISTENCIAS
  - FORMACIÓN BRUTA DE CAPITAL FIJO
  - EXPORTACIONES DE BIENES Y SERVICIOS

### `unidad`

- Base 1990
- Estructura porcentual

## De dónde viene

Cuadro `c01010115` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01010115.htm). Actualizado en la fuente el 2025-08-25; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Instituto Nacional de Estadística (INE).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
