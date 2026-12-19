# Matricula total en escuelas superiores de formación de maestros y unidades académicas, según municipio de ubicación

## Qué es

Datos anuales de 2010 a 2025, por departamento y municipio.

|  |  |
| --- | --- |
| Periodo | 2010–2025, anual |
| Unidad | No declarada por la fuente; vea el título |
| Territorio más detallado | municipio |
| Filas | 864 |
| Tema | social / educación / educación superior |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `departamento` | string | Departamento de Bolivia. |
| `municipio` | string | Municipio o autonomía indígena, con el nombre que usa la fuente. |
| `valor` | integer | Valor publicado. Nulo si la fuente no da un número. |
| `preliminar` | boolean | Verdadero si la fuente marca el dato como preliminar y puede revisarlo. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |
| `notas` | string | Identificadores de las notas al pie que se aplican a la fila, separados por comas. |

- Cada fila es un valor del cuadro, identificado por: `anio`, `departamento`, `municipio`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Para sumar, filtre `es_agregado = false`.
- Las filas con `departamento` nulo son del ámbito nacional (total o promedio publicado por la fuente); no las sume con las de los departamentos.
- Algunos departamentos tienen fila de total (`municipio` nulo, `es_agregado = true`) porque la fuente no coincide con la suma de sus municipios; los demás se obtienen sumando.

### Notas al pie

La columna `notas` indica las filas que llevan cada nota marcada; las demás valen para todo el cuadro.

- (1) Territorio Indígena Originario Campesino - TIOC.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Cochabamba»:

```sql
select anio, valor, preliminar
from 'datos/social/educacion/matricula_total_escuelas_superiores_formacion_maestros_unidades__2010_2025_2/datos.parquet'
where departamento is null
  and municipio = 'Cochabamba'
  and es_agregado = true
order by anio;
```

Comparar por `departamento` en 2025:

```sql
select departamento, valor
from 'datos/social/educacion/matricula_total_escuelas_superiores_formacion_maestros_unidades__2010_2025_2/datos.parquet'
where municipio is null
  and departamento is not null
  and anio = 2025
order by valor desc;
```

## De dónde viene

Cuadro `c03030521` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03030521.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Ministerio de Educación (ME).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
