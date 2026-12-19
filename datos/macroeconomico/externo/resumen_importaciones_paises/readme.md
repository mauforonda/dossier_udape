# Resumen de las importaciones por países

## Qué es

Datos anuales de 1980 a 2025, en valores oficiales en millones de dólares. Las categorías del cuadro están en `pais`.

|  |  |
| --- | --- |
| Periodo | 1980–2025, anual |
| Unidad | Valores oficiales en millones de dólares |
| Territorio más detallado | país |
| Filas | 1242 |
| Tema | macroeconómico / externo / balanza comercial |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `pais` | string | Pais de la fila. |
| `pais_ruta` | string | Ruta completa de `pais` con los grupos que la contienen, separados por ' > '. Identifica la categoría sin ambigüedad cuando el nombre se repite. |
| `nivel` | integer | Nivel de profundidad en la jerarquía (1 = más general). |
| `valor` | number | Valor publicado (valores oficiales en millones de dólares). Nulo si la fuente no da un número. |
| `preliminar` | boolean | Verdadero si la fuente marca el dato como preliminar y puede revisarlo. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |
| `notas` | string | Identificadores de las notas al pie que se aplican a la fila, separados por comas. |

- Cada fila es un valor del cuadro, identificado por: `anio`, `pais`, `pais_ruta`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Use `pais_ruta` para filtrar sin ambigüedad cuando `pais` se repite en distintos grupos.
- Para sumar, filtre `es_agregado = false`.

### Notas al pie

La columna `notas` indica las filas que llevan cada nota marcada; las demás valen para todo el cuadro.

- (*) Incluye Efectos Personales.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «SUB-TOTAL»:

```sql
select anio, valor, preliminar
from 'datos/macroeconomico/externo/resumen_importaciones_paises/datos.parquet'
where pais_ruta = 'SUB-TOTAL'
  and es_agregado = true
order by anio;
```

Comparar por `pais_ruta` en 2025:

```sql
select pais_ruta, valor
from 'datos/macroeconomico/externo/resumen_importaciones_paises/datos.parquet'
where not es_agregado
  and pais_ruta is not null
  and anio = 2025
order by valor desc;
```

Listar valores de `pais_ruta`:

```sql
select distinct pais_ruta, nivel
from 'datos/macroeconomico/externo/resumen_importaciones_paises/datos.parquet'
order by 1;
```

## Categorías

### `pais` y su jerarquía (`pais_ruta`)

27 categorías.

- SUB-TOTAL
  - Alemania
  - Argentina
  - Brasil
  - Bélgica
  - Canadá
  - China
  - Colombia
  - Corea (Sur), República de
  - Chile
  - Ecuador
  - España
  - Estados Unidos
  - Francia
  - Países Bajos (Holanda)
  - Italia
  - Japón
  - México
  - Paraguay
  - Perú
  - Reino Unido
  - Suecia
  - Uruguay
  - Venezuela
  - Resto de los países
- EFECTOS PERSONALES
- Total

## De dónde viene

Cuadro `c01020204` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01020204.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Instituto Nacional de Estadística (INE).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
