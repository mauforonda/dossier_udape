# Número de defunciones por año, según sexo y edad a la defunción

## Qué es

Datos anuales de 2000 a 2025, en número (según el título), por sexo. Las categorías del cuadro están en `concepto`.

|  |  |
| --- | --- |
| Periodo | 2000–2025, anual |
| Unidad | Número (según el título) |
| Territorio más detallado | nacional |
| Filas | 1456 |
| Tema | social / demografía / estadísticas vitales |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `sexo` | string | Sexo: Hombres o Mujeres. |
| `concepto` | string | Categoría o concepto de la fila. |
| `valor` | integer | Valor publicado (número (según el título)). Nulo si la fuente no da un número. |
| `preliminar` | boolean | Verdadero si la fuente marca el dato como preliminar y puede revisarlo. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |

- Cada fila es un valor del cuadro, identificado por: `anio`, `sexo`, `concepto`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Para sumar, filtre `es_agregado = false`.
- Una fila con `sexo` nulo no distingue esa dimensión: es el total o el promedio de sus categorías.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «0»:

```sql
select anio, valor, preliminar
from 'datos/social/demografia/numero_defunciones_ano_sexo_edad_defuncion/datos.parquet'
where sexo is null
  and concepto = '0'
  and es_agregado = true
order by anio;
```

Listar valores de `concepto`:

```sql
select distinct concepto
from 'datos/social/demografia/numero_defunciones_ano_sexo_edad_defuncion/datos.parquet'
order by 1;
```

## Categorías

### `concepto`

- Total
- 0
- 1
- 2
- 3
- 4
- 5 - 9
- 10 - 19
- 20-29
- 30-39
- 40-49
- 50-59
- 60 o más
- Sin especificar edad

## De dónde viene

Cuadro `c03010207` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03010207.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Órgano Electoral Plurinacional (OEP) - Servicio de Registro Cívico (SERECI).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
