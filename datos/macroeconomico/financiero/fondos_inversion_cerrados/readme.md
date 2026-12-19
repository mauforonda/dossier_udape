# Fondos de inversión cerrados

## Qué es

Datos mensuales de 2006 a 2025, en número de SAFI, de participantes y monto de cartera. Las categorías del cuadro están en `concepto`, `medida`.

|  |  |
| --- | --- |
| Periodo | 2006–2025, mensual (sin datos: 2019) |
| Unidad | En número de SAFI, de participantes y monto de cartera |
| Territorio más detallado | nacional |
| Filas | 1711 |
| Tema | macroeconómico / financiero / valores |
| Detalle que declara la fuente | (En número de SAFI's, de participantes y monto de cartera) (2006 - 2025) |

Todos los valores están bajo el encabezado «FONDOS DE INVERSIÓN CERRADOS».

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `mes` | integer | Mes (1 = enero, 12 = diciembre). Nulo: la fila no es de un mes en particular. |
| `concepto` | string | Categoría o concepto de la fila. |
| `medida` | string | Encabezado de columna del cuadro: qué mide el valor. Los niveles se separan con ' > '. |
| `valor` | number | Valor publicado (en número de SAFI, de participantes y monto de cartera). Nulo si la fuente no da un número. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |
| `notas` | string | Identificadores de las notas al pie que se aplican a la fila, separados por comas. |

- Cada fila es un valor del cuadro, identificado por: `anio`, `mes`, `concepto`, `medida`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Para sumar, filtre `es_agregado = false`.
- Una fila con `mes` nulo es el valor del año (total, promedio o cierre, según el cuadro).

### Notas al pie

La columna `notas` indica las filas que llevan cada nota marcada; las demás valen para todo el cuadro.

- El primer fondo de inversión cerrado empezó a operar en 10.2006, a cargo de Fortaleza Safi S.A.
- El monto ha sido expresado en dólares, utilizando el tipo de cambio de compra del último día del mes (para las SAFI en bolivianos).
- (3) Los montos de cartera difieren de los boletines de la BBV, debido a que se utiliza tipo de cambio de compra en lugar de venta. De manera, similar al criterio utilizado para el Sistema Bancario y No Bancario.

### Definiciones y notas generales

- SAFI: Sociedades Administradoras de Fondos de Inversión

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «No de SAFI»:

```sql
select anio, mes, valor
from 'datos/macroeconomico/financiero/fondos_inversion_cerrados/datos.parquet'
where concepto is null
  and medida = 'En bolivianos > No de SAFI'
  and es_agregado = false
  and mes is not null
order by anio, mes;
```

Comparar por `concepto` en 2018, mes 12:

```sql
select concepto, valor
from 'datos/macroeconomico/financiero/fondos_inversion_cerrados/datos.parquet'
where medida = 'En bolivianos > No de SAFI'
  and not es_agregado
  and concepto is not null
  and anio = 2018
  and mes = 12
order by valor desc;
```

Listar valores de `concepto`:

```sql
select distinct concepto
from 'datos/macroeconomico/financiero/fondos_inversion_cerrados/datos.parquet'
order by 1;
```

## Categorías

### `concepto`

- Total
- 2019

### `medida`

- En bolivianos > No de SAFI
- En bolivianos > Monto Cartera En $us
- En bolivianos > Participantes
- Monto Cartera En $us
- Participantes
- En dólares > No de SAFI
- En dólares > Monto Cartera En $us
- En dólares > Participantes
- En dólares > Monto Cartera
- En bolivianos > Monto Cartera
- En UFV > No de SAFI
- En UFV > Monto Cartera
- En UFV > Participantes

## De dónde viene

Cuadro `c01060805` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01060805.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Bolsa Boliviana de Valores (BBV).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
