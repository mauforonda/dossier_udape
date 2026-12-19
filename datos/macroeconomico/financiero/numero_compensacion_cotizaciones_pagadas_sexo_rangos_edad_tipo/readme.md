# Número de compensación de cotizaciones pagadas por sexo,por rangos de edad y tipo

## Qué es

Datos anuales de 2002 a 2025, en número (según el título), por sexo. Las categorías del cuadro están en `concepto`, `medida`.

|  |  |
| --- | --- |
| Periodo | 2002–2025, anual |
| Unidad | Número (según el título) |
| Territorio más detallado | nacional |
| Filas | 1299 |
| Tema | macroeconómico / financiero / pensiones - sistema de reparto |
| Detalle que declara la fuente | (En número de compensaciones) (2002 - 2025) |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `sexo` | string | Sexo: Hombres o Mujeres. |
| `concepto` | string | Categoría o concepto de la fila. |
| `medida` | string | Encabezado de columna del cuadro: qué mide el valor. Los niveles se separan con ' > '. |
| `valor` | integer | Valor publicado (número (según el título)). Nulo si la fuente no da un número. |
| `dato_faltante` | string | Por qué no hay número (según el símbolo de la fuente). Nulo cuando hay valor. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |

- Cada fila es un valor del cuadro, identificado por: `anio`, `sexo`, `concepto`, `medida`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Para sumar, filtre `es_agregado = false`.
- Una fila con `sexo` nulo no distingue esa dimensión: es el total o el promedio de sus categorías.

### Notas al pie

Valen para todo el cuadro o para sus columnas.

- Incluye los casos de CC pagados a miembros de las FF.AA.
- Información correspondiente a la planilla de diciembre de cada año

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «50 - 54» (Total):

```sql
select anio, valor
from 'datos/macroeconomico/financiero/numero_compensacion_cotizaciones_pagadas_sexo_rangos_edad_tipo/datos.parquet'
where sexo is null
  and concepto = '50 - 54'
  and medida = 'Total'
  and es_agregado = true
order by anio;
```

Listar valores de `concepto`:

```sql
select distinct concepto
from 'datos/macroeconomico/financiero/numero_compensacion_cotizaciones_pagadas_sexo_rangos_edad_tipo/datos.parquet'
order by 1;
```

## Categorías

### `concepto`

- Total
- Menores a 50
- 50 - 54
- 55 - 59
- 60 - 64
- 65 - 69
- 70 - 74
- Mayores o iguales a 75

### `medida`

- Mensual
- Pago Global
- Total
- CC Mensual
- CC Global

## De dónde viene

Cuadro `c01061011` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01061011.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Servicio Nacional del Sistema de Reparto (SENASIR).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
