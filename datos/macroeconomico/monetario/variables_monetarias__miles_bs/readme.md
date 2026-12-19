# Variables monetarias

## Qué es

Datos mensuales de 1980 a 2025, en miles de bolivianos. Las categorías del cuadro están en `medida`.

|  |  |
| --- | --- |
| Periodo | 1980–2025, mensual |
| Unidad | En miles de bolivianos |
| Territorio más detallado | nacional |
| Filas | 7176 |
| Tema | macroeconómico / monetario / base y variables monetarias |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `mes` | integer | Mes (1 = enero, 12 = diciembre). Nulo: la fila no es de un mes en particular. |
| `medida` | string | Encabezado de columna del cuadro: qué mide el valor. Los niveles se separan con ' > '. |
| `valor` | number | Valor publicado (en miles de bolivianos). Nulo si la fuente no da un número. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |

- Cada fila es un valor del cuadro, identificado por: `anio`, `mes`, `medida`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Para sumar, filtre `es_agregado = false`.
- Una fila con `mes` nulo es el valor del año (total, promedio o cierre, según el cuadro).

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «TOTAL A=F+G»:

```sql
select anio, mes, valor
from 'datos/macroeconomico/monetario/variables_monetarias__miles_bs/datos.parquet'
where medida = 'CUASIDINERO > TOTAL A=F+G'
  and es_agregado = true
  and mes is not null
order by anio, mes;
```

Comparar por `medida` en 2025, mes 12:

```sql
select medida, valor
from 'datos/macroeconomico/monetario/variables_monetarias__miles_bs/datos.parquet'
where es_agregado = true
  and medida is not null
  and anio = 2025
  and mes = 12
order by valor desc;
```

## Categorías

### `medida`

- EMISIÓN MONETARIA E
- BASE MONETARIA B=C+R
- BILL.Y MON EN PODER DEL PÚBLICO C
- RESERVAS BANCARIAS R=CB+DB
- CAJA BANCOS EN MN CB
- DEPÓSITOS DE BANCOS EN BCB DB
- DEPÓSITOS A LA VISTA D
- MEDIO CIRCULANTE M´1=C+D
- CUASIDINERO MN CMV y UFV F
- CUASIDINERO ME G
- CUASIDINERO > TOTAL A=F+G
- LIQUIDEZ > TOTAL M´3=M´1+A

## De dónde viene

Cuadro `c01040102` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01040102.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Banco Central de Bolivia (BCB).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
