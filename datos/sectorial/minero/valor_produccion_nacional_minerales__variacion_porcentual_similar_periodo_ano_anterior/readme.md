# Valor de la producción nacional de minerales

## Qué es

Datos trimestrales de 1992 a 2025, en variación Porcentual a Similar Periodo del Año Anterior. Las categorías del cuadro están en `medida`.

|  |  |
| --- | --- |
| Periodo | 1992–2025, trimestral |
| Unidad | Variación Porcentual a Similar Periodo del Año Anterior |
| Territorio más detallado | nacional |
| Filas | 2160 |
| Tema | sectorial / minero / actividad minero |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `seccion` | string | Sección de la hoja a la que pertenece la fila. Filtre por una sección en cada consulta. |
| `anio` | integer | Año (gestión). |
| `trimestre` | integer | Trimestre (1 a 4). Nulo: la fila no es de un trimestre en particular. |
| `medida` | string | Encabezado de columna del cuadro: qué mide el valor. Los niveles se separan con ' > '. |
| `valor` | number | Valor publicado (variación Porcentual a Similar Periodo del Año Anterior). Nulo si la fuente no da un número. |
| `dato_faltante` | string | Por qué no hay número (según el símbolo de la fuente). Nulo cuando hay valor. |
| `preliminar` | boolean | Verdadero si la fuente marca el dato como preliminar y puede revisarlo. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |
| `notas` | string | Identificadores de las notas al pie que se aplican a la fila, separados por comas. |

- Cada fila es un valor del cuadro, identificado por: `seccion`, `anio`, `trimestre`, `medida`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- La unidad es relativa (porcentaje, índice, tasa, precio o promedio): no sume los valores entre filas.
- Una fila con `trimestre` nulo es el valor del año (total, promedio o cierre, según el cuadro).

### Notas al pie

La columna `notas` indica las filas que llevan cada nota marcada; las demás valen para todo el cuadro.

- (1) La cifra de producción de oro corresponde a una estimación del Ministerio de Minería y Metalurgia en base a datos de exportaciones, ventas en mercado interno para producción de joyas e información proveniente del SENARECOM.
- Datos actualizados desde la gestión 2010 por el Ministerio de Minería y Metalurgia.

### Definiciones y notas generales

- n.d.: No disponible.
- n.a.: No aplica.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «ANTIMONIO» (VALOR DE LA PRODUCCIÓN NACIONAL DE MINERALES):

```sql
select anio, trimestre, valor, preliminar
from 'datos/sectorial/minero/valor_produccion_nacional_minerales__variacion_porcentual_similar_periodo_ano_anterior/datos.parquet'
where seccion = 'VALOR DE LA PRODUCCIÓN NACIONAL DE MINERALES'
  and medida = 'ANTIMONIO'
  and es_agregado = false
  and trimestre is not null
order by anio, trimestre;
```

Comparar por `medida` en 2009, trimestre 4:

```sql
select medida, valor
from 'datos/sectorial/minero/valor_produccion_nacional_minerales__variacion_porcentual_similar_periodo_ano_anterior/datos.parquet'
where seccion = 'VALOR DE LA PRODUCCIÓN NACIONAL DE MINERALES'
  and es_agregado = false
  and medida is not null
  and anio = 2009
  and trimestre = 4
order by valor desc;
```

## Categorías

### `seccion`

- VALOR DE LA PRODUCCIÓN NACIONAL DE MINERALES
- PRODUCCIÓN NACIONAL DE MINERALES

### `medida`

- ZINC
- ESTAÑO
- ORO
- PLATA
- ANTIMONIO
- PLOMO
- WOLFRAM
- COBRE
- BISMUTO
- HIERRO
- ULEXITA
- ACIDO BORICO
- TRIOXIDO DE ARSENICO
- SAL NATURAL
- BARITINA
- CARBONATO DE LITIO
- CLORURO DE POTASIO
- MANGANESO

## De dónde viene

Cuadro `c02080109` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c02080109.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Ministerio de Minería y Metalurgia (MMM).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
