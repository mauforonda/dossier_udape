# Oferta y demanda final a precios constantes

## Qué es

Datos de 1980 a 2024, en estructura porcentual. Cuadro contable en una tabla, con partidas y relaciones comprobadas con los valores publicados.

|  |  |
| --- | --- |
| Periodo | 1980–2024, anual |
| Unidad | Estructura porcentual |
| Territorio más detallado | nacional |
| Tema | macroeconómico / real / producto interno bruto |

### Tablas

- **Estructura porcentual de la oferta y demanda final a precios constantes** ([`oferta_demanda.parquet`](oferta_demanda.parquet), 1980–2024). Oferta final (PIB más importaciones) y demanda final (consumo, inversión y exportaciones), con base 1990. La oferta final es igual a la demanda final. Cada valor es el porcentaje de la oferta final.

## Cómo usarlo

- Cuadro contable: sus partidas no forman un árbol de sumas. Hay saldos con signo, resultados en cadena y detalles parciales; use las relaciones declaradas en cada tabla.
- Cada tabla tiene su propio archivo parquet. No combine tablas distintas: usan metodologías o estructuras diferentes.
- Cada fila es un valor identificado por `anio`, `variable` y las demás columnas de `primaryKey`. Fije o agrupe todas esas columnas en cada consulta.
- Para sumar o descomponer, use las relaciones de la tabla (expresiones SQL válidas sobre la tabla pivotada por `variable`, como muestran las consultas de ejemplo).
- Tipo de cada variable: «partida» no se descompone en el cuadro; «total o saldo» se obtiene de otras partidas (el paquete guarda el valor publicado); «detalle parcial» cubre solo parte de su total; «indicador» es un cociente o porcentaje y no se suma.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Oferta final» en la tabla «Estructura porcentual de la oferta y demanda final a precios constantes»:

```sql
select anio, valor, preliminar
from 'datos/macroeconomico/real/oferta_demanda_final_precios_constantes/oferta_demanda.parquet'
where variable = 'oferta_final'
order by all;
```

Comprobar la relación Oferta final = Producto interno bruto + Importaciones de bienes y servicios:

```sql
with t as (
  pivot (select anio, variable, valor
         from 'datos/macroeconomico/real/oferta_demanda_final_precios_constantes/oferta_demanda.parquet')
  on variable using first(valor)
)
select anio, oferta_final as publicado, pib + importaciones as calculado
from t
order by anio;
```

## Contenido de las tablas

### Estructura porcentual de la oferta y demanda final a precios constantes

Archivo [`oferta_demanda.parquet`](oferta_demanda.parquet), con 450 valores de 1980 a 2024. Los años 2017, 2018, 2019, 2020, 2021, 2022, 2023 y 2024 son preliminares. Cada valor se identifica por `anio`, `variable`.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año. |
| `variable` | string | Partida del cuadro. Su nombre y tipo están en la lista de partidas (`x-variables`). |
| `valor` | number | Valor publicado en la unidad del paquete. |
| `preliminar` | boolean | La fuente marca el año como preliminar. |

#### Partidas

| Nombre | Variable | Tipo | Notas |
| --- | --- | --- | --- |
| Oferta final | `oferta_final` | total o saldo |  |
| Producto interno bruto | `pib` | partida |  |
| Importaciones de bienes y servicios | `importaciones` | partida |  |
| Demanda final | `demanda_final` | total o saldo |  |
| Consumo final | `consumo_final` | total o saldo |  |
| Gasto de consumo público | `consumo_gobierno` | partida |  |
| Gasto de consumo privado | `consumo_hogares` | partida |  |
| Variación de existencias | `variacion_existencias` | partida |  |
| Formación bruta de capital fijo | `formacion_bruta_capital_fijo` | partida |  |
| Exportaciones de bienes y servicios | `exportaciones` | partida |  |

#### Relaciones entre partidas

Cada relación se comprobó con los valores publicados.

- Oferta final = Producto interno bruto + Importaciones de bienes y servicios. Se cumple en los 45 casos con datos.
  Fórmula: `oferta_final = pib + importaciones`
- Demanda final = Consumo final + Variación de existencias + Formación bruta de capital fijo + Exportaciones de bienes y servicios. Se cumple en los 45 casos con datos.
  Fórmula: `demanda_final = consumo_final + variacion_existencias + formacion_bruta_capital_fijo + exportaciones`
- Consumo final = Gasto de consumo público + Gasto de consumo privado. Se cumple en los 45 casos con datos.
  Fórmula: `consumo_final = consumo_gobierno + consumo_hogares`
- Oferta final = Demanda final. Se cumple en los 45 casos con datos.
  Fórmula: `oferta_final = demanda_final`

## De dónde viene

Es el cuadro `c01010113` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01010113.htm). La fuente lo actualizó el 2025-08-28 y se descargó el 2026-11-29.

El cuadro cita:

- Fuente: Instituto Nacional de Estadística (INE).

Las partidas, relaciones y notas están declaradas en `codigo/modelos/c01010113.yaml` y se leen con `codigo/extraccion/modelo.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
