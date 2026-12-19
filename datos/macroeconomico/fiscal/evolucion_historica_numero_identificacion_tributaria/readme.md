# Evolución histórica del número de identificación tributaria

## Qué es

Datos mensuales de 1987 a 2024, en número de contribuyentes, por departamento. Las categorías del cuadro están en `concepto`, `medida`.

|  |  |
| --- | --- |
| Periodo | 1987–2024, mensual |
| Unidad | En número de contribuyentes |
| Territorio más detallado | departamento |
| Filas | 1150 |
| Tema | macroeconómico / fiscal / recaudaciones renta interna |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `seccion` | string | Sección de la hoja a la que pertenece la fila. Filtre por una sección en cada consulta. |
| `anio` | integer | Año (gestión). |
| `mes` | integer | Mes (1 = enero, 12 = diciembre). Nulo: la fila no es de un mes en particular. |
| `periodo` | string | Periodo tal como lo escribe la fuente cuando no es un año, mes o trimestre simple. |
| `departamento` | string | Departamento de Bolivia. |
| `concepto` | string | Categoría o concepto de la fila. |
| `medida` | string | Encabezado de columna del cuadro: qué mide el valor. Los niveles se separan con ' > '. |
| `valor` | integer | Valor publicado (en número de contribuyentes). Nulo si la fuente no da un número. |
| `dato_faltante` | string | Por qué no hay número (según el símbolo de la fuente). Nulo cuando hay valor. |
| `preliminar` | boolean | Verdadero si la fuente marca el dato como preliminar y puede revisarlo. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |
| `notas` | string | Identificadores de las notas al pie que se aplican a la fila, separados por comas. |

- Cada fila es un valor del cuadro, identificado por: `seccion`, `anio`, `mes`, `periodo`, `departamento`, `concepto`, `medida`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Para sumar, filtre `es_agregado = false`.
- `departamento` nulo: con `es_agregado = true` es un total o promedio; con `es_agregado = false` es una partida sin departamento asignado, que forma parte de las sumas.
- Una fila con `mes` nulo es el valor del año (total, promedio o cierre, según el cuadro).

### Advertencias

- Algunos totales nacionales no coinciden con la suma de los departamentos; esos se conservan como filas con `departamento` nulo.

### Notas al pie

La columna `notas` indica las filas que llevan cada nota marcada; las demás valen para todo el cuadro.

- (1) Esta desagregación se encuentra disponible a partir de la gestión 2002.

### Definiciones y notas generales

- NIT: Número de Identificación Tributaria) antes RUC (Registro Único de Contribuyentes).
- Nota: Esta desagregación en GRACOS se encuentra disponible solamente a partir de la gestión 1995.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Total» (Cochabamba):

```sql
select anio, mes, periodo, valor, preliminar
from 'datos/macroeconomico/fiscal/evolucion_historica_numero_identificacion_tributaria/datos.parquet'
where seccion = 'EVOLUCIÓN HISTÓRICA DEL NÚMERO DE IDENTIFICACIÓN TRIBUTARIA GRANDES CONTRIBUYENTES POR TIPO DE PERSONERÍA JURÍDICA Y DEPARTAMENTO'
  and departamento = 'Cochabamba'
  and concepto = 'Total'
  and medida = 'Total'
  and es_agregado = true
  and mes is null
order by anio, mes, periodo;
```

Comparar por `departamento` en 2024, periodo 31/1/2025:

```sql
select departamento, valor
from 'datos/macroeconomico/fiscal/evolucion_historica_numero_identificacion_tributaria/datos.parquet'
where seccion = 'EVOLUCIÓN HISTÓRICA DEL NÚMERO DE IDENTIFICACIÓN TRIBUTARIA GRANDES CONTRIBUYENTES POR TIPO DE PERSONERÍA JURÍDICA Y DEPARTAMENTO'
  and concepto = 'Total'
  and medida = 'Total'
  and departamento is not null
  and anio = 2024
  and mes is null
  and periodo = '31/1/2025'
order by valor desc;
```

Listar valores de `concepto`:

```sql
select distinct concepto
from 'datos/macroeconomico/fiscal/evolucion_historica_numero_identificacion_tributaria/datos.parquet'
order by 1;
```

## Categorías

### `seccion`

- EVOLUCIÓN HISTÓRICA DEL NÚMERO DE IDENTIFICACIÓN TRIBUTARIA RÉGIMEN GENERAL POR TIPO DE PERSONERÍA JURÍDICA
- EVOLUCIÓN HISTÓRICA DEL NÚMERO DE IDENTIFICACIÓN TRIBUTARIA GRANDES CONTRIBUYENTES POR TIPO DE PERSONERÍA JURÍDICA Y DEPARTAMENTO

### `periodo`

- 04/01/96
- 09/01/97
- 04/02/98
- 03/03/99
- 12/31/99
- 12/31/00
- 12/31/01
- 12/31/02
- 12/31/03
- 12/31/04
- 12/31/05
- 12/31/06
- 12/31/07
- 12/31/08
- 18/05/10
- 18/05/11
- 13/06/12
- 02/07/14
- 12/06/15
- 18/07/16
- 18/07/17
- 11/5/2018
- 7/6/2019
- 1/7/2020
- 1/6/2021
- 10/1/2022
- 31/12/2022
- 30/6/2024
- 31/1/2025

### `concepto`

- Total
- Sectorial Hidrocarburos

### `medida`

- Personas Jurídicas
- Personas Naturales
- Sucesiones Indivisas
- Empresa Unipersonal
- Total

## De dónde viene

Cuadro `c01030404` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01030404.htm). Actualizado en la fuente el 2025-08-25; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Servicio de Impuestos Nacionales.

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
