# Bancarización e inclusión financiera - evolución de puntos de atención financiera

## Qué es

Datos anuales de 2007 a 2025, en número por área urbana y rural, por área urbana o rural. Las categorías del cuadro están en `concepto`.

|  |  |
| --- | --- |
| Periodo | 2007–2025, anual |
| Unidad | En número por área urbana y rural |
| Territorio más detallado | nacional |
| Filas | 133 |
| Tema | macroeconómico / financiero / inclusión financiera |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `area_geografica` | string | Área geográfica: Urbana o Rural. |
| `concepto` | string | Categoría o concepto de la fila. |
| `valor` | integer | Valor publicado (en número por área urbana y rural). Nulo si la fuente no da un número. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |
| `notas` | string | Identificadores de las notas al pie que se aplican a la fila, separados por comas. |

- Cada fila es un valor del cuadro, identificado por: `anio`, `area_geografica`, `concepto`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Para sumar, filtre `es_agregado = false`.

### Notas al pie

La columna `notas` indica las filas que llevan cada nota marcada; las demás valen para todo el cuadro.

- Categorización de municipios mencionada en el Anexo 1 del Libro 10°, Título I, Capítulo I de la Recopilación de Normas para Servicios Financieros.
- (**) Corresponde a agencias fija y móvil, oficina central, externa y ferial, ventanillas de cobranza, puntos promocionales, puntos de atención corresponsal no financieros.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Rural»:

```sql
select anio, valor
from 'datos/macroeconomico/financiero/bancarizacion_e_inclusion_financiera_evolucion_puntos_atencion/datos.parquet'
where area_geografica = 'Rural'
  and concepto is null
  and es_agregado = true
order by anio;
```

Comparar por `concepto` en 2025:

```sql
select concepto, valor
from 'datos/macroeconomico/financiero/bancarizacion_e_inclusion_financiera_evolucion_puntos_atencion/datos.parquet'
where area_geografica = 'Rural'
  and not es_agregado
  and concepto is not null
  and anio = 2025
order by valor desc;
```

Listar valores de `concepto`:

```sql
select distinct concepto
from 'datos/macroeconomico/financiero/bancarizacion_e_inclusion_financiera_evolucion_puntos_atencion/datos.parquet'
order by 1;
```

## Categorías

### `concepto`

- Sucursales, Agencias y otros
- Cajeros Automáticos
- TOTAL SISTEMA

## De dónde viene

Cuadro `c01060701` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01060701.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Autoridad de Supervisión del Sistema Financiero (ASFI).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
