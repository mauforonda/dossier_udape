# Agregados monetarios

## Qué es

Datos anuales de 1990 a 2025, en porcentaje del PIB. Las categorías del cuadro están en `medida`.

|  |  |
| --- | --- |
| Periodo | 1990–2025, anual |
| Unidad | En porcentaje del PIB |
| Territorio más detallado | nacional |
| Filas | 288 |
| Tema | macroeconómico / monetario / base y variables monetarias |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `medida` | string | Encabezado de columna del cuadro: qué mide el valor. Los niveles se separan con ' > '. |
| `valor` | number | Valor publicado (en porcentaje del PIB). Nulo si la fuente no da un número. |
| `preliminar` | boolean | Verdadero si la fuente marca el dato como preliminar y puede revisarlo. |
| `notas` | string | Identificadores de las notas al pie que se aplican a la fila, separados por comas. |

- Cada fila es un valor del cuadro, identificado por: `anio`, `medida`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- La unidad es relativa (porcentaje, índice, tasa, precio o promedio): no sume los valores entre filas.

### Notas al pie

La columna `notas` indica las filas que llevan cada nota marcada; las demás valen para todo el cuadro.

- (*) Cifras referidas al Sistema Financiero desde julio de1996.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «M1»:

```sql
select anio, valor, preliminar
from 'datos/macroeconomico/monetario/agregados_monetarios__pct_pib/datos.parquet'
where medida = 'M1'
order by anio;
```

Comparar por `medida` en 2025:

```sql
select medida, valor
from 'datos/macroeconomico/monetario/agregados_monetarios__pct_pib/datos.parquet'
where medida is not null
  and anio = 2025
order by valor desc;
```

## Categorías

### `medida`

- M1
- M´1
- M2
- M´2
- M3
- M´3
- M4
- M´4

## De dónde viene

Cuadro `c01040104` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01040104.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Banco Central de Bolivia (BCB).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
