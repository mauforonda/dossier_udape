# Exportación de recursos evaporíticos

## Qué es

Datos mensuales de 2017 a 2025, en Millones de Dólares. Las categorías del cuadro están en `medida`.

|  |  |
| --- | --- |
| Periodo | 2017–2025, mensual |
| Unidad | En Millones de Dólares |
| Territorio más detallado | nacional |
| Filas | 585 |
| Tema | macroeconómico / externo / balanza comercial |
| Detalle que declara la fuente | (En millones de bolivianos) (2017 - 2025) |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `mes` | integer | Mes (1 = enero, 12 = diciembre). Nulo: la fila no es de un mes en particular. |
| `medida` | string | Encabezado de columna del cuadro: qué mide el valor. Los niveles se separan con ' > '. |
| `valor` | number | Valor publicado (en Millones de Dólares). Nulo si la fuente no da un número. |
| `dato_faltante` | string | Por qué no hay número (según el símbolo de la fuente). Nulo cuando hay valor. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |

- Cada fila es un valor del cuadro, identificado por: `anio`, `mes`, `medida`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Para sumar, filtre `es_agregado = false`.
- Una fila con `mes` nulo es el valor del año (total, promedio o cierre, según el cuadro).

### Definiciones y notas generales

- Nota: Las diferencias entre los tipos de Cloruro de Potasio se basan en los niveles de concentración de los componentes del producto o sus propiedades físicoquímicas.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Total»:

```sql
select anio, mes, valor
from 'datos/macroeconomico/externo/exportacion_recursos_evaporiticos__millones_bs/datos.parquet'
where medida = 'Total'
  and es_agregado = true
  and mes is not null
order by anio, mes;
```

Comparar por `medida` en 2025, mes 12:

```sql
select medida, valor
from 'datos/macroeconomico/externo/exportacion_recursos_evaporiticos__millones_bs/datos.parquet'
where es_agregado = true
  and medida is not null
  and anio = 2025
  and mes = 12
order by valor desc;
```

## Categorías

### `medida`

- CARBONATO DE LITIO GRADO TÉCNICO
- CLORURO DE POTASIO
- CLORURO DE MAGNESIO
- SALMUERA – AGUAS SALINAS
- Total

## De dónde viene

Cuadro `c01020217` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01020217.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Yacimientos de Litio Bolivianos (YLB).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
