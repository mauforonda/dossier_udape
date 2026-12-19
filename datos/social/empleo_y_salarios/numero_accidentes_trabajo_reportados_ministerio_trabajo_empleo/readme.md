# Número de accidentes de trabajo reportados al ministerio de trabajo, empleo y previsión social, por gestión y sexo según departamento y trimestre

## Qué es

Datos trimestrales de 2009 a 2025, en número (según el título), por departamento y sexo.

|  |  |
| --- | --- |
| Periodo | 2009–2025, trimestral |
| Unidad | Número (según el título) |
| Territorio más detallado | departamento |
| Filas | 2426 |
| Tema | social / empleo y salarios / trabajo empleo y previsión social |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `trimestre` | integer | Trimestre (1 a 4). Nulo: la fila no es de un trimestre en particular. |
| `departamento` | string | Departamento de Bolivia. |
| `sexo` | string | Sexo: Hombres o Mujeres. |
| `valor` | integer | Valor publicado (número (según el título)). Nulo si la fuente no da un número. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |

- Cada fila es un valor del cuadro, identificado por: `anio`, `trimestre`, `departamento`, `sexo`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Para sumar, filtre `es_agregado = false`.
- Las filas de total de la fuente que coinciden con la suma de los departamentos se retiraron: obtenga el total sumando.
- Una fila con `sexo` nulo no distingue esa dimensión: es el total o el promedio de sus categorías.
- Una fila con `trimestre` nulo es el valor del año (total, promedio o cierre, según el cuadro).

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Beni»:

```sql
select anio, trimestre, valor
from 'datos/social/empleo_y_salarios/numero_accidentes_trabajo_reportados_ministerio_trabajo_empleo/datos.parquet'
where departamento = 'Beni'
  and sexo is null
  and es_agregado = true
  and trimestre is not null
order by anio, trimestre;
```

Comparar por `departamento` en 2025, trimestre 4:

```sql
select departamento, valor
from 'datos/social/empleo_y_salarios/numero_accidentes_trabajo_reportados_ministerio_trabajo_empleo/datos.parquet'
where sexo is null
  and departamento is not null
  and anio = 2025
  and trimestre = 4
order by valor desc;
```

## De dónde viene

Cuadro `c03020409` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03020409.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Ministerio de Trabajo, Empleo y Previsión Social (MTEPS).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
