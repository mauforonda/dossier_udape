# Personal docente en educación regular, que ejerce en el nivel de acuerdo a su formación (pertinente), según departamento, nivel y sexo

## Qué es

Datos anuales de 2000 a 2025, en porcentaje respecto al total de maestros, por departamento y sexo. Las categorías del cuadro están en `concepto`.

|  |  |
| --- | --- |
| Periodo | 2000–2025, anual |
| Unidad | En porcentaje respecto al total de maestros |
| Territorio más detallado | departamento |
| Filas | 3120 |
| Tema | social / educación / educación regular |
| Detalle que declara la fuente | (En porcentaje) (2000 - 2025) |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `departamento` | string | Departamento de Bolivia. |
| `sexo` | string | Sexo: Hombres o Mujeres. |
| `concepto` | string | Categoría o concepto de la fila. |
| `valor` | number | Valor publicado (en porcentaje respecto al total de maestros). Nulo si la fuente no da un número. |
| `preliminar` | boolean | Verdadero si la fuente marca el dato como preliminar y puede revisarlo. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |
| `notas` | string | Identificadores de las notas al pie que se aplican a la fila, separados por comas. |

- Cada fila es un valor del cuadro, identificado por: `anio`, `departamento`, `sexo`, `concepto`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- La unidad es relativa (porcentaje, índice, tasa, precio o promedio): no sume los valores entre filas.
- Las filas con `departamento` nulo son del ámbito nacional (total o promedio publicado por la fuente); no las sume con las de los departamentos.
- Una fila con `sexo` nulo no distingue esa dimensión: es el total o el promedio de sus categorías.

### Notas al pie

La columna `notas` indica las filas que llevan cada nota marcada; las demás valen para todo el cuadro.

- El personal docente corresponde sólo al Sector Público.
- (2) En la gestión 2013 se realiza el reordenamiento en la base de datos de docentes de acuerdo a la estructura definida en la Ley N°70 (primaria de 1° a 6° y secundaria de 1° a 6°).

### Definiciones y notas generales

- Nota: : Para el cálculo de la serie de docentes, se contabiliza a estos de manera independiente de acuerdo a los niveles en los que imparten clases.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Inicial»:

```sql
select anio, valor, preliminar
from 'datos/social/educacion/personal_docente_educacion_regular_que_ejerce_nivel_acuerdo_formacion__pct/datos.parquet'
where departamento is null
  and sexo is null
  and concepto = 'Inicial'
  and es_agregado = true
order by anio;
```

Comparar por `departamento` en 2025:

```sql
select departamento, valor
from 'datos/social/educacion/personal_docente_educacion_regular_que_ejerce_nivel_acuerdo_formacion__pct/datos.parquet'
where sexo is null
  and concepto = 'Inicial'
  and departamento is not null
  and anio = 2025
order by valor desc;
```

Listar valores de `concepto`:

```sql
select distinct concepto
from 'datos/social/educacion/personal_docente_educacion_regular_que_ejerce_nivel_acuerdo_formacion__pct/datos.parquet'
order by 1;
```

## Categorías

### `concepto`

- Inicial
- Primaria
- Secundaria
- Total

## De dónde viene

Cuadro `c03030234` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03030234.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Ministerio de Educación (ME).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
