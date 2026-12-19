# Emisión y distribución porcentual de pasaportes corrientes por año, según departamento

## Qué es

Datos anuales de 2018 a 2025, por departamento. Las categorías del cuadro están en `concepto`.

|  |  |
| --- | --- |
| Periodo | 2018–2025, anual |
| Unidad | No declarada por la fuente; vea el título |
| Territorio más detallado | departamento |
| Filas | 144 |
| Tema | social / ciudadanía / indicadores de ciudadanía |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `departamento` | string | Departamento de Bolivia. |
| `concepto` | string | Categoría o concepto de la fila. |
| `valor` | number | Valor publicado. Nulo si la fuente no da un número. |

- Cada fila es un valor del cuadro, identificado por: `anio`, `departamento`, `concepto`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Las filas de total de la fuente que coinciden con la suma de los departamentos se retiraron: obtenga el total sumando.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Distribución porcentual» (Beni):

```sql
select anio, valor
from 'datos/social/ciudadania/emision_distribucion_porcentual_pasaportes_corrientes_ano_departamento/datos.parquet'
where departamento = 'Beni'
  and concepto = 'Distribución porcentual'
order by anio;
```

Comparar por `departamento` en 2025:

```sql
select departamento, valor
from 'datos/social/ciudadania/emision_distribucion_porcentual_pasaportes_corrientes_ano_departamento/datos.parquet'
where concepto = 'Distribución porcentual'
  and departamento is not null
  and anio = 2025
order by valor desc;
```

Listar valores de `concepto`:

```sql
select distinct concepto
from 'datos/social/ciudadania/emision_distribucion_porcentual_pasaportes_corrientes_ano_departamento/datos.parquet'
order by 1;
```

## Categorías

### `concepto`

- Emisión de pasaportes
- Distribución porcentual

## De dónde viene

Cuadro `c03090106` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03090106.htm). Actualizado en la fuente el 2026-10-01; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Ministerio de Gobierno (MG), Dirección General de Migración (DIGEMIG).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
