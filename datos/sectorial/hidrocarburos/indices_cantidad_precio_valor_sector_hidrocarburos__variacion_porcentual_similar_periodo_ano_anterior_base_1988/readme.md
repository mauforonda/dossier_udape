# Índices de cantidad, precio y valor del sector hidrocarburos

## Qué es

Datos trimestrales de 1981 a 2025, en variación porcentual a similar periodo del año anterior; Base 1988; variación porcentual a similar periodo del año anterior; Base 1990. Las categorías del cuadro están en `medida`.

|  |  |
| --- | --- |
| Periodo | 1981–2025, trimestral |
| Unidad | Variación porcentual a similar periodo del año anterior; Base 1988; Variación porcentual a similar periodo del año anterior; Base 1990 |
| Territorio más detallado | nacional |
| Filas | 884 |
| Tema | sectorial / hidrocarburos / actividad hidrocarburos |
| Detalle que declara la fuente | (Variación porcentual a similar período del año anterior) (Base 1988) (1981 - 1988) y (Base 1990) (1989 - 2025) |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `trimestre` | integer | Trimestre (1 a 4). Nulo: la fila no es de un trimestre en particular. |
| `medida` | string | Encabezado de columna del cuadro: qué mide el valor. Los niveles se separan con ' > '. |
| `unidad` | string | Unidad del valor de la fila. |
| `valor` | number | Valor publicado. Nulo si la fuente no da un número. |
| `dato_faltante` | string | Por qué no hay número (según el símbolo de la fuente). Nulo cuando hay valor. |
| `preliminar` | boolean | Verdadero si la fuente marca el dato como preliminar y puede revisarlo. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |

- Cada fila es un valor del cuadro, identificado por: `anio`, `trimestre`, `medida`, `unidad`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- La unidad es relativa (porcentaje, índice, tasa, precio o promedio): no sume los valores entre filas.
- El cuadro mezcla unidades: filtre por `unidad` antes de comparar o sumar.
- Una fila con `trimestre` nulo es el valor del año (total, promedio o cierre, según el cuadro).

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «EXTRACCIÓN CANTIDAD»:

```sql
select anio, trimestre, valor, preliminar
from 'datos/sectorial/hidrocarburos/indices_cantidad_precio_valor_sector_hidrocarburos__variacion_porcentual_similar_periodo_ano_anterior_base_1988/datos.parquet'
where medida = 'EXTRACCIÓN CANTIDAD'
  and unidad = 'Variación porcentual a similar periodo del año anterior; Base 1990'
  and es_agregado = false
  and trimestre is not null
order by anio, trimestre;
```

Comparar por `medida` en 2025, trimestre 4:

```sql
select medida, valor
from 'datos/sectorial/hidrocarburos/indices_cantidad_precio_valor_sector_hidrocarburos__variacion_porcentual_similar_periodo_ano_anterior_base_1988/datos.parquet'
where unidad = 'Variación porcentual a similar periodo del año anterior; Base 1990'
  and es_agregado = false
  and medida is not null
  and anio = 2025
  and trimestre = 4
order by valor desc;
```

## Categorías

### `medida`

- EXTRACCIÓN CANTIDAD
- VENTA DE PRODUCTOS REFINADOS > CANTIDAD
- VENTA DE PRODUCTOS REFINADOS > PRECIO
- VENTA DE PRODUCTOS REFINADOS > VALOR

### `unidad`

- Variación porcentual a similar periodo del año anterior; Base 1988
- Variación porcentual a similar periodo del año anterior; Base 1990

## De dónde viene

Cuadro `c02020102` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c02020102.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Instituto Nacional de Estadística (INE).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
