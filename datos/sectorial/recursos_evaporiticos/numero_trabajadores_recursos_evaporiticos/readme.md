# Número de trabajadores en recursos evaporíticos

## Qué es

Datos anuales de 2017 a 2025, en número (según el título). Las categorías del cuadro están en `medida`.

|  |  |
| --- | --- |
| Periodo | 2017–2025, anual |
| Unidad | Número (según el título) |
| Territorio más detallado | nacional |
| Filas | 36 |
| Tema | sectorial / recursos evaporíticos / recursos evaporíticos |
| Detalle que declara la fuente | (Por grupo ocupacional) (2017-2025) |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `medida` | string | Encabezado de columna del cuadro: qué mide el valor. Los niveles se separan con ' > '. |
| `valor` | integer | Valor publicado (número (según el título)). Nulo si la fuente no da un número. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |

- Cada fila es un valor del cuadro, identificado por: `anio`, `medida`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Para sumar, filtre `es_agregado = false`.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Total»:

```sql
select anio, valor
from 'datos/sectorial/recursos_evaporiticos/numero_trabajadores_recursos_evaporiticos/datos.parquet'
where medida = 'Total'
  and es_agregado = true
order by anio;
```

Comparar por `medida` en 2025:

```sql
select medida, valor
from 'datos/sectorial/recursos_evaporiticos/numero_trabajadores_recursos_evaporiticos/datos.parquet'
where es_agregado = true
  and medida is not null
  and anio = 2025
order by valor desc;
```

## Categorías

### `medida`

- DIRECTIVOS
- PROFESIONALES TÉCNICOS Y ADMINISTRATIVOS
- PERSONAL DE SERVICIO Y OBREROS
- Total

## De dónde viene

Cuadro `c02090104` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c02090104.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Yacimientos de Litio Bolivianos (YLB).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
