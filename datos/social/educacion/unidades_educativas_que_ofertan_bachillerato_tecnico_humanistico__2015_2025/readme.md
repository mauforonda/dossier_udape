# Unidades educativas que ofertan el bachillerato técnico humanistico, según departamento y dependencia

## Qué es

Datos anuales de 2015 a 2025, por departamento. Las categorías del cuadro están en `concepto`.

|  |  |
| --- | --- |
| Periodo | 2015–2025, anual |
| Unidad | No declarada por la fuente; vea el título |
| Territorio más detallado | departamento |
| Filas | 297 |
| Tema | social / educación / educación regular |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `departamento` | string | Departamento de Bolivia. |
| `concepto` | string | Categoría o concepto de la fila. |
| `valor` | integer | Valor publicado. Nulo si la fuente no da un número. |
| `preliminar` | boolean | Verdadero si la fuente marca el dato como preliminar y puede revisarlo. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |

- Cada fila es un valor del cuadro, identificado por: `anio`, `departamento`, `concepto`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Para sumar, filtre `es_agregado = false`.
- Las filas de total de la fuente que coinciden con la suma de los departamentos se retiraron: obtenga el total sumando.

### Notas al pie

Valen para todo el cuadro o para sus columnas.

- La información corresponde al Sector Público y Privado.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Beni»:

```sql
select anio, valor, preliminar
from 'datos/social/educacion/unidades_educativas_que_ofertan_bachillerato_tecnico_humanistico__2015_2025/datos.parquet'
where departamento = 'Beni'
  and concepto is null
  and es_agregado = true
order by anio;
```

Comparar por `departamento` en 2025:

```sql
select departamento, valor
from 'datos/social/educacion/unidades_educativas_que_ofertan_bachillerato_tecnico_humanistico__2015_2025/datos.parquet'
where concepto is null
  and departamento is not null
  and anio = 2025
order by valor desc;
```

Listar valores de `concepto`:

```sql
select distinct concepto
from 'datos/social/educacion/unidades_educativas_que_ofertan_bachillerato_tecnico_humanistico__2015_2025/datos.parquet'
order by 1;
```

## Categorías

### `concepto`

- Fiscal
- Privado

## De dónde viene

Cuadro `c03030246` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03030246.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Ministerio de Educación (ME).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
