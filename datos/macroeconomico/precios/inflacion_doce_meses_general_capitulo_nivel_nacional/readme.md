# Inflación a doce meses general y por capítulo, a nivel nacional

## Qué es

Datos mensuales de 1992 a 2008, en porcentaje. Las categorías del cuadro están en `concepto`, `medida`.

|  |  |
| --- | --- |
| Periodo | 1992–2008, mensual |
| Unidad | En porcentaje |
| Territorio más detallado | nacional |
| Filas | 2250 |
| Tema | macroeconómico / precios / índice de precios al consumidor base 1991 |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `serie` | string | Serie con cifras distintas para los mismos periodos (cambio de base o metodología). Elija una sola serie. serie 1: bloques de 1991-2008; serie 2: bloques de 2003-2005. |
| `anio` | integer | Año (gestión). |
| `mes` | integer | Mes (1 = enero, 12 = diciembre). Nulo: la fila no es de un mes en particular. |
| `concepto` | string | Categoría o concepto de la fila. |
| `concepto_ruta` | string | Ruta completa de `concepto` con los grupos que la contienen, separados por ' > '. Identifica la categoría sin ambigüedad cuando el nombre se repite. |
| `nivel` | integer | Nivel de profundidad en la jerarquía (1 = más general). |
| `medida` | string | Encabezado de columna del cuadro: qué mide el valor. Los niveles se separan con ' > '. |
| `valor` | number | Valor publicado (en porcentaje). Nulo si la fuente no da un número. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |
| `notas` | string | Identificadores de las notas al pie que se aplican a la fila, separados por comas. |

- Cada fila es un valor del cuadro, identificado por: `serie`, `anio`, `mes`, `concepto`, `concepto_ruta`, `medida`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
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
from 'datos/macroeconomico/precios/inflacion_doce_meses_general_capitulo_nivel_nacional/datos.parquet'
where serie = '1'
  and concepto_ruta = 'ÍNDICE GENERAL NACIONAL'
  and medida is null
  and es_agregado = true
  and mes is not null
order by anio, mes;
```

Comparar por `concepto_ruta` en 2008, mes 3:

```sql
select concepto_ruta, valor
from 'datos/macroeconomico/precios/inflacion_doce_meses_general_capitulo_nivel_nacional/datos.parquet'
where serie = '1'
  and medida is null
  and not es_agregado
  and concepto_ruta is not null
  and anio = 2008
  and mes = 3
order by valor desc;
```

Listar valores de `concepto_ruta`:

```sql
select distinct concepto_ruta, nivel
from 'datos/macroeconomico/precios/inflacion_doce_meses_general_capitulo_nivel_nacional/datos.parquet'
order by 1;
```

## Categorías

### `serie`

- 1
- 2

### `concepto` y su jerarquía (`concepto_ruta`)

21 categorías.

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
- jun.-05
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

Cuadro `c01050108` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01050108.htm). Actualizado en la fuente el 2024-10-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Instituto Nacional de Estadística (INE).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
