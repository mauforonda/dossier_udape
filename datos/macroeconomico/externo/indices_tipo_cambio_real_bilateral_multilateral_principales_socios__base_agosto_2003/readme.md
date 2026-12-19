# Índices de tipo de cambio real bilateral y multilateral con los principales socios comerciales de Bolivia

## Qué es

Datos mensuales de 1991 a 2024, en base agosto 2003. Las categorías del cuadro están en `medida`.

|  |  |
| --- | --- |
| Periodo | 1991–2024, mensual |
| Unidad | Base agosto 2003 |
| Territorio más detallado | nacional |
| Filas | 11322 |
| Tema | macroeconómico / externo / tipo de cambio |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `mes` | integer | Mes (1 = enero, 12 = diciembre). Nulo: la fila no es de un mes en particular. |
| `medida` | string | Encabezado de columna del cuadro: qué mide el valor. Los niveles se separan con ' > '. |
| `valor` | number | Valor publicado (base agosto 2003). Nulo si la fuente no da un número. |
| `preliminar` | boolean | Verdadero si la fuente marca el dato como preliminar y puede revisarlo. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |
| `notas` | string | Identificadores de las notas al pie que se aplican a la fila, separados por comas. |

- Cada fila es un valor del cuadro, identificado por: `anio`, `mes`, `medida`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- La unidad es relativa (porcentaje, índice, tasa, precio o promedio): no sume los valores entre filas.
- Una fila con `mes` nulo es el valor del año (total, promedio o cierre, según el cuadro).

### Notas al pie

La columna `notas` indica las filas que llevan cada nota marcada; las demás valen para todo el cuadro.

- Las ponderaciones anuales son publicadas por el Banco Central de Bolivia en su Boletín Estadístico; los índices bilaterales sombreados corresponden a países que no se consideran para el cálculo del índice multilateral debido a que su participación en el comercio con Bolivia en el total fue menor a 0,50%.
- A partir de mayo 2005 se incorpora en el cálculo el tipo de cambio de Bolivia promedio ponderado por monto de operación del sistema financiero con sus clientes.
- (3) A partir de mayo de 2007 se calcula el índice de tipo de cambio bilateral con China.
- (4) El índice de tipo de cambio real bilateral con Panamá se modificó debido a la actualización de la inflación.
- (5) El índice de tipo de cambio real bilateral con la Zona del Euro se modificó a partir de enero 2006 debido a la revisión de la inflación.
- (6) A partir de mayo 2007, el valor del índice de tipo de cambio real general se modificó debido a que se revisaron los ponderadores de comercio exterior para el período 1999-2006.

### Definiciones y notas generales

- Nota: Los datos en negrilla para cada año representan el promedio de los índices mensuales.
- Donde:
- e = tipo de cambio nominal expresado en Bolivianos por unidad de la moneda del socio i pi = índice de precios del socio i p = índice de precios de Bolivia wi = ponderador del socio i, que puede cambiar anualmente según la participación del comercio del socio i en el comercio total de Bolivia; solo se consideran los países cuya participación en el comercio total de Bolivia es mayor 0%
- Io = índice con base en agosto de 2003
- Nota: Los datos en negrilla para cada año representan el promedio anual de los índices mensuales.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «ARGENTINA»:

```sql
select anio, mes, valor, preliminar
from 'datos/macroeconomico/externo/indices_tipo_cambio_real_bilateral_multilateral_principales_socios__base_agosto_2003/datos.parquet'
where medida = 'ARGENTINA'
  and es_agregado = false
  and mes is not null
order by anio, mes;
```

Comparar por `medida` en 2024, mes 12:

```sql
select medida, valor
from 'datos/macroeconomico/externo/indices_tipo_cambio_real_bilateral_multilateral_principales_socios__base_agosto_2003/datos.parquet'
where es_agregado = false
  and medida is not null
  and anio = 2024
  and mes = 12
order by valor desc;
```

## Categorías

### `medida`

- ARGENTINA
- BRASIL
- CANADÁ
- CHILE
- CHINA
- COLOMBIA
- COREA DEL SUR
- DINAMARCA
- ECUADOR
- EL SALVADOR
- EE.UU.
- JAPÓN
- MALASIA
- MÉXICO
- PANAMÁ
- PARAGUAY
- PERÚ
- REINO UNIDO
- SUECIA
- SUIZA
- URUGUAY
- VENEZUELA
- ZONA DEL EURO
- MULTILATERAL
- ANTILLAS HOLANDESAS
- AUSTRALIA
- EMIRATOS ÁRABES UNIDOS
- INDIA

## De dónde viene

Cuadro `c01020109` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01020109.htm). Actualizado en la fuente el 2025-08-25; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Banco Central de Bolivia (BCB).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
