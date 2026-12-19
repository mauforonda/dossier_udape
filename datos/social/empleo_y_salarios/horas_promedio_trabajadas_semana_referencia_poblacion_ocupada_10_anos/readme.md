# Horas promedio trabajadas en la semana de referencia por la población ocupada de 10 años o más, según sexo en ciudades capitales

## Qué es

Datos trimestrales de 1989 a 2025, en horas a la semana, por sexo.

|  |  |
| --- | --- |
| Periodo | 1989–2025, trimestral (sin datos: 1998, 2004, 2010) |
| Unidad | En horas a la semana |
| Territorio más detallado | ciudad |
| Filas | 192 |
| Tema | social / empleo y salarios / encuesta de hogares |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `seccion` | string | Sección de la hoja a la que pertenece la fila. Filtre por una sección en cada consulta. |
| `anio` | integer | Año (gestión). |
| `trimestre` | integer | Trimestre (1 a 4). Nulo: la fila no es de un trimestre en particular. |
| `sexo` | string | Sexo: Hombres o Mujeres. |
| `valor` | number | Valor publicado (en horas a la semana). Nulo si la fuente no da un número. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |

- Cada fila es un valor del cuadro, identificado por: `seccion`, `anio`, `trimestre`, `sexo`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Para sumar, filtre `es_agregado = false`.
- Una fila con `sexo` nulo no distingue esa dimensión: es el total o el promedio de sus categorías.
- Una fila con `trimestre` nulo es el valor del año (total, promedio o cierre, según el cuadro).

### Notas al pie

Valen para todo el cuadro o para sus columnas.

- Incluye las Ciudades Capitales de Departamento y El Alto, en la Ciudad de Cochabamba se excluye los ejes de Sacaba y Quillacollo. De 1989 a 1995 no incluye Cobija.
- Incluye las Ciudades Capitales de Departamento y El Alto. Los datos provenientes de la Encuesta de Hogares que corresponden al año 2004 no son estadísticamente significativos por lo tanto no se incluyen en la serie.
- Incluye las Ciudades Capitales de Departamento y El Alto.
- A partir del año 2016, las cifras oficiales de empleo provienen de la Encuesta Continua de Empleo.
- Considera factores de expansión basados en las Estimaciones y Proyecciones de Población Revisión 2025.

### Definiciones y notas generales

- 2005, 2006, 2007, 2008, 2009, 2011, 2012, 2013, 2014, 2015.
- Noviembre 1996, Noviembre 1997, Encuesta Continua de Hogares, 1er Trimestre 1999; Encuesta de Hogares - Programa Medición de Condiciones de Vida Noviembre-Diciembre de 2000, 2001 y 2002; Encuesta de Hogares 2003-2004,
- Nota: Contempla las horas trabajadas a la semana tanto de la actividad principal como de la secundaria.
- Nota.- Debido a la pandemia, desde el segundo trimestre 2020 no contempla las horas trabajadas en la actividad secundaria.
- Nota: Contempla las horas trabajadas a la semana tanto de la actividad principal como de la secundaria hasta el primer trimestre de 2020. Desde el segundo trimestre de 2020 sólo contempla a las horas trabajadas a la semana en la actividad principal.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «HORAS PROMEDIO TRABAJADAS EN LA SEMANA DE REFERENCIA POR LA…»:

```sql
select anio, trimestre, valor
from 'datos/social/empleo_y_salarios/horas_promedio_trabajadas_semana_referencia_poblacion_ocupada_10_anos/datos.parquet'
where seccion = 'HORAS PROMEDIO TRABAJADAS EN LA SEMANA DE REFERENCIA POR LA POBLACIÓN OCUPADA DE 14 AÑOS O MÁS, SEGÚN SEXO EN CIUDADES CAPITALES'
  and sexo is null
  and es_agregado = true
  and trimestre is not null
order by anio, trimestre;
```

## Categorías

### `seccion`

- HORAS PROMEDIO TRABAJADAS EN LA SEMANA DE REFERENCIA POR LA POBLACIÓN OCUPADA DE 10 AÑOS O MÁS, SEGÚN SEXO EN CIUDADES CAPITALES Sexo
- HORAS PROMEDIO TRABAJADAS EN LA SEMANA DE REFERENCIA POR LA POBLACIÓN OCUPADA DE 14 AÑOS O MÁS, SEGÚN SEXO EN CIUDADES CAPITALES

## De dónde viene

Cuadro `c03020114` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03020114.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Elaborado con datos del Instituto Nacional de Estadística (INE), Encuesta Integrada de Hogares, Marzo 1989, Septiembre 1990, Noviembre 1991, Noviembre 1992, Junio-Diciembre 1993, Junio-Diciembre 1994, Junio 1995; Encuesta Nacional de Empleo, Noviembre 1996, Noviembre 1997, Encuesta Continua de Hogares, 1er Trimestre 1999; Encuesta de Hogares - Programa Medición de Condiciones de Vida Noviembre-Diciembre de 2000, 2001 y 2002; Encuesta de Hogares 2003-2004,
- Fuente: Elaborado con datos del Instituto Nacional de Estadística (INE), Encuesta Integrada de Hogares, Marzo 1989, Septiembre 1990, Noviembre 1991, Noviembre 1992, Junio-Diciembre 1993, Junio-Diciembre 1994, Junio 1995; Encuesta Nacional de Empleo,
- Fuente: Elaborado con datos del Instituto Nacional de Estadística (INE), Encuesta Continua de Empleo (ECE).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
