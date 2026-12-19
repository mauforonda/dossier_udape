# Pobreza estimada por el método de línea de pobreza según grupo etario y área geográfica

## Qué es

Datos anuales de 1996 a 2025, por área urbana o rural. Las categorías del cuadro están en `concepto`, `medida`.

|  |  |
| --- | --- |
| Periodo | 1996–2025, anual (sin datos: 1998, 2003, 2004, 2010) |
| Unidad | No declarada por la fuente; vea el título |
| Territorio más detallado | nacional |
| Filas | 4230 |
| Tema | social / pobreza y desigualdad / pobreza y pobreza extrema de niñas, niños y adolescentes |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `periodo` | string | Periodo tal como lo escribe la fuente cuando no es un año, mes o trimestre simple. |
| `area_geografica` | string | Área geográfica: Urbana o Rural. |
| `concepto` | string | Categoría o concepto de la fila. |
| `concepto_ruta` | string | Ruta completa de `concepto` con los grupos que la contienen, separados por ' > '. Identifica la categoría sin ambigüedad cuando el nombre se repite. |
| `nivel` | integer | Nivel de profundidad en la jerarquía (1 = más general). |
| `medida` | string | Encabezado de columna del cuadro: qué mide el valor. Los niveles se separan con ' > '. |
| `valor` | number | Valor publicado. Nulo si la fuente no da un número. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |
| `notas` | string | Identificadores de las notas al pie que se aplican a la fila, separados por comas. |

- Cada fila es un valor del cuadro, identificado por: `anio`, `periodo`, `area_geografica`, `concepto`, `concepto_ruta`, `medida`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Use `concepto_ruta` para filtrar sin ambigüedad cuando `concepto` se repite en distintos grupos.
- Para sumar, filtre `es_agregado = false`.
- Una fila con `area_geografica` nulo no distingue esa dimensión: es el total o el promedio de sus categorías.

### Advertencias

- En «Entre 0 y 17 años», solo el número de personas es la suma de sus tres grupos de edad (con diferencias de redondeo). Los porcentajes, el ingreso per cápita y las incidencias de pobreza no se suman.

### Notas al pie

La columna `notas` indica las filas que llevan cada nota marcada; las demás valen para todo el cuadro.

- (*) Contempla los factores de expansión basados en las Estimaciones y Proyecciones Revisión 2025.

### Definiciones y notas generales

- Definición de Indicadores:
- Incidencia de Pobreza: Porcentaje de la población que se encuentra por debajo de la línea de pobreza la cual es calculada en función a un ingreso mínimo requerido para satisfacer las necesidades básicas.
- Incidencia de Pobreza Extrema: Porcentaje de la población cuyo ingreso total es tan bajo que aún destinándolo exclusivamente a la alimentación, no llegará a satisfacer los requerimientos nutricionales mínimos.
- Brecha de Pobreza: Es la distancia entre la línea de pobreza y el ingreso de los pobres ponderada por la incidencia de la pobreza.
- Severidad de Pobreza: Es la distancia entre la línea de pobreza y el ingreso de los pobres elevada al cuadrado ponderada por la incidencia de la pobreza.
- Nota: La serie 1996-2015 está basada en la canasta básica alimentaria 1991 (área urbana) y 1997 (área rural).
- La serie 2016-2024 está basada en la canasta básica alimentaria 2015-2016,

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Nº de personas (En miles)»:

```sql
select anio, periodo, valor
from 'datos/social/pobreza_y_desigualdad/pobreza_estimada_metodo_linea_pobreza_grupo_etario_area_geografica/datos.parquet'
where area_geografica is null
  and concepto_ruta is null
  and medida = 'Nº de personas (En miles)'
  and es_agregado = true
order by anio, periodo;
```

Listar valores de `concepto_ruta`:

```sql
select distinct concepto_ruta, nivel
from 'datos/social/pobreza_y_desigualdad/pobreza_estimada_metodo_linea_pobreza_grupo_etario_area_geografica/datos.parquet'
order by 1;
```

## Categorías

### `periodo`

- 2003-2004

### `concepto` y su jerarquía (`concepto_ruta`)

7 categorías.

- Entre 0 y 17 años
  - Menor a 5 años
  - Entre 6 a 11 años
  - Entre 12 y 17 años
- Entre 18 y 28 años
- Entre 29 y 59 años
- Mayor a 60 años

### `medida`

- Nº de personas (En miles)
- % de personas
- Ingreso Per Cápita del Hogar (Bs)
- Incidencia de Pobreza (%)
- Incidencia de Pobreza Extrema (%)
- Brecha de Pobreza (%)
- Severidad de Pobreza (%)

## De dónde viene

Cuadro `c03060901` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03060901.htm). Actualizado en la fuente el 2026-10-01; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Elaborado con información del Instituto Nacional de Estadística (INE), Encuesta Nacional de Empleo (1996 y 1997) y Encuesta de Hogares Medición de Condiciones de Vida, Noviembre 1999.
- Fuente: Elaborado con información del Instituto Nacional de Estadística (INE), Encuesta de Hogares Medición de Condiciones de Vida (2000, 2001, 2002).
- Fuente: Elaborado con información del Instituto Nacional de Estadística (INE), Encuesta de Hogares (2003-2004, 2005, 2006).
- Fuente: Elaborado con información del Instituto Nacional de Estadística (INE), Encuesta de Hogares (2007, 2008, 2009).
- Fuente: Elaborado con información del Instituto Nacional de Estadística (INE), Encuesta de Hogares (2011, 2012, 2013).
- Fuente: Elaborado con información del Instituto Nacional de Estadística (INE), Encuesta de Hogares (2014 y 2015).
- Fuente: Elaborado con información del Instituto Nacional de Estadística (INE), Encuesta de Hogares (2016, 2017, 2018, 2019).
- Fuente: Elaborado con información del Instituto Nacional de Estadística (INE), Encuesta de Hogares (2020, 2021, 2022).
- Fuente: Elaborado con información del Instituto Nacional de Estadística (INE), Encuesta de Hogares (2023, 2024, 2025).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
