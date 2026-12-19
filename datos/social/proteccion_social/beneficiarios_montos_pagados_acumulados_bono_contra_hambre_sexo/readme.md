# Beneficiarios y montos pagados acumulados del bono contra el hambre por sexo, según departamento

## Qué es

Por departamento y sexo. Las categorías del cuadro están en `medida`.

|  |  |
| --- | --- |
| Periodo | Ver columnas |
| Unidad | No declarada por la fuente; vea el título |
| Territorio más detallado | departamento |
| Filas | 54 |
| Tema | social / protección social / indicadores de protección social |
| Detalle que declara la fuente | (Acumulado) (2020 - 2021) |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `periodo` | string | Periodo tal como lo escribe la fuente cuando no es un año, mes o trimestre simple. |
| `departamento` | string | Departamento de Bolivia. |
| `sexo` | string | Sexo: Hombres o Mujeres. |
| `medida` | string | Encabezado de columna del cuadro: qué mide el valor. Los niveles se separan con ' > '. |
| `valor` | number | Valor publicado. Nulo si la fuente no da un número. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |

- Cada fila es un valor del cuadro, identificado por: `periodo`, `departamento`, `sexo`, `medida`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Para sumar, filtre `es_agregado = false`.
- Las filas de total de la fuente que coinciden con la suma de los departamentos se retiraron: obtenga el total sumando.
- Una fila con `sexo` nulo no distingue esa dimensión: es el total o el promedio de sus categorías.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Beneficiarios» (Beni):

```sql
select periodo, valor
from 'datos/social/proteccion_social/beneficiarios_montos_pagados_acumulados_bono_contra_hambre_sexo/datos.parquet'
where departamento = 'Beni'
  and sexo is null
  and medida = 'Beneficiarios'
  and es_agregado = true
order by periodo;
```

Comparar por `departamento` en periodo 2020-2021:

```sql
select departamento, valor
from 'datos/social/proteccion_social/beneficiarios_montos_pagados_acumulados_bono_contra_hambre_sexo/datos.parquet'
where sexo is null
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

Cuadro `c03070108` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03070108.htm). Actualizado en la fuente el 2025-08-28; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Gestora Pública de la Seguridad Social de Largo Plazo (GESTORA).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
