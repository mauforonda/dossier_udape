# Indicadores de pobreza y desigualdad fgt (foster greer y thorbecke) estimados por el método de línea de pobreza según área geográfica

## Qué es

Datos anuales de 1996 a 2025, en porcentaje, por área urbana o rural. Las categorías del cuadro están en `concepto`, `medida`.

|  |  |
| --- | --- |
| Periodo | 1996–2025, anual (sin datos: 1998, 2003, 2004, 2010) |
| Unidad | En porcentaje |
| Territorio más detallado | nacional |
| Filas | 720 |
| Tema | social / pobreza y desigualdad / pobreza y desigualdad - nacional |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `serie` | string | Serie con cifras distintas para los mismos periodos (cambio de base o metodología). Elija una sola serie. serie 1: bloques de 1996-2018; serie 2: bloques de 2016-2025. |
| `anio` | integer | Año (gestión). |
| `periodo` | string | Periodo tal como lo escribe la fuente cuando no es un año, mes o trimestre simple. |
| `area_geografica` | string | Área geográfica: Urbana o Rural. |
| `concepto` | string | Categoría o concepto de la fila. |
| `medida` | string | Encabezado de columna del cuadro: qué mide el valor. Los niveles se separan con ' > '. |
| `valor` | number | Valor publicado (en porcentaje). Nulo si la fuente no da un número. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |
| `notas` | string | Identificadores de las notas al pie que se aplican a la fila, separados por comas. |

- Cada fila es un valor del cuadro, identificado por: `serie`, `anio`, `periodo`, `area_geografica`, `concepto`, `medida`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- La unidad es relativa (porcentaje, índice, tasa, precio o promedio): no sume los valores entre filas.
- `area_geografica` nulo: la fila no se desglosa por esa dimensión; es total solo si `es_agregado = true`.

### Notas al pie

La columna `notas` indica las filas que llevan cada nota marcada; las demás valen para todo el cuadro.

- Serie construida con la Canasta Básica Alimentaria 1990 para el área urbana y 1997 para el área rural.
- (1) Incluye Ciudades capitales de Departamento y El Alto.
- Serie construida con la Canasta Básica Alimentaria 2015-2016 para las áreas urbana y rural. Contempla los factores de expansión basados en las Estimaciones y Proyecciones Revisión 2025.

### Definiciones y notas generales

- Definiciones:
- Incidencia de Pobreza (FGT0): Mide el porcentaje de la población que vive con un ingreso menor a la línea de pobreza.
- Brecha de pobreza (FGT1): Mide la distancia promedio de los ingresos de los hogares a la línea de pobreza.
- Magnitud (FGT2): Mide la desigualdad entre los pobres.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Brecha de Pobreza (FGT1)»:

```sql
select anio, periodo, valor
from 'datos/social/pobreza_y_desigualdad/indicadores_pobreza_desigualdad_fgt_foster_greer_thorbecke_estimados/datos.parquet'
where serie = '1'
  and area_geografica is null
  and concepto is null
  and medida = 'Pobreza > Brecha de Pobreza (FGT1)'
  and es_agregado = true
order by anio, periodo;
```

Comparar por `concepto` en 2018:

```sql
select concepto, valor
from 'datos/social/pobreza_y_desigualdad/indicadores_pobreza_desigualdad_fgt_foster_greer_thorbecke_estimados/datos.parquet'
where serie = '1'
  and area_geografica is null
  and medida = 'Pobreza > Brecha de Pobreza (FGT1)'
  and not es_agregado
  and concepto is not null
  and anio = 2018
  and periodo is null
order by valor desc;
```

Listar valores de `concepto`:

```sql
select distinct concepto
from 'datos/social/pobreza_y_desigualdad/indicadores_pobreza_desigualdad_fgt_foster_greer_thorbecke_estimados/datos.parquet'
order by 1;
```

## Categorías

### `serie`

- 1
- 2

### `periodo`

- 2003-2004

### `concepto`

- Ciudades Capitales

### `medida`

- Pobreza > Incidencia de Pobreza (FGT0)
- Pobreza > Brecha de Pobreza (FGT1)
- Pobreza > Magnitud de Pobreza (FGT2)
- Pobreza extrema (indigencia) > Incidencia de Pobreza (FGT0)
- Pobreza extrema (indigencia) > Brecha de Pobreza (FGT1)
- Pobreza extrema (indigencia) > Magnitud de Pobreza (FGT2)

## De dónde viene

Cuadro `c03060103` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03060103.htm). Actualizado en la fuente el 2026-10-01; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Elaborado con información del Instituto Nacional de Estadística (INE), Encuesta Nacional de Empleo Noviembre 1996; Encuesta Nacional de Empleo Noviembre-1997; Encuesta de Hogares - Programa Medición de Condiciones de Vida, Noviembre-Diciembre de 1999,2000,2001,2002; Encuesta de Hogares 2003-2004, 2005, 2006, 2007, 2008, 2009, 2011, 2012, 2013, 2014, 2015, 2016, 2017, 2018).
- Fuente: Elaborado con información del Instituto Nacional de Estadística (INE), Encuesta de Hogares.

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
