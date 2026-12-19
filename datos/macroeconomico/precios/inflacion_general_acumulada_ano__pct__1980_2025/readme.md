# Inflación general acumulada por año

## Qué es

Datos mensuales de 1980 a 2025, en porcentaje.

|  |  |
| --- | --- |
| Periodo | 1980–2025, mensual |
| Unidad | En porcentaje |
| Territorio más detallado | nacional |
| Filas | 552 |
| Tema | macroeconómico / precios / índice de precios al consumidor base 2016 |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `mes` | integer | Mes (1 = enero, 12 = diciembre). Nulo: la fila no es de un mes en particular. |
| `valor` | number | Valor publicado (en porcentaje). Nulo si la fuente no da un número. |

- Cada fila es un valor del cuadro, identificado por: `anio`, `mes`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- La unidad es relativa (porcentaje, índice, tasa, precio o promedio): no sume los valores entre filas.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie temporal:

```sql
select anio, mes, valor
from 'datos/macroeconomico/precios/inflacion_general_acumulada_ano__pct__1980_2025/datos.parquet'
order by anio, mes;
```

## De dónde viene

Cuadro `c01050303` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01050303.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Instituto Nacional de Estadística (INE).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
