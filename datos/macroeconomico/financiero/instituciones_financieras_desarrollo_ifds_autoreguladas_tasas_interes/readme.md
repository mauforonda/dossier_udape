# Instituciones financieras de desarrollo (ifds) autoreguladas - tasas de interés anuales activas

## Qué es

Datos mensuales de 2005 a 2013, en porcentaje. Las categorías del cuadro están en `medida`.

|  |  |
| --- | --- |
| Periodo | 2005–2013, mensual |
| Unidad | En porcentaje |
| Territorio más detallado | nacional |
| Filas | 823 |
| Tema | macroeconómico / financiero / instituciones financieras de desarrollo (ifd’s) |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `mes` | integer | Mes (1 = enero, 12 = diciembre). Nulo: la fila no es de un mes en particular. |
| `medida` | string | Encabezado de columna del cuadro: qué mide el valor. Los niveles se separan con ' > '. |
| `valor` | integer | Valor publicado (en porcentaje). Nulo si la fuente no da un número. |
| `notas` | string | Identificadores de las notas al pie que se aplican a la fila, separados por comas. |

- Cada fila es un valor del cuadro, identificado por: `anio`, `mes`, `medida`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- La unidad es relativa (porcentaje, índice, tasa, precio o promedio): no sume los valores entre filas.

### Notas al pie

La columna `notas` indica las filas que llevan cada nota marcada; las demás valen para todo el cuadro.

- Los datos corresponden a las IFD u ONG financieras asociadas a FINRURAL, dedicadas fundamentalmente al Microcrédito y Autorreguladas. Solo se dispone de información desde 06.2005
- Las Tasas Activas de los créditos de las IFD están agrupadas de acuerdo a la tecnología microcrediticia y corresponden al promedio simple observado.
- Las Tasas Activas de los Créditos de las IFD estan agrupadas de acuerdo con la tecnología microcrediticia y corresponden al promedio simple observado.
- (3) No se cuenta con información sobre tasas en Moneda Extranjera para la gestión 2010, 2011, 2012 y 2013.
- (4) A partir de 08.2013 las IFD dejaron de reportar tasas de interés agrupadas según Grupos Solidarios, Individuales, Asociativos, Bancos Comunales, Consumo, Producción de Servicios y Producción de bienes

### Definiciones y notas generales

- A partir de 03.2008 se inicia un proceso de incorporación de las IFD al ámbito de la Ley de Bancos y Entidades Financieras, como entidades de intermediación no bancarias, organizadas como fundaciones o asociaciones sin fines de lucro o sociedades civiles autorizadas (Resolución SB Nº 034/2008 de la ex SBEF)

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Bancos Comunales»:

```sql
select anio, mes, valor
from 'datos/macroeconomico/financiero/instituciones_financieras_desarrollo_ifds_autoreguladas_tasas_interes/datos.parquet'
where medida = 'CRÉDITOS EN MONEDA NACIONAL (MN) > Bancos Comunales'
  and mes is not null
order by anio, mes;
```

Comparar por `medida` en 2013, mes 7:

```sql
select medida, valor
from 'datos/macroeconomico/financiero/instituciones_financieras_desarrollo_ifds_autoreguladas_tasas_interes/datos.parquet'
where medida is not null
  and anio = 2013
  and mes = 7
order by valor desc;
```

## Categorías

### `medida`

- CRÉDITOS EN MONEDA NACIONAL (MN) > Indivi-duales
- CRÉDITOS EN MONEDA NACIONAL (MN) > Bancos Comunales
- CRÉDITOS EN MONEDA EXTRANJERA (ME) > Grupos Solidarios
- CRÉDITOS EN MONEDA EXTRANJERA (ME) > Indivi-duales
- CRÉDITOS EN MONEDA EXTRANJERA (ME) > Asocia-tivos
- CRÉDITOS EN MONEDA EXTRANJERA (ME) > Bancos Comunales
- CRÉDITOS EN MONEDA EXTRANJERA (ME) > Producción de Bienes
- CRÉDITOS EN MONEDA NACIONAL (MN) > Grupos Solidarios
- CRÉDITOS EN MONEDA NACIONAL (MN) > Asocia-tivos
- CRÉDITOS EN MONEDA NACIONAL (MN) > Producción de Bienes
- CRÉDITOS EN MONEDA EXTRANJERA (ME) > Consumo
- CRÉDITOS EN MONEDA EXTRANJERA (ME) > Producción de Servicios
- CRÉDITOS EN MONEDA NACIONAL (MN) > Producción de Servicios
- CRÉDITOS EN MONEDA NACIONAL (MN) > Consumo

## De dónde viene

Cuadro `c01060404` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01060404.htm). Actualizado en la fuente el 2025-03-05; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Asociación de Instituciones Financieras de Desarrollo (FINRURAL).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
