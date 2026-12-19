# Población ocupada de 10 años o más, según sexo y rangos de edad por trimestre en ciudades capitales

## Qué es

Datos trimestrales de 2009 a 2025, en miles de personas y porcentaje, por sexo. Las categorías del cuadro están en `concepto`.

|  |  |
| --- | --- |
| Periodo | 2009–2025, trimestral (sin datos: 2012, 2013, 2014, 2015) |
| Unidad | En miles de personas y porcentaje |
| Territorio más detallado | ciudad |
| Filas | 1320 |
| Tema | social / empleo y salarios / encuesta de hogares |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `seccion` | string | Sección de la hoja a la que pertenece la fila. Filtre por una sección en cada consulta. |
| `anio` | integer | Año (gestión). |
| `trimestre` | integer | Trimestre (1 a 4). Nulo: la fila no es de un trimestre en particular. |
| `sexo` | string | Sexo: Hombres o Mujeres. |
| `concepto` | string | Categoría o concepto de la fila. |
| `valor` | number | Valor publicado (en miles de personas y porcentaje). Nulo si la fuente no da un número. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |

- Cada fila es un valor del cuadro, identificado por: `seccion`, `anio`, `trimestre`, `sexo`, `concepto`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- La unidad es relativa (porcentaje, índice, tasa, precio o promedio): no sume los valores entre filas.
- Una fila con `sexo` nulo no distingue esa dimensión: es el total o el promedio de sus categorías.

### Notas al pie

Valen para todo el cuadro o para sus columnas.

- Incluye las ciudades capitales de Departamento y El Alto.
- A partir del año 2016, las cifras oficiales de empleo provienen de la Encuesta Continua de Empleo.
- Considera factores de expansión basados en las Estimaciones y Proyecciones de Población Revisión 2025.

### Definiciones y notas generales

- Nota: La estimación de las personas en valor absoluto (miles de personas) no es estrictamente comparable entre la ETE y la ECE.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «14 - 19» (POBLACIÓN OCUPADA DE 14 AÑOS O MÁS, SEGÚN SEXO Y RANGOS DE…):

```sql
select anio, trimestre, valor
from 'datos/social/empleo_y_salarios/poblacion_ocupada_10_anos_o_mas_sexo_rangos_edad_trimestre_ciudades/datos.parquet'
where seccion = 'POBLACIÓN OCUPADA DE 14 AÑOS O MÁS, SEGÚN SEXO Y RANGOS DE EDAD POR TRIMESTRE EN CIUDADES CAPITALES'
  and sexo is null
  and concepto = '14 - 19'
  and es_agregado = true
  and trimestre is not null
order by anio, trimestre;
```

Listar valores de `concepto`:

```sql
select distinct concepto
from 'datos/social/empleo_y_salarios/poblacion_ocupada_10_anos_o_mas_sexo_rangos_edad_trimestre_ciudades/datos.parquet'
order by 1;
```

## Categorías

### `seccion`

- POBLACIÓN OCUPADA DE 10 AÑOS O MÁS, SEGÚN SEXO Y RANGOS DE EDAD POR TRIMESTRE EN CIUDADES CAPITALES
- POBLACIÓN OCUPADA DE 14 AÑOS O MÁS, SEGÚN SEXO Y RANGOS DE EDAD POR TRIMESTRE EN CIUDADES CAPITALES

### `concepto`

- Total
- 10 - 19
- 20 - 29
- 30 - 39
- 40 - 49
- 50 - 59
- 60 - 69
- 70 - 98
- 14 - 19
- NS/NR

## De dónde viene

Cuadro `c03020120` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03020120.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Elaborado con datos del Instituto Nacional de Estadística (INE), Encuesta Trimestral de Empleo (ETE).
- Fuente: Elaborado con datos del Instituto Nacional de Estadística (INE), Encuesta Continua de Empleo (ECE).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
