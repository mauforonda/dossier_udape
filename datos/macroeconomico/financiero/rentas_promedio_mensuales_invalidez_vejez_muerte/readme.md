# Rentas promedio mensuales - invalidez, vejez y muerte

## Qué es

Datos mensuales de 1997 a 2025, en bolivianos. Las categorías del cuadro están en `medida`.

|  |  |
| --- | --- |
| Periodo | 1997–2025, mensual |
| Unidad | En bolivianos |
| Territorio más detallado | nacional |
| Filas | 2088 |
| Tema | macroeconómico / financiero / pensiones - sistema de reparto |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `mes` | integer | Mes (1 = enero, 12 = diciembre). Nulo: la fila no es de un mes en particular. |
| `medida` | string | Encabezado de columna del cuadro: qué mide el valor. Los niveles se separan con ' > '. |
| `valor` | number | Valor publicado (en bolivianos). Nulo si la fuente no da un número. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |

- Cada fila es un valor del cuadro, identificado por: `anio`, `mes`, `medida`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Para sumar, filtre `es_agregado = false`.

### Notas al pie

Valen para todo el cuadro o para sus columnas.

- Rentistas financiados por el Seguro Social Obligatorio.
- Rentistas financiados por el Seguro Social Obligatorio y desde 2001 además con Tesoro General de la Nación por el Inv. Proporcional.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «TOTAL IVM»:

```sql
select anio, mes, valor
from 'datos/macroeconomico/financiero/rentas_promedio_mensuales_invalidez_vejez_muerte/datos.parquet'
where medida = 'TOTAL IVM'
  and es_agregado = true
  and mes is not null
order by anio, mes;
```

Comparar por `medida` en 2025, mes 12:

```sql
select medida, valor
from 'datos/macroeconomico/financiero/rentas_promedio_mensuales_invalidez_vejez_muerte/datos.parquet'
where es_agregado = true
  and medida is not null
  and anio = 2025
  and mes = 12
order by valor desc;
```

## Categorías

### `medida`

- VEJEZ
- VIUDEZ
- ORFANDAD
- INVALIDEZ
- PADRES Y HERMANOS
- TOTAL IVM

## De dónde viene

Cuadro `c01061005` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01061005.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Dirección General de Pensiones.
- Fuente: Servicio Nacional del Sistema de Reparto (SENASIR). Datos anteriores a 2002 con fuente en la Dirección General de Pensiones.
- Fuente: Servicio Nacional del Sistema de Reparto (SENASIR).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
