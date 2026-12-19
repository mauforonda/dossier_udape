# Personas afectadas con enfermedad renal crónica, pacientes que reciben terapia dialítica y número de trasplantes renales, según departamento

## Qué es

Datos anuales de 2008 a 2025, por departamento. Las categorías del cuadro están en `concepto`.

|  |  |
| --- | --- |
| Periodo | 2008–2025, anual |
| Unidad | No declarada por la fuente; vea el título |
| Territorio más detallado | departamento |
| Filas | 252 |
| Tema | social / salud / enfermedades no transmisibles |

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
- Las filas con `departamento` nulo son del ámbito nacional (total o promedio publicado por la fuente); no las sume con las de los departamentos.

### Notas al pie

La columna `notas` indica las filas que llevan cada nota marcada; las demás valen para todo el cuadro.

- (1) Los trasplantes renales sólo se realizan en 4 departamentos a nivel nacional.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Personas afectadas con enfermedad renal crónica»:

```sql
select anio, valor, preliminar
from 'datos/social/salud/personas_afectadas_enfermedad_renal_cronica_pacientes_que_reciben/datos.parquet'
where departamento is null
  and concepto = 'Personas afectadas con enfermedad renal crónica'
  and es_agregado = true
order by anio;
```

Listar valores de `concepto`:

```sql
select distinct concepto
from 'datos/social/salud/personas_afectadas_enfermedad_renal_cronica_pacientes_que_reciben/datos.parquet'
order by 1;
```

## Categorías

### `concepto`

- Personas afectadas con enfermedad renal crónica
- Pacientes que reciben tratamiento de terapia dialítica
- Trasplantes Renales

## De dónde viene

Cuadro `c03040401` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03040401.htm). Actualizado en la fuente el 2026-10-01; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Ministerio de Salud y Deportes (MSyD).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
