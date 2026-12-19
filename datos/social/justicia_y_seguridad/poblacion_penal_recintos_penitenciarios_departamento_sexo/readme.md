# Población penal en recintos penitenciarios, según departamento y sexo

## Qué es

Datos anuales de 2001 a 2025, por departamento y sexo. Las categorías del cuadro están en `concepto`.

|  |  |
| --- | --- |
| Periodo | 2001–2025, anual |
| Unidad | No declarada por la fuente; vea el título |
| Territorio más detallado | departamento |
| Filas | 1000 |
| Tema | social / justicia y seguridad / seguridad ciudadana |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `departamento` | string | Departamento de Bolivia. |
| `sexo` | string | Sexo: Hombres o Mujeres. |
| `concepto` | string | Categoría o concepto de la fila. |
| `valor` | integer | Valor publicado. Nulo si la fuente no da un número. |
| `dato_faltante` | string | Por qué no hay número (según el símbolo de la fuente). Nulo cuando hay valor. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |

- Cada fila es un valor del cuadro, identificado por: `anio`, `departamento`, `sexo`, `concepto`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Para sumar, filtre `es_agregado = false`.
- `departamento` nulo: con `es_agregado = true` es un total o promedio; con `es_agregado = false` es una partida sin departamento asignado, que forma parte de las sumas.
- `sexo` nulo: la fila no se desglosa por esa dimensión; es total solo si `es_agregado = true`.

### Definiciones y notas generales

- LGBTI: Lesbianas, gays, bisexuales, transgénero e intersexuales.
- Nota: A partir del año 2004, se incluye la cárcel de Quillacollo en Cochabamba y a partir del año 2006, se incluye información de carceletas.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie del total nacional:

```sql
select anio, valor
from 'datos/social/justicia_y_seguridad/poblacion_penal_recintos_penitenciarios_departamento_sexo/datos.parquet'
where departamento is null
  and sexo is null
  and concepto is null
  and es_agregado = true
order by anio;
```

Comparar por `departamento` en 2025:

```sql
select departamento, valor
from 'datos/social/justicia_y_seguridad/poblacion_penal_recintos_penitenciarios_departamento_sexo/datos.parquet'
where sexo is null
  and concepto is null
  and departamento is not null
  and anio = 2025
order by valor desc;
```

Listar valores de `concepto`:

```sql
select distinct concepto
from 'datos/social/justicia_y_seguridad/poblacion_penal_recintos_penitenciarios_departamento_sexo/datos.parquet'
order by 1;
```

## Categorías

### `concepto`

- LGBTI

## De dónde viene

Cuadro `c03080218` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03080218.htm). Actualizado en la fuente el 2026-10-01; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Ministerio de Gobierno (MG), Dirección General de Régimen Penitenciario (DGRP).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
