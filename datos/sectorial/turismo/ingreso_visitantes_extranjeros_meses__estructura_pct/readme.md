# Ingreso de visitantes extranjeros según meses

## Qué es

Datos mensuales de 1982 a 2025, en estructura porcentual.

|  |  |
| --- | --- |
| Periodo | 1982–2025, mensual |
| Unidad | Estructura porcentual |
| Territorio más detallado | nacional |
| Filas | 572 |
| Tema | sectorial / turismo / actividad turismo |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `mes` | integer | Mes (1 = enero, 12 = diciembre). Nulo: la fila no es de un mes en particular. |
| `valor` | number | Valor publicado (estructura porcentual). Nulo si la fuente no da un número. |
| `preliminar` | boolean | Verdadero si la fuente marca el dato como preliminar y puede revisarlo. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |

- Cada fila es un valor del cuadro, identificado por: `anio`, `mes`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- La unidad es relativa (porcentaje, índice, tasa, precio o promedio): no sume los valores entre filas.
- Una fila con `mes` nulo es el valor del año (total, promedio o cierre, según el cuadro).

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie temporal:

```sql
select anio, mes, valor, preliminar
from 'datos/sectorial/turismo/ingreso_visitantes_extranjeros_meses__estructura_pct/datos.parquet'
where es_agregado = false
  and mes is not null
order by anio, mes;
```

## De dónde viene

Cuadro `c02060102` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c02060102.htm). Actualizado en la fuente el 2026-10-19; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Instituto Nacional de Estadística (INE).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
