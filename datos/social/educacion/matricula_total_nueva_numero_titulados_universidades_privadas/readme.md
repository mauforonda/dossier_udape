# Matrícula total nueva y número de titulados en universidades privadas, por departamento

## Qué es

Datos anuales de 2001 a 2016, por departamento. Las categorías del cuadro están en `concepto`.

|  |  |
| --- | --- |
| Periodo | 2001–2016, anual |
| Unidad | No declarada por la fuente; vea el título |
| Territorio más detallado | departamento |
| Filas | 432 |
| Tema | social / educación / educación superior |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `departamento` | string | Departamento de Bolivia. |
| `concepto` | string | Categoría o concepto de la fila. |
| `valor` | integer | Valor publicado. Nulo si la fuente no da un número. |

- Cada fila es un valor del cuadro, identificado por: `anio`, `departamento`, `concepto`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Las filas de total de la fuente que coinciden con la suma de los departamentos se retiraron: obtenga el total sumando.

### Definiciones y notas generales

- Nota: Datos actualizados a junio de 2017.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Evolución de la matrícula nueva» (Beni):

```sql
select anio, valor
from 'datos/social/educacion/matricula_total_nueva_numero_titulados_universidades_privadas/datos.parquet'
where departamento = 'Beni'
  and concepto = 'Evolución de la matrícula nueva'
order by anio;
```

Comparar por `departamento` en 2016:

```sql
select departamento, valor
from 'datos/social/educacion/matricula_total_nueva_numero_titulados_universidades_privadas/datos.parquet'
where concepto = 'Evolución de la matrícula nueva'
  and departamento is not null
  and anio = 2016
order by valor desc;
```

Listar valores de `concepto`:

```sql
select distinct concepto
from 'datos/social/educacion/matricula_total_nueva_numero_titulados_universidades_privadas/datos.parquet'
order by 1;
```

## Categorías

### `concepto`

- Evolución de la matrícula total
- Evolución de la matrícula nueva
- Número de titulados

## De dónde viene

Cuadro `c03030509` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03030509.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Ministerio de Educación (ME).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
