# Composición de las exportaciones según productos tradicionales y no tradicionales

## Qué es

Datos anuales de 1980 a 2025, en valores oficiales en millones de dólares. Las categorías del cuadro están en `concepto`.

|  |  |
| --- | --- |
| Periodo | 1980–2025, anual |
| Unidad | Valores oficiales en millones de dólares |
| Territorio más detallado | nacional |
| Filas | 1426 |
| Tema | macroeconómico / externo / balanza comercial |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `concepto` | string | Categoría o concepto de la fila. |
| `concepto_ruta` | string | Ruta completa de `concepto` con los grupos que la contienen, separados por ' > '. Identifica la categoría sin ambigüedad cuando el nombre se repite. |
| `nivel` | integer | Nivel de profundidad en la jerarquía (1 = más general). |
| `valor` | number | Valor publicado (valores oficiales en millones de dólares). Nulo si la fuente no da un número. |
| `preliminar` | boolean | Verdadero si la fuente marca el dato como preliminar y puede revisarlo. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |

- Cada fila es un valor del cuadro, identificado por: `anio`, `concepto`, `concepto_ruta`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Use `concepto_ruta` para filtrar sin ambigüedad cuando `concepto` se repite en distintos grupos.
- Para sumar, filtre `es_agregado = false`.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «TOTAL VALOR FOB DE LA BALANZA DE PAGOS»:

```sql
select anio, valor, preliminar
from 'datos/macroeconomico/externo/composicion_exportaciones_productos_tradicionales_no_tradicionales/datos.parquet'
where concepto_ruta = 'TOTAL VALOR FOB DE LA BALANZA DE PAGOS'
  and es_agregado = true
order by anio;
```

Comparar por `concepto_ruta` en 2025:

```sql
select concepto_ruta, valor
from 'datos/macroeconomico/externo/composicion_exportaciones_productos_tradicionales_no_tradicionales/datos.parquet'
where not es_agregado
  and concepto_ruta is not null
  and anio = 2025
order by valor desc;
```

Listar valores de `concepto_ruta`:

```sql
select distinct concepto_ruta, nivel
from 'datos/macroeconomico/externo/composicion_exportaciones_productos_tradicionales_no_tradicionales/datos.parquet'
order by 1;
```

## Categorías

### `concepto` y su jerarquía (`concepto_ruta`)

31 categorías.

- TOTAL VALOR OFICIAL
  - SUB - TOTAL
    - A) PRODUCTOS TRADICIONALES
      - I. MINERALES Y METALES
        - Estaño
        - Plata
        - Zinc
        - Wólfram
        - Antimonio
        - Plomo
        - Oro
        - Otros
      - II. HIDROCARBUROS
        - Gas natural
        - Otros
    - B) PRODUCTOS NO TRADICIONALES
      - Soya y derivados
      - Café en grano
      - Cacao
      - Azúcar
      - Bebidas en general
      - Maderas y manufacturas de maderas
      - Cueros y manufacturas de cueros
      - Goma
      - Castaña
      - Algodón
      - Productos de joyería
      - Otros
  - C) REEXPORTACIONES
  - D) EFECTOS PERSONALES
- TOTAL VALOR FOB DE LA BALANZA DE PAGOS

## De dónde viene

Cuadro `c01020201` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01020201.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Instituto Nacional de Estadística (INE) y Banco Central de Bolivia (BCB).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
