# Valor mensual de compensación de cotizaciones pagadas por modalidad y tipo

## Qué es

Datos mensuales de 2002 a 2025, en bolivianos. Las categorías del cuadro están en `medida`.

|  |  |
| --- | --- |
| Periodo | 2002–2025, mensual |
| Unidad | En bolivianos |
| Territorio más detallado | nacional |
| Filas | 2138 |
| Tema | macroeconómico / financiero / pensiones - sistema de reparto |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `mes` | integer | Mes (1 = enero, 12 = diciembre). Nulo: la fila no es de un mes en particular. |
| `medida` | string | Encabezado de columna del cuadro: qué mide el valor. Los niveles se separan con ' > '. |
| `valor` | integer | Valor publicado (en bolivianos). Nulo si la fuente no da un número. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |
| `notas` | string | Identificadores de las notas al pie que se aplican a la fila, separados por comas. |

- Cada fila es un valor del cuadro, identificado por: `anio`, `mes`, `medida`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Para sumar, filtre `es_agregado = false`.
- Una fila con `mes` nulo es el valor del año (total, promedio o cierre, según el cuadro).

### Notas al pie

La columna `notas` indica las filas que llevan cada nota marcada; las demás valen para todo el cuadro.

- Incluye los casos de CC pagados a miembros de las FF.AA.
- (2) El aumento se debe a nuevos pagos con la CC que cumplieron requisitos en el marco de la Ley Nº 065 de Pensiones.
- (3) A partir de la gestión 2017 se incluye el pago del aguinaldo en el periodo de diciembre.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «CC Global»:

```sql
select anio, mes, valor
from 'datos/macroeconomico/financiero/valor_mensual_compensacion_cotizaciones_pagadas_modalidad_tipo/datos.parquet'
where medida = 'CC Global'
  and es_agregado = true
  and mes is not null
order by anio, mes;
```

Comparar por `medida` en 2025, mes 12:

```sql
select medida, valor
from 'datos/macroeconomico/financiero/valor_mensual_compensacion_cotizaciones_pagadas_modalidad_tipo/datos.parquet'
where es_agregado = true
  and medida is not null
  and anio = 2025
  and mes = 12
order by valor desc;
```

## Categorías

### `medida`

- Modalidad Automática > CC Mensual
- Modalidad Automática > CC Global
- Modalidad Manual > CC Mensual
- Modalidad Manual > CC Global
- CC Mensual
- CC Global
- Total

## De dónde viene

Cuadro `c01061010` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01061010.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Servicio Nacional del Sistema de Reparto (SENASIR).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
