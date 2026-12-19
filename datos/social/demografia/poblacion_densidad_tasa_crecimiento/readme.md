# Población, densidad y tasa de crecimiento

## Qué es

Datos anuales de 1976 a 2024, por departamento. Las categorías del cuadro están en `medida`.

|  |  |
| --- | --- |
| Periodo | 1976–2024, anual (sin datos: 1977, 1978, 1979, 1980, 1981, 1982, 1983, 1984, 1985, 1986, 1987, 1988, 1989, 1990, 1991…) |
| Unidad | No declarada por la fuente; vea el título |
| Territorio más detallado | departamento |
| Filas | 150 |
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
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |

- Cada fila es un valor del cuadro, identificado por: `anio`, `periodo`, `departamento`, `medida`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Para sumar, filtre `es_agregado = false`.
- Las filas con `departamento` nulo son del ámbito nacional (total o promedio publicado por la fuente); no las sume con las de los departamentos.

### Advertencias

- La superficie (km²) es un dato fijo de cada departamento y no tiene año.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Densidad de la población (hab/Km2)»:

```sql
select anio, periodo, valor
from 'datos/social/demografia/poblacion_densidad_tasa_crecimiento/datos.parquet'
where departamento is null
  and medida = 'Densidad de la población (hab/Km2)'
  and es_agregado = true
order by anio, periodo;
```

Comparar por `departamento` en 2024:

```sql
select departamento, valor
from 'datos/social/demografia/poblacion_densidad_tasa_crecimiento/datos.parquet'
where medida = 'Densidad de la población (hab/Km2)'
  and departamento is not null
  and anio = 2024
  and periodo is null
order by valor desc;
```

## Categorías

### `periodo`

- 1976-1992
- 1992-2001
- 2001-2012
- 2012-2024

### `medida`

- Población (hab)
- Superficie (Km2)
- Densidad de la población (hab/Km2)
- Tasa de crecimiento (%)

## De dónde viene

Cuadro `c03010103` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03010103.htm). Actualizado en la fuente el 2025-08-26; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Instituto Nacional de Estadística (INE).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
