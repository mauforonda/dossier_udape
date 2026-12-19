# Indicadores de pobreza y desigualdad estimados por el método de línea de pobreza - total ciudades capitales

## Qué es

Datos mensuales de 1989 a 2025, en porcentaje. Las categorías del cuadro están en `indicador`.

|  |  |
| --- | --- |
| Periodo | 1989–2025, mensual (sin datos: 1998, 2003, 2010) |
| Unidad | En porcentaje |
| Territorio más detallado | ciudad |
| Filas | 185 |
| Tema | social / pobreza y desigualdad / pobreza - ciudades capitales |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `serie` | string | Serie con cifras distintas para los mismos periodos (cambio de base o metodología). Elija una sola serie. serie 1: bloques de 1989-2018; serie 2: bloques de 2016-2025. |
| `anio` | integer | Año (gestión). |
| `mes` | integer | Mes (1 = enero, 12 = diciembre). Nulo: la fila no es de un mes en particular. |
| `periodo` | string | Periodo tal como lo escribe la fuente cuando no es un año, mes o trimestre simple. |
| `indicador` | string | Indicador de la fila. |
| `indicador_ruta` | string | Ruta completa de `indicador` con los grupos que la contienen, separados por ' > '. Identifica la categoría sin ambigüedad cuando el nombre se repite. |
| `nivel` | integer | Nivel de profundidad en la jerarquía (1 = más general). |
| `valor` | number | Valor publicado (en porcentaje). Nulo si la fuente no da un número. |
| `dato_faltante` | string | Por qué no hay número (según el símbolo de la fuente). Nulo cuando hay valor. |
| `notas` | string | Identificadores de las notas al pie que se aplican a la fila, separados por comas. |

- Cada fila es un valor del cuadro, identificado por: `serie`, `anio`, `mes`, `periodo`, `indicador`, `indicador_ruta`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Use `indicador_ruta` para filtrar sin ambigüedad cuando `indicador` se repite en distintos grupos.
- La unidad es relativa (porcentaje, índice, tasa, precio o promedio): no sume los valores entre filas.
- Una fila con `mes` nulo es el valor del año (total, promedio o cierre, según el cuadro).

### Notas al pie

La columna `notas` indica las filas que llevan cada nota marcada; las demás valen para todo el cuadro.

- (*) Serie construida con la Canasta Básica Alimentaria 1990 para el área urbana y 1997 para el área rural.
- (**) Serie construida con la Canasta Básica Alimentaria 2015-2016 para las áreas urbana y rural. Contempla los factores de expansión basados en las Estimaciones y Proyecciones Revisión 2025.

### Definiciones y notas generales

- P90: Percentil 90
- P10: Percentil 10
- D10: Decil 10
- D1: Decil 1

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Pobreza»:

```sql
select anio, mes, periodo, valor
from 'datos/social/pobreza_y_desigualdad/indicadores_pobreza_desigualdad_estimados_metodo_linea_pobreza_total/datos.parquet'
where serie = '1'
  and indicador_ruta = 'Pobreza'
  and mes is null
order by anio, mes, periodo;
```

Comparar por `indicador_ruta` en 2018, periodo Nov-Dic. 2018:

```sql
select indicador_ruta, valor
from 'datos/social/pobreza_y_desigualdad/indicadores_pobreza_desigualdad_estimados_metodo_linea_pobreza_total/datos.parquet'
where serie = '1'
  and indicador_ruta is not null
  and anio = 2018
  and mes is null
  and periodo = 'Nov-Dic. 2018'
order by valor desc;
```

Listar valores de `indicador_ruta`:

```sql
select distinct indicador_ruta, nivel
from 'datos/social/pobreza_y_desigualdad/indicadores_pobreza_desigualdad_estimados_metodo_linea_pobreza_total/datos.parquet'
order by 1;
```

## Categorías

### `serie`

- 1
- 2

### `periodo`

- May-Oct.93
- May-Oct.94
- Oct-Nov. 2001
- Nov-Dic. 2002
- Nov03- Oct. 04
- Nov-Dic 2005
- Nov-Dic 2006
- Nov-Dic 2007
- Nov-Dic 2008
- Nov-Dic 2009
- Nov-Dic 2011
- Oct-Nov 2012
- Oct-Nov 2013
- Oct-Nov 2014
- Oct-Nov 2015
- Nov-Dic. 2016
- Nov-Dic. 2017
- Nov-Dic. 2018
- Nov-Dic. 2019
- Nov-Dic. 2020
- Nov-Dic. 2021
- Nov-Dic. 2022
- Nov-Dic. 2023
- Nov-Dic. 2024

### `indicador` y su jerarquía (`indicador_ruta`)

6 categorías.

- Pobreza
- Pobreza Extrema
- Desigualdad
  - Gini
  - P90/P10
  - D10/D1

## De dónde viene

Cuadro `c03060301` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03060301.htm). Actualizado en la fuente el 2026-10-19; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Elaborado con nformación del Instituto Nacional de Estadística (INE), Encuesta Integrada de Hogares 1989-1995, Encuesta Nacional de Empleo ENE 1996-1997, Encuesta de Hogares Programa Medición de Condiciones de Vida 1999-2002 y Encuesta de Hogares 2003-2015.
- Fuente: Elaborado con información del Instituto Nacional de Estadística (INE), Encuesta Integrada de Hogares 1989-1995, Encuesta Nacional de Empleo ENE 1996-1997, Encuesta de Hogares Programa Medición de Condiciones de Vida 1999-2002 y Encuesta de Hogares 2003-2023.
- Fuente: Elaborado con información del Instituto Nacional de Estadística (INE), Encuesta Integrada de Hogares 1989-1995, Encuesta Nacional de Empleo ENE 1996-1997, Encuesta de Hogares Programa Medición de Condiciones de Vida 1999-2002 y Encuesta de Hogares 2003-2025.

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
