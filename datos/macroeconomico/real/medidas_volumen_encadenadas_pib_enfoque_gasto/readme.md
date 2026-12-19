# Medidas de volumen encadenadas del producto interno bruto por el enfoque del gasto

## Qué es

Datos de 2017 a 2025, en base Ref. 2017; En millones de bolivianos encadenados. Cuadro contable en una tabla, con partidas y relaciones comprobadas con los valores publicados.

|  |  |
| --- | --- |
| Periodo | 2017–2025, anual |
| Unidad | Base Ref. 2017; En millones de bolivianos encadenados |
| Territorio más detallado | nacional |
| Tema | macroeconómico / real / producto interno bruto |
| Detalle que declara la fuente | (Base Ref. 2017) (En millones de bolivianos encadenados) (2017-2025) |

### Tablas

- **PIB por el enfoque del gasto en volumen encadenado** ([`pib_gasto.parquet`](pib_gasto.parquet), 2017–2025). Medidas de volumen encadenadas (base 2017) del PIB y sus componentes de gasto. No son aditivas: los componentes suman el PIB solo en el año de referencia, 2017. Las importaciones se publican en positivo y se restan.

### Notas de la fuente

- Nota: La diferencia entre la suma del valor de los componentes y el valor total se explica por la aplicación del método de medidas de volumen encadenadas en el cálculo del valor del PIB en bolivianos encadenados.

## Cómo usarlo

- Cuadro contable: sus partidas no forman un árbol de sumas. Hay saldos con signo, resultados en cadena y detalles parciales; use las relaciones declaradas en cada tabla.
- Cada tabla tiene su propio archivo parquet. No combine tablas distintas: usan metodologías o estructuras diferentes.
- Cada fila es un valor identificado por `anio`, `variable` y las demás columnas de `primaryKey`. Fije o agrupe todas esas columnas en cada consulta.
- Para sumar o descomponer, use las relaciones de la tabla (expresiones SQL válidas sobre la tabla pivotada por `variable`, como muestran las consultas de ejemplo).
- Tipo de cada variable: «partida» no se descompone en el cuadro; «total o saldo» se obtiene de otras partidas (el paquete guarda el valor publicado); «detalle parcial» cubre solo parte de su total; «indicador» es un cociente o porcentaje y no se suma.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Producto interno bruto» en la tabla «PIB por el enfoque del gasto en volumen encadenado»:

```sql
select anio, valor, preliminar
from 'datos/macroeconomico/real/medidas_volumen_encadenadas_pib_enfoque_gasto/pib_gasto.parquet'
where variable = 'pib'
order by all;
```

Comprobar la relación Producto interno bruto = Gasto de consumo final de los hogares y las ISFLSH + Gasto de consumo final de la administración pública + Variación de existencias + Formación bruta de capital fijo + Adquisición menos disposición de objetos valiosos + Exportaciones de bienes y servicios − Importaciones de bienes y servicios (se restan):

```sql
with t as (
  pivot (select anio, variable, valor
         from 'datos/macroeconomico/real/medidas_volumen_encadenadas_pib_enfoque_gasto/pib_gasto.parquet')
  on variable using first(valor)
)
select anio, pib as publicado, consumo_hogares + consumo_gobierno + variacion_existencias + formacion_bruta_capital_fijo + objetos_valiosos + exportaciones - importaciones as calculado
from t
order by anio;
```

## Contenido de las tablas

### PIB por el enfoque del gasto en volumen encadenado

Archivo [`pib_gasto.parquet`](pib_gasto.parquet), con 72 valores de 2017 a 2025. Los años 2022, 2023, 2024 y 2025 son preliminares. Cada valor se identifica por `anio`, `variable`.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año. |
| `variable` | string | Partida del cuadro. Su nombre y tipo están en la lista de partidas (`x-variables`). |
| `valor` | number | Valor publicado en la unidad del paquete. |
| `preliminar` | boolean | La fuente marca el año como preliminar. |

#### Partidas

| Nombre | Variable | Tipo | Notas |
| --- | --- | --- | --- |
| Producto interno bruto | `pib` | total o saldo |  |
| Gasto de consumo final de los hogares y las ISFLSH | `consumo_hogares` | partida | Instituciones sin fines de lucro que sirven a los hogares. |
| Gasto de consumo final de la administración pública | `consumo_gobierno` | partida |  |
| Variación de existencias | `variacion_existencias` | partida |  |
| Formación bruta de capital fijo | `formacion_bruta_capital_fijo` | partida |  |
| Adquisición menos disposición de objetos valiosos | `objetos_valiosos` | partida |  |
| Exportaciones de bienes y servicios | `exportaciones` | partida |  |
| Importaciones de bienes y servicios (se restan) | `importaciones` | partida |  |

#### Relaciones entre partidas

Cada relación se comprobó con los valores publicados.

- Producto interno bruto = Gasto de consumo final de los hogares y las ISFLSH + Gasto de consumo final de la administración pública + Variación de existencias + Formación bruta de capital fijo + Adquisición menos disposición de objetos valiosos + Exportaciones de bienes y servicios − Importaciones de bienes y servicios (se restan). Vale solo en 2017. Se cumple en los 1 casos con datos.
  Fórmula: `pib = consumo_hogares + consumo_gobierno + variacion_existencias + formacion_bruta_capital_fijo + objetos_valiosos + exportaciones - importaciones`

## De dónde viene

Es el cuadro `c01010122` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01010122.htm). La fuente lo actualizó el 2026-10-23 y se descargó el 2026-11-29.

El cuadro cita:

- Fuente: Instituto Nacional de Estadística (INE).

Las partidas, relaciones y notas están declaradas en `codigo/modelos/c01010122.yaml` y se leen con `codigo/extraccion/modelo.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
