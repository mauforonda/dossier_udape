# Condición de actividad de la población de 10 años o más, según sexo por trimestre en ciudades capitales

## Qué es

Datos trimestrales de 2009 a 2025, en miles de personas y porcentaje, por sexo. Las categorías del cuadro están en `concepto`.

|  |  |
| --- | --- |
| Periodo | 2009–2025, trimestral (sin datos: 2012, 2013, 2014, 2015) |
| Unidad | En miles de personas y porcentaje |
| Territorio más detallado | ciudad |
| Filas | 1830 |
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
| `concepto_ruta` | string | Ruta completa de `concepto` con los grupos que la contienen, separados por ' > '. Identifica la categoría sin ambigüedad cuando el nombre se repite. |
| `nivel` | integer | Nivel de profundidad en la jerarquía (1 = más general). |
| `valor` | number | Valor publicado (en miles de personas y porcentaje). Nulo si la fuente no da un número. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |

- Cada fila es un valor del cuadro, identificado por: `seccion`, `anio`, `trimestre`, `sexo`, `concepto`, `concepto_ruta`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Use `concepto_ruta` para filtrar sin ambigüedad cuando `concepto` se repite en distintos grupos.
- La unidad es relativa (porcentaje, índice, tasa, precio o promedio): no sume los valores entre filas.
- Una fila con `sexo` nulo no distingue esa dimensión: es el total o el promedio de sus categorías.

### Notas al pie

Valen para todo el cuadro o para sus columnas.

- Incluye las ciudades capitales de Departamento y El Alto.
- A partir del año 2016, las cifras oficiales de empleo provienen de la Encuesta Continua de Empleo.
- Considera factores de expansión basados en las Estimaciones y Proyecciones de Población Revisión 2025.

### Definiciones y notas generales

- Nota: Existen casos que no se dispone información sobre el sexo de los entrevistados, por lo que la suma de los valores de los Hombres y Mujeres no corresponde al Total.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Población Económicamente Activa (PEA)» (CONDICIÓN DE ACTIVIDAD DE LA POBLACIÓN DE 14 AÑOS O MÁS,…):

```sql
select anio, trimestre, valor
from 'datos/social/empleo_y_salarios/condicion_actividad_poblacion_10_anos_o_mas_sexo_trimestre_ciudades__miles_personas_pct/datos.parquet'
where seccion = 'CONDICIÓN DE ACTIVIDAD DE LA POBLACIÓN DE 14 AÑOS O MÁS, SEGÚN SEXO POR TRIMESTRE EN CIUDADES CAPITALES'
  and sexo is null
  and concepto_ruta = 'Población Económicamente Activa (PEA)'
  and es_agregado = true
  and trimestre is not null
order by anio, trimestre;
```

Listar valores de `concepto_ruta`:

```sql
select distinct concepto_ruta, nivel
from 'datos/social/empleo_y_salarios/condicion_actividad_poblacion_10_anos_o_mas_sexo_trimestre_ciudades__miles_personas_pct/datos.parquet'
order by 1;
```

## Categorías

### `seccion`

- CONDICIÓN DE ACTIVIDAD DE LA POBLACIÓN DE 10 AÑOS O MÁS, SEGÚN SEXO POR TRIMESTRE EN CIUDADES CAPITALES
- CONDICIÓN DE ACTIVIDAD DE LA POBLACIÓN DE 14 AÑOS O MÁS, SEGÚN SEXO POR TRIMESTRE EN CIUDADES CAPITALES

### `concepto` y su jerarquía (`concepto_ruta`)

13 categorías.

- Población Total Ciudades Capitales
- No Sabe/No Responde
- Población en Edad de No Trabajar (PENT)
- Población en Edad de Trabajar (PET)
- Población Económicamente Activa (PEA)
  - Ocupados (PO)
  - Desocupados (PD)
    - Cesantes
    - Aspirantes
- Población Económicamente Inactiva (PEI)
  - Temporales (PEIT)
  - Permanentes (PEIP)
- Tasa de Desocupación Abierta (TDA) (%)

## De dónde viene

Cuadro `c03020116` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03020116.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Elaborado con datos del Instituto Nacional de Estadística (INE), Encuesta Trimestral de Empleo 2009 - 2011.
- Fuente: Elaborado con datos del Instituto Nacional de Estadística INE, Encuesta Continua de Empleo (ECE).
- Fuente: Elaborado con datos del Instituto Nacional de Estadística (INE), Encuesta Continua de Empleo (ECE).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
