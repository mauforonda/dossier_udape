# Alumnos matriculados en el subsistema de educación regular, según departamento, nivel y sexo

## Qué es

Datos anuales de 2000 a 2025, por departamento y sexo. Las categorías del cuadro están en `concepto`.

|  |  |
| --- | --- |
| Periodo | 2000–2025, anual |
| Unidad | No declarada por la fuente; vea el título |
| Territorio más detallado | departamento |
| Filas | 2808 |
| Tema | social / educación / educación regular |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `departamento` | string | Departamento de Bolivia. |
| `sexo` | string | Sexo: Hombres o Mujeres. |
| `concepto` | string | Categoría o concepto de la fila. |
| `valor` | integer | Valor publicado. Nulo si la fuente no da un número. |
| `preliminar` | boolean | Verdadero si la fuente marca el dato como preliminar y puede revisarlo. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |

- Cada fila es un valor del cuadro, identificado por: `anio`, `departamento`, `sexo`, `concepto`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Para sumar, filtre `es_agregado = false`.
- Las filas de total de la fuente que coinciden con la suma de los departamentos se retiraron: obtenga el total sumando.
- Una fila con `sexo` nulo no distingue esa dimensión: es el total o el promedio de sus categorías.

### Notas al pie

Valen para todo el cuadro o para sus columnas.

- A partir de la gestión 2011, se adopta la estructura definida en la Ley N° 070 de la Educación "Avelino Siñani-Elizardo Pérez", de 20 de diciembre de 2010, es decir: Inicial 2 años, Primaria 6 años y Secundaria 6 años. Para fines comparativos, los datos para el periodo 2000 - 2010 fueron ajustados según la nueva estructura del Subsistema de Educación Regular.

### Definiciones y notas generales

- Nota: La información corresponde al Sector Público y Privado.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Inicial» (Beni):

```sql
select anio, valor, preliminar
from 'datos/social/educacion/alumnos_matriculados_subsistema_educacion_regular_departamento_nivel__2000_2025/datos.parquet'
where departamento = 'Beni'
  and sexo is null
  and concepto = 'Inicial'
  and es_agregado = true
order by anio;
```

Comparar por `departamento` en 2025:

```sql
select departamento, valor
from 'datos/social/educacion/alumnos_matriculados_subsistema_educacion_regular_departamento_nivel__2000_2025/datos.parquet'
where sexo is null
  and concepto = 'Inicial'
  and departamento is not null
  and anio = 2025
order by valor desc;
```

Listar valores de `concepto`:

```sql
select distinct concepto
from 'datos/social/educacion/alumnos_matriculados_subsistema_educacion_regular_departamento_nivel__2000_2025/datos.parquet'
order by 1;
```

## Categorías

### `concepto`

- Inicial
- Primaria
- Secundaria
- Total

## De dónde viene

Cuadro `c03030201` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03030201.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Ministerio de Educación (ME).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
