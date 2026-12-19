# Número de adopciones con sentencia por tipo de adopción

## Qué es

Datos anuales de 2020 a 2025, en número (según el título). Las categorías del cuadro están en `medida`.

|  |  |
| --- | --- |
| Periodo | 2020–2025, anual |
| Unidad | Número (según el título) |
| Territorio más detallado | nacional |
| Filas | 18 |
| Tema | social / protección social / indicadores de protección social |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `medida` | string | Encabezado de columna del cuadro: qué mide el valor. Los niveles se separan con ' > '. |
| `valor` | integer | Valor publicado (número (según el título)). Nulo si la fuente no da un número. |
| `dato_faltante` | string | Por qué no hay número (según el símbolo de la fuente). Nulo cuando hay valor. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |

- Cada fila es un valor del cuadro, identificado por: `anio`, `medida`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Para sumar, filtre `es_agregado = false`.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Adopción Nacional»:

```sql
select anio, valor
from 'datos/social/proteccion_social/numero_adopciones_sentencia_tipo_adopcion/datos.parquet'
where medida = 'Adopción Nacional'
  and es_agregado = false
order by anio;
```

Comparar por `medida` en 2025:

```sql
select medida, valor
from 'datos/social/proteccion_social/numero_adopciones_sentencia_tipo_adopcion/datos.parquet'
where es_agregado = false
  and medida is not null
  and anio = 2025
order by valor desc;
```

## Categorías

### `medida`

- Adopción Nacional
- Adopción Internacional
- Total

## De dónde viene

Cuadro `c03070116` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03070116.htm). Actualizado en la fuente el 2026-10-01; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Ministerio de Justicia y Transparencia Institucional

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
