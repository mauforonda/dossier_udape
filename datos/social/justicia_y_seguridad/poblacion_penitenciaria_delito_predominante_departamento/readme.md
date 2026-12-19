# Población penitenciaria por delito predominante, según departamento

## Qué es

Datos anuales de 2015 a 2025. Las categorías del cuadro están en `concepto`.

|  |  |
| --- | --- |
| Periodo | 2015–2025, anual |
| Unidad | No declarada por la fuente; vea el título |
| Territorio más detallado | nacional |
| Filas | 142 |
| Tema | social / justicia y seguridad / seguridad ciudadana |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `concepto` | string | Categoría o concepto de la fila. |
| `valor` | integer | Valor publicado. Nulo si la fuente no da un número. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |
| `notas` | string | Identificadores de las notas al pie que se aplican a la fila, separados por comas. |

- Cada fila es un valor del cuadro, identificado por: `anio`, `concepto`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Para sumar, filtre `es_agregado = false`.

### Notas al pie

La columna `notas` indica las filas que llevan cada nota marcada; las demás valen para todo el cuadro.

- (*) Incluye falsedad material, secuestro, terrorismo, organización criminal, tenencia, porte o portación y uso de armas no convencionales, y otros delitos con menor frecuencia.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Total»:

```sql
select anio, valor
from 'datos/social/justicia_y_seguridad/poblacion_penitenciaria_delito_predominante_departamento/datos.parquet'
where concepto = 'Total'
  and es_agregado = true
order by anio;
```

Comparar por `concepto` en 2025:

```sql
select concepto, valor
from 'datos/social/justicia_y_seguridad/poblacion_penitenciaria_delito_predominante_departamento/datos.parquet'
where not es_agregado
  and concepto is not null
  and anio = 2025
order by valor desc;
```

Listar valores de `concepto`:

```sql
select distinct concepto
from 'datos/social/justicia_y_seguridad/poblacion_penitenciaria_delito_predominante_departamento/datos.parquet'
order by 1;
```

## Categorías

### `concepto`

- Violación
- Robo y hurto
- Asesinato y homicidio
- Trafico ilícito de sustancias controladas y delitos conexos
- Abuso sexual, abuso deshonesto, estupro, proxenetismo y corrupción de menores
- Violencia familiar
- Feminicidio
- Incumplimiento de asistencia familiar
- Estafa
- Trata y tráfico de personas
- Lesiones graves y leves
- Otros delitos
- Total

## De dónde viene

Cuadro `c03080219` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03080219.htm). Actualizado en la fuente el 2026-10-01; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Ministerio de Gobierno (MG), Dirección General de Régimen Penitenciario (DGRP).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
