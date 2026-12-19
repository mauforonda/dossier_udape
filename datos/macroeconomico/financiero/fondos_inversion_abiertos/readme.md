# Fondos de inversión abiertos

## Qué es

Datos mensuales de 2000 a 2025, en número de SAFI, de participantes y monto de cartera. Las categorías del cuadro están en `medida`.

|  |  |
| --- | --- |
| Periodo | 2000–2025, mensual |
| Unidad | En número de SAFI, de participantes y monto de cartera |
| Territorio más detallado | nacional |
| Filas | 2795 |
| Tema | macroeconómico / financiero / valores |
| Detalle que declara la fuente | (En número de SAFI's, de participantes y monto de cartera) (2000 - 2025) |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `seccion` | string | Sección de la hoja a la que pertenece la fila. Filtre por una sección en cada consulta. |
| `anio` | integer | Año (gestión). |
| `mes` | integer | Mes (1 = enero, 12 = diciembre). Nulo: la fila no es de un mes en particular. |
| `medida` | string | Encabezado de columna del cuadro: qué mide el valor. Los niveles se separan con ' > '. |
| `valor` | number | Valor publicado (en número de SAFI, de participantes y monto de cartera). Nulo si la fuente no da un número. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |
| `notas` | string | Identificadores de las notas al pie que se aplican a la fila, separados por comas. |

- Cada fila es un valor del cuadro, identificado por: `seccion`, `anio`, `mes`, `medida`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Para sumar, filtre `es_agregado = false`.

### Notas al pie

La columna `notas` indica las filas que llevan cada nota marcada; las demás valen para todo el cuadro.

- El monto ha sido expresado en dólares, utilizando el tipo de cambio de compra (Bs 6.86) del último día del mes (para las SAFI en bolivianos) o en su caso el valor de la UFV para las SAFI en UFV.
- (2) Los montos de cartera difieren de los boletines de la BBV, debido a que se utiliza tipo de cambio de compra en lugar de venta. De manera, similar al criterio utilizado para el Sistema Bancario y No Bancario.

### Definiciones y notas generales

- SAFI: Sociedades Administradoras de Fondos de Inversión

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Monto Cartera En $us» (FONDOS DE INVERSIÓN ABIERTOS):

```sql
select anio, mes, valor
from 'datos/macroeconomico/financiero/fondos_inversion_abiertos/datos.parquet'
where seccion = 'FONDOS DE INVERSIÓN ABIERTOS'
  and medida = 'FONDOS DE INVERSIÓN ABIERTOS > Monto Cartera En $us'
  and es_agregado = true
  and mes is not null
order by anio, mes;
```

Comparar por `medida` en 2020, mes 12:

```sql
select medida, valor
from 'datos/macroeconomico/financiero/fondos_inversion_abiertos/datos.parquet'
where seccion = 'FONDOS DE INVERSIÓN ABIERTOS'
  and es_agregado = true
  and medida is not null
  and anio = 2020
  and mes = 12
order by valor desc;
```

## Categorías

### `seccion`

- FONDOS DE INVERSIÓN ABIERTOS
- FONDOS DE INVERSIÓN ABIERTOS FONDOS DE INVERSIÓN ABIERTOS

### `medida`

- FONDOS DE INVERSIÓN ABIERTOS > En dólares > No de Fondos
- FONDOS DE INVERSIÓN ABIERTOS > En dólares > Monto Cartera En $us
- FONDOS DE INVERSIÓN ABIERTOS > En dólares > Participantes
- FONDOS DE INVERSIÓN ABIERTOS > Monto Cartera En $us
- FONDOS DE INVERSIÓN ABIERTOS > Participantes
- FONDOS DE INVERSIÓN ABIERTOS > En bolivianos > No de Fondos
- FONDOS DE INVERSIÓN ABIERTOS > En bolivianos > Monto Cartera En $us
- FONDOS DE INVERSIÓN ABIERTOS > En bolivianos > Participantes
- FONDOS DE INVERSIÓN ABIERTOS > En UFV > No de Fondos
- FONDOS DE INVERSIÓN ABIERTOS > En UFV > Monto Cartera En $us
- FONDOS DE INVERSIÓN ABIERTOS > En UFV > Participantes
- En dólares > No de Fondos
- En dólares > Monto Cartera
- En dólares > Participantes
- En bolivianos > No de Fondos
- En bolivianos > Monto Cartera
- En bolivianos > Participantes
- En UFV > No de Fondos
- En UFV > Monto Cartera
- En UFV > Participantes

## De dónde viene

Cuadro `c01060804` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01060804.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Bolsa Boliviana de Valores (BBV).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
