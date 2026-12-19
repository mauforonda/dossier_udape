# Percepción de inseguridad de la población de 15 años o más de edad, según sexo, grupo de edad, área geográfica, piso ecológico y departamento

## Qué es

Datos anuales de 2016 a 2025, en porcentaje, por departamento, área urbana o rural y sexo. Las categorías del cuadro están en `concepto`.

|  |  |
| --- | --- |
| Periodo | 2016–2025, anual (sin datos: 2020) |
| Unidad | En porcentaje |
| Territorio más detallado | departamento |
| Filas | 198 |
| Tema | social / justicia y seguridad / seguridad ciudadana |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `departamento` | string | Departamento de Bolivia. |
| `area_geografica` | string | Área geográfica: Urbana o Rural. |
| `sexo` | string | Sexo: Hombres o Mujeres. |
| `concepto` | string | Categoría o concepto de la fila. |
| `concepto_ruta` | string | Ruta completa de `concepto` con los grupos que la contienen, separados por ' > '. Identifica la categoría sin ambigüedad cuando el nombre se repite. |
| `nivel` | integer | Nivel de profundidad en la jerarquía (1 = más general). |
| `valor` | number | Valor publicado (en porcentaje). Nulo si la fuente no da un número. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |
| `notas` | string | Identificadores de las notas al pie que se aplican a la fila, separados por comas. |

- Cada fila es un valor del cuadro, identificado por: `anio`, `departamento`, `area_geografica`, `sexo`, `concepto`, `concepto_ruta`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Use `concepto_ruta` para filtrar sin ambigüedad cuando `concepto` se repite en distintos grupos.
- La unidad es relativa (porcentaje, índice, tasa, precio o promedio): no sume los valores entre filas.
- `departamento` nulo: con `es_agregado = true` es un total o promedio; con `es_agregado = false` es una partida sin departamento asignado, que forma parte de las sumas.
- `area_geografica` nulo: la fila no se desglosa por esa dimensión; es total solo si `es_agregado = true`.
- `sexo` nulo: la fila no se desglosa por esa dimensión; es total solo si `es_agregado = true`.

### Notas al pie

La columna `notas` indica las filas que llevan cada nota marcada; las demás valen para todo el cuadro.

- (*) Las estimaciones a partir del 2021 provienen de informante directo.

### Definiciones y notas generales

- Nota 1.- La percepción de inseguridad se define como el porcentaje de población de 15 años o más de edad que no se siente segura caminando sola(o) cerca de su vivienda cuando es de noche.
- Nota 2.- La Encuesta de Hogares 2020, no incluyó el módulo de seguridad ciudadana.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Región»:

```sql
select anio, valor
from 'datos/social/justicia_y_seguridad/percepcion_inseguridad_poblacion_15_anos_o_mas_edad_sexo_grupo_edad/datos.parquet'
where departamento is null
  and area_geografica is null
  and sexo is null
  and concepto_ruta = 'Edad > Región'
  and es_agregado = true
order by anio;
```

Comparar por `departamento` en 2025:

```sql
select departamento, valor
from 'datos/social/justicia_y_seguridad/percepcion_inseguridad_poblacion_15_anos_o_mas_edad_sexo_grupo_edad/datos.parquet'
where area_geografica is null
  and sexo is null
  and concepto_ruta = 'Edad > Región'
  and departamento is not null
  and anio = 2025
order by valor desc;
```

Listar valores de `concepto_ruta`:

```sql
select distinct concepto_ruta, nivel
from 'datos/social/justicia_y_seguridad/percepcion_inseguridad_poblacion_15_anos_o_mas_edad_sexo_grupo_edad/datos.parquet'
order by 1;
```

## Categorías

### `concepto` y su jerarquía (`concepto_ruta`)

12 categorías.

- Sexo
- Edad
  - 15 a 28 años
  - 29 a 39 años
  - 40 a 49 años
  - 50 a 59 años
  - 60 años o más
  - Área
  - Región
    - Altiplano
    - Valle
    - Llano

## De dónde viene

Cuadro `c03080216` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03080216.htm). Actualizado en la fuente el 2025-08-28; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Instituto Nacional de Estadística (INE), con base en las Encuestas de Hogares 2016 a 2019 y 2021 a 2025.

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
