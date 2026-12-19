# Vivienda de interés social cartera renegociados, nuevos y totales

## Qué es

Datos mensuales de 2020 a 2025, en número de operaciones. Las categorías del cuadro están en `medida`.

|  |  |
| --- | --- |
| Periodo | 2020–2025, mensual |
| Unidad | En número de operaciones |
| Territorio más detallado | nacional |
| Filas | 216 |
| Tema | macroeconómico / financiero / vivienda de interés social |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `mes` | integer | Mes (1 = enero, 12 = diciembre). Nulo: la fila no es de un mes en particular. |
| `medida` | string | Encabezado de columna del cuadro: qué mide el valor. Los niveles se separan con ' > '. |
| `valor` | integer | Valor publicado (en número de operaciones). Nulo si la fuente no da un número. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |

- Cada fila es un valor del cuadro, identificado por: `anio`, `mes`, `medida`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Para sumar, filtre `es_agregado = false`.

### Definiciones y notas generales

- Notas.-
- Nuevos: Corresponden a los créditos de vivienda de interés social, otorgados a partir de la emisión del Decreto Supremo N° 1842 de 18.12.2013.
- Renegociados: Son créditos desembolsados con anterioridad al Decreto Supremo N° 1842, cuyas tasas de interés fueron renegociadas con el cliente en el marco de las tasas máximas establecidas para los créditos de vivienda de interés social.
- A partir de 04.2023, no se considera al ex Banco Fassil S.A. considerando que fue intervenido según lo dispuesto en la Resolución ASFI/539/2023 de 25.04.2023.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Total»:

```sql
select anio, mes, valor
from 'datos/macroeconomico/financiero/vivienda_interes_social_cartera_renegociados_nuevos_totales__numero_operaciones/datos.parquet'
where medida = 'Total'
  and es_agregado = true
  and mes is not null
order by anio, mes;
```

Comparar por `medida` en 2025, mes 12:

```sql
select medida, valor
from 'datos/macroeconomico/financiero/vivienda_interes_social_cartera_renegociados_nuevos_totales__numero_operaciones/datos.parquet'
where es_agregado = true
  and medida is not null
  and anio = 2025
  and mes = 12
order by valor desc;
```

## Categorías

### `medida`

- Créditos Renegociados
- Créditos Nuevos
- Total

## De dónde viene

Cuadro `c01060502` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01060502.htm). Actualizado en la fuente el 2026-11-18; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Autoridad de Supervisión del Sistema Financiero (ASFI).
- Fuente: Autoridad de Supervisión del Sistema Financiero

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
