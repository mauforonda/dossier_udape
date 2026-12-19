# Unidades educativas que ofertan el bachillerato técnico humanistico, según departamento y dependencia

## Qué es

Datos anuales de 2015 a 2025, en porcentaje, por departamento. Las categorías del cuadro están en `concepto`.

|  |  |
| --- | --- |
| Periodo | 2015–2025, anual |
| Unidad | En porcentaje |
| Territorio más detallado | departamento |
| Filas | 330 |
| Tema | social / educación / educación regular |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `departamento` | string | Departamento de Bolivia. |
| `concepto` | string | Categoría o concepto de la fila. |
| `valor` | number | Valor publicado (en porcentaje). Nulo si la fuente no da un número. |
| `dato_faltante` | string | Por qué no hay número (según el símbolo de la fuente). Nulo cuando hay valor. |
| `preliminar` | boolean | Verdadero si la fuente marca el dato como preliminar y puede revisarlo. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |

- Cada fila es un valor del cuadro, identificado por: `anio`, `departamento`, `concepto`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- La unidad es relativa (porcentaje, índice, tasa, precio o promedio): no sume los valores entre filas.
- Las filas con `departamento` nulo son del ámbito nacional (total o promedio publicado por la fuente); no las sume con las de los departamentos.

### Definiciones y notas generales

- Nota: El porcentaje de unidades educativas que ofertan el bachillerato técnico humanístico se calculan respecto al total de unidades educativas que ofertan secundaria.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Fiscal»:

```sql
select anio, valor, preliminar
from 'datos/social/educacion/unidades_educativas_que_ofertan_bachillerato_tecnico_humanistico__pct__2015_2025/datos.parquet'
where departamento is null
  and concepto = 'Fiscal'
  and es_agregado = true
order by anio;
```

Comparar por `departamento` en 2025:

```sql
select departamento, valor
from 'datos/social/educacion/unidades_educativas_que_ofertan_bachillerato_tecnico_humanistico__pct__2015_2025/datos.parquet'
where concepto = 'Fiscal'
  and departamento is not null
  and anio = 2025
order by valor desc;
```

Listar valores de `concepto`:

```sql
select distinct concepto
from 'datos/social/educacion/unidades_educativas_que_ofertan_bachillerato_tecnico_humanistico__pct__2015_2025/datos.parquet'
order by 1;
```

## Categorías

### `concepto`

- Total
- Fiscal
- Privado

## De dónde viene

Cuadro `c03030247` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03030247.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Ministerio de Educación (ME).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
