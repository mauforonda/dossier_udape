# Porcentaje de pacientes curados de tuberculosis pulmonar y extrapulmonar, según departamento

## Qué es

Datos anuales de 2012 a 2024, por departamento. Las categorías del cuadro están en `concepto`.

|  |  |
| --- | --- |
| Periodo | 2012–2024, anual |
| Unidad | No declarada por la fuente; vea el título |
| Territorio más detallado | departamento |
| Filas | 260 |
| Tema | social / salud / enfermedades transmisibles |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `departamento` | string | Departamento de Bolivia. |
| `concepto` | string | Categoría o concepto de la fila. |
| `valor` | number | Valor publicado. Nulo si la fuente no da un número. |
| `preliminar` | boolean | Verdadero si la fuente marca el dato como preliminar y puede revisarlo. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |

- Cada fila es un valor del cuadro, identificado por: `anio`, `departamento`, `concepto`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Para sumar, filtre `es_agregado = false`.
- Las filas con `departamento` nulo son del ámbito nacional (total o promedio publicado por la fuente); no las sume con las de los departamentos.

### Definiciones y notas generales

- Nota: En razón de que el tratamiento de la Tuberculosis dura mínimamente 6 meses, los resultados del tratamiento se miden con una gestión de retraso.
- La definición de curación fue modificada a partir de la gestión 2018, la cual señala "Paciente con TB pulmonar con bacteriología confirmada al inicio del tratamiento y que tiene baciloscopías negativas en los dos últimos meses de tratamiento y cultivo negativo al 4º mes (si se prolongó la fase intensiva deberá contar con cultivo negativo al 5º mes de tratamiento)".

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Porcentaje de curación de tuberculosis Pulmonar…»:

```sql
select anio, valor, preliminar
from 'datos/social/salud/porcentaje_pacientes_curados_tuberculosis_pulmonar_extrapulmonar/datos.parquet'
where departamento is null
  and concepto = 'Porcentaje de curación de tuberculosis Pulmonar bacteriológicamente confirmados'
  and es_agregado = true
order by anio;
```

Comparar por `departamento` en 2024:

```sql
select departamento, valor
from 'datos/social/salud/porcentaje_pacientes_curados_tuberculosis_pulmonar_extrapulmonar/datos.parquet'
where concepto = 'Porcentaje de curación de tuberculosis Pulmonar bacteriológicamente confirmados'
  and departamento is not null
  and anio = 2024
order by valor desc;
```

Listar valores de `concepto`:

```sql
select distinct concepto
from 'datos/social/salud/porcentaje_pacientes_curados_tuberculosis_pulmonar_extrapulmonar/datos.parquet'
order by 1;
```

## Categorías

### `concepto`

- Porcentaje de curación de tuberculosis Pulmonar bacteriológicamente confirmados
- Porcentaje de éxito del tratamiento de tuberculosis pulmonar y extrapulmonar

## De dónde viene

Cuadro `c03040313` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03040313.htm). Actualizado en la fuente el 2026-10-01; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Ministerio de Salud y Deportes (MSyD).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
