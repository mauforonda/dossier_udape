# Exportaciones según la clasificación industrial internacional uniforme (CIIU rev. 3)

## Qué es

Datos anuales de 2000 a 2025, en millones de dólares. Las categorías del cuadro están en `concepto`.

|  |  |
| --- | --- |
| Periodo | 2000–2025, anual |
| Unidad | En millones de dólares |
| Territorio más detallado | nacional |
| Filas | 1742 |
| Tema | macroeconómico / externo / balanza comercial |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `concepto` | string | Categoría o concepto de la fila. |
| `concepto_ruta` | string | Ruta completa de `concepto` con los grupos que la contienen, separados por ' > '. Identifica la categoría sin ambigüedad cuando el nombre se repite. |
| `nivel` | integer | Nivel de profundidad en la jerarquía (1 = más general). |
| `valor` | number | Valor publicado (en millones de dólares). Nulo si la fuente no da un número. |
| `preliminar` | boolean | Verdadero si la fuente marca el dato como preliminar y puede revisarlo. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |
| `notas` | string | Identificadores de las notas al pie que se aplican a la fila, separados por comas. |

- Cada fila es un valor del cuadro, identificado por: `anio`, `concepto`, `concepto_ruta`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Use `concepto_ruta` para filtrar sin ambigüedad cuando `concepto` se repite en distintos grupos.
- Para sumar, filtre `es_agregado = false`.

### Notas al pie

La columna `notas` indica las filas que llevan cada nota marcada; las demás valen para todo el cuadro.

- (1) Incluye reexportaciones y efectos personales.
- (2) Corresponde a productos de origen extranjero.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Total»:

```sql
select anio, valor, preliminar
from 'datos/macroeconomico/externo/exportaciones_clasificacion_industrial_internacional_uniforme_ciiu_rev/datos.parquet'
where concepto_ruta = 'Total'
  and es_agregado = true
order by anio;
```

Comparar por `concepto_ruta` en 2025:

```sql
select concepto_ruta, valor
from 'datos/macroeconomico/externo/exportaciones_clasificacion_industrial_internacional_uniforme_ciiu_rev/datos.parquet'
where not es_agregado
  and concepto_ruta is not null
  and anio = 2025
order by valor desc;
```

Listar valores de `concepto_ruta`:

```sql
select distinct concepto_ruta, nivel
from 'datos/macroeconomico/externo/exportaciones_clasificacion_industrial_internacional_uniforme_ciiu_rev/datos.parquet'
order by 1;
```

## Categorías

### `concepto` y su jerarquía (`concepto_ruta`)

131 categorías. Se muestran 67 de 131; consulte los datos para ver el resto.

- 011
- 012
- 013
- 020
- 050
- 103
- 111
- 131
- 132
- 141
- 142
- 151
- 152
- 153
- 154
- 155
- 160
- 171
- 172
- 173
- 181
- 182
- 191
- 192
- 201
- 202
- 210
- 221
- 222
- 232
- 241
- 242
- 243
- 251
- 252
- 261
- 269
- 271
- 272
- 281
- 289
- 291
- 292
- 293
- 300
- 311
- 312
- 313
- 314
- 315
- 319
- 322
- 323
- 331
- 332
- 333
- 342
- 343
- 351
- 361
- 371
- 372
- 369
- 401
- EFECTOS PERSONALES
- REEXPORTACIÓN
- Total

## De dónde viene

Cuadro `c01020207` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01020207.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Instituto Nacional de Estadística (INE).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
