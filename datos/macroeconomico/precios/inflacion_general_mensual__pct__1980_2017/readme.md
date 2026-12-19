# Inflación general mensual

## Qué es

Datos mensuales de 1980 a 2017, en porcentaje. Las categorías del cuadro están en `concepto`, `medida`.

|  |  |
| --- | --- |
| Periodo | 1980–2017, mensual |
| Unidad | En porcentaje |
| Territorio más detallado | nacional |
| Filas | 507 |
| Tema | macroeconómico / precios / índice de precios al consumidor base 2007 |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `mes` | integer | Mes (1 = enero, 12 = diciembre). Nulo: la fila no es de un mes en particular. |
| `concepto` | string | Categoría o concepto de la fila. |
| `medida` | string | Encabezado de columna del cuadro: qué mide el valor. Los niveles se separan con ' > '. |
| `valor` | number | Valor publicado (en porcentaje). Nulo si la fuente no da un número. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |

- Cada fila es un valor del cuadro, identificado por: `anio`, `mes`, `concepto`, `medida`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- La unidad es relativa (porcentaje, índice, tasa, precio o promedio): no sume los valores entre filas.
- Una fila con `mes` nulo es el valor del año (total, promedio o cierre, según el cuadro).

### Notas al pie

Valen para todo el cuadro o para sus columnas.

- Variación porcentual entre índices promedio anual.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie temporal:

```sql
select anio, mes, valor
from 'datos/macroeconomico/precios/inflacion_general_mensual__pct__1980_2017/datos.parquet'
where concepto is null
  and medida is null
  and es_agregado = false
  and mes is not null
order by anio, mes;
```

Comparar por `concepto` en 1980, mes 12:

```sql
select concepto, valor
from 'datos/macroeconomico/precios/inflacion_general_mensual__pct__1980_2017/datos.parquet'
where medida is null
  and not es_agregado
  and concepto is not null
  and anio = 1980
  and mes = 12
order by valor desc;
```

Listar valores de `concepto`:

```sql
select distinct concepto
from 'datos/macroeconomico/precios/inflacion_general_mensual__pct__1980_2017/datos.parquet'
order by 1;
```

## Categorías

### `concepto`

- 1979

### `medida`

- PROMEDIO ANUAL

## De dónde viene

Cuadro `c01050202` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01050202.htm). Actualizado en la fuente el 2026-10-18; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Instituto Nacional de Estadística (INE).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
