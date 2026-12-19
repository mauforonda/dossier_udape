# Indicadores de mortalidad, según departamento

## Qué es

Datos anuales de 2024 a 2026, por departamento y sexo. Las categorías del cuadro están en `concepto`.

|  |  |
| --- | --- |
| Periodo | 2024–2026, anual |
| Unidad | No declarada por la fuente; vea el título |
| Territorio más detallado | departamento |
| Filas | 150 |
| Tema | social / demografía / censos y proyecciones de población |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `departamento` | string | Departamento de Bolivia. |
| `sexo` | string | Sexo: Hombres o Mujeres. |
| `concepto` | string | Categoría o concepto de la fila. |
| `valor` | number | Valor publicado. Nulo si la fuente no da un número. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |

- Cada fila es un valor del cuadro, identificado por: `anio`, `departamento`, `sexo`, `concepto`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Para sumar, filtre `es_agregado = false`.
- Las filas con `departamento` nulo son del ámbito nacional (total o promedio publicado por la fuente); no las sume con las de los departamentos.
- `sexo` nulo: la fila no se desglosa por esa dimensión; es total solo si `es_agregado = true`.

### Definiciones y notas generales

- Definiciones:
- Tasa Bruta de Mortalidad. Es el número de muertes por cada 1.000 habitantes durante un año determinado.
- Esperanza de Vida al Nacer. Es una estimación del número promedio de años de vida que un recién nacido podría esperar vivir.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Defunciones»:

```sql
select anio, valor
from 'datos/social/demografia/indicadores_mortalidad_departamento/datos.parquet'
where departamento is null
  and sexo is null
  and concepto = 'Defunciones'
  and es_agregado = true
order by anio;
```

Comparar por `departamento` en 2026:

```sql
select departamento, valor
from 'datos/social/demografia/indicadores_mortalidad_departamento/datos.parquet'
where sexo is null
  and concepto = 'Defunciones'
  and departamento is not null
  and anio = 2026
order by valor desc;
```

Listar valores de `concepto`:

```sql
select distinct concepto
from 'datos/social/demografia/indicadores_mortalidad_departamento/datos.parquet'
order by 1;
```

## Categorías

### `concepto`

- Defunciones
- Tasa Bruta de Mortalidad (Por 1.000)
- Esperanza de Vida al Nacer (Años)

## De dónde viene

Cuadro `c03010114` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03010114.htm). Actualizado en la fuente el 2024-10-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Instituto Nacional de Estadística (INE).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
