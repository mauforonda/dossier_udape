# Número de estudiantes matriculados en institutos técnicos tecnológicos fiscales y de convenio, según departamento

## Qué es

Datos anuales de 2000 a 2025, en número (según el título), por departamento.

|  |  |
| --- | --- |
| Periodo | 2000–2025, anual |
| Unidad | Número (según el título) |
| Territorio más detallado | departamento |
| Filas | 234 |
| Tema | social / educación / educación superior |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `departamento` | string | Departamento de Bolivia. |
| `valor` | integer | Valor publicado (número (según el título)). Nulo si la fuente no da un número. |
| `preliminar` | boolean | Verdadero si la fuente marca el dato como preliminar y puede revisarlo. |
| `notas` | string | Identificadores de las notas al pie que se aplican a la fila, separados por comas. |

- Cada fila es un valor del cuadro, identificado por: `anio`, `departamento`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Las filas de total de la fuente que coinciden con la suma de los departamentos se retiraron: obtenga el total sumando.

### Notas al pie

La columna `notas` indica las filas que llevan cada nota marcada; las demás valen para todo el cuadro.

- (1) A partir de la gestión 2006 la información fue ajustada con información de la Dirección General de Educación Superior Técnica, Tecnológica, Lingüística y Artística (DGESTTLA).

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Beni»:

```sql
select anio, valor, preliminar
from 'datos/social/educacion/numero_estudiantes_matriculados_institutos_tecnicos_tecnologicos/datos.parquet'
where departamento = 'Beni'
order by anio;
```

Comparar por `departamento` en 2025:

```sql
select departamento, valor
from 'datos/social/educacion/numero_estudiantes_matriculados_institutos_tecnicos_tecnologicos/datos.parquet'
where departamento is not null
  and anio = 2025
order by valor desc;
```

## De dónde viene

Cuadro `c03030517` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03030517.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Ministerio de Educación (ME).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
