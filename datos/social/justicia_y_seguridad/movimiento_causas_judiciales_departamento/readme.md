# Movimiento de causas judiciales, según departamento

## Qué es

Datos anuales de 2012 a 2023, por departamento. Las categorías del cuadro están en `concepto`.

|  |  |
| --- | --- |
| Periodo | 2012–2023, anual |
| Unidad | No declarada por la fuente; vea el título |
| Territorio más detallado | departamento |
| Filas | 360 |
| Tema | social / justicia y seguridad / justicia |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `departamento` | string | Departamento de Bolivia. |
| `concepto` | string | Categoría o concepto de la fila. |
| `valor` | number | Valor publicado. Nulo si la fuente no da un número. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |
| `notas` | string | Identificadores de las notas al pie que se aplican a la fila, separados por comas. |

- Cada fila es un valor del cuadro, identificado por: `anio`, `departamento`, `concepto`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Para sumar, filtre `es_agregado = false`.
- Las filas con `departamento` nulo son del ámbito nacional (total o promedio publicado por la fuente); no las sume con las de los departamentos.

### Notas al pie

La columna `notas` indica las filas que llevan cada nota marcada; las demás valen para todo el cuadro.

- (1) Comprende las causas ingresadas en la gestión de referencia así como aquellas pendientes de la gestión anterior, tanto en ciudades capitales como en provincias.
- (2) Se consideran resueltas las causas con sentencia o auto definitivo, y las que finalizaron mediante otras formas como la conciliación, perención, desistimiento, acumulación, retiro de la demanda, y excusa o recusación, entre otras.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Causas atendidas en la gestión»:

```sql
select anio, valor
from 'datos/social/justicia_y_seguridad/movimiento_causas_judiciales_departamento/datos.parquet'
where departamento is null
  and concepto = 'Causas atendidas en la gestión'
  and es_agregado = true
order by anio;
```

Comparar por `departamento` en 2023:

```sql
select departamento, valor
from 'datos/social/justicia_y_seguridad/movimiento_causas_judiciales_departamento/datos.parquet'
where concepto = 'Causas atendidas en la gestión'
  and departamento is not null
  and anio = 2023
order by valor desc;
```

Listar valores de `concepto`:

```sql
select distinct concepto
from 'datos/social/justicia_y_seguridad/movimiento_causas_judiciales_departamento/datos.parquet'
order by 1;
```

## Categorías

### `concepto`

- Causas atendidas en la gestión
- Causas resueltas
- Proporción de causas resueltas

## De dónde viene

Cuadro `c03080101` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03080101.htm). Actualizado en la fuente el 2025-08-28; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Consejo de la Magistratura (CM). Anuarios estadísticos judiciales de las gestiones 2012 a la 2023.

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
