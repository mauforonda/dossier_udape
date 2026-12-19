# Estructura del envejecimiento de la poblacion, según departamento

## Qué es

Datos anuales de 2001 a 2024, por departamento. Las categorías del cuadro están en `medida`.

|  |  |
| --- | --- |
| Periodo | 2001–2024, anual (sin datos: 2002, 2003, 2004, 2005, 2006, 2007, 2008, 2009, 2010, 2011, 2013, 2014, 2015, 2016, 2017…) |
| Unidad | No declarada por la fuente; vea el título |
| Territorio más detallado | departamento |
| Filas | 180 |
| Tema | social / demografía / censos y proyecciones de población |
| Detalle que declara la fuente | (Censos 2012 - 2024) |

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
- Edad mediana. Es una medida de tendencia central y se interpreta como el valor que divide a la población en dos partes iguales.
- Índice de envejecimiento. Expresa la relación entre la población adulta mayor (60 y más años), respecto a la población menor de 15 años (0 a 14 años).
- Relación de apoyo potencial. Expresa la relación entre la población de 15 a 59 años, respecto a la población adulta mayor (60 y más años).

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Edad mediana de la población (Años)»:

```sql
select anio, periodo, valor
from 'datos/social/demografia/estructura_envejecimiento_poblacion_departamento/datos.parquet'
where departamento is null
  and medida = 'Edad mediana de la población (Años)'
  and es_agregado = true
order by anio, periodo;
```

Comparar por `departamento` en 2024, periodo Censo 2024:

```sql
select departamento, valor
from 'datos/social/demografia/estructura_envejecimiento_poblacion_departamento/datos.parquet'
where medida = 'Edad mediana de la población (Años)'
  and departamento is not null
  and anio = 2024
  and periodo = 'Censo 2024'
order by valor desc;
```

## Categorías

### `periodo`

- Censo 2001
- Censo 2012
- Censo 2024

### `medida`

- Porcentaje de población respecto al total > 0-14 años
- Porcentaje de población respecto al total > 15-59 años
- Porcentaje de población respecto al total > 60 y más años
- Edad mediana de la población (Años)
- Índice de envejecimiento (Por 100)
- Relación de apoyo potencial

## De dónde viene

Cuadro `c03010112` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03010112.htm). Actualizado en la fuente el 2025-09-19; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Instituto Nacional de Estadística (INE).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
