# Índices de tipo de cambio real bilateral y multilateral con los principales socios comerciales de Bolivia

## Qué es

Datos mensuales de 2004 a 2025, en base 2022. Las categorías del cuadro están en `medida`.

|  |  |
| --- | --- |
| Periodo | 2004–2025, mensual |
| Unidad | Base 2022 |
| Territorio más detallado | nacional |
| Filas | 6006 |
| Tema | macroeconómico / externo / tipo de cambio |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `mes` | integer | Mes (1 = enero, 12 = diciembre). Nulo: la fila no es de un mes en particular. |
| `medida` | string | Encabezado de columna del cuadro: qué mide el valor. Los niveles se separan con ' > '. |
| `valor` | number | Valor publicado (base 2022). Nulo si la fuente no da un número. |
| `preliminar` | boolean | Verdadero si la fuente marca el dato como preliminar y puede revisarlo. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |
| `notas` | string | Identificadores de las notas al pie que se aplican a la fila, separados por comas. |

- Cada fila es un valor del cuadro, identificado por: `anio`, `mes`, `medida`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- La unidad es relativa (porcentaje, índice, tasa, precio o promedio): no sume los valores entre filas.
- Una fila con `mes` nulo es el valor del año (total, promedio o cierre, según el cuadro).

### Notas al pie

La columna `notas` indica las filas que llevan cada nota marcada; las demás valen para todo el cuadro.

- Las ponderaciones anuales son publicadas por el Banco Central de Bolivia en su Boletín Estadístico; los índices bilaterales sombreados corresponden a países que no se consideran para el cálculo del índice multilateral debido a que su participación en el comercio con Bolivia en el total fue menor a 0,50%.
- A partir de mayo 2005 se incorpora en el cálculo de los índices, el tipo de cambio de Bolivia promedio ponderado por monto de operación del sistema financiero con sus clientes.
- A partir de mayo 2005 se incorpora en el cálculo el tipo de cambio de Bolivia promedio ponderado por monto de operación del sistema financiero con sus clientes.
- (3.1) Siguiendo procedimientos metodológicos que comúnmente se realizan en el primer trimestre del año, las cifras del índice de tipo de cambio efectivo y real se modifican por:
- (3.2) A partir de mayo de 2007 se calcula el índice de tipo de cambio bilateral con China.
- (4) A partir del Boletín N° 252 se considera el tipo de cambio de venta en el mercado paralelo desde diciembre de 2007 hasta diciembre de 2015, cuando se levantó el cepo cambiario de Argentina. A partir de este hecho se vuelve a considerar el tipo de cambio oficial para el cálculo.

### Definiciones y notas generales

- Nota: Los datos en negrilla para cada año representan el promedio de los índices mensuales.
- La revisión de los ponderadores de comercio exterior en función a la última información disponible del comercio de bienes, que también puede implicar la inclusión o eliminación de socios comerciales, o cambios en el cálculo del nivel de precios de los mismos.
- Donde:
- e = tipo de cambio nominal expresado en Bolivianos por unidad de la moneda del socio i pi = índice de precios del socio i p = índice de precios de Bolivia wi = ponderador del socio i, que puede cambiar anualmente según la participación del comercio del socio i en el comercio total de Bolivia; solo se consideran los países cuya participación en el comercio total de Bolivia es mayor 0%
- Io = índice con base en agosto de 2003
- Nota: Los datos en negrilla para cada año representan el promedio anual de los índices mensuales.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Argentina»:

```sql
select anio, mes, valor, preliminar
from 'datos/macroeconomico/externo/indices_tipo_cambio_real_bilateral_multilateral_principales_socios__base_2022/datos.parquet'
where medida = 'Argentina'
  and es_agregado = false
  and mes is not null
order by anio, mes;
```

Comparar por `medida` en 2025, mes 12:

```sql
select medida, valor
from 'datos/macroeconomico/externo/indices_tipo_cambio_real_bilateral_multilateral_principales_socios__base_2022/datos.parquet'
where es_agregado = false
  and medida is not null
  and anio = 2025
  and mes = 12
order by valor desc;
```

## Categorías

### `medida`

- Australia
- Argentina
- Brasil
- Canada
- Chile
- China
- Colombia
- Corea del Sur
- Ecuador
- Emiratos Árabes Unidos
- Estados Unidos
- India
- Japón
- México
- Paraguay
- Perú
- Reino Unido
- Suecia
- Suiza
- Zona del Euro
- Multilateral

## De dónde viene

Cuadro `c01020110` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01020110.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Banco Central de Bolivia (BCB).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
