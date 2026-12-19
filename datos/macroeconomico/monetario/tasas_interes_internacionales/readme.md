# Tasas de interés internacionales

## Qué es

Datos mensuales de 1980 a 2025, en porcentaje. Las categorías del cuadro están en `concepto`, `medida`.

|  |  |
| --- | --- |
| Periodo | 1980–2025, mensual |
| Unidad | En porcentaje |
| Territorio más detallado | nacional |
| Filas | 2438 |
| Tema | macroeconómico / monetario / tasas de interés |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `mes` | integer | Mes (1 = enero, 12 = diciembre). Nulo: la fila no es de un mes en particular. |
| `concepto` | string | Categoría o concepto de la fila. |
| `medida` | string | Encabezado de columna del cuadro: qué mide el valor. Los niveles se separan con ' > '. |
| `valor` | number | Valor publicado (en porcentaje). Nulo si la fuente no da un número. |
| `dato_faltante` | string | Por qué no hay número (según el símbolo de la fuente). Nulo cuando hay valor. |

- Cada fila es un valor del cuadro, identificado por: `anio`, `mes`, `concepto`, `medida`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- La unidad es relativa (porcentaje, índice, tasa, precio o promedio): no sume los valores entre filas.
- Una fila con `mes` nulo es el valor del año (total, promedio o cierre, según el cuadro).

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «PRIME RATE»:

```sql
select anio, mes, valor
from 'datos/macroeconomico/monetario/tasas_interes_internacionales/datos.parquet'
where concepto is null
  and medida = 'PRIME RATE'
  and mes is not null
order by anio, mes;
```

Comparar por `concepto` en 2025:

```sql
select concepto, valor
from 'datos/macroeconomico/monetario/tasas_interes_internacionales/datos.parquet'
where medida = 'PRIME RATE'
  and concepto is not null
  and anio = 2025
  and mes is null
order by valor desc;
```

Listar valores de `concepto`:

```sql
select distinct concepto
from 'datos/macroeconomico/monetario/tasas_interes_internacionales/datos.parquet'
order by 1;
```

## Categorías

### `concepto`

- PROMEDIO

### `medida`

- LIBOR > 1 MES
- LIBOR > 3 MESES
- LIBOR > 6 MESES
- LIBOR > 12 MESES
- PRIME RATE
- SOFR (Secured Overnight Financing Rate) > 1 MES
- SOFR (Secured Overnight Financing Rate) > 3 MESES
- SOFR (Secured Overnight Financing Rate) > 6 MESES

## De dónde viene

Cuadro `c01040204` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01040204.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Banco Central de Bolivia (BCB).
- Fuente: Banco Central de Bolivia (BCB) y Federal Reserve Bank of New York.

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
