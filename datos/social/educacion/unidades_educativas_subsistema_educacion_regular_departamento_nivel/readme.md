# Unidades educativas del subsistema de educación regular, según departamento y nivel ofertado

## Qué es

Datos anuales de 2000 a 2025, por departamento. Las categorías del cuadro están en `concepto`.

|  |  |
| --- | --- |
| Periodo | 2000–2025, anual |
| Unidad | No declarada por la fuente; vea el título |
| Territorio más detallado | departamento |
| Filas | 2124 |
| Tema | social / educación / educación regular |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `departamento` | string | Departamento de Bolivia. |
| `concepto` | string | Categoría o concepto de la fila. |
| `valor` | integer | Valor publicado. Nulo si la fuente no da un número. |
| `dato_faltante` | string | Por qué no hay número (según el símbolo de la fuente). Nulo cuando hay valor. |
| `preliminar` | boolean | Verdadero si la fuente marca el dato como preliminar y puede revisarlo. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |
| `notas` | string | Identificadores de las notas al pie que se aplican a la fila, separados por comas. |

- Cada fila es un valor del cuadro, identificado por: `anio`, `departamento`, `concepto`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Para sumar, filtre `es_agregado = false`.
- `departamento` nulo: con `es_agregado = true` es un total o promedio; con `es_agregado = false` es una partida sin departamento asignado, que forma parte de las sumas.

### Notas al pie

La columna `notas` indica las filas que llevan cada nota marcada; las demás valen para todo el cuadro.

- (1) El año 2012 se realizó un operativo de depuración de unidades educativas, razón por la cual el número de unidades educativas y locales educativos cae en relación a la gestión 2011.

### Definiciones y notas generales

- RUE: Registro de Unidades Educativas.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Total» (Beni):

```sql
select anio, valor, preliminar
from 'datos/social/educacion/unidades_educativas_subsistema_educacion_regular_departamento_nivel/datos.parquet'
where departamento = 'Beni'
  and concepto = 'Total'
  and es_agregado = true
order by anio;
```

Comparar por `departamento` en 2025:

```sql
select departamento, valor
from 'datos/social/educacion/unidades_educativas_subsistema_educacion_regular_departamento_nivel/datos.parquet'
where concepto = 'Total'
  and departamento is not null
  and anio = 2025
order by valor desc;
```

Listar valores de `concepto`:

```sql
select distinct concepto
from 'datos/social/educacion/unidades_educativas_subsistema_educacion_regular_departamento_nivel/datos.parquet'
order by 1;
```

## Categorías

### `concepto`

- Inicial
- Primaria
- Inicial y Primaria
- Secundaria
- Inicial y Secundaria
- Primaria y Secundaria
- Inicial, Primaria y Secundaria
- Sin Registro en el RUE
- Total

## De dónde viene

Cuadro `c03030244` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03030244.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Ministerio de Educación (ME).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
