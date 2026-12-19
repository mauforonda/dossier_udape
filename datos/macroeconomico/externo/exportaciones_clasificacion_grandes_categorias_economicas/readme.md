# Exportaciones según clasificación de grandes categorías económicas

## Qué es

Datos anuales de 1981 a 2025, en millones de dólares. Las categorías del cuadro están en `concepto`.

|  |  |
| --- | --- |
| Periodo | 1981–2025, anual |
| Unidad | En millones de dólares |
| Territorio más detallado | nacional |
| Filas | 1176 |
| Tema | macroeconómico / externo / balanza comercial |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `concepto` | string | Categoría o concepto de la fila. |
| `concepto_ruta` | string | Ruta completa de `concepto` con los grupos que la contienen, separados por ' > '. Identifica la categoría sin ambigüedad cuando el nombre se repite. |
| `nivel` | integer | Nivel de profundidad en la jerarquía (1 = más general). |
| `valor` | number | Valor publicado (en millones de dólares). Nulo si la fuente no da un número. |
| `preliminar` | boolean | Verdadero si la fuente marca el dato como preliminar y puede revisarlo. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |
| `notas` | string | Identificadores de las notas al pie que se aplican a la fila, separados por comas. |

- Cada fila es un valor del cuadro, identificado por: `anio`, `concepto`, `concepto_ruta`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Use `concepto_ruta` para filtrar sin ambigüedad cuando `concepto` se repite en distintos grupos.
- Para sumar, filtre `es_agregado = false`.

### Notas al pie

La columna `notas` indica las filas que llevan cada nota marcada; las demás valen para todo el cuadro.

- (1) Incluye efectos personales.
- (2) Corresponde a productos de origen extranjero.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «ALIMENTOS Y BEBIDAS»:

```sql
select anio, valor, preliminar
from 'datos/macroeconomico/externo/exportaciones_clasificacion_grandes_categorias_economicas/datos.parquet'
where concepto_ruta = 'ALIMENTOS Y BEBIDAS'
  and es_agregado = true
order by anio;
```

Comparar por `concepto_ruta` en 2025:

```sql
select concepto_ruta, valor
from 'datos/macroeconomico/externo/exportaciones_clasificacion_grandes_categorias_economicas/datos.parquet'
where not es_agregado
  and concepto_ruta is not null
  and anio = 2025
order by valor desc;
```

Listar valores de `concepto_ruta`:

```sql
select distinct concepto_ruta, nivel
from 'datos/macroeconomico/externo/exportaciones_clasificacion_grandes_categorias_economicas/datos.parquet'
order by 1;
```

## Categorías

### `concepto` y su jerarquía (`concepto_ruta`)

45 categorías.

- Total
- ALIMENTOS Y BEBIDAS
  - 111
    - Alimentos y Bebidas Básicas destinados Principalmente a la Industria
  - 112
    - Alimentos y Bebidas Básicos destinados Principalmente al Consumo de los Hogares
  - 121
    - Alimentos y Bebidas Elaborados destinados Principalmente a la Industria
  - 122
    - Alimentos y Bebidas Elaborados destinados Principalmente al Consumo de los Hogares
- SUMINISTROS INDUSTRIALES
  - 210
    - Suministros Industriales Básicos
  - 220
    - Suministros Industriales Elaborados
- COMBUSTIBLES Y LUBRICANTES
  - 310
    - Combustibles y Lubricantes Básicos
  - 321
    - Combustibles y Lubricantes Elaborados Gasolina
  - 322
    - Otros Combustibles y Lubricantes Elaborados
- BIENES DE CAPITAL
  - 410
    - Bienes de Capital (Excepto el Equipo de Transporte)
  - 420
    - Piezas y Accesorios
- EQUIPO DE TRANSPORTE Y SUS PIEZAS Y ACCESORIOS
  - 521
    - Otros Vehículos de Uso Industrial
  - 522
    - Otros Vehículos de Uso No Industrial
  - 530
    - Piezas de Accesorios de Equipo de Transporte
  - 510
    - VehÍculos Automotores de Pasajeros
- ARTÍCULOS DE CONSUMO
  - 610
    - Artículos de Consumo Duraderos
  - 620
    - Artículos de Consumo Semiduraderos
  - 630
    - Artículos de Consumo no Duraderos
- BIENES NO ESPECIFICADOS EN OTRA PARTIDA
- REEXPORTACIÓN

## De dónde viene

Cuadro `c01020208` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01020208.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Instituto Nacional de Estadística (INE).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
