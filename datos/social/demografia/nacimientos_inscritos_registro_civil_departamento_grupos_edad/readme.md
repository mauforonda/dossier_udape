# Nacimientos inscritos en el registro civil, según departamento y grupos de edad

## Qué es

Datos anuales de 2000 a 2025, por departamento. Las categorías del cuadro están en `concepto`.

|  |  |
| --- | --- |
| Periodo | 2000–2025, anual |
| Unidad | No declarada por la fuente; vea el título |
| Territorio más detallado | departamento |
| Filas | 2340 |
| Tema | social / demografía / estadísticas vitales |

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

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Beni»:

```sql
select anio, valor, preliminar
from 'datos/social/demografia/nacimientos_inscritos_registro_civil_departamento_grupos_edad/datos.parquet'
where departamento = 'Beni'
  and concepto is null
  and es_agregado = true
order by anio;
```

Comparar por `departamento` en 2025:

```sql
select departamento, valor
from 'datos/social/demografia/nacimientos_inscritos_registro_civil_departamento_grupos_edad/datos.parquet'
where concepto is null
  and departamento is not null
  and anio = 2025
order by valor desc;
```

Listar valores de `concepto`:

```sql
select distinct concepto
from 'datos/social/demografia/nacimientos_inscritos_registro_civil_departamento_grupos_edad/datos.parquet'
order by 1;
```

## Categorías

### `concepto`

- Menor a 1 año
- 1 año
- 2 años
- 3 años
- 4 años
- 5 a 12 años
- 13 a 18 años
- 19 años ó mas
- Sin espedificar edad

## De dónde viene

Cuadro `c03010202` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03010202.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Tribunal Supremo Electoral, Servicio de Registro Cívico (SERECÍ).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
