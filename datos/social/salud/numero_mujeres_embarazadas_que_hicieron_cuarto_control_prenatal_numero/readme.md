# Número de mujeres embarazadas que hicieron el cuarto control prenatal, número de partos atendidos institucionalmente, número de niñas(os) nacidos vivos y nacidos muertos atendidos por personal de servicio de salud, según departamento

## Qué es

Datos anuales de 1996 a 2025, en número (según el título), por departamento. Las categorías del cuadro están en `concepto`.

|  |  |
| --- | --- |
| Periodo | 1996–2025, anual |
| Unidad | Número (según el título) |
| Territorio más detallado | departamento |
| Filas | 1085 |
| Tema | social / salud / servicios en salud |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `departamento` | string | Departamento de Bolivia. |
| `concepto` | string | Categoría o concepto de la fila. |
| `valor` | integer | Valor publicado (número (según el título)). Nulo si la fuente no da un número. |
| `preliminar` | boolean | Verdadero si la fuente marca el dato como preliminar y puede revisarlo. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |

- Cada fila es un valor del cuadro, identificado por: `anio`, `departamento`, `concepto`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Para sumar, filtre `es_agregado = false`.
- Las filas con `departamento` nulo son del ámbito nacional (total o promedio publicado por la fuente); no las sume con las de los departamentos.

### Advertencias

- Algunos totales nacionales no coinciden con la suma de los departamentos; esos se conservan como filas con `departamento` nulo.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Mujeres embarazadas que hicieron el cuarto control prenatal» (Beni):

```sql
select anio, valor, preliminar
from 'datos/social/salud/numero_mujeres_embarazadas_que_hicieron_cuarto_control_prenatal_numero/datos.parquet'
where departamento = 'Beni'
  and concepto = 'Mujeres embarazadas que hicieron el cuarto control prenatal'
  and es_agregado = false
order by anio;
```

Comparar por `departamento` en 2025:

```sql
select departamento, valor
from 'datos/social/salud/numero_mujeres_embarazadas_que_hicieron_cuarto_control_prenatal_numero/datos.parquet'
where concepto = 'Mujeres embarazadas que hicieron el cuarto control prenatal'
  and departamento is not null
  and anio = 2025
order by valor desc;
```

Listar valores de `concepto`:

```sql
select distinct concepto
from 'datos/social/salud/numero_mujeres_embarazadas_que_hicieron_cuarto_control_prenatal_numero/datos.parquet'
order by 1;
```

## Categorías

### `concepto`

- Mujeres embarazadas que hicieron el cuarto control prenatal
- Partos atendidos institucionalmente
- Número de niñas(os) nacidos vivos atendidos en servicio de salud
- Número de niñas(os) nacidos muertos atendidos en servicio de salud

## De dónde viene

Cuadro `c03040214` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03040214.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Ministerio de Salud y Deportes (MSyD).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
