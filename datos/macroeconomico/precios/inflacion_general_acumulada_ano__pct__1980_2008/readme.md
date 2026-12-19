# Inflación general acumulada por año

## Qué es

Datos mensuales de 1980 a 2008, en porcentaje.

|  |  |
| --- | --- |
| Periodo | 1980–2008, mensual |
| Unidad | En porcentaje |
| Territorio más detallado | nacional |
| Filas | 339 |
| Tema | macroeconómico / precios / índice de precios al consumidor base 1991 |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `mes` | integer | Mes (1 = enero, 12 = diciembre). Nulo: la fila no es de un mes en particular. |
| `valor` | number | Valor publicado (en porcentaje). Nulo si la fuente no da un número. |
| `notas` | string | Identificadores de las notas al pie que se aplican a la fila, separados por comas. |

- Cada fila es un valor del cuadro, identificado por: `anio`, `mes`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- La unidad es relativa (porcentaje, índice, tasa, precio o promedio): no sume los valores entre filas.

### Notas al pie

La columna `notas` indica las filas que llevan cada nota marcada; las demás valen para todo el cuadro.

- (1) Datos hasta marzo 2008 debido a cambio de año base del IPC.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie temporal:

```sql
select anio, mes, valor
from 'datos/macroeconomico/precios/inflacion_general_acumulada_ano__pct__1980_2008/datos.parquet'
order by anio, mes;
```

## De dónde viene

Cuadro `c01050103` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01050103.htm). Actualizado en la fuente el 2025-03-05; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Instituto Nacional de Estadística (INE).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
