# Cotización mensual oficial y paralela del dólar norteamericano

## Qué es

Datos mensuales de 1957 a 2025, en bolivianos por dólar; en porcentaje. Las categorías del cuadro están en `medida`.

|  |  |
| --- | --- |
| Periodo | 1957–2025, mensual |
| Unidad | Bolivianos por dólar; En porcentaje |
| Territorio más detallado | nacional |
| Filas | 3610 |
| Tema | macroeconómico / externo / tipo de cambio |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `mes` | integer | Mes (1 = enero, 12 = diciembre). Nulo: la fila no es de un mes en particular. |
| `medida` | string | Encabezado de columna del cuadro: qué mide el valor. Los niveles se separan con ' > '. |
| `unidad` | string | Unidad del valor de la fila. |
| `valor` | number | Valor publicado. Nulo si la fuente no da un número. |
| `dato_faltante` | string | Por qué no hay número (según el símbolo de la fuente). Nulo cuando hay valor. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |
| `notas` | string | Identificadores de las notas al pie que se aplican a la fila, separados por comas. |

- Cada fila es un valor del cuadro, identificado por: `anio`, `mes`, `medida`, `unidad`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- La unidad es relativa (porcentaje, índice, tasa, precio o promedio): no sume los valores entre filas.
- El cuadro mezcla unidades: filtre por `unidad` antes de comparar o sumar.
- Una fila con `mes` nulo es el valor del año (total, promedio o cierre, según el cuadro).

### Notas al pie

La columna `notas` indica las filas que llevan cada nota marcada; las demás valen para todo el cuadro.

- (1.1) Decreto Supremo No. 06161 del 13 de julio de 1962, por el cual se cambiaba la denominación monetaria de boliviano a peso boliviano
- Con la Ley N°901 de noviembre de 1986 se sustituyó el "Peso Boliviano" por el "Boliviano" (1 Bs. = 1.000.000 de Pesos Bolivianos).
- (2) El artículo 1 establece la creación del Boliviano (Bs) cuya circulación en calidad de curso legal y forzoso fue a partir del 1ro de enero de 1987.

### Definiciones y notas generales

- Nota: Los datos en negrilla para cada año representan el promedio anual de las cotizaciones de compra y venta, según la columna.
- Para las depreciaciones, los datos en negrilla corresponden a la variación del promedio del tipo de cambio de venta anual.
- (1 $Bs. = 1.000 Bolivianos).

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «VENTA»:

```sql
select anio, mes, valor
from 'datos/macroeconomico/externo/cotizacion_mensual_oficial_paralela_dolar_norteamericano/datos.parquet'
where medida = 'MERCADO OFICIAL > VENTA'
  and unidad = 'Bolivianos por dólar'
  and es_agregado = false
  and mes is not null
order by anio, mes;
```

Comparar por `medida` en 2025, mes 12:

```sql
select medida, valor
from 'datos/macroeconomico/externo/cotizacion_mensual_oficial_paralela_dolar_norteamericano/datos.parquet'
where unidad = 'Bolivianos por dólar'
  and es_agregado = false
  and medida is not null
  and anio = 2025
  and mes = 12
order by valor desc;
```

## Categorías

### `medida`

- MERCADO OFICIAL > COMPRA
- MERCADO OFICIAL > VENTA
- VARIACIÓN MENSUAL DEL TC OFICIAL VENTA
- MERCADO PARALELO > VENTA
- MERCADO PARALELO > COMPRA

### `unidad`

- Bolivianos por dólar
- En porcentaje

## De dónde viene

Cuadro `c01020101` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01020101.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: UDAPE, elaborado con base en información del Banco Central de Bolivia (BCB).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
