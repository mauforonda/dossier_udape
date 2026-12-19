# Producto interno bruto por tipo de gasto a precios constantes

## Qué es

Datos de 1980 a 2024, en estructura porcentual. Cuadro contable en una tabla, con partidas y relaciones comprobadas con los valores publicados.

|  |  |
| --- | --- |
| Periodo | 1980–2024, anual |
| Unidad | Estructura porcentual |
| Territorio más detallado | nacional |
| Tema | macroeconómico / real / producto interno bruto |

### Tablas

- **Estructura porcentual del PIB por tipo de gasto a precios constantes** ([`pib_gasto.parquet`](pib_gasto.parquet), 1980–2024). Producto interno bruto por tipo de gasto, con base 1990. Las importaciones se publican en positivo y se restan. Cada valor es el porcentaje del PIB; las mismas relaciones valen entre porcentajes.

### Notas de la fuente

- I.P.S.F.L: Instituciones Privadas Sin Fines de Lucro.

## Cómo usarlo

- Cuadro contable: sus partidas no forman un árbol de sumas. Hay saldos con signo, resultados en cadena y detalles parciales; use las relaciones declaradas en cada tabla.
- Cada tabla tiene su propio archivo parquet. No combine tablas distintas: usan metodologías o estructuras diferentes.
- Cada fila es un valor identificado por `anio`, `variable` y las demás columnas de `primaryKey`. Fije o agrupe todas esas columnas en cada consulta.
- Para sumar o descomponer, use las relaciones de la tabla (expresiones SQL válidas sobre la tabla pivotada por `variable`, como muestran las consultas de ejemplo).
- Tipo de cada variable: «partida» no se descompone en el cuadro; «total o saldo» se obtiene de otras partidas (el paquete guarda el valor publicado); «detalle parcial» cubre solo parte de su total; «indicador» es un cociente o porcentaje y no se suma.

### Advertencias

- En «Estructura porcentual del PIB por tipo de gasto a precios constantes», la relación PIB a precios de mercado = Gasto de consumo final de la administración pública + Gasto de consumo final de los hogares + Variación de existencias + Formación bruta de capital fijo + Exportaciones de bienes y servicios − Importaciones de bienes y servicios (se restan) no se cumple de 2021 a 2024. Es una diferencia de la fuente; el paquete conserva los valores publicados.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Gasto de consumo final de la administración pública» en la tabla «Estructura porcentual del PIB por tipo de gasto a precios constantes»:

```sql
select anio, valor, preliminar
from 'datos/macroeconomico/real/pib_tipo_gasto_precios_constantes__estructura_pct/pib_gasto.parquet'
where variable = 'consumo_gobierno'
order by all;
```

Comprobar la relación PIB a precios de mercado = Gasto de consumo final de la administración pública + Gasto de consumo final de los hogares + Variación de existencias + Formación bruta de capital fijo + Exportaciones de bienes y servicios − Importaciones de bienes y servicios (se restan):

```sql
with t as (
  pivot (select anio, variable, valor
         from 'datos/macroeconomico/real/pib_tipo_gasto_precios_constantes__estructura_pct/pib_gasto.parquet')
  on variable using first(valor)
)
select anio, pib as publicado, consumo_gobierno + consumo_hogares + variacion_existencias + formacion_bruta_capital_fijo + exportaciones - importaciones as calculado
from t
order by anio;
```

## Contenido de las tablas

### Estructura porcentual del PIB por tipo de gasto a precios constantes

Archivo [`pib_gasto.parquet`](pib_gasto.parquet), con 315 valores de 1980 a 2024. Los años 2017, 2018, 2019, 2020, 2021, 2022, 2023 y 2024 son preliminares. Cada valor se identifica por `anio`, `variable`.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año. |
| `variable` | string | Partida del cuadro. Su nombre y tipo están en la lista de partidas (`x-variables`). |
| `valor` | number | Valor publicado en la unidad del paquete. |
| `preliminar` | boolean | La fuente marca el año como preliminar. |

#### Partidas

| Nombre | Variable | Tipo | Notas |
| --- | --- | --- | --- |
| Gasto de consumo final de la administración pública | `consumo_gobierno` | partida |  |
| Gasto de consumo final de los hogares | `consumo_hogares` | partida |  |
| Variación de existencias | `variacion_existencias` | partida |  |
| Formación bruta de capital fijo | `formacion_bruta_capital_fijo` | partida |  |
| Exportaciones de bienes y servicios | `exportaciones` | partida |  |
| Importaciones de bienes y servicios (se restan) | `importaciones` | partida |  |
| PIB a precios de mercado | `pib` | total o saldo |  |

#### Relaciones entre partidas

Cada relación se comprobó con los valores publicados.

- PIB a precios de mercado = Gasto de consumo final de la administración pública + Gasto de consumo final de los hogares + Variación de existencias + Formación bruta de capital fijo + Exportaciones de bienes y servicios − Importaciones de bienes y servicios (se restan). No se cumple en 4 de 45 casos: 2021: publicado 100, calculado 100,77; 2022: publicado 100, calculado 100,46; 2023: publicado 100, calculado 100,39; 2024: publicado 100, calculado 100,09.
  Fórmula: `pib = consumo_gobierno + consumo_hogares + variacion_existencias + formacion_bruta_capital_fijo + exportaciones - importaciones`

## De dónde viene

Es el cuadro `c01010108` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01010108.htm). La fuente lo actualizó el 2026-10-18 y se descargó el 2026-11-29.

El cuadro cita:

- Fuente: Instituto Nacional de Estadística (INE).

Las partidas, relaciones y notas están declaradas en `codigo/modelos/c01010108.yaml` y se leen con `codigo/extraccion/modelo.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
