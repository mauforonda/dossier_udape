# Inversiones en recursos evaporíticos

## Qué es

Datos anuales de 2010 a 2025, en Millones de Bolivianos. Las categorías del cuadro están en `medida`.

|  |  |
| --- | --- |
| Periodo | 2010–2025, anual |
| Unidad | En Millones de Bolivianos |
| Territorio más detallado | nacional |
| Filas | 64 |
| Tema | sectorial / recursos evaporíticos / recursos evaporíticos |
| Detalle que declara la fuente | (En miles de bolivianos) (2010-2025) |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `medida` | string | Encabezado de columna del cuadro: qué mide el valor. Los niveles se separan con ' > '. |
| `valor` | number | Valor publicado (en Millones de Bolivianos). Nulo si la fuente no da un número. |
| `dato_faltante` | string | Por qué no hay número (según el símbolo de la fuente). Nulo cuando hay valor. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |

- Cada fila es un valor del cuadro, identificado por: `anio`, `medida`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Para sumar, filtre `es_agregado = false`.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Total»:

```sql
select anio, valor
from 'datos/sectorial/recursos_evaporiticos/inversiones_recursos_evaporiticos/datos.parquet'
where medida = 'Total'
  and es_agregado = true
order by anio;
```

Comparar por `medida` en 2025:

```sql
select medida, valor
from 'datos/sectorial/recursos_evaporiticos/inversiones_recursos_evaporiticos/datos.parquet'
where es_agregado = true
  and medida is not null
  and anio = 2025
order by valor desc;
```

## Categorías

### `medida`

- EXPLORACIÓN
- INDUSTRIALIZACIÓN
- INVESTIGACIÓN
- Total

## De dónde viene

Cuadro `c02090103` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c02090103.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Yacimientos de Litio Bolivianos (YLB).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
