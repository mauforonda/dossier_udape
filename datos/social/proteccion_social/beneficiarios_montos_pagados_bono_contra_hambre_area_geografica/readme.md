# Beneficiarios y montos pagados del bono contra el hambre por área geográfica, según departamento

## Qué es

Por departamento y área urbana o rural. Las categorías del cuadro están en `medida`.

|  |  |
| --- | --- |
| Periodo | Ver columnas |
| Unidad | No declarada por la fuente; vea el título |
| Territorio más detallado | departamento |
| Filas | 60 |
| Tema | social / protección social / indicadores de protección social |
| Detalle que declara la fuente | (Acumulado)(2020 - 2021) |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `periodo` | string | Periodo tal como lo escribe la fuente cuando no es un año, mes o trimestre simple. |
| `departamento` | string | Departamento de Bolivia. |
| `area_geografica` | string | Área geográfica: Urbana o Rural. |
| `medida` | string | Encabezado de columna del cuadro: qué mide el valor. Los niveles se separan con ' > '. |
| `valor` | integer | Valor publicado. Nulo si la fuente no da un número. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |
| `notas` | string | Identificadores de las notas al pie que se aplican a la fila, separados por comas. |

- Cada fila es un valor del cuadro, identificado por: `periodo`, `departamento`, `area_geografica`, `medida`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Para sumar, filtre `es_agregado = false`.
- Las filas con `departamento` nulo son del ámbito nacional (total o promedio publicado por la fuente); no las sume con las de los departamentos.
- Una fila con `area_geografica` nulo no distingue esa dimensión: es el total o el promedio de sus categorías.

### Notas al pie

La columna `notas` indica las filas que llevan cada nota marcada; las demás valen para todo el cuadro.

- (*) Comprende las ciudades capitales de departamento, incluida la ciudad de El Alto.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Beneficiarios»:

```sql
select periodo, valor
from 'datos/social/proteccion_social/beneficiarios_montos_pagados_bono_contra_hambre_area_geografica/datos.parquet'
where departamento is null
  and area_geografica is null
  and medida = 'Beneficiarios'
  and es_agregado = true
order by periodo;
```

Comparar por `departamento` en periodo 2020-2021:

```sql
select departamento, valor
from 'datos/social/proteccion_social/beneficiarios_montos_pagados_bono_contra_hambre_area_geografica/datos.parquet'
where area_geografica is null
  and medida = 'Beneficiarios'
  and departamento is not null
  and periodo = '2020-2021'
order by valor desc;
```

## Categorías

### `periodo`

- 2020-2021

### `medida`

- Beneficiarios
- Montos Pagados (En millones de Bs)

## De dónde viene

Cuadro `c03070107` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03070107.htm). Actualizado en la fuente el 2024-10-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Gestora Pública de la Seguridad Social de Largo Plazo (GESTORA).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
