# Población desocupada cesante de 10 años y más, según sexo y sector económico del último empleo por trimestre en ciudades capitales

## Qué es

Datos trimestrales de 2009 a 2025, en porcentaje, por sexo. Las categorías del cuadro están en `concepto`.

|  |  |
| --- | --- |
| Periodo | 2009–2025, trimestral (sin datos: 2012, 2013, 2014, 2015) |
| Unidad | En porcentaje |
| Territorio más detallado | ciudad |
| Filas | 1650 |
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
| `valor` | number | Valor publicado (en porcentaje). Nulo si la fuente no da un número. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |

- Cada fila es un valor del cuadro, identificado por: `seccion`, `anio`, `trimestre`, `sexo`, `concepto`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- La unidad es relativa (porcentaje, índice, tasa, precio o promedio): no sume los valores entre filas.
- Una fila con `sexo` nulo no distingue esa dimensión: es el total o el promedio de sus categorías.

### Notas al pie

Valen para todo el cuadro o para sus columnas.

- Incluye las ciudades capitales de Departamento y El Alto.
- Considera factores de expansión basados en las Estimaciones y Proyecciones de Población Revisión 2025.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Actividades Financieras y Empresariales» (POBLACIÓN DESOCUPADA CESANTE DE 14 AÑOS Y MÁS, SEGÚN SEXO Y…):

```sql
select anio, trimestre, valor
from 'datos/social/empleo_y_salarios/poblacion_desocupada_cesante_10_anos_mas_sexo_sector_economico_ultimo/datos.parquet'
where seccion = 'POBLACIÓN DESOCUPADA CESANTE DE 14 AÑOS Y MÁS, SEGÚN SEXO Y SECTOR ECONÓMICO DEL ÚLTIMO EMPLEO POR TRIMESTRE EN CIUDADES CAPITALES'
  and sexo is null
  and concepto = 'Actividades Financieras y Empresariales'
  and es_agregado = true
  and trimestre is not null
order by anio, trimestre;
```

Listar valores de `concepto`:

```sql
select distinct concepto
from 'datos/social/empleo_y_salarios/poblacion_desocupada_cesante_10_anos_mas_sexo_sector_economico_ultimo/datos.parquet'
order by 1;
```

## Categorías

### `seccion`

- POBLACIÓN DESOCUPADA CESANTE DE 10 AÑOS Y MÁS, SEGÚN SEXO Y SECTOR ECONÓMICO DEL ÚLTIMO EMPLEO POR TRIMESTRE EN CIUDADES CAPITALES
- POBLACIÓN DESOCUPADA CESANTE DE 14 AÑOS Y MÁS, SEGÚN SEXO Y SECTOR ECONÓMICO DEL ÚLTIMO EMPLEO POR TRIMESTRE EN CIUDADES CAPITALES

### `concepto`

- Total
- Agropecuaria
- Explotación de Minas y Extracción de Hidrocarburos
- Industria Manufacturera
- Electricidad, Gas y Agua
- Construcción
- Comercio, Restaurant y Hoteles
- Transporte y Comunicaciones
- Actividades Financieras y Empresariales
- Administración Pública, Servicios Sociales y Comunales
- No sabe / No responde

## De dónde viene

Cuadro `c03020129` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03020129.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Elaborado con datos del Instituto Nacional de Estadística (INE), Encuesta Trimestral de Empleo (ETE).
- Fuente: Elaborado con datos del Instituto Nacional de Estadística (INE), Encuesta Continua de Empleo (ECE).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
