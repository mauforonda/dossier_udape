# Variables monetarias

## Qué es

Datos anuales de 1980 a 2025, en porcentaje del PIB. Las categorías del cuadro están en `medida`.

|  |  |
| --- | --- |
| Periodo | 1980–2025, anual |
| Unidad | En porcentaje del PIB |
| Territorio más detallado | nacional |
| Filas | 552 |
| Tema | macroeconómico / monetario / base y variables monetarias |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `medida` | string | Encabezado de columna del cuadro: qué mide el valor. Los niveles se separan con ' > '. |
| `valor` | number | Valor publicado (en porcentaje del PIB). Nulo si la fuente no da un número. |
| `preliminar` | boolean | Verdadero si la fuente marca el dato como preliminar y puede revisarlo. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |

- Cada fila es un valor del cuadro, identificado por: `anio`, `medida`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- La unidad es relativa (porcentaje, índice, tasa, precio o promedio): no sume los valores entre filas.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «TOTAL A=F+G»:

```sql
select anio, valor, preliminar
from 'datos/macroeconomico/monetario/variables_monetarias__pct_pib/datos.parquet'
where medida = 'CUASIDINERO > TOTAL A=F+G'
  and es_agregado = true
order by anio;
```

Comparar por `medida` en 2025:

```sql
select medida, valor
from 'datos/macroeconomico/monetario/variables_monetarias__pct_pib/datos.parquet'
where es_agregado = true
  and medida is not null
  and anio = 2025
order by valor desc;
```

## Categorías

### `medida`

- EMISIÓN MONETARIA E
- BASE MONETARIA B=C+R
- BILL.Y MON. EN PODER DEL PÚBLICO C
- RESERV. BANCARIAS R=CB+DBAN
- CAJA BANCOS EN MN CB
- DEPÓSITOS DE BANCOS EN BCB DBAN
- DEPÓSITOS A LA VISTA D
- MEDIO CIRCULANTE M´1=C+D
- CUASIDINERO MN y CMV F
- CUASIDINERO M/E G
- CUASIDINERO > TOTAL A=F+G
- LIQUIDEZ > TOTAL M'3=M1+A

## De dónde viene

Cuadro `c01040106` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01040106.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Elaborado por UDAPE en base información del Instituto Nacional de Estadística (INE) y Banco Central de Bolivia (BCB).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
