# Resumen de las exportaciones por países

## Qué es

Datos anuales de 1980 a 2025, en valores oficiales en millones de dólares. Las categorías del cuadro están en `pais`.

|  |  |
| --- | --- |
| Periodo | 1980–2025, anual (sin datos: 1985, 1986, 1987, 1988, 1989, 1995, 1996, 1997, 1998, 1999, 2005, 2006, 2007, 2008, 2009…) |
| Unidad | Valores oficiales en millones de dólares |
| Territorio más detallado | país |
| Filas | 751 |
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

- Cada fila es un valor del cuadro, identificado por: `anio`, `pais`, `pais_ruta`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Use `pais_ruta` para filtrar sin ambigüedad cuando `pais` se repite en distintos grupos.
- Para sumar, filtre `es_agregado = false`.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «TOTAL VALOR OFICIAL»:

```sql
select anio, valor, preliminar
from 'datos/macroeconomico/externo/resumen_exportaciones_paises/datos.parquet'
where pais_ruta = 'TOTAL VALOR OFICIAL'
  and es_agregado = true
order by anio;
```

Comparar por `pais_ruta` en 2025:

```sql
select pais_ruta, valor
from 'datos/macroeconomico/externo/resumen_exportaciones_paises/datos.parquet'
where not es_agregado
  and pais_ruta is not null
  and anio = 2025
order by valor desc;
```

Listar valores de `pais_ruta`:

```sql
select distinct pais_ruta, nivel
from 'datos/macroeconomico/externo/resumen_exportaciones_paises/datos.parquet'
order by 1;
```

## Categorías

### `pais` y su jerarquía (`pais_ruta`)

29 categorías.

- TOTAL VALOR OFICIAL
  - SUB-TOTAL
    - Alemania
    - Argentina
    - Australia
    - Bélgica
    - Brasil
    - Canadá
    - Chile
    - China
    - Colombia
    - Corea del Sur
    - Ecuador
    - Estados Unidos
    - España
    - Francia
    - Italia
    - Japón
    - México
    - Países Bajos
    - Paraguay
    - Perú
    - Reino Unido
    - Suiza
    - Uruguay
    - Venezuela
    - Resto de Países
  - REEXPORTACIONES
  - EFECTOS PERSONALES

## De dónde viene

Cuadro `c01020203` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01020203.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Instituto Nacional de Estadística (INE).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
