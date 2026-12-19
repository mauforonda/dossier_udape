# Infanticidios registrados en la fiscalía, según departamento

## Qué es

Datos anuales de 2013 a 2025, por departamento.

|  |  |
| --- | --- |
| Periodo | 2013–2025, anual |
| Unidad | No declarada por la fuente; vea el título |
| Territorio más detallado | departamento |
| Filas | 117 |
| Tema | social / justicia y seguridad / seguridad ciudadana |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `departamento` | string | Departamento de Bolivia. |
| `valor` | integer | Valor publicado. Nulo si la fuente no da un número. |
| `notas` | string | Identificadores de las notas al pie que se aplican a la fila, separados por comas. |

- Cada fila es un valor del cuadro, identificado por: `anio`, `departamento`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Las filas de total de la fuente que coinciden con la suma de los departamentos se retiraron: obtenga el total sumando.

### Notas al pie

La columna `notas` indica las filas que llevan cada nota marcada; las demás valen para todo el cuadro.

- (*) Datos al 31/10/2025.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Beni»:

```sql
select anio, valor
from 'datos/social/justicia_y_seguridad/infanticidios_registrados_fiscalia_departamento/datos.parquet'
where departamento = 'Beni'
order by anio;
```

Comparar por `departamento` en 2025:

```sql
select departamento, valor
from 'datos/social/justicia_y_seguridad/infanticidios_registrados_fiscalia_departamento/datos.parquet'
where departamento is not null
  and anio = 2025
order by valor desc;
```

## De dónde viene

Cuadro `c03080210` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03080210.htm). Actualizado en la fuente el 2026-10-01; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Fiscalía General del Estado (FGE). https://www.fiscalia.gob.bo/estadisticas/infanticidios/infanticidios-reporte-31-10-2025.

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
