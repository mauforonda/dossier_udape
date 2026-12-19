# Tasa de promoción del subsistema de educación regular, según departamento, nivel y dependencia

## Qué es

Datos anuales de 2000 a 2025, en porcentaje, por departamento. Las categorías del cuadro están en `concepto`.

|  |  |
| --- | --- |
| Periodo | 2000–2025, anual (sin datos: 2020) |
| Unidad | En porcentaje |
| Territorio más detallado | departamento |
| Filas | 2000 |
| Tema | social / educación / educación regular |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `departamento` | string | Departamento de Bolivia. |
| `concepto` | string | Categoría o concepto de la fila. |
| `concepto_ruta` | string | Ruta completa de `concepto` con los grupos que la contienen, separados por ' > '. Identifica la categoría sin ambigüedad cuando el nombre se repite. |
| `nivel` | integer | Nivel de profundidad en la jerarquía (1 = más general). |
| `valor` | number | Valor publicado (en porcentaje). Nulo si la fuente no da un número. |
| `preliminar` | boolean | Verdadero si la fuente marca el dato como preliminar y puede revisarlo. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |

- Cada fila es un valor del cuadro, identificado por: `anio`, `departamento`, `concepto`, `concepto_ruta`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Use `concepto_ruta` para filtrar sin ambigüedad cuando `concepto` se repite en distintos grupos.
- La unidad es relativa (porcentaje, índice, tasa, precio o promedio): no sume los valores entre filas.
- Las filas con `departamento` nulo son del ámbito nacional (total o promedio publicado por la fuente); no las sume con las de los departamentos.

### Notas al pie

Valen para todo el cuadro o para sus columnas.

- A partir de la gestión 2011, se adopta la estructura definida en la Ley N° 070 de la Educación "Avelino Siñani-Elizardo Pérez", de 20 de diciembre de 2010, es decir: Inicial 2 años, Primaria 6 años y Secundaria 6 años. Para fines comparativos, los datos para el periodo 2000 - 2010 fueron ajustados según la nueva estructura del Subsistema de Educación Regular.

### Definiciones y notas generales

- Nota 1: La información corresponde al Sector Público y Privado.
- Nota 2: Debido a la clausura del año escolar la gestión 2020, no se cuenta con información de este indicador.
- Tasa de promoción: Número de alumnos matriculados en un determinado nivel de educación que fueron promovidos al grado inmediato superior / Número de alumnos matriculados en un determinado nivel de educación.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Fiscal»:

```sql
select anio, valor, preliminar
from 'datos/social/educacion/tasa_promocion_subsistema_educacion_regular_departamento_nivel/datos.parquet'
where departamento is null
  and concepto_ruta = 'Fiscal'
  and es_agregado = true
order by anio;
```

Comparar por `departamento` en 2025:

```sql
select departamento, valor
from 'datos/social/educacion/tasa_promocion_subsistema_educacion_regular_departamento_nivel/datos.parquet'
where concepto_ruta = 'Fiscal'
  and departamento is not null
  and anio = 2025
order by valor desc;
```

Listar valores de `concepto_ruta`:

```sql
select distinct concepto_ruta, nivel
from 'datos/social/educacion/tasa_promocion_subsistema_educacion_regular_departamento_nivel/datos.parquet'
order by 1;
```

## Categorías

### `concepto` y su jerarquía (`concepto_ruta`)

8 categorías.

- Fiscal
  - Inicial
  - Primaria
  - Secundaria
- Privada
  - Inicial
  - Primaria
  - Secundaria

## De dónde viene

Cuadro `c03030208` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03030208.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Ministerio de Educación (ME).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
