# Regalía de recursos evaporíticos

## Qué es

Datos anuales de 2017 a 2025, en Miles de Bolivianos y Porcentaje. Las categorías del cuadro están en `medida`.

|  |  |
| --- | --- |
| Periodo | 2017–2025, anual |
| Unidad | En Miles de Bolivianos y Porcentaje |
| Territorio más detallado | nacional |
| Filas | 18 |
| Tema | sectorial / recursos evaporíticos / recursos evaporíticos |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `medida` | string | Encabezado de columna del cuadro: qué mide el valor. Los niveles se separan con ' > '. |
| `valor` | number | Valor publicado (en Miles de Bolivianos y Porcentaje). Nulo si la fuente no da un número. |
| `dato_faltante` | string | Por qué no hay número (según el símbolo de la fuente). Nulo cuando hay valor. |

- Cada fila es un valor del cuadro, identificado por: `anio`, `medida`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- La unidad es relativa (porcentaje, índice, tasa, precio o promedio): no sume los valores entre filas.

### Definiciones y notas generales

- n.a.: No aplica.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Regalía de Recursos Evaporíticos»:

```sql
select anio, valor
from 'datos/sectorial/recursos_evaporiticos/regalia_recursos_evaporiticos/datos.parquet'
where medida = 'Regalía de Recursos Evaporíticos'
order by anio;
```

Comparar por `medida` en 2025:

```sql
select medida, valor
from 'datos/sectorial/recursos_evaporiticos/regalia_recursos_evaporiticos/datos.parquet'
where medida is not null
  and anio = 2025
order by valor desc;
```

## Categorías

### `medida`

- Regalía de Recursos Evaporíticos
- Variación Porcentual a Período Anterior

## De dónde viene

Cuadro `c02090102` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c02090102.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Yacimientos de Litio Bolivianos (YLB).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
