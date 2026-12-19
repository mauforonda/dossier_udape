# Velocidad de circulación del dinero

## Qué es

Datos anuales de 1990 a 2025. Las categorías del cuadro están en `medida`.

|  |  |
| --- | --- |
| Periodo | 1990–2025, anual |
| Unidad | No declarada por la fuente; vea el título |
| Territorio más detallado | nacional |
| Filas | 288 |
| Tema | macroeconómico / monetario / base y variables monetarias |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `medida` | string | Encabezado de columna del cuadro: qué mide el valor. Los niveles se separan con ' > '. |
| `valor` | number | Valor publicado. Nulo si la fuente no da un número. |
| `preliminar` | boolean | Verdadero si la fuente marca el dato como preliminar y puede revisarlo. |
| `notas` | string | Identificadores de las notas al pie que se aplican a la fila, separados por comas. |

- Cada fila es un valor del cuadro, identificado por: `anio`, `medida`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.

### Notas al pie

La columna `notas` indica las filas que llevan cada nota marcada; las demás valen para todo el cuadro.

- (*) Cifras referidas al Sistema Financiero desde julio de 1996.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «PIB/M1»:

```sql
select anio, valor, preliminar
from 'datos/macroeconomico/monetario/velocidad_circulacion_dinero/datos.parquet'
where medida = 'PIB/M1'
order by anio;
```

Comparar por `medida` en 2025:

```sql
select medida, valor
from 'datos/macroeconomico/monetario/velocidad_circulacion_dinero/datos.parquet'
where medida is not null
  and anio = 2025
order by valor desc;
```

## Categorías

### `medida`

- PIB/M1
- PIB/M´1
- PIB/M2
- PIB/M´2
- PIB/M3
- PIB/M´3
- PIB/M4
- PIB/M´4

## De dónde viene

Cuadro `c01040105` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01040105.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Banco Central de Bolivia (BCB).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
