# Número de niñas, niños y mujeres inscritas al bono Juana Azurduy, según departamento

## Qué es

Datos anuales de 2009 a 2025, en número (según el título), por departamento. Las categorías del cuadro están en `concepto`.

|  |  |
| --- | --- |
| Periodo | 2009–2025, anual |
| Unidad | Número (según el título) |
| Territorio más detallado | departamento |
| Filas | 306 |
| Tema | social / protección social / indicadores de protección social |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `departamento` | string | Departamento de Bolivia. |
| `concepto` | string | Categoría o concepto de la fila. |
| `valor` | integer | Valor publicado (número (según el título)). Nulo si la fuente no da un número. |

- Cada fila es un valor del cuadro, identificado por: `anio`, `departamento`, `concepto`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Las filas de total de la fuente que coinciden con la suma de los departamentos se retiraron: obtenga el total sumando.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «NÚMERO DE MUJERES EMBARAZADAS INSCRITAS» (Beni):

```sql
select anio, valor
from 'datos/social/proteccion_social/numero_ninas_ninos_mujeres_inscritas_bono_juana_azurduy_departamento/datos.parquet'
where departamento = 'Beni'
  and concepto = 'NÚMERO DE MUJERES EMBARAZADAS INSCRITAS'
order by anio;
```

Comparar por `departamento` en 2025:

```sql
select departamento, valor
from 'datos/social/proteccion_social/numero_ninas_ninos_mujeres_inscritas_bono_juana_azurduy_departamento/datos.parquet'
where concepto = 'NÚMERO DE MUJERES EMBARAZADAS INSCRITAS'
  and departamento is not null
  and anio = 2025
order by valor desc;
```

Listar valores de `concepto`:

```sql
select distinct concepto
from 'datos/social/proteccion_social/numero_ninas_ninos_mujeres_inscritas_bono_juana_azurduy_departamento/datos.parquet'
order by 1;
```

## Categorías

### `concepto`

- NÚMERO DE NIÑAS Y NIÑOS INSCRITOS
- NÚMERO DE MUJERES EMBARAZADAS INSCRITAS

## De dónde viene

Cuadro `c03070103` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03070103.htm). Actualizado en la fuente el 2026-10-01; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Ministerio de Salud y Deportes (MSD).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
