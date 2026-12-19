# Población total por sexo, según área y grupos quinquenales de edad

## Qué es

Datos anuales de 1976 a 2024, por área urbana o rural y sexo. Las categorías del cuadro están en `concepto`, `medida`.

|  |  |
| --- | --- |
| Periodo | 1976–2024, anual (sin datos: 1977, 1978, 1979, 1980, 1981, 1982, 1983, 1984, 1985, 1986, 1987, 1988, 1989, 1990, 1991…) |
| Unidad | No declarada por la fuente; vea el título |
| Territorio más detallado | nacional |
| Filas | 720 |
| Tema | social / demografía / censos y proyecciones de población |
| Detalle que declara la fuente | (Censos 1976 - 2024) |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `periodo` | string | Periodo tal como lo escribe la fuente cuando no es un año, mes o trimestre simple. |
| `area_geografica` | string | Área geográfica: Urbana o Rural. |
| `sexo` | string | Sexo: Hombres o Mujeres. |
| `concepto` | string | Categoría o concepto de la fila. |
| `medida` | string | Encabezado de columna del cuadro: qué mide el valor. Los niveles se separan con ' > '. |
| `valor` | integer | Valor publicado. Nulo si la fuente no da un número. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |

- Cada fila es un valor del cuadro, identificado por: `anio`, `periodo`, `area_geografica`, `sexo`, `concepto`, `medida`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Para sumar, filtre `es_agregado = false`.
- Una fila con `area_geografica` nulo no distingue esa dimensión: es el total o el promedio de sus categorías.
- `sexo` nulo: la fila no se desglosa por esa dimensión; es total solo si `es_agregado = true`.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «0 – 4» (Población total):

```sql
select anio, periodo, valor
from 'datos/social/demografia/poblacion_total_sexo_area_grupos_quinquenales_edad/datos.parquet'
where area_geografica is null
  and sexo is null
  and concepto = '0 – 4'
  and medida = 'Población total'
  and es_agregado = true
order by anio, periodo;
```

Listar valores de `concepto`:

```sql
select distinct concepto
from 'datos/social/demografia/poblacion_total_sexo_area_grupos_quinquenales_edad/datos.parquet'
order by 1;
```

## Categorías

### `periodo`

- Censo 1976
- Censo 1992
- Censo 2001
- Censo 2012
- Censo 2024

### `concepto`

- Total
- 0 – 4
- 5 – 9
- 10 – 14
- 15 – 19
- 20 – 24
- 25 – 29
- 30 – 34
- 35 – 39
- 40 – 44
- 45 – 49
- 50 – 54
- 55 – 59
- 60 – 64
- 65 o más
- Sin especificar

### `medida`

- Población total
- Total

## De dónde viene

Cuadro `c03010102` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03010102.htm). Actualizado en la fuente el 2025-09-19; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Instituto Nacional de Estadística (INE).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
