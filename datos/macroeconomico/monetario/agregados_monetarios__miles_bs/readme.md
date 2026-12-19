# Agregados monetarios

## Qué es

Datos mensuales de 1990 a 2025, en miles de bolivianos. Las categorías del cuadro están en `medida`.

|  |  |
| --- | --- |
| Periodo | 1990–2025, mensual |
| Unidad | En miles de bolivianos |
| Territorio más detallado | nacional |
| Filas | 3743 |
| Tema | macroeconómico / monetario / base y variables monetarias |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `mes` | integer | Mes (1 = enero, 12 = diciembre). Nulo: la fila no es de un mes en particular. |
| `medida` | string | Encabezado de columna del cuadro: qué mide el valor. Los niveles se separan con ' > '. |
| `valor` | integer | Valor publicado (en miles de bolivianos). Nulo si la fuente no da un número. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |

- Cada fila es un valor del cuadro, identificado por: `anio`, `mes`, `medida`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Para sumar, filtre `es_agregado = false`.
- Una fila con `mes` nulo es el valor del año (total, promedio o cierre, según el cuadro).

### Definiciones y notas generales

- M1 = C + Dmn + Dufv
- M'1 = C + Dmn + Dme + Dmv + Dufv
- M2 = C + Dmn + Amn + Aufv
- M'2 = C + Dmn + Dme + Dmv + Dufv + Amn + Ame + Amv + Aufv
- M3 = C + Dmn + Dufv + Amn + Aufv +Pmn + Pufv + Omn + Oufv
- M'3 = C + Dmn + Dme + Dmv + Dufv + Amn + Ame + Amv + Aufv + Pmn + Pufv + Pme + Pmv + Omn + Ome + Omv + Oufv
- M'4 = C + Dmn + Dme + Dmv + Dufv + Amn + Ame + Amv + Aufv + Pmn + Pufv + Pme + Pmv + Omn + Ome + Omv + Oufv + TPmn + TPme + TPmv +TPufv

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «M1»:

```sql
select anio, mes, valor
from 'datos/macroeconomico/monetario/agregados_monetarios__miles_bs/datos.parquet'
where medida = 'M1'
  and es_agregado = false
  and mes is not null
order by anio, mes;
```

Comparar por `medida` en 2025, mes 12:

```sql
select medida, valor
from 'datos/macroeconomico/monetario/agregados_monetarios__miles_bs/datos.parquet'
where es_agregado = false
  and medida is not null
  and anio = 2025
  and mes = 12
order by valor desc;
```

## Categorías

### `medida`

- M1
- M´1
- M2
- M´2
- M3
- M´3
- M4
- M´4

## De dónde viene

Cuadro `c01040103` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01040103.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Banco Central de Bolivia (BCB).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
