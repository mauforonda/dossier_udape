# Condición de actividad de la población de 5 a 17 años, por año y área según sexo

## Qué es

Datos anuales de 2016 a 2019, en miles de personas, por área urbana o rural y sexo. Las categorías del cuadro están en `concepto`.

|  |  |
| --- | --- |
| Periodo | 2016–2019, anual (sin datos: 2017, 2018) |
| Unidad | En miles de personas |
| Territorio más detallado | nacional |
| Filas | 126 |
| Tema | social / empleo y salarios / encuesta de niñas, niños y adolescentes |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `area_geografica` | string | Área geográfica: Urbana o Rural. |
| `sexo` | string | Sexo: Hombres o Mujeres. |
| `concepto` | string | Categoría o concepto de la fila. |
| `concepto_ruta` | string | Ruta completa de `concepto` con los grupos que la contienen, separados por ' > '. Identifica la categoría sin ambigüedad cuando el nombre se repite. |
| `nivel` | integer | Nivel de profundidad en la jerarquía (1 = más general). |
| `valor` | integer | Valor publicado (en miles de personas). Nulo si la fuente no da un número. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |
| `notas` | string | Identificadores de las notas al pie que se aplican a la fila, separados por comas. |

- Cada fila es un valor del cuadro, identificado por: `anio`, `area_geografica`, `sexo`, `concepto`, `concepto_ruta`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Use `concepto_ruta` para filtrar sin ambigüedad cuando `concepto` se repite en distintos grupos.
- Para sumar, filtre `es_agregado = false`.
- Una fila con `area_geografica` nulo no distingue esa dimensión: es el total o el promedio de sus categorías.
- Una fila con `sexo` nulo no distingue esa dimensión: es el total o el promedio de sus categorías.

### Advertencias

- «Actividad laboral o trabajo» es la suma de «Actividad laboral» y «Trabajo» en el total nacional, pero no en el área urbana ni en la rural: ahí la fuente publica cifras que no cuadran (por ejemplo, en 2016 el trabajo urbano, 219, supera al total urbano, 215).

### Notas al pie

La columna `notas` indica las filas que llevan cada nota marcada; las demás valen para todo el cuadro.

- Las condiciones de actividad laboral o trabajo, marco familiar o comunitario, están establecidos en la Ley N° 548, de 17 de julio de 2014, Código Niña, Niño y Adolescente (CNNA) y la Sentencia Constitucional Plurinacional N° 025/2017 de 21 de julio de 2017.
- (*) Con coeficiente de variación superior al 20%, debe ser utilizado solo como referencia.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Hombres»:

```sql
select anio, valor
from 'datos/social/empleo_y_salarios/condicion_actividad_poblacion_5_17_anos_ano_area_sexo/datos.parquet'
where area_geografica is null
  and sexo = 'Hombres'
  and concepto_ruta is null
  and es_agregado = true
order by anio;
```

Listar valores de `concepto_ruta`:

```sql
select distinct concepto_ruta, nivel
from 'datos/social/empleo_y_salarios/condicion_actividad_poblacion_5_17_anos_ano_area_sexo/datos.parquet'
order by 1;
```

## Categorías

### `concepto` y su jerarquía (`concepto_ruta`)

7 categorías.

- Total
- Actividad laboral o trabajo
  - Actividad laboral
  - Trabajo
- Desocupado
- Inactivo temporal
- Inactivo permanente

## De dónde viene

Cuadro `c03020502` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03020502.htm). Actualizado en la fuente el 2024-10-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Elaborado con datos del Instituto Nacional de Estadística (INE), Encuesta de Niñas, Niños y Adolescentes que realizan alguna actividad laboral (ENNA).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
