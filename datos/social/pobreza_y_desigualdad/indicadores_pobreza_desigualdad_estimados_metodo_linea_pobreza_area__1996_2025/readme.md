# Indicadores de pobreza y desigualdad estimados por el método de línea de pobreza según área geográfica

## Qué es

Datos anuales de 1996 a 2025, por área urbana o rural. Las categorías del cuadro están en `concepto`.

|  |  |
| --- | --- |
| Periodo | 1996–2025, anual (sin datos: 1998, 2003, 2004, 2010) |
| Unidad | No declarada por la fuente; vea el título |
| Territorio más detallado | nacional |
| Filas | 510 |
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
| `concepto_ruta` | string | Ruta completa de `concepto` con los grupos que la contienen, separados por ' > '. Identifica la categoría sin ambigüedad cuando el nombre se repite. |
| `nivel` | integer | Nivel de profundidad en la jerarquía (1 = más general). |
| `valor` | number | Valor publicado. Nulo si la fuente no da un número. |
| `dato_faltante` | string | Por qué no hay número (según el símbolo de la fuente). Nulo cuando hay valor. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |
| `notas` | string | Identificadores de las notas al pie que se aplican a la fila, separados por comas. |

- Cada fila es un valor del cuadro, identificado por: `serie`, `anio`, `periodo`, `area_geografica`, `concepto`, `concepto_ruta`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Use `concepto_ruta` para filtrar sin ambigüedad cuando `concepto` se repite en distintos grupos.
- Para sumar, filtre `es_agregado = false`.
- `area_geografica` nulo: la fila no se desglosa por esa dimensión; es total solo si `es_agregado = true`.

### Notas al pie

La columna `notas` indica las filas que llevan cada nota marcada; las demás valen para todo el cuadro.

- (1) Incluye Ciudades capitales de Departamento y El Alto.
- (2) Para el cálculo del Gini se excluye a los ingresos per cápita iguales a cero (0).
- (3) Al clasificar a la población en 100 grupos de igual tamaño, éste indicador corresponde a la relación del percentil 90 y el percentil 10.
- (4) Al clasificar a la población en 10 grupos de igual tamaño, éste indicador corresponde a la relación del decil 10 y el decil 1.
- Serie construida con la Canasta Básica Alimentaria 1990 para el Área Urbana y 1997 para el Área Rural.
- Serie construida con la Canasta Básica Alimentaria 2015-2016 para las áreas urbana y rural. Contempla los factores de expansión basados en las Estimaciones y Proyecciones Revisión 2025.

### Definiciones y notas generales

- Definición de Indicadores:
- Incidencia de Pobreza: Porcentaje de la población que se encuentra por debajo de la línea de pobreza la cual es calculada en función a un ingreso mínimo requerido para satisfacer las necesidades básicas.
- Incidencia de Pobreza Extrema: Porcentaje de la población cuyo ingreso total es tan bajo que aún destinándolo exclusivamente a la alimentación, no llegará a satisfacer los requerimientos nutricionales mínimos.
- Índice de Gini: Mide cuan desigual es una sociedad. Mientras más cerca a 1, la sociedad es más inequitativa, y lo contrario ocurre si el indicador está cerca de 0.
- Decil 10/Decil 1: Tanto el ratio Percentil 90/Percentil 10 como Decil 10/decil 1 son expresados como la relación del 10% más rico entre el 10% más pobre.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Decil 10/Decil 1»:

```sql
select anio, periodo, valor
from 'datos/social/pobreza_y_desigualdad/indicadores_pobreza_desigualdad_estimados_metodo_linea_pobreza_area__1996_2025/datos.parquet'
where serie = '1'
  and area_geografica is null
  and concepto_ruta = 'Decil 10/Decil 1'
  and es_agregado = true
order by anio, periodo;
```

Comparar por `concepto_ruta` en 2018:

```sql
select concepto_ruta, valor
from 'datos/social/pobreza_y_desigualdad/indicadores_pobreza_desigualdad_estimados_metodo_linea_pobreza_area__1996_2025/datos.parquet'
where serie = '1'
  and area_geografica is null
  and not es_agregado
  and concepto_ruta is not null
  and anio = 2018
  and periodo is null
order by valor desc;
```

Listar valores de `concepto_ruta`:

```sql
select distinct concepto_ruta, nivel
from 'datos/social/pobreza_y_desigualdad/indicadores_pobreza_desigualdad_estimados_metodo_linea_pobreza_area__1996_2025/datos.parquet'
order by 1;
```

## Categorías

### `serie`

- 1
- 2

### `periodo`

- 2003-2004

### `concepto` y su jerarquía (`concepto_ruta`)

8 categorías.

- Incidencia de pobreza (%)
- Incidencia de pobreza extrema (%)
- Índice de Gini
- Percentil 90/Percentil 10
- Decil 10/Decil 1
- Ciudades Capitales
  - Incidencia de pobreza (%)
  - Incidencia de pobreza extrema (%)

## De dónde viene

Cuadro `c03060101` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03060101.htm). Actualizado en la fuente el 2026-10-01; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Elaborado con información del Instituto Nacional de Estadística (INE), Encuesta Nacional de Empleo, Nov 1996 y 1997; Encuesta de Hogares - Programa Medición de Condiciones de Vida, Noviembre-Diciembre de 1999,2000,2001 y 2002 y Encuesta de Hogares 2003-2004, 2005, 2006, 2007, 2008, 2009, 2011, 2012 , 2013, 2014 y 2015.
- Fuente: Elaborado con información del Instituto Nacional de Estadística (INE), Encuesta Nacional de Empleo, Nov 1996 y 1997; Encuesta de Hogares - Programa Medición de Condiciones de Vida, Noviembre-Diciembre de 1999,2000,2001 y 2002 y Encuesta de Hogares 2003-2004, 2005, 2006, 2007, 2008, 2009, 2011, 2012 , 2013, 2014, 2015, 2016,2017 y 2018.
- Fuente: Elaborado con información del Instituto Nacional de Estadística (INE), Encuesta de Hogares.

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
