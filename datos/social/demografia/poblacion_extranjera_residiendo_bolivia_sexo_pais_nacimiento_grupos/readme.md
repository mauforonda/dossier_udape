# Población extranjera residiendo en Bolivia, por sexo y país de nacimiento, según grupos quinquenales de edad

## Qué es

Datos anuales de 2001 a 2024, por sexo. Las categorías del cuadro están en `concepto`, `medida`.

|  |  |
| --- | --- |
| Periodo | 2001–2024, anual (sin datos: 2002, 2003, 2004, 2005, 2006, 2007, 2008, 2009, 2010, 2011, 2013, 2014, 2015, 2016, 2017…) |
| Unidad | No declarada por la fuente; vea el título |
| Territorio más detallado | país |
| Filas | 1196 |
| Tema | social / demografía / censos y proyecciones de población |
| Detalle que declara la fuente | (Censos 2001 - 2024) |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `sexo` | string | Sexo: Hombres o Mujeres. |
| `concepto` | string | Categoría o concepto de la fila. |
| `medida` | string | Encabezado de columna del cuadro: qué mide el valor. Los niveles se separan con ' > '. |
| `valor` | integer | Valor publicado. Nulo si la fuente no da un número. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |

- Cada fila es un valor del cuadro, identificado por: `anio`, `sexo`, `concepto`, `medida`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Para sumar, filtre `es_agregado = false`.
- Una fila con `sexo` nulo no distingue esa dimensión: es el total o el promedio de sus categorías.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «0 - 4» (Argentina):

```sql
select anio, valor
from 'datos/social/demografia/poblacion_extranjera_residiendo_bolivia_sexo_pais_nacimiento_grupos/datos.parquet'
where sexo is null
  and concepto = '0 - 4'
  and medida = 'Argentina'
  and es_agregado = true
order by anio;
```

Listar valores de `concepto`:

```sql
select distinct concepto
from 'datos/social/demografia/poblacion_extranjera_residiendo_bolivia_sexo_pais_nacimiento_grupos/datos.parquet'
order by 1;
```

## Categorías

### `concepto`

- Total
- 0 - 4
- 5 - 9
- 10 - 14
- 15 - 19
- 20 - 24
- 25 - 29
- 30 - 34
- 35 - 39
- 40 - 44
- 45 - 49
- 50 - 54
- 55 - 59
- 60 - 64
- 65 - 69
- 70 - 74
- 75 - 79
- 80 - 84
- 85 y más

### `medida`

- Total
- Argentina
- Brasil
- Chile
- Paraguay
- Perú
- Resto países

## De dónde viene

Cuadro `c03010115` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03010115.htm). Actualizado en la fuente el 2025-09-19; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Instituto Nacional de Estadística (INE).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
