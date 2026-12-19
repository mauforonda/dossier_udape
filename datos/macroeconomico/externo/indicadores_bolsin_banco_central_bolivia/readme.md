# Indicadores del bolsín del banco central de Bolivia

## Qué es

Datos mensuales de 1990 a 2025. Las categorías del cuadro están en `medida`.

|  |  |
| --- | --- |
| Periodo | 1990–2025, mensual |
| Unidad | No declarada por la fuente; vea el título |
| Territorio más detallado | nacional |
| Filas | 5092 |
| Tema | macroeconómico / externo / balanza cambiaria e indicadores bolsín b.c.b. |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `mes` | integer | Mes (1 = enero, 12 = diciembre). Nulo: la fila no es de un mes en particular. |
| `medida` | string | Encabezado de columna del cuadro: qué mide el valor. Los niveles se separan con ' > '. |
| `valor` | number | Valor publicado. Nulo si la fuente no da un número. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |
| `notas` | string | Identificadores de las notas al pie que se aplican a la fila, separados por comas. |

- Cada fila es un valor del cuadro, identificado por: `anio`, `mes`, `medida`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Para sumar, filtre `es_agregado = false`.
- Una fila con `mes` nulo es el valor del año (total, promedio o cierre, según el cuadro).

### Notas al pie

La columna `notas` indica las filas que llevan cada nota marcada; las demás valen para todo el cuadro.

- (1.1) Promedio calculado con tipos de cambio del día de operación del Bolsín.
- (1.2) Promedio calculado con tipos de cambio del día de operación del Bolsín. Continúa……
- (2) El precio oficial de compra se fija de acuerdo alas R.S. 042/89 y 051/89 y D.S. 22139 de 21/02/89 (Art. 5to).
- El BCB dejó de publicar el número de sesiones y participantes a partir de 2002.

### Definiciones y notas generales

- Nota: Los datos en negrillas corresponden al promedio anual paralos precios y al acumulado anual paralas demás variables.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «BASE»:

```sql
select anio, mes, valor
from 'datos/macroeconomico/externo/indicadores_bolsin_banco_central_bolivia/datos.parquet'
where medida = 'PRECIOS (En bolivianos por dólar) > PRECIO > BASE'
  and es_agregado = false
  and mes is not null
order by anio, mes;
```

Comparar por `medida` en 2025, mes 12:

```sql
select medida, valor
from 'datos/macroeconomico/externo/indicadores_bolsin_banco_central_bolivia/datos.parquet'
where es_agregado = false
  and medida is not null
  and anio = 2025
  and mes = 12
order by valor desc;
```

## Categorías

### `medida`

- No. DE SESIONES
- PRECIOS (En bolivianos por dólar) > PRECIO > BASE
- PRECIOS (En bolivianos por dólar) > PRECIO > MAX.
- PRECIOS (En bolivianos por dólar) > PRECIO > MIN.
- PRECIOS (En bolivianos por dólar) > PROMEDIO PONDERADO > VENTA
- PRECIOS (En bolivianos por dólar) > PROMEDIO PONDERADO > COMPRA
- OFERTA DEL PERIODO > (En Miles de Dólares)
- DEMANDA DEL PERIODO > (En Miles de Dólares)
- DEMANDA NO ADJUDICADA > (En Miles de Dólares)
- DEMANDA EFECTIVA > (En Miles de Dólares)
- VENTA EFECTIVA > (En Miles de Dólares)
- PARTICIPANTES
- PARTICIPANTES > RECHAZADOS
- PARTICIPANTES > ADJUDICADOS
- OFERTA DEL PERIODO > (En millones de dólares)
- DEMANDA DEL PERIODO > (En millones de dólares)
- DEMANDA NO ADJUDICADA > (En millones de dólares)
- DEMANDA EFECTIVA > (En millones de dólares)
- VENTA EFECTIVA > (En millones de dólares)

## De dónde viene

Cuadro `c01020303` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01020303.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Banco Central de Bolivia (BCB). Continúa……
- Fuente: Banco Central de Bolivia (BCB).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
