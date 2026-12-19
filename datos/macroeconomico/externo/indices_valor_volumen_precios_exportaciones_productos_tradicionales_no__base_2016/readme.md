# Índices de valor, volumen y precios de las exportaciones, según productos tradicionales y no tradicionales

## Qué es

Datos anuales de 2016 a 2025, en base 2016. Las categorías del cuadro están en `concepto`, `medida`.

|  |  |
| --- | --- |
| Periodo | 2016–2025, anual |
| Unidad | Base 2016 |
| Territorio más detallado | nacional |
| Filas | 720 |
| Tema | macroeconómico / externo / comercio exterior |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `concepto` | string | Categoría o concepto de la fila. |
| `concepto_ruta` | string | Ruta completa de `concepto` con los grupos que la contienen, separados por ' > '. Identifica la categoría sin ambigüedad cuando el nombre se repite. |
| `nivel` | integer | Nivel de profundidad en la jerarquía (1 = más general). |
| `medida` | string | Encabezado de columna del cuadro: qué mide el valor. Los niveles se separan con ' > '. |
| `valor` | number | Valor publicado (base 2016). Nulo si la fuente no da un número. |
| `preliminar` | boolean | Verdadero si la fuente marca el dato como preliminar y puede revisarlo. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |
| `notas` | string | Identificadores de las notas al pie que se aplican a la fila, separados por comas. |

- Cada fila es un valor del cuadro, identificado por: `anio`, `concepto`, `concepto_ruta`, `medida`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Use `concepto_ruta` para filtrar sin ambigüedad cuando `concepto` se repite en distintos grupos.
- La unidad es relativa (porcentaje, índice, tasa, precio o promedio): no sume los valores entre filas.

### Notas al pie

La columna `notas` indica las filas que llevan cada nota marcada; las demás valen para todo el cuadro.

- (1) Incluye joyería de oro nacional e importado.
- (2) Incluye algodón.

### Definiciones y notas generales

- Nota: Debido a que el método de cálculo del índice es Fisher y que el promedio de los índices de valor unitario y volumen fueron ajustados, los índices de valor en el año de referencia son distintos de 100.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «ÍNDICE GENERAL» (PRECIO):

```sql
select anio, valor, preliminar
from 'datos/macroeconomico/externo/indices_valor_volumen_precios_exportaciones_productos_tradicionales_no__base_2016/datos.parquet'
where concepto_ruta = 'ÍNDICE GENERAL'
  and medida = 'PRECIO'
  and es_agregado = true
order by anio;
```

Comparar por `concepto_ruta` en 2025:

```sql
select concepto_ruta, valor
from 'datos/macroeconomico/externo/indices_valor_volumen_precios_exportaciones_productos_tradicionales_no__base_2016/datos.parquet'
where medida = 'PRECIO'
  and not es_agregado
  and concepto_ruta is not null
  and anio = 2025
order by valor desc;
```

Listar valores de `concepto_ruta`:

```sql
select distinct concepto_ruta, nivel
from 'datos/macroeconomico/externo/indices_valor_volumen_precios_exportaciones_productos_tradicionales_no__base_2016/datos.parquet'
order by 1;
```

## Categorías

### `concepto` y su jerarquía (`concepto_ruta`)

24 categorías.

- ÍNDICE GENERAL
  - TRADICIONALES
    - Minerales
      - Estaño
      - Zinc
      - Wólfram
      - Plata
      - Antimonio
      - Plomo
      - Oro
      - Otros minerales
    - Hidrocarburos
      - Gas natural
      - Otros hidrocarburos
  - NO TRADICIONALES
    - Castaña
    - Café
    - Cacao
    - Bebidas
    - Cueros
    - Maderas
    - Soya
    - Joyería
    - Otros No Tradicionales

### `medida`

- PRECIO
- VOLUMEN
- VALOR

## De dónde viene

Cuadro `c01020606` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01020606.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Instituto Nacional de Estadística (INE).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
