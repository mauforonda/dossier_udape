# Valor mensual de las rentas invalidez, vejez y muerte

## Qué es

Datos mensuales de 1997 a 2025, en miles de bolivianos. Las categorías del cuadro están en `concepto`, `medida`.

|  |  |
| --- | --- |
| Periodo | 1997–2025, mensual |
| Unidad | En miles de bolivianos |
| Territorio más detallado | nacional |
| Filas | 2088 |
| Tema | macroeconómico / financiero / pensiones - sistema de reparto |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `mes` | integer | Mes (1 = enero, 12 = diciembre). Nulo: la fila no es de un mes en particular. |
| `concepto` | string | Categoría o concepto de la fila. |
| `medida` | string | Encabezado de columna del cuadro: qué mide el valor. Los niveles se separan con ' > '. |
| `valor` | number | Valor publicado (en miles de bolivianos). Nulo si la fuente no da un número. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |

- Cada fila es un valor del cuadro, identificado por: `anio`, `mes`, `concepto`, `medida`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Para sumar, filtre `es_agregado = false`.

### Notas al pie

Valen para todo el cuadro o para sus columnas.

- Rentistas financiados con recursos del Tesoro General de la Nación.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Total» (TOTAL IVM):

```sql
select anio, mes, valor
from 'datos/macroeconomico/financiero/valor_mensual_rentas_invalidez_vejez_muerte/datos.parquet'
where concepto = 'Total'
  and medida = 'TOTAL IVM'
  and es_agregado = true
  and mes is not null
order by anio, mes;
```

Listar valores de `concepto`:

```sql
select distinct concepto
from 'datos/macroeconomico/financiero/valor_mensual_rentas_invalidez_vejez_muerte/datos.parquet'
order by 1;
```

## Categorías

### `concepto`

- Total
- Marzo
- Abril
- Mayo
- Junio
- Julio
- Agosto
- Septiembre
- Octubre
- Noviembre
- Diciembre

### `medida`

- VEJEZ
- VIUDEZ
- ORFANDAD
- INVALIDEZ
- PADRES Y HERMANOS
- TOTAL IVM

## De dónde viene

Cuadro `c01061003` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01061003.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Servicio Nacional del Sistema de Reparto (SENASIR).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
