# Salario mínimo nacional por año

## Qué es

Datos anuales de 1991 a 2026, en bolivianos. Las categorías del cuadro están en `concepto`.

|  |  |
| --- | --- |
| Periodo | 1991–2026, anual |
| Unidad | En bolivianos |
| Territorio más detallado | nacional |
| Filas | 36 |
| Tema | social / empleo y salarios / salarios y remuneraciones |

Todos los valores están bajo el encabezado «Salario mínimo (En Bs. corrientes)».

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `concepto` | string | Categoría o concepto de la fila. |
| `concepto_ruta` | string | Ruta completa de `concepto` con los grupos que la contienen, separados por ' > '. Identifica la categoría sin ambigüedad cuando el nombre se repite. |
| `nivel` | integer | Nivel de profundidad en la jerarquía (1 = más general). |
| `valor` | number | Valor publicado (en bolivianos). Nulo si la fuente no da un número. |
| `notas` | string | Identificadores de las notas al pie que se aplican a la fila, separados por comas. |

- Cada fila es un valor del cuadro, identificado por: `anio`, `concepto`, `concepto_ruta`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Use `concepto_ruta` para filtrar sin ambigüedad cuando `concepto` se repite en distintos grupos.

### Notas al pie

La columna `notas` indica las filas que llevan cada nota marcada; las demás valen para todo el cuadro.

- Resolución Ministerial
- Decreto Supremo
- (*) En estos años no hubo modificación en el salario mínimo.

### Definiciones y notas generales

- Descripción:
- (Ley): Ley del Presupuesto General de la Nación (PGN)
- Nota: La vigencia es a partir de enero para todas las gestiones, a excepción de la gestión 2006.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «26-mayo-2003»:

```sql
select anio, valor
from 'datos/social/empleo_y_salarios/salario_minimo_nacional_ano/datos.parquet'
where concepto_ruta = 'D.S. Nº 27049 > 26-mayo-2003'
order by anio;
```

Comparar por `concepto_ruta` en 2026:

```sql
select concepto_ruta, valor
from 'datos/social/empleo_y_salarios/salario_minimo_nacional_ano/datos.parquet'
where concepto_ruta is not null
  and anio = 2026
order by valor desc;
```

Listar valores de `concepto_ruta`:

```sql
select distinct concepto_ruta, nivel
from 'datos/social/empleo_y_salarios/salario_minimo_nacional_ano/datos.parquet'
order by 1;
```

## Categorías

### `concepto` y su jerarquía (`concepto_ruta`)

66 categorías.

- D.S. Nº 22739
  - 01-marzo-1991
- D.S. Nº 23093
  - 03-marzo-1992
- D.S. Nº 23410
  - 16-febrero-1993
- D.S. Nº 23791
  - 30-mayo-1995
- D.S. Nº 24067
  - 10-julio-1995
- D.S. Nº 24280
  - 20-abril-1996
- D.S. Nº 24468
  - 14-enero-1997
- Ley 1286 (PGN), DS 25051
  - 23-mayo-1998
- RM145/99, DS 25318
  - 18-marzo-1999
- D.S. Nº 25679
  - 25-febrero-2000
- Ley 2158 PGN, DS 26047
  - 12-enero-2001
- D.S. Nº 26547
  - 14-marzo-2002
- D.S. Nº 27049
  - 26-mayo-2003
- D.S. Nº 28700
  - 01-mayo-2006
- D.S. Nº 29116
  - 01-mayo-2007
- D.S. Nº 29473
  - 05-marzo-2008
- D.S. Nº 0016
  - 19-febrero-2009
- D.S. Nº 0497
  - 01-mayo-2010
- D.S. Nº 0809
  - 02-marzo-2011
- D.S. Nº 1213
  - 01-mayo-2012
- D.S. Nº 1549
  - 10-abril-2013
- D.S. Nº 1988
  - 01-mayo-2014
- D.S. Nº 2346
  - 01-mayo-2015
- D.S. Nº 2748
  - 01-mayo-2016
- D.S. Nº 3161
  - 01-mayo-2017
- D.S. Nº 3544
  - 01-mayo-2018
- D.S. Nº 3888
  - 01-mayo-2019
- D.S. Nº 4501
  - 01-mayo-2021
- D.S. Nº 4711
  - 01-mayo-2022
- D.S. Nº 4928
  - 01-mayo-2023
- D.S. Nº 5154
  - 01-mayo-2024
- D.S. Nº 5383
  - 01-mayo-2025
- D.S. Nº 5516
  - 13-enero-2026

## De dónde viene

Cuadro `c03020201` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03020201.htm). Actualizado en la fuente el 2025-08-27; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Elaborado con datos de la Gaceta del Estado Plurinacional de Bolivia.

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
