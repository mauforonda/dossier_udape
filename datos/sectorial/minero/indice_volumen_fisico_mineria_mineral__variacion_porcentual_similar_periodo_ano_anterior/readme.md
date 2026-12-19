# Índice de volumen físico de la minería por mineral

## Qué es

Datos trimestrales de 1991 a 2025, en variación porcentual a Similar Periodo del Año Anterior. Las categorías del cuadro están en `medida`.

|  |  |
| --- | --- |
| Periodo | 1991–2025, trimestral |
| Unidad | Variación porcentual a Similar Periodo del Año Anterior |
| Territorio más detallado | nacional |
| Filas | 1525 |
| Tema | sectorial / minero / actividad minero |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `trimestre` | integer | Trimestre (1 a 4). Nulo: la fila no es de un trimestre en particular. |
| `medida` | string | Encabezado de columna del cuadro: qué mide el valor. Los niveles se separan con ' > '. |
| `valor` | number | Valor publicado (variación porcentual a Similar Periodo del Año Anterior). Nulo si la fuente no da un número. |
| `dato_faltante` | string | Por qué no hay número (según el símbolo de la fuente). Nulo cuando hay valor. |
| `preliminar` | boolean | Verdadero si la fuente marca el dato como preliminar y puede revisarlo. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |

- Cada fila es un valor del cuadro, identificado por: `anio`, `trimestre`, `medida`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- La unidad es relativa (porcentaje, índice, tasa, precio o promedio): no sume los valores entre filas.
- Una fila con `trimestre` nulo es el valor del año (total, promedio o cierre, según el cuadro).

### Definiciones y notas generales

- n.a.: No aplica.
- n.d.: No disponible.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «ANTIMONIO»:

```sql
select anio, trimestre, valor, preliminar
from 'datos/sectorial/minero/indice_volumen_fisico_mineria_mineral__variacion_porcentual_similar_periodo_ano_anterior/datos.parquet'
where medida = 'ANTIMONIO'
  and es_agregado = false
  and trimestre is not null
order by anio, trimestre;
```

Comparar por `medida` en 2025, trimestre 4:

```sql
select medida, valor
from 'datos/sectorial/minero/indice_volumen_fisico_mineria_mineral__variacion_porcentual_similar_periodo_ano_anterior/datos.parquet'
where es_agregado = false
  and medida is not null
  and anio = 2025
  and trimestre = 4
order by valor desc;
```

## Categorías

### `medida`

- ESTAÑO
- PLOMO
- ZINC
- WÓLFRAM
- PLATA
- ANTIMONIO
- ORO
- GENERAL
- COBRE

## De dónde viene

Cuadro `c02080102` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c02080102.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Instituto Nacional de Estadística (INE).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
