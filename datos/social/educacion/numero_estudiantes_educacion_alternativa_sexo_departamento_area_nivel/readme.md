# Número de estudiantes en educación alternativa por sexo, según departamento, área y nivel

## Qué es

Datos anuales de 2018 a 2025, en número (según el título), por departamento y sexo. Las categorías del cuadro están en `concepto`.

|  |  |
| --- | --- |
| Periodo | 2018–2025, anual |
| Unidad | Número (según el título) |
| Territorio más detallado | departamento |
| Filas | 1728 |
| Tema | social / educación / educación alternativa |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `departamento` | string | Departamento de Bolivia. |
| `sexo` | string | Sexo: Hombres o Mujeres. |
| `concepto` | string | Categoría o concepto de la fila. |
| `concepto_ruta` | string | Ruta completa de `concepto` con los grupos que la contienen, separados por ' > '. Identifica la categoría sin ambigüedad cuando el nombre se repite. |
| `nivel` | integer | Nivel de profundidad en la jerarquía (1 = más general). |
| `valor` | integer | Valor publicado (número (según el título)). Nulo si la fuente no da un número. |
| `preliminar` | boolean | Verdadero si la fuente marca el dato como preliminar y puede revisarlo. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |
| `notas` | string | Identificadores de las notas al pie que se aplican a la fila, separados por comas. |

- Cada fila es un valor del cuadro, identificado por: `anio`, `departamento`, `sexo`, `concepto`, `concepto_ruta`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Use `concepto_ruta` para filtrar sin ambigüedad cuando `concepto` se repite en distintos grupos.
- Para sumar, filtre `es_agregado = false`.
- Las filas de total de la fuente que coinciden con la suma de los departamentos se retiraron: obtenga el total sumando.
- Una fila con `sexo` nulo no distingue esa dimensión: es el total o el promedio de sus categorías.

### Notas al pie

La columna `notas` indica las filas que llevan cada nota marcada; las demás valen para todo el cuadro.

- (1) Primaria abarca aprendizajes básicos y avanzados. Secundaria contempla aprendizajes aplicados, comunes y especializados.
- (2) El área técnica comprende al técnico básico, auxiliar y medio.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Primaria» (Beni):

```sql
select anio, valor, preliminar
from 'datos/social/educacion/numero_estudiantes_educacion_alternativa_sexo_departamento_area_nivel/datos.parquet'
where departamento = 'Beni'
  and sexo is null
  and concepto_ruta = 'Primaria'
  and es_agregado = true
order by anio;
```

Comparar por `departamento` en 2025:

```sql
select departamento, valor
from 'datos/social/educacion/numero_estudiantes_educacion_alternativa_sexo_departamento_area_nivel/datos.parquet'
where sexo is null
  and concepto_ruta = 'Primaria'
  and departamento is not null
  and anio = 2025
order by valor desc;
```

Listar valores de `concepto_ruta`:

```sql
select distinct concepto_ruta, nivel
from 'datos/social/educacion/numero_estudiantes_educacion_alternativa_sexo_departamento_area_nivel/datos.parquet'
order by 1;
```

## Categorías

### `concepto` y su jerarquía (`concepto_ruta`)

8 categorías.

- Área Humanística
- Primaria
- Secundaria
- Área Técnica
  - Técnico básico
  - Técnico auxiliar
  - Técnico medio
- Total

## De dónde viene

Cuadro `c03030301` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03030301.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Ministerio de Educación (ME).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
