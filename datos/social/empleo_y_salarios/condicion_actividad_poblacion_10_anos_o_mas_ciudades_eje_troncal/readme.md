# Condición de actividad de la población de 10 años o más, según ciudades del eje troncal por trimestre

## Qué es

Datos trimestrales de 2009 a 2025, en miles de personas, por departamento. Las categorías del cuadro están en `concepto`.

|  |  |
| --- | --- |
| Periodo | 2009–2025, trimestral (sin datos: 2012, 2013, 2014) |
| Unidad | En miles de personas |
| Territorio más detallado | departamento |
| Filas | 1203 |
| Tema | social / empleo y salarios / encuesta de hogares |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `seccion` | string | Sección de la hoja a la que pertenece la fila. Filtre por una sección en cada consulta. |
| `anio` | integer | Año (gestión). |
| `trimestre` | integer | Trimestre (1 a 4). Nulo: la fila no es de un trimestre en particular. |
| `departamento` | string | Departamento de Bolivia. |
| `concepto` | string | Categoría o concepto de la fila. |
| `concepto_ruta` | string | Ruta completa de `concepto` con los grupos que la contienen, separados por ' > '. Identifica la categoría sin ambigüedad cuando el nombre se repite. |
| `nivel` | integer | Nivel de profundidad en la jerarquía (1 = más general). |
| `valor` | integer | Valor publicado (en miles de personas). Nulo si la fuente no da un número. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |
| `notas` | string | Identificadores de las notas al pie que se aplican a la fila, separados por comas. |

- Cada fila es un valor del cuadro, identificado por: `seccion`, `anio`, `trimestre`, `departamento`, `concepto`, `concepto_ruta`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Use `concepto_ruta` para filtrar sin ambigüedad cuando `concepto` se repite en distintos grupos.
- Para sumar, filtre `es_agregado = false`.
- `departamento` nulo: con `es_agregado = true` es un total o promedio; con `es_agregado = false` es una partida sin departamento asignado, que forma parte de las sumas.

### Notas al pie

La columna `notas` indica las filas que llevan cada nota marcada; las demás valen para todo el cuadro.

- (1) Incluye las ciudades capitales de departamento y El Alto.
- A partir del año 2016, las cifras oficiales de empleo provienen de la Encuesta Continua de Empleo.

### Definiciones y notas generales

- Nota: La estimación de las personas en valor absoluto (miles de personas) no es estrictamente comparable entre la ETE y la ECE.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Población Económicamente Activa (PEA)» (Cochabamba):

```sql
select anio, trimestre, valor
from 'datos/social/empleo_y_salarios/condicion_actividad_poblacion_10_anos_o_mas_ciudades_eje_troncal/datos.parquet'
where seccion = 'CONDICIÓN DE ACTIVIDAD DE LA POBLACIÓN DE 14 AÑOS O MÁS, SEGÚN CIUDADES DEL EJE TRONCAL POR TRIMESTRE'
  and departamento = 'Cochabamba'
  and concepto_ruta = 'Población Económicamente Activa (PEA)'
  and es_agregado = true
  and trimestre is not null
order by anio, trimestre;
```

Comparar por `departamento` en 2025, trimestre 4:

```sql
select departamento, valor
from 'datos/social/empleo_y_salarios/condicion_actividad_poblacion_10_anos_o_mas_ciudades_eje_troncal/datos.parquet'
where seccion = 'CONDICIÓN DE ACTIVIDAD DE LA POBLACIÓN DE 14 AÑOS O MÁS, SEGÚN CIUDADES DEL EJE TRONCAL POR TRIMESTRE'
  and concepto_ruta = 'Población Económicamente Activa (PEA)'
  and departamento is not null
  and anio = 2025
  and trimestre = 4
order by valor desc;
```

Listar valores de `concepto_ruta`:

```sql
select distinct concepto_ruta, nivel
from 'datos/social/empleo_y_salarios/condicion_actividad_poblacion_10_anos_o_mas_ciudades_eje_troncal/datos.parquet'
order by 1;
```

## Categorías

### `seccion`

- CONDICIÓN DE ACTIVIDAD DE LA POBLACIÓN DE 10 AÑOS O MÁS, SEGÚN CIUDADES DEL EJE TRONCAL POR TRIMESTRE
- CONDICIÓN DE ACTIVIDAD DE LA POBLACIÓN DE 14 AÑOS O MÁS, SEGÚN CIUDADES DEL EJE TRONCAL POR TRIMESTRE

### `concepto` y su jerarquía (`concepto_ruta`)

29 categorías.

- Eje Troncal
  - Población Total Ciudades Capitales Nacional
  - Población Total Ciudades Capitales del EJE TRONCAL
- La Paz y El Alto
  - Población Total Ciudad de La Paz
  - No Sabe/No Responde
  - Población en Edad de No Trabajar (PENT)
  - Población en Edad de Trabajar (PET)
  - Población Económicamente Activa (PEA)
    - Ocupados (PO)
    - Desocupados (PD)
  - Población Económicamente Inactiva (PEI)
- Población Total Ciudad de Cochabamba
- No Sabe/No Responde
- Población en Edad de No Trabajar (PENT)
- Población en Edad de Trabajar (PET)
- Población Económicamente Activa (PEA)
  - Ocupados (PO)
  - Desocupados (PD)
- Población Económicamente Inactiva (PEI)
- Santa Cruz de la Sierra
  - Población Total Ciudad de Santa Cruz de la Sierra
  - No Sabe/No Responde
  - Población en Edad de No Trabajar (PENT)
  - Población en Edad de Trabajar (PET)
  - Población Económicamente Activa (PEA)
    - Ocupados (PO)
    - Desocupados (PD)
  - Población Económicamente Inactiva (PEI)

## De dónde viene

Cuadro `c03020118` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03020118.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Elaborado con datos del Instituto Nacional de Estadística (INE), Encuesta Trimestral de Empleo (ETE).
- Fuente: Elaborado con datos del Instituto Nacional de Estadística (INE), Encuesta Continua de Empleo (ECE).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
