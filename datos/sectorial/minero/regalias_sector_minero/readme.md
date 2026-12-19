# Regalías del sector minero

## Qué es

Datos anuales de 1980 a 2025, en miles de Dólares Americanos y Porcentaje. Las categorías del cuadro están en `medida`.

|  |  |
| --- | --- |
| Periodo | 1980–2025, anual |
| Unidad | En miles de Dólares Americanos y Porcentaje |
| Territorio más detallado | nacional |
| Filas | 92 |
| Tema | sectorial / minero / actividad minero |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `medida` | string | Encabezado de columna del cuadro: qué mide el valor. Los niveles se separan con ' > '. |
| `valor` | number | Valor publicado (en miles de Dólares Americanos y Porcentaje). Nulo si la fuente no da un número. |
| `dato_faltante` | string | Por qué no hay número (según el símbolo de la fuente). Nulo cuando hay valor. |
| `preliminar` | boolean | Verdadero si la fuente marca el dato como preliminar y puede revisarlo. |

- Cada fila es un valor del cuadro, identificado por: `anio`, `medida`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- La unidad es relativa (porcentaje, índice, tasa, precio o promedio): no sume los valores entre filas.

### Definiciones y notas generales

- n.d.: No disponible.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Regalía Minera»:

```sql
select anio, valor, preliminar
from 'datos/sectorial/minero/regalias_sector_minero/datos.parquet'
where medida = 'Regalía Minera'
order by anio;
```

Comparar por `medida` en 2025:

```sql
select medida, valor
from 'datos/sectorial/minero/regalias_sector_minero/datos.parquet'
where medida is not null
  and anio = 2025
order by valor desc;
```

## Categorías

### `medida`

- Regalía Minera
- Variación Porcentual a Período Anterior

## De dónde viene

Cuadro `c02080110` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c02080110.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Ministerio de Minería y Metalurgia (MMM).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
