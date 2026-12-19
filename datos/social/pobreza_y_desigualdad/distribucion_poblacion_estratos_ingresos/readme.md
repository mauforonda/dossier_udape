# Distribución de la población según estratos de ingresos

## Qué es

Datos anuales de 1996 a 2025, en porcentaje. Las categorías del cuadro están en `concepto`.

|  |  |
| --- | --- |
| Periodo | 1996–2025, anual (sin datos: 1998, 2003, 2004, 2010) |
| Unidad | En porcentaje |
| Territorio más detallado | nacional |
| Filas | 108 |
| Tema | social / pobreza y desigualdad / estratos de ingreso |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `periodo` | string | Periodo tal como lo escribe la fuente cuando no es un año, mes o trimestre simple. |
| `concepto` | string | Categoría o concepto de la fila. |
| `valor` | number | Valor publicado (en porcentaje). Nulo si la fuente no da un número. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |
| `notas` | string | Identificadores de las notas al pie que se aplican a la fila, separados por comas. |

- Cada fila es un valor del cuadro, identificado por: `anio`, `periodo`, `concepto`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- La unidad es relativa (porcentaje, índice, tasa, precio o promedio): no sume los valores entre filas.

### Notas al pie

La columna `notas` indica las filas que llevan cada nota marcada; las demás valen para todo el cuadro.

- Contempla la nueva Canasta Básica Alimentaria y por ende las nuevas líneas de pobreza elaboradas por el INE.
- (1.2) Serie construida con la Canasta Básica Alimentaria 2015-2016 para las áreas urbana y rural. Contempla los factores de expansión basados en las Estimaciones y Proyecciones Revisión 2025.

### Definiciones y notas generales

- Estrato de ingresos bajos: Comprende a todas las personas que poseen ingresos del hogar per cápita inferior a la línea de pobreza nacional. Estrato de ingresos medio vulnerable. Agrupa las personas que poseen ingresos del hogar per cápita entre 1 y 5 veces la línea de pobreza nacional. Estrato de ingreso alto. Considera a las personas que poseen ingresos del hogar per cápita mayor a veces la línea de pobreza nacional.
- Estrato de ingresos bajos: Comprende a todas las personas que poseen ingresos del hogar per cápita inferior a la línea de pobreza nacional. Estrato de ingresos medio vulnerable. Agrupa las personas que poseen ingresos del hogar per cápita entre 1 y 5 veces la línea de pobreza nacional. Estrato de ingreso alto. Considera a las personas que poseen ingresos del hogar per cápita mayor a 5 veces la línea de pobreza nacional.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie temporal:

```sql
select anio, periodo, valor
from 'datos/social/pobreza_y_desigualdad/distribucion_poblacion_estratos_ingresos/datos.parquet'
where concepto is null
  and es_agregado = true
order by anio, periodo;
```

Comparar por `concepto` en 2025:

```sql
select concepto, valor
from 'datos/social/pobreza_y_desigualdad/distribucion_poblacion_estratos_ingresos/datos.parquet'
where not es_agregado
  and concepto is not null
  and anio = 2025
  and periodo is null
order by valor desc;
```

Listar valores de `concepto`:

```sql
select distinct concepto
from 'datos/social/pobreza_y_desigualdad/distribucion_poblacion_estratos_ingresos/datos.parquet'
order by 1;
```

## Categorías

### `periodo`

- 2003-2004

### `concepto`

- Bajo
- Medio
- Alto

## De dónde viene

Cuadro `c03060601` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03060601.htm). Actualizado en la fuente el 2026-10-01; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Elaborado con datos del Instituto Nacional de Estadística (INE), Encuesta de Hogares.

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
