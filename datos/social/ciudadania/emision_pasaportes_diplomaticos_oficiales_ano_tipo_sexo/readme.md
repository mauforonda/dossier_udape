# Emisión de pasaportes diplomáticos y oficiales por año, según tipo y sexo

## Qué es

Datos anuales de 2006 a 2025, por sexo. Las categorías del cuadro están en `concepto`.

|  |  |
| --- | --- |
| Periodo | 2006–2025, anual |
| Unidad | No declarada por la fuente; vea el título |
| Territorio más detallado | nacional |
| Filas | 180 |
| Tema | social / ciudadanía / indicadores de ciudadanía |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `sexo` | string | Sexo: Hombres o Mujeres. |
| `concepto` | string | Categoría o concepto de la fila. |
| `valor` | integer | Valor publicado. Nulo si la fuente no da un número. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |

- Cada fila es un valor del cuadro, identificado por: `anio`, `sexo`, `concepto`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Para sumar, filtre `es_agregado = false`.
- Una fila con `sexo` nulo no distingue esa dimensión: es el total o el promedio de sus categorías.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Diplomáticos»:

```sql
select anio, valor
from 'datos/social/ciudadania/emision_pasaportes_diplomaticos_oficiales_ano_tipo_sexo/datos.parquet'
where sexo is null
  and concepto = 'Diplomáticos'
  and es_agregado = true
order by anio;
```

Listar valores de `concepto`:

```sql
select distinct concepto
from 'datos/social/ciudadania/emision_pasaportes_diplomaticos_oficiales_ano_tipo_sexo/datos.parquet'
order by 1;
```

## Categorías

### `concepto`

- Total
- Diplomáticos
- Oficiales

## De dónde viene

Cuadro `c03090107` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03090107.htm). Actualizado en la fuente el 2026-10-01; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Ministerio de Relaciones Exteriores (MRE).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
