# Población total y distribución porcentual, según departamento

## Qué es

Datos anuales de 1976 a 2024, por departamento. Las categorías del cuadro están en `medida`.

|  |  |
| --- | --- |
| Periodo | 1976–2024, anual (sin datos: 1977, 1978, 1979, 1980, 1981, 1982, 1983, 1984, 1985, 1986, 1987, 1988, 1989, 1990, 1991…) |
| Unidad | No declarada por la fuente; vea el título |
| Territorio más detallado | departamento |
| Filas | 90 |
| Tema | social / demografía / censos y proyecciones de población |
| Detalle que declara la fuente | (Censos 1976 - 2024) |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `periodo` | string | Periodo tal como lo escribe la fuente cuando no es un año, mes o trimestre simple. |
| `departamento` | string | Departamento de Bolivia. |
| `medida` | string | Encabezado de columna del cuadro: qué mide el valor. Los niveles se separan con ' > '. |
| `valor` | number | Valor publicado. Nulo si la fuente no da un número. |

- Cada fila es un valor del cuadro, identificado por: `anio`, `periodo`, `departamento`, `medida`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Las filas de total de la fuente que coinciden con la suma de los departamentos se retiraron: obtenga el total sumando.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Distribución porcentual» (Beni):

```sql
select anio, periodo, valor
from 'datos/social/demografia/poblacion_total_distribucion_porcentual_departamento/datos.parquet'
where departamento = 'Beni'
  and medida = 'Distribución porcentual'
order by anio, periodo;
```

Comparar por `departamento` en 2024, periodo Censo 2024:

```sql
select departamento, valor
from 'datos/social/demografia/poblacion_total_distribucion_porcentual_departamento/datos.parquet'
where medida = 'Distribución porcentual'
  and departamento is not null
  and anio = 2024
  and periodo = 'Censo 2024'
order by valor desc;
```

## Categorías

### `periodo`

- Censo 1976
- Censo 1992
- Censo 2001
- Censo 2012
- Censo 2024

### `medida`

- Población
- Distribución porcentual

## De dónde viene

Cuadro `c03010101` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03010101.htm). Actualizado en la fuente el 2025-08-26; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Instituto Nacional de Estadística (INE).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
