# Producto interno bruto por tipo de gasto

## Qué es

Datos de 1980 a 2024, en miles de bolivianos de 1990. Cuadro contable en una tabla, con partidas y relaciones comprobadas con los valores publicados.

|  |  |
| --- | --- |
| Periodo | 1980–2024, anual |
| Unidad | En miles de bolivianos de 1990 |
| Territorio más detallado | nacional |
| Tema | macroeconómico / real / producto interno bruto |

### Tablas

- **PIB por tipo de gasto a precios constantes de 1990** ([`pib_gasto.parquet`](pib_gasto.parquet), 1980–2024). Producto interno bruto por tipo de gasto, con base 1990. Las importaciones se publican en positivo y se restan. En miles de bolivianos de 1990.

### Notas de la fuente

- I.P.S.F.L: Instituciones Privadas Sin Fines de Lucro.

## Cómo usarlo

- Cuadro contable: sus partidas no forman un árbol de sumas. Hay saldos con signo, resultados en cadena y detalles parciales; use las relaciones declaradas en cada tabla.
- Cada tabla tiene su propio archivo parquet. No combine tablas distintas: usan metodologías o estructuras diferentes.
- Cada fila es un valor identificado por `anio`, `variable` y las demás columnas de `primaryKey`. Fije o agrupe todas esas columnas en cada consulta.
- Para sumar o descomponer, use las relaciones de la tabla (expresiones SQL válidas sobre la tabla pivotada por `variable`, como muestran las consultas de ejemplo).
- Tipo de cada variable: «partida» no se descompone en el cuadro; «total o saldo» se obtiene de otras partidas (el paquete guarda el valor publicado); «detalle parcial» cubre solo parte de su total; «indicador» es un cociente o porcentaje y no se suma.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Gasto de consumo final de la administración pública» en la tabla «PIB por tipo de gasto a precios constantes de 1990»:

```sql
select anio, valor, preliminar
from 'datos/macroeconomico/real/pib_tipo_gasto__miles_bs_1990/pib_gasto.parquet'
where variable = 'consumo_gobierno'
order by all;
```

Comprobar la relación PIB a precios de mercado = Gasto de consumo final de la administración pública + Gasto de consumo final de los hogares + Variación de existencias + Formación bruta de capital fijo + Exportaciones de bienes y servicios − Importaciones de bienes y servicios (se restan):

```sql
with t as (
  pivot (select anio, variable, valor
         from 'datos/macroeconomico/real/pib_tipo_gasto__miles_bs_1990/pib_gasto.parquet')
  on variable using first(valor)
)
select anio, pib as publicado, consumo_gobierno + consumo_hogares + variacion_existencias + formacion_bruta_capital_fijo + exportaciones - importaciones as calculado
from t
order by anio;
```

## Contenido de las tablas

### PIB por tipo de gasto a precios constantes de 1990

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

- PIB a precios de mercado = Gasto de consumo final de la administración pública + Gasto de consumo final de los hogares + Variación de existencias + Formación bruta de capital fijo + Exportaciones de bienes y servicios − Importaciones de bienes y servicios (se restan). Se cumple en los 45 casos con datos.
  Fórmula: `pib = consumo_gobierno + consumo_hogares + variacion_existencias + formacion_bruta_capital_fijo + exportaciones - importaciones`

## De dónde viene

Es el cuadro `c01010106` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01010106.htm). La fuente lo actualizó el 2026-10-18 y se descargó el 2026-11-29.

El cuadro cita:

- Fuente: Instituto Nacional de Estadística (INE).

Las partidas, relaciones y notas están declaradas en `codigo/modelos/c01010106.yaml` y se leen con `codigo/extraccion/modelo.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
