# Precio internacional del petróleo (wti)

## Qué es

Datos mensuales de 1996 a 2025, en dólares por barril.

|  |  |
| --- | --- |
| Periodo | 1996–2025, mensual |
| Unidad | En dólares por barril |
| Territorio más detallado | nacional |
| Filas | 360 |
| Tema | sectorial / hidrocarburos / actividad hidrocarburos |

Todos los valores están bajo el encabezado «PRECIO».

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `mes` | integer | Mes (1 = enero, 12 = diciembre). Nulo: la fila no es de un mes en particular. |
| `valor` | number | Valor publicado (en dólares por barril). Nulo si la fuente no da un número. |
| `notas` | string | Identificadores de las notas al pie que se aplican a la fila, separados por comas. |

- Cada fila es un valor del cuadro, identificado por: `anio`, `mes`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.

### Notas al pie

La columna `notas` indica las filas que llevan cada nota marcada; las demás valen para todo el cuadro.

- (*) Promedio mensual de los días con registro de cotización.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie temporal:

```sql
select anio, mes, valor
from 'datos/sectorial/hidrocarburos/precio_internacional_petroleo_wti/datos.parquet'
order by anio, mes;
```

## De dónde viene

Cuadro `c02020109` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c02020109.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Instituto Nacional de Estadistica (INE)

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
