# Cobija: inflación mensual general y por división

## Qué es

Datos mensuales de 2008 a 2017, en base 2007, por ciudad. Las categorías del cuadro están en `concepto`, `medida`.

|  |  |
| --- | --- |
| Periodo | 2008–2017, mensual |
| Unidad | Base 2007 |
| Territorio más detallado | ciudad |
| Filas | 1534 |
| Tema | macroeconómico / precios / índice de precios al consumidor base 2007 |
| Detalle que declara la fuente | (En porcentaje) (2008 - 2017) |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `mes` | integer | Mes (1 = enero, 12 = diciembre). Nulo: la fila no es de un mes en particular. |
| `ciudad` | string | Ciudad a la que se refieren los datos (figura en el título del cuadro). |
| `concepto` | string | Categoría o concepto de la fila. |
| `medida` | string | Encabezado de columna del cuadro: qué mide el valor. Los niveles se separan con ' > '. |
| `valor` | number | Valor publicado (base 2007). Nulo si la fuente no da un número. |
| `notas` | string | Identificadores de las notas al pie que se aplican a la fila, separados por comas. |

- Cada fila es un valor del cuadro, identificado por: `anio`, `mes`, `ciudad`, `concepto`, `medida`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- La unidad es relativa (porcentaje, índice, tasa, precio o promedio): no sume los valores entre filas.
- Una fila con `mes` nulo es el valor del año (total, promedio o cierre, según el cuadro).

### Notas al pie

La columna `notas` indica las filas que llevan cada nota marcada; las demás valen para todo el cuadro.

- (1) Ponderación fija correspondiente a la elaboración del Índice Laspeyres.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «ALIMENTOS Y BEBIDAS NO ALCOHÓLICAS» (Cobija):

```sql
select anio, mes, valor
from 'datos/macroeconomico/precios/cobija_inflacion_mensual_general_division__pct__2008_2017/datos.parquet'
where ciudad = 'Cobija'
  and concepto is null
  and medida = 'ALIMENTOS Y BEBIDAS NO ALCOHÓLICAS'
  and mes is not null
order by anio, mes;
```

Comparar por `concepto` en el periodo disponible:

```sql
select concepto, valor
from 'datos/macroeconomico/precios/cobija_inflacion_mensual_general_division__pct__2008_2017/datos.parquet'
where ciudad = 'Cobija'
  and medida = 'ALIMENTOS Y BEBIDAS NO ALCOHÓLICAS'
  and concepto is not null
  and anio is null
  and mes is null
order by valor desc;
```

Listar valores de `concepto`:

```sql
select distinct concepto
from 'datos/macroeconomico/precios/cobija_inflacion_mensual_general_division__pct__2008_2017/datos.parquet'
order by 1;
```

## Categorías

### `concepto`

- PONDERACIÓN 2007

### `medida`

- GENERAL
- ALIMENTOS Y BEBIDAS NO ALCOHÓLICAS
- BEBIDAS ALCOHÓLICAS Y TABACO
- PRENDAS DE VESTIR Y CALZADO
- VIVIENDA Y SERV. BÁSICOS
- MUEBLES, ART. Y SERV. DOMÉSTICOS
- SALUD
- TRANSPORTE
- COMUNICACIONES
- RECREACIÓN Y CULTURA
- EDUCACIÓN
- RESTAURANTES Y HOTELES
- BIENES Y SERV. DIVERSOS

## De dónde viene

Cuadro `c01050224` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01050224.htm). Actualizado en la fuente el 2024-10-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Instituto Nacional de Estadística (INE).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
