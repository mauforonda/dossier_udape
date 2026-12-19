# Oferta laboral registrada en el ministerio de trabajo, empleo y previsión social, por sexo, según departamento y trimestre

## Qué es

Datos trimestrales de 2006 a 2025, por departamento y sexo.

|  |  |
| --- | --- |
| Periodo | 2006–2025, trimestral |
| Unidad | No declarada por la fuente; vea el título |
| Territorio más detallado | departamento |
| Filas | 2682 |
| Tema | social / empleo y salarios / trabajo empleo y previsión social |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `seccion` | string | Sección de la hoja a la que pertenece la fila. Filtre por una sección en cada consulta. |
| `anio` | integer | Año (gestión). |
| `trimestre` | integer | Trimestre (1 a 4). Nulo: la fila no es de un trimestre en particular. |
| `departamento` | string | Departamento de Bolivia. |
| `sexo` | string | Sexo: Hombres o Mujeres. |
| `valor` | integer | Valor publicado. Nulo si la fuente no da un número. |
| `dato_faltante` | string | Por qué no hay número (según el símbolo de la fuente). Nulo cuando hay valor. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |

- Cada fila es un valor del cuadro, identificado por: `seccion`, `anio`, `trimestre`, `departamento`, `sexo`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Para sumar, filtre `es_agregado = false`.
- Las filas de total de la fuente que coinciden con la suma de los departamentos se retiraron: obtenga el total sumando.
- Una fila con `sexo` nulo no distingue esa dimensión: es el total o el promedio de sus categorías.
- Una fila con `trimestre` nulo es el valor del año (total, promedio o cierre, según el cuadro).

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «La Paz» (OFERTA LABORAL REGISTRADA EN EL MINISTERIO DE TRABAJO, EMPLEO…):

```sql
select anio, trimestre, valor
from 'datos/social/empleo_y_salarios/oferta_laboral_registrada_ministerio_trabajo_empleo_prevision_social__2006_2025/datos.parquet'
where seccion = 'OFERTA LABORAL REGISTRADA EN EL MINISTERIO DE TRABAJO, EMPLEO Y PREVISIÓN SOCIAL, SEGÚN SEXO Y DEPARTAMENTO POR TRIMESTRE'
  and departamento = 'La Paz'
  and sexo is null
  and es_agregado = true
  and trimestre is not null
order by anio, trimestre;
```

Comparar por `departamento` en 2025, trimestre 4:

```sql
select departamento, valor
from 'datos/social/empleo_y_salarios/oferta_laboral_registrada_ministerio_trabajo_empleo_prevision_social__2006_2025/datos.parquet'
where seccion = 'OFERTA LABORAL REGISTRADA EN EL MINISTERIO DE TRABAJO, EMPLEO Y PREVISIÓN SOCIAL, SEGÚN SEXO Y DEPARTAMENTO POR TRIMESTRE'
  and sexo is null
  and departamento is not null
  and anio = 2025
  and trimestre = 4
order by valor desc;
```

## Categorías

### `seccion`

- OFERTA LABORAL REGISTRADA EN EL MINISTERIO DE TRABAJO, EMPLEO Y PREVISIÓN SOCIAL POR SEXO, SEGÚN DEPARTAMENTO Y TRIMESTRE
- OFERTA LABORAL REGISTRADA EN EL MINISTERIO DE TRABAJO, EMPLEO Y PREVISIÓN SOCIAL, SEGÚN SEXO Y DEPARTAMENTO POR TRIMESTRE

## De dónde viene

Cuadro `c03020401` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03020401.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Ministerio de Trabajo, Empleo y Previsión Social (MTEPS).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
