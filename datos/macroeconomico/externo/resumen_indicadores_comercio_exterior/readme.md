# Resumen de indicadores de comercio exterior

## Qué es

Datos anuales de 1980 a 2025, en base 1990; en millones de $us. de 1990; en millones de $us.; base 1990 y 2006; en millones de $us. de 1990 y 2006; base 2006 y 2012; en millones de $us. de 2006 y 2012; base 2012 y 2016; en millones de $us. de 2012 y 2016 según corresponda; base 2016. Las categorías del cuadro están en `concepto`.

|  |  |
| --- | --- |
| Periodo | 1980–2025, anual |
| Unidad | Base 1990; En millones de $us. de 1990; En millones de $us.; Base 1990 y 2006; En millones de $us. de 1990 y 2006; Base 2006 y 2012; En millones de $us. de 2006 y 2012; Base 2012 y 2016; En millones de $us. de 2012 y 2016 según corresponda; Base 2016 |
| Territorio más detallado | nacional |
| Filas | 3318 |
| Tema | macroeconómico / externo / comercio exterior |
| Detalle que declara la fuente | (Base 1990, 2006 Y 2012) (1980 - 2025) |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `concepto` | string | Categoría o concepto de la fila. |
| `concepto_ruta` | string | Ruta completa de `concepto` con los grupos que la contienen, separados por ' > '. Identifica la categoría sin ambigüedad cuando el nombre se repite. |
| `nivel` | integer | Nivel de profundidad en la jerarquía (1 = más general). |
| `unidad` | string | Unidad del valor de la fila. |
| `valor` | number | Valor publicado. Nulo si la fuente no da un número. |
| `dato_faltante` | string | Por qué no hay número (según el símbolo de la fuente). Nulo cuando hay valor. |
| `preliminar` | boolean | Verdadero si la fuente marca el dato como preliminar y puede revisarlo. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |
| `notas` | string | Identificadores de las notas al pie que se aplican a la fila, separados por comas. |

- Cada fila es un valor del cuadro, identificado por: `anio`, `concepto`, `concepto_ruta`, `unidad`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Use `concepto_ruta` para filtrar sin ambigüedad cuando `concepto` se repite en distintos grupos.
- Para sumar, filtre `es_agregado = false`.
- El cuadro mezcla unidades: filtre por `unidad` antes de comparar o sumar.

### Advertencias

- La remesa de utilidades e intereses (XIX) es la suma de utilidades e intereses pagados hasta 2022. De 2023 a 2025 la fuente publica un detalle que no suma el total (en 2025 las utilidades solas superan el total).

### Notas al pie

La columna `notas` indica las filas que llevan cada nota marcada; las demás valen para todo el cuadro.

- (1) No incluyen reexportaciones.
- (2.1) Saldos a fin de período.
- (2.2) Saldos a fin de período, considera valores en bruto.
- (3) No se cuenta con datos del movimiento de capital a corto plazo.
- (4.1) De acuerdo a la implementación del Sexto Manual de Balanza de Pagos (MBP6), la deuda de mediano y largo plazo, incluye las asignaciones DEG, así como pasivos del BCB con Organismos Internacionales en el BCB y las asignaciones de Pesos Andinos y SUCREs.
- (4.2) No incluye la emisión de bonos soberanos ni su servicio, considerando que en el Sexto Manual de Balanza de Pagos (MBP6), ambas son consideradas como inversión de cartera.
- (5.1) No incluye la emisión de bonos soberanos ni su servicio, considerando que en el Sexto Manual de Balanza de Pagos (MBP6), ambas son consideradas como inversión de cartera.
- (5.2) Corresponde a renta de la inversión directa de ingresos primarios, bajo el Sexto Manual de Balanza de Pagos (MBP6).
- (6) Corresponde a renta de la inversión directa de ingresos primarios, bajo el Sexto Manual de Balanza de Pagos (MBP6).

### Definiciones y notas generales

- Nota: A partir de 2006, el INE envía información con base 2006=100, antes del 2006 se utiliza base 1990.
- n.d.: No disponible.
- Nota: A partir de 2006, el INE envía información con base 2006=100, antes del 2006 se utiliza base 1990. A partir de 2012 se utiliza base 2012.
- Nota: A partir de 2006, el INE envía información con base 2006=100, antes del 2006 se utiliza base 1990. A partir de 2012 se utiliza base 2012. A partir de 2016 se utiliza base 2016.
- Debido al método de cálculo del índice (índice Fisher), el promedio de los índices del año de referencia es distinto a 100, por este motivo se realizó un ajuste a los índices de tal manera que el año de referencia promedie 100.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «mediano y largo plazo»:

```sql
select anio, valor, preliminar
from 'datos/macroeconomico/externo/resumen_indicadores_comercio_exterior/datos.parquet'
where concepto_ruta = 'ÍNDICE DE LA CAPACIDAD TOTAL DE PAGOS > XXI. > SALIDAS DE CAPITAL EXTRANJERO > mediano y largo plazo'
  and unidad = 'En millones de $us.'
  and es_agregado = false
order by anio;
```

Comparar por `concepto_ruta` en 2025:

```sql
select concepto_ruta, valor
from 'datos/macroeconomico/externo/resumen_indicadores_comercio_exterior/datos.parquet'
where unidad = 'En millones de $us.'
  and not es_agregado
  and concepto_ruta is not null
  and anio = 2025
order by valor desc;
```

Listar valores de `concepto_ruta`:

```sql
select distinct concepto_ruta, nivel
from 'datos/macroeconomico/externo/resumen_indicadores_comercio_exterior/datos.parquet'
order by 1;
```

## Categorías

### `concepto` y su jerarquía (`concepto_ruta`)

167 categorías. Se muestran 90 de 167; consulte los datos para ver el resto.

- I.
  - ÍNDICE DE PRECIOS DE LAS EXPORTACIONES
    - a, Según Productos
    - b, Según la CIIU
- II.
  - ÍNDICE DE PRECIOS DE LAS IMPORTACIONES
    - Bienes de Consumo
    - Materias Primas e Insumos
    - Bienes de Capital
    - Diversos
    - Índice General
- ÍNDICE DE LA RELACIÓN DE PRECIOS
  - III.
    - DEL INTERCAMBIO (I/II x 100)
  - IV.
    - ÍNDICE DE VALOR DE LAS EXPORTACIONES
  - V.
    - ÍNDICE DE VOLUMEN DE LAS EXPORTACIONES
  - VI.
    - ÍNDICE DE VALOR DE LAS IMPORTACIONES
  - VII.
    - ÍNDICE DE VOLUMEN DE LAS IMPORTACIONES
- VIII.
  - VALOR OFICIAL DE LAS EXPORTACIONES
    - (En millones de $us.)
- IX.
  - QUANTUM DE EXPORTACIONES
    - (VIII/I x 100)
  - VALOR DE LAS EXPORTACIONES
    - (VIII/I x 100)
    - (En millones de $us. de 2016)
- X.
  - PODER DE COMPRA DE LAS EXPORTACIONES
    - (IX x III/100)
    - (En millones de $us. de 2016)
- XI.
  - ÍNDICE DE PODER DE COMPRA DE LAS EXPORTACIONES
  - ÍNDICE DE PODER DE COMPRA DE LAS EXPORTACIONES (Base 1990)
  - ÍNDICE DE PODER DE COMPRA DE LAS EXPORTACIONES (Base 1990 y 2006)
  - ÍNDICE DE PODER DE COMPRA DE LAS EXPORTACIONES (Base 2006 y 2012)
  - ÍNDICE DE PODER DE COMPRA DE LAS EXPORTACIONES (Base 2012 y 2016 según corresponda)
  - ÍNDICE DE PODER DE COMPRA DE LAS EXPORTACIONES (Base 2016)
- EFECTO DE LA RELACIÓN DE PRECIOS
  - XII.
    - DEL INTERCAMBIO
  - XIII.
    - EXISTENCIA DE ORO Y DIVISAS
  - XIV.
    - EXISTENCIA DE ORO Y DIVISAS
  - XV.
    - AFLUENCIA DE CAPITALES EXTRANJEROS
  - XVI.
    - AFLUENCIA DE CAPITALES EXTRANJEROS
- CAPACIDAD TOTAL DE PAGOS SOBRE EL
  - XVII.
    - EXTERIOR
  - XVIII.
    - ÍNDICE DE LA CAPACIDAD TOTAL DE PAGOS
  - XIX.
    - REMESA DE UTILIDADES E INTERESES
  - XX.
    - REMESA DE UTILIDADES E INTERESES
  - XXI.
    - SALIDAS DE CAPITAL EXTRANJERO
  - XXII.
    - SALIDAS DE CAPITAL EXTRANJERO
  - XXIII.
    - CAPACIDAD PARA IMPORTAR
    - XXIV.
- ÍNDICE DE LA CAPACIDAD TOTAL DE PAGOS
  - XVIII.
    - SOBRE EL EXTERIOR (Base 1990)
    - SOBRE EL EXTERIOR (Base 1990 y 2006)
    - SOBRE EL EXTERIOR (Base 2006 y 2012)
    - SOBRE EL EXTERIOR (Base 2012 y 2016 según corresponda)
  - XIX.
    - REMESA DE UTILIDADES E INTERESES
  - XX.
    - REMESA DE UTILIDADES E INTERESES
  - XXI.
    - SALIDAS DE CAPITAL EXTRANJERO
  - XXII.
    - SALIDAS DE CAPITAL EXTRANJERO
  - XXIII.
    - CAPACIDAD PARA IMPORTAR
  - XXIV.
    - ÍNDICE DE LA CAPACIDAD PARA IMPORTAR (Base 1990)
    - ÍNDICE DE LA CAPACIDAD PARA IMPORTAR (Base 1990 y 2006)
    - ÍNDICE DE LA CAPACIDAD PARA IMPORTAR (Base 2006 y 2012)
    - ÍNDICE DE LA CAPACIDAD PARA IMPORTAR (Base 2012 y 2016 según corresponda)

### `unidad`

- Base 1990
- En millones de $us. de 1990
- En millones de $us.
- Base 1990 y 2006
- En millones de $us. de 1990 y 2006
- Base 2006 y 2012
- En millones de $us. de 2006 y 2012
- Base 2012 y 2016
- En millones de $us. de 2012 y 2016 según corresponda
- Base 2016

## De dónde viene

Cuadro `c01020601` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01020601.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Instituto Nacional de Estadística (INE) y Banco Central de Bolivia (BCB).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
