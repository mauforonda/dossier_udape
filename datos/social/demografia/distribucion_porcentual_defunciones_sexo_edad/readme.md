# Distribución porcentual de defunciones según sexo y edad

## Qué es

Datos de 2000 a 2025. Cuadro contable en dos tablas, con partidas y relaciones comprobadas con los valores publicados.

|  |  |
| --- | --- |
| Periodo | 2000–2025, anual |
| Unidad | No declarada por la fuente |
| Territorio más detallado | nacional |
| Tema | social / demografía / estadísticas vitales |

### Tablas

- **Distribución de las defunciones por sexo** ([`por_sexo.parquet`](por_sexo.parquet), 2000–2025). Porcentaje de las defunciones de cada año que corresponde a hombres y a mujeres.
- **Distribución de las defunciones por edad, para cada sexo** ([`por_edad.parquet`](por_edad.parquet), 2000–2025). Porcentaje de las defunciones de cada sexo (y del total) que corresponde a cada grupo de edad. Cada sexo suma 100.

## Cómo usarlo

- Cuadro contable: sus partidas no forman un árbol de sumas. Hay saldos con signo, resultados en cadena y detalles parciales; use las relaciones declaradas en cada tabla.
- Cada tabla tiene su propio archivo parquet. No combine tablas distintas: usan metodologías o estructuras diferentes.
- Cada fila es un valor identificado por `anio`, `variable` y las demás columnas de `primaryKey`. Fije o agrupe todas esas columnas en cada consulta.
- Para sumar o descomponer, use las relaciones de la tabla (expresiones SQL válidas sobre la tabla pivotada por `variable`, como muestran las consultas de ejemplo).
- Tipo de cada variable: «partida» no se descompone en el cuadro; «total o saldo» se obtiene de otras partidas (el paquete guarda el valor publicado); «detalle parcial» cubre solo parte de su total; «indicador» es un cociente o porcentaje y no se suma.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Porcentaje de las defunciones» en la tabla «Distribución de las defunciones por sexo»:

```sql
select anio, sexo, valor, preliminar
from 'datos/social/demografia/distribucion_porcentual_defunciones_sexo_edad/por_sexo.parquet'
where variable = 'porcentaje'
order by all;
```

Comprobar la relación Total = Hombres + Mujeres:

```sql
with t as (
  pivot (select anio, variable, sexo, valor
         from 'datos/social/demografia/distribucion_porcentual_defunciones_sexo_edad/por_sexo.parquet')
  on sexo using first(valor)
)
select anio, variable, total as publicado, hombres + mujeres as calculado
from t
order by anio, variable;
```

Serie de «Porcentaje de las defunciones del sexo» en la tabla «Distribución de las defunciones por edad, para cada sexo»:

```sql
select anio, sexo, edad, valor, preliminar
from 'datos/social/demografia/distribucion_porcentual_defunciones_sexo_edad/por_edad.parquet'
where variable = 'porcentaje'
order by all;
```

Comprobar la relación Todas las edades = 0 años + 1 año + 2 años + 3 años + 4 años + 5 a 9 años + 10 a 19 años + 20 a 29 años + 30 a 39 años + 40 a 49 años + 50 a 59 años + 60 años o más + Edad sin especificar:

```sql
with t as (
  pivot (select anio, variable, sexo, edad, valor
         from 'datos/social/demografia/distribucion_porcentual_defunciones_sexo_edad/por_edad.parquet')
  on edad using first(valor)
)
select anio, variable, sexo, total as publicado, e0 + e1 + e2 + e3 + e4 + e5_9 + e10_19 + e20_29 + e30_39 + e40_49 + e50_59 + e60_mas + sin_especificar as calculado
from t
order by anio, variable, sexo;
```

## Contenido de las tablas

### Distribución de las defunciones por sexo

Archivo [`por_sexo.parquet`](por_sexo.parquet), con 78 valores de 2000 a 2025. El año 2025 es preliminar. Cada valor se identifica por `anio`, `variable`, `sexo`.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año. |
| `variable` | string | Partida del cuadro. Su nombre y tipo están en la lista de partidas (`x-variables`). |
| `sexo` | string | Desglose de la partida por `sexo`. Sus valores se listan debajo. |
| `valor` | number | Valor publicado en la unidad del paquete. |
| `preliminar` | boolean | La fuente marca el año como preliminar. |

Valores de `sexo`: `total` (Total), `hombres` (Hombres), `mujeres` (Mujeres).

#### Partidas

| Nombre | Variable | Tipo | `sexo` | Notas |
| --- | --- | --- | --- | --- |
| Porcentaje de las defunciones | `porcentaje` | partida | Total, Hombres, Mujeres |  |

#### Relaciones entre partidas

Cada relación se comprobó con los valores publicados.

- Total = Hombres + Mujeres. Vale para cada partida, entre sus valores de `sexo`. Se cumple en los 26 casos con datos.
  Fórmula: `total = hombres + mujeres`

### Distribución de las defunciones por edad, para cada sexo

Archivo [`por_edad.parquet`](por_edad.parquet), con 1092 valores de 2000 a 2025. El año 2025 es preliminar. Cada valor se identifica por `anio`, `variable`, `sexo`, `edad`.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año. |
| `variable` | string | Partida del cuadro. Su nombre y tipo están en la lista de partidas (`x-variables`). |
| `sexo` | string | Desglose de la partida por `sexo`. Sus valores se listan debajo. |
| `edad` | string | Desglose de la partida por `edad`. Sus valores se listan debajo. |
| `valor` | number | Valor publicado en la unidad del paquete. |
| `preliminar` | boolean | La fuente marca el año como preliminar. |

Valores de `sexo`: `total` (Total), `hombres` (Hombres), `mujeres` (Mujeres).

Valores de `edad`: `total` (Todas las edades), `e0` (0 años), `e1` (1 año), `e2` (2 años), `e3` (3 años), `e4` (4 años), `e5_9` (5 a 9 años), `e10_19` (10 a 19 años), `e20_29` (20 a 29 años), `e30_39` (30 a 39 años), `e40_49` (40 a 49 años), `e50_59` (50 a 59 años), `e60_mas` (60 años o más), `sin_especificar` (Edad sin especificar).

#### Partidas

| Nombre | Variable | Tipo | `sexo` | `edad` | Notas |
| --- | --- | --- | --- | --- | --- |
| Porcentaje de las defunciones del sexo | `porcentaje` | partida | Total, Hombres, Mujeres | Total, 0 años, 1 año, 2 años, 3 años, 4 años, 5 a 9 años, 10 a 19 años, 20 a 29 años, 30 a 39 años, 40 a 49 años, 50 a 59 años, 60 años o más, Edad sin especificar |  |

#### Relaciones entre partidas

Cada relación se comprobó con los valores publicados.

- Todas las edades = 0 años + 1 año + 2 años + 3 años + 4 años + 5 a 9 años + 10 a 19 años + 20 a 29 años + 30 a 39 años + 40 a 49 años + 50 a 59 años + 60 años o más + Edad sin especificar. Vale para cada partida, entre sus valores de `edad`. Se cumple en los 78 casos con datos.
  Fórmula: `total = e0 + e1 + e2 + e3 + e4 + e5_9 + e10_19 + e20_29 + e30_39 + e40_49 + e50_59 + e60_mas + sin_especificar`

## De dónde viene

Es el cuadro `c03010208` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03010208.htm). La fuente lo actualizó el 2026-09-30 y se descargó el 2026-11-29.

El cuadro cita:

- Fuente: Órgano Electoral Plurinacional (OEP) - Servicio de Registro Cívico (SERECI).

Las partidas, relaciones y notas están declaradas en `codigo/modelos/c03010208.yaml` y se leen con `codigo/extraccion/modelo.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
