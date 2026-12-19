# Índice de precios al consumidor mensual

## Qué es

Datos mensuales de 1980 a 2008, en base 1991. Las categorías del cuadro están en `medida`.

|  |  |
| --- | --- |
| Periodo | 1980–2008, mensual |
| Unidad | Base 1991 |
| Territorio más detallado | nacional |
| Filas | 368 |
| Tema | macroeconómico / precios / índice de precios al consumidor base 1991 |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `mes` | integer | Mes (1 = enero, 12 = diciembre). Nulo: la fila no es de un mes en particular. |
| `medida` | string | Encabezado de columna del cuadro: qué mide el valor. Los niveles se separan con ' > '. |
| `valor` | number | Valor publicado (base 1991). Nulo si la fuente no da un número. |
| `notas` | string | Identificadores de las notas al pie que se aplican a la fila, separados por comas. |

- Cada fila es un valor del cuadro, identificado por: `anio`, `mes`, `medida`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- La unidad es relativa (porcentaje, índice, tasa, precio o promedio): no sume los valores entre filas.
- Una fila con `mes` nulo es el valor del año (total, promedio o cierre, según el cuadro).

### Notas al pie

La columna `notas` indica las filas que llevan cada nota marcada; las demás valen para todo el cuadro.

- Promedio anual de índices mensuales.
- (1) Datos hasta marzo 2008 debido a cambio de año base del IPC.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie temporal:

```sql
select anio, mes, valor
from 'datos/macroeconomico/precios/ipc_mensual__base_1991/datos.parquet'
where medida is null
  and mes is not null
order by anio, mes;
```

Comparar por `medida` en 2008:

```sql
select medida, valor
from 'datos/macroeconomico/precios/ipc_mensual__base_1991/datos.parquet'
where medida is not null
  and anio = 2008
  and mes is null
order by valor desc;
```

## Categorías

### `medida`

- PROMEDIO ANUAL

## De dónde viene

Cuadro `c01050101` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01050101.htm). Actualizado en la fuente el 2024-10-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Instituto Nacional de Estadística (INE).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
