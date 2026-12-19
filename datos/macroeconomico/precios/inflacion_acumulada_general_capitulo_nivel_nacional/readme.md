# Inflación acumulada general y por capítulo, a nivel nacional

## Qué es

Datos mensuales de 1991 a 2008, en porcentaje. Las categorías del cuadro están en `concepto`, `medida`.

|  |  |
| --- | --- |
| Periodo | 1991–2008, mensual |
| Unidad | En porcentaje |
| Territorio más detallado | nacional |
| Filas | 2250 |
| Tema | macroeconómico / precios / índice de precios al consumidor base 1991 |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `mes` | integer | Mes (1 = enero, 12 = diciembre). Nulo: la fila no es de un mes en particular. |
| `concepto` | string | Categoría o concepto de la fila. |
| `concepto_ruta` | string | Ruta completa de `concepto` con los grupos que la contienen, separados por ' > '. Identifica la categoría sin ambigüedad cuando el nombre se repite. |
| `nivel` | integer | Nivel de profundidad en la jerarquía (1 = más general). |
| `medida` | string | Encabezado de columna del cuadro: qué mide el valor. Los niveles se separan con ' > '. |
| `valor` | number | Valor publicado (en porcentaje). Nulo si la fuente no da un número. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |
| `notas` | string | Identificadores de las notas al pie que se aplican a la fila, separados por comas. |

- Cada fila es un valor del cuadro, identificado por: `anio`, `mes`, `concepto`, `concepto_ruta`, `medida`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Use `concepto_ruta` para filtrar sin ambigüedad cuando `concepto` se repite en distintos grupos.
- La unidad es relativa (porcentaje, índice, tasa, precio o promedio): no sume los valores entre filas.
- Una fila con `mes` nulo es el valor del año (total, promedio o cierre, según el cuadro).

### Notas al pie

La columna `notas` indica las filas que llevan cada nota marcada; las demás valen para todo el cuadro.

- (1.1) Las ponderaciones de los capítulos para los años 1988 a 1991 son con base en 1966, a partir de 1992 rige la base 1991.
- (1.2) Datos hasta marzo 2008 debido a cambio de año base del IPC.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «ÍNDICE GENERAL NACIONAL»:

```sql
select anio, mes, valor
from 'datos/macroeconomico/precios/inflacion_acumulada_general_capitulo_nivel_nacional/datos.parquet'
where concepto_ruta = 'ÍNDICE GENERAL NACIONAL'
  and medida is null
  and es_agregado = true
  and mes is not null
order by anio, mes;
```

Comparar por `concepto_ruta` en 2008, mes 3:

```sql
select concepto_ruta, valor
from 'datos/macroeconomico/precios/inflacion_acumulada_general_capitulo_nivel_nacional/datos.parquet'
where medida is null
  and not es_agregado
  and concepto_ruta is not null
  and anio = 2008
  and mes = 3
order by valor desc;
```

Listar valores de `concepto_ruta`:

```sql
select distinct concepto_ruta, nivel
from 'datos/macroeconomico/precios/inflacion_acumulada_general_capitulo_nivel_nacional/datos.parquet'
order by 1;
```

## Categorías

### `concepto` y su jerarquía (`concepto_ruta`)

10 categorías.

- ÍNDICE GENERAL NACIONAL
  - ALIMENTOS Y BEBIDAS
  - VESTIDOS Y CALZADOS
  - VIVIENDA
  - EQUIPAMIENTO Y FUNCNTO. DEL HOGAR
  - SALUD
  - TRANSPORTE Y COMUNICACIÓN
  - EDUCACIÓN
  - ESPARCIMIENTO Y CULTURA
  - BIENES Y SERVICIOS DIVERSOS

### `medida`

- POND.

## De dónde viene

Cuadro `c01050107` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01050107.htm). Actualizado en la fuente el 2024-10-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Instituto Nacional de Estadística (INE).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
