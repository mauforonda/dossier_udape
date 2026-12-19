# Índice de cantidad, precio y valor de telecomunicaciones según año y trimestre

## Qué es

Datos trimestrales de 2001 a 2025, en variación porcentual a similar período del año anterior. Las categorías del cuadro están en `medida`.

|  |  |
| --- | --- |
| Periodo | 2001–2025, trimestral |
| Unidad | Variación porcentual a similar período del año anterior |
| Territorio más detallado | nacional |
| Filas | 1125 |
| Tema | sectorial / telecomunicaciones / actividad telecomunicaciones |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `seccion` | string | Sección de la hoja a la que pertenece la fila. Filtre por una sección en cada consulta. |
| `anio` | integer | Año (gestión). |
| `trimestre` | integer | Trimestre (1 a 4). Nulo: la fila no es de un trimestre en particular. |
| `medida` | string | Encabezado de columna del cuadro: qué mide el valor. Los niveles se separan con ' > '. |
| `valor` | number | Valor publicado (variación porcentual a similar período del año anterior). Nulo si la fuente no da un número. |
| `preliminar` | boolean | Verdadero si la fuente marca el dato como preliminar y puede revisarlo. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |

- Cada fila es un valor del cuadro, identificado por: `seccion`, `anio`, `trimestre`, `medida`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- La unidad es relativa (porcentaje, índice, tasa, precio o promedio): no sume los valores entre filas.
- Una fila con `trimestre` nulo es el valor del año (total, promedio o cierre, según el cuadro).

### Notas al pie

Valen para todo el cuadro o para sus columnas.

- El índice de Telecomunicaciones comprende al tráfico de llamadas nacionales e internacionales y no considera el uso de internet.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «CANTIDAD» (ÍNDICE DE CANTIDAD, PRECIO Y VALOR DE TELECOMUNICACIONESSEGÚN…):

```sql
select anio, trimestre, valor, preliminar
from 'datos/sectorial/telecomunicaciones/indice_cantidad_precio_valor_telecomunicaciones_ano_trimestre__variacion_porcentual_similar_periodo_ano_anterior/datos.parquet'
where seccion = 'ÍNDICE DE CANTIDAD, PRECIO Y VALOR DE TELECOMUNICACIONESSEGÚN AÑO Y TRIMESTRE'
  and medida = 'CANTIDAD'
  and es_agregado = true
  and trimestre is not null
order by anio, trimestre;
```

Comparar por `medida` en 2025, trimestre 4:

```sql
select medida, valor
from 'datos/sectorial/telecomunicaciones/indice_cantidad_precio_valor_telecomunicaciones_ano_trimestre__variacion_porcentual_similar_periodo_ano_anterior/datos.parquet'
where seccion = 'ÍNDICE DE CANTIDAD, PRECIO Y VALOR DE TELECOMUNICACIONESSEGÚN AÑO Y TRIMESTRE'
  and es_agregado = true
  and medida is not null
  and anio = 2025
  and trimestre = 4
order by valor desc;
```

## Categorías

### `seccion`

- ÍNDICE DE CANTIDAD, PRECIO Y VALOR DE TELECOMUNICACIONES SEGÚN AÑO Y TRIMESTRE
- ÍNDICE DE CANTIDAD, PRECIO Y VALOR DE TELECOMUNICACIONESSEGÚN AÑO Y TRIMESTRE

### `medida`

- CANTIDAD > INTERNACIONAL
- CANTIDAD
- CANTIDAD > GENERAL
- PRECIOS > INTERNACIONAL
- PRECIOS
- PRECIOS > GENERAL
- VALOR > INTERNACIONAL
- VALOR
- VALOR > GENERAL

## De dónde viene

Cuadro `c02050102` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c02050102.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Instituto Nacional de Estadística (INE).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
