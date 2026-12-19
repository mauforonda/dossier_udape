# Indicadores de urbanización y distribución espacial de la población, según departamento

## Qué es

Datos anuales de 1992 a 2024, por departamento. Las categorías del cuadro están en `medida`.

|  |  |
| --- | --- |
| Periodo | 1992–2024, anual (sin datos: 1993, 1994, 1995, 1996, 1997, 1998, 1999, 2000, 2002, 2003, 2004, 2005, 2006, 2007, 2008…) |
| Unidad | No declarada por la fuente; vea el título |
| Territorio más detallado | departamento |
| Filas | 160 |
| Tema | social / demografía / censos y proyecciones de población |
| Detalle que declara la fuente | (Censos 2001 - 2024) |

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

### Definiciones y notas generales

- Definiciones:
- Densidad de la población. La densidad de la población se define como el número de personas por Km
- Tasa anual de crecimiento. Es el incremento anual de una población durante un período determinado, expresado como un porcentaje de la población base.
- Tasa de urbanización. La tasa de urbanización se define como la diferencia entre la tasa de crecimiento de la población urbana respecto a la población total.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Densidad de la población (hab/Km2)»:

```sql
select anio, periodo, valor
from 'datos/social/demografia/indicadores_urbanizacion_distribucion_espacial_poblacion_departamento/datos.parquet'
where departamento is null
  and medida = 'Densidad de la población (hab/Km2)'
  and es_agregado = true
order by anio, periodo;
```

Comparar por `departamento` en 2024:

```sql
select departamento, valor
from 'datos/social/demografia/indicadores_urbanizacion_distribucion_espacial_poblacion_departamento/datos.parquet'
where medida = 'Densidad de la población (hab/Km2)'
  and departamento is not null
  and anio = 2024
  and periodo is null
order by valor desc;
```

## Categorías

### `periodo`

- 1992-2001
- 2001-2012
- 2012-2024

### `medida`

- Densidad de la población (hab/Km2)
- Tasa anual de crecimiento (%)
- Tasa anual de crecimiento de la población urbana (%)
- Tasa anual de crecimiento de la población rural (%)
- Tasa de urbanización

## De dónde viene

Cuadro `c03010110` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03010110.htm). Actualizado en la fuente el 2025-09-19; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Elaborado en base a los Censos de Población y Vivienda del Instituto Nacional de Estadística (INE).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
