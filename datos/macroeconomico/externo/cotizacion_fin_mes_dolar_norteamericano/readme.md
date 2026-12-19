# Cotización a fin de mes del dólar norteamericano

## Qué es

Datos mensuales de 1957 a 2025, en bolivianos por dólar. Las categorías del cuadro están en `medida`.

|  |  |
| --- | --- |
| Periodo | 1957–2025, mensual |
| Unidad | Bolivianos por dólar |
| Territorio más detallado | nacional |
| Filas | 1590 |
| Tema | macroeconómico / externo / tipo de cambio |

Todos los valores están bajo el encabezado «FIN DE MES».

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `mes` | integer | Mes (1 = enero, 12 = diciembre). Nulo: la fila no es de un mes en particular. |
| `medida` | string | Encabezado de columna del cuadro: qué mide el valor. Los niveles se separan con ' > '. |
| `valor` | number | Valor publicado (bolivianos por dólar). Nulo si la fuente no da un número. |

- Cada fila es un valor del cuadro, identificado por: `anio`, `mes`, `medida`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- La unidad es relativa (porcentaje, índice, tasa, precio o promedio): no sume los valores entre filas.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «COMPRA»:

```sql
select anio, mes, valor
from 'datos/macroeconomico/externo/cotizacion_fin_mes_dolar_norteamericano/datos.parquet'
where medida = 'COMPRA'
  and mes is not null
order by anio, mes;
```

Comparar por `medida` en 2025, mes 12:

```sql
select medida, valor
from 'datos/macroeconomico/externo/cotizacion_fin_mes_dolar_norteamericano/datos.parquet'
where medida is not null
  and anio = 2025
  and mes = 12
order by valor desc;
```

## Categorías

### `medida`

- COMPRA
- VENTA

## De dónde viene

Cuadro `c01020102` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01020102.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Banco Central de Bolivia (BCB).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
