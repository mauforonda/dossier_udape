# Cochabamba: índice de precios al consumidor por capítulos

## Qué es

Datos mensuales de 1996 a 2008, en base 1991, por ciudad. Las categorías del cuadro están en `concepto`, `medida`.

|  |  |
| --- | --- |
| Periodo | 1996–2008, mensual |
| Unidad | Base 1991 |
| Territorio más detallado | ciudad |
| Filas | 1853 |
| Tema | macroeconómico / precios / índice de precios al consumidor base 1991 |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `serie` | string | Serie con cifras distintas para los mismos periodos (cambio de base o metodología). Elija una sola serie. serie 1: bloques de 1993-2008; serie 2: bloques de 2005-2007. |
| `anio` | integer | Año (gestión). |
| `mes` | integer | Mes (1 = enero, 12 = diciembre). Nulo: la fila no es de un mes en particular. |
| `ciudad` | string | Ciudad a la que se refieren los datos (figura en el título del cuadro). |
| `concepto` | string | Categoría o concepto de la fila. |
| `medida` | string | Encabezado de columna del cuadro: qué mide el valor. Los niveles se separan con ' > '. |
| `valor` | number | Valor publicado (base 1991). Nulo si la fuente no da un número. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |
| `notas` | string | Identificadores de las notas al pie que se aplican a la fila, separados por comas. |

- Cada fila es un valor del cuadro, identificado por: `serie`, `anio`, `mes`, `ciudad`, `concepto`, `medida`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- La unidad es relativa (porcentaje, índice, tasa, precio o promedio): no sume los valores entre filas.
- Una fila con `mes` nulo es el valor del año (total, promedio o cierre, según el cuadro).

### Notas al pie

La columna `notas` indica las filas que llevan cada nota marcada; las demás valen para todo el cuadro.

- (1) Ponderación fija correspondiente a la elaboración del Índice Laspeyres.
- (2) Datos hasta marzo 2008 debido a cambio de año base del IPC.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «ALIMENTOS Y BEBIDAS» (Cochabamba):

```sql
select anio, mes, valor
from 'datos/macroeconomico/precios/cochabamba_ipc_capitulos/datos.parquet'
where serie = '1'
  and ciudad = 'Cochabamba'
  and concepto is null
  and medida = 'ALIMENTOS Y BEBIDAS'
  and es_agregado = false
  and mes is not null
order by anio, mes;
```

Comparar por `concepto` en 2005, mes 6:

```sql
select concepto, valor
from 'datos/macroeconomico/precios/cochabamba_ipc_capitulos/datos.parquet'
where serie = '1'
  and ciudad = 'Cochabamba'
  and medida = 'ALIMENTOS Y BEBIDAS'
  and not es_agregado
  and concepto is not null
  and anio = 2005
  and mes = 6
order by valor desc;
```

Listar valores de `concepto`:

```sql
select distinct concepto
from 'datos/macroeconomico/precios/cochabamba_ipc_capitulos/datos.parquet'
order by 1;
```

## Categorías

### `serie`

- 1
- 2

### `concepto`

- PONDERACIÓN 1991
- Enero
- Febrero
- Marzo
- Abril
- Mayo
- Julio
- Agosto
- Septiembre
- Octubre
- Noviembre
- Diciembre
- 1.994,00
- 1.995,00

### `medida`

- GENERAL
- ALIMENTOS Y BEBIDAS
- VESTIDOS Y CALZADOS
- VIVIENDA
- EQUIPAMIENTO DEL HOGAR
- SALUD
- TRANSPORTE Y COMUNIC.
- EDUCACIÓN
- ESPARCIM. Y CULTURA
- BS Y SS DIVERSOS
- EQUIPAM. DEL HOGAR
- TRANSP. Y COMUNIC.
- ESPARCIM. CULTURA

## De dónde viene

Cuadro `c01050113` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01050113.htm). Actualizado en la fuente el 2024-10-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Instituto Nacional de Estadística (INE).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
