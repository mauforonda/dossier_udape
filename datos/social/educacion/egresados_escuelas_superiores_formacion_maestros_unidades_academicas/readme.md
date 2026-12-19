# Egresados de las escuelas superiores de formación de maestros y unidades académicas, según departamento y sexo

## Qué es

Datos anuales de 2014 a 2025, por departamento y sexo.

|  |  |
| --- | --- |
| Periodo | 2014–2025, anual |
| Unidad | No declarada por la fuente; vea el título |
| Territorio más detallado | departamento |
| Filas | 324 |
| Tema | social / educación / educación superior |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `departamento` | string | Departamento de Bolivia. |
| `sexo` | string | Sexo: Hombres o Mujeres. |
| `valor` | integer | Valor publicado. Nulo si la fuente no da un número. |
| `preliminar` | boolean | Verdadero si la fuente marca el dato como preliminar y puede revisarlo. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |

- Cada fila es un valor del cuadro, identificado por: `anio`, `departamento`, `sexo`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Para sumar, filtre `es_agregado = false`.
- Las filas de total de la fuente que coinciden con la suma de los departamentos se retiraron: obtenga el total sumando.
- Una fila con `sexo` nulo no distingue esa dimensión: es el total o el promedio de sus categorías.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Beni»:

```sql
select anio, valor, preliminar
from 'datos/social/educacion/egresados_escuelas_superiores_formacion_maestros_unidades_academicas/datos.parquet'
where departamento = 'Beni'
  and sexo is null
  and es_agregado = true
order by anio;
```

Comparar por `departamento` en 2025:

```sql
select departamento, valor
from 'datos/social/educacion/egresados_escuelas_superiores_formacion_maestros_unidades_academicas/datos.parquet'
where sexo is null
  and departamento is not null
  and anio = 2025
order by valor desc;
```

## De dónde viene

Cuadro `c03030523` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03030523.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Ministerio de Educación (ME).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
