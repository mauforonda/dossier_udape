# PASIVOS DEL SISTEMA BANCARIO (Segunda Parte)

## Qué es

Datos de 1980 a 2025, en miles de bolivianos. Cuadro contable en cuatro tablas, con partidas y relaciones comprobadas con los valores publicados.

|  |  |
| --- | --- |
| Periodo | 1980–2025, mensual |
| Unidad | En miles de bolivianos |
| Territorio más detallado | nacional |
| Tema | macroeconómico / monetario / base y variables monetarias |

### Tablas

- **Pasivos del sistema bancario, segunda parte (1980–2003)** ([`pasivos_1980_2003.parquet`](pasivos_1980_2003.parquet), 1989–2003). Pasivos del sistema bancario consolidado que no son obligaciones con el sector privado (vea la primera parte): depósitos del sector público por moneda, depósitos de organismos internacionales, obligaciones externas de mediano y largo plazo, otras cuentas y capital y reservas, en miles de bolivianos. Hasta 1988 o 1989 hay un dato por año, a fin de año; después, uno por mes y el promedio del año. Las cifras anuales están en la tabla `pasivos_1980_2003_anual`.
- **Pasivos del sistema bancario, segunda parte (1980–2003): cifras anuales** ([`pasivos_1980_2003_anual.parquet`](pasivos_1980_2003_anual.parquet), 1980–2003). Pasivos del sistema bancario consolidado que no son obligaciones con el sector privado (vea la primera parte): depósitos del sector público por moneda, depósitos de organismos internacionales, obligaciones externas de mediano y largo plazo, otras cuentas y capital y reservas, en miles de bolivianos. Hasta 1988 o 1989 hay un dato por año, a fin de año; después, uno por mes y el promedio del año. Una cifra por año: el saldo a fin de año o el promedio del año, según la columna `dato`.
- **Pasivos del sistema bancario, segunda parte (desde 2004)** ([`pasivos_2004.parquet`](pasivos_2004.parquet), 2004–2025). Pasivos del sistema bancario consolidado que no son obligaciones con el sector privado (vea la primera parte): depósitos del sector público por moneda, depósitos de organismos internacionales, obligaciones externas de mediano y largo plazo, otras cuentas y capital y reservas, en miles de bolivianos. Hasta 1988 o 1989 hay un dato por año, a fin de año; después, uno por mes y el promedio del año. Las cifras anuales están en la tabla `pasivos_2004_anual`.
- **Pasivos del sistema bancario, segunda parte (desde 2004): cifras anuales** ([`pasivos_2004_anual.parquet`](pasivos_2004_anual.parquet), 2004–2025). Pasivos del sistema bancario consolidado que no son obligaciones con el sector privado (vea la primera parte): depósitos del sector público por moneda, depósitos de organismos internacionales, obligaciones externas de mediano y largo plazo, otras cuentas y capital y reservas, en miles de bolivianos. Hasta 1988 o 1989 hay un dato por año, a fin de año; después, uno por mes y el promedio del año. Una cifra por año: el saldo a fin de año o el promedio del año, según la columna `dato`.

## Cómo usarlo

- Cuadro contable: sus partidas no forman un árbol de sumas. Hay saldos con signo, resultados en cadena y detalles parciales; use las relaciones declaradas en cada tabla.
- Cada tabla tiene su propio archivo parquet. No combine tablas distintas: usan metodologías o estructuras diferentes.
- Cada fila es un valor identificado por `anio`, `variable` y las demás columnas de `primaryKey`. Fije o agrupe todas esas columnas en cada consulta.
- Para sumar o descomponer, use las relaciones de la tabla (expresiones SQL válidas sobre la tabla pivotada por `variable`, como muestran las consultas de ejemplo).
- Tipo de cada variable: «partida» no se descompone en el cuadro; «total o saldo» se obtiene de otras partidas (el paquete guarda el valor publicado); «detalle parcial» cubre solo parte de su total; «indicador» es un cociente o porcentaje y no se suma.

### Advertencias

- En «Pasivos del sistema bancario, segunda parte (desde 2004): cifras anuales», la relación Total = Moneda nacional (MN) + Unidad de Fomento a la Vivienda (UFV) + Moneda extranjera (ME) + MN con mantenimiento de valor (CMV) no se cumple en 2005. Es una diferencia de la fuente; el paquete conserva los valores publicados.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Depósitos del sector público» en la tabla «Pasivos del sistema bancario, segunda parte (1980–2003)»:

```sql
select anio, moneda, mes, dato, valor, preliminar
from 'datos/macroeconomico/monetario/pasivos_sistema_bancario_segunda_parte/pasivos_1980_2003.parquet'
where variable = 'depositos_sector_publico'
order by all;
```

Comprobar la relación Total = Moneda nacional (MN) + Moneda extranjera (ME) + MN con mantenimiento de valor (CMV):

```sql
with t as (
  pivot (select anio, variable, mes, dato, moneda, valor
         from 'datos/macroeconomico/monetario/pasivos_sistema_bancario_segunda_parte/pasivos_1980_2003.parquet')
  on moneda using first(valor)
)
select anio, variable, mes, dato, total as publicado, mn + me + cmv as calculado
from t
order by anio, variable, mes, dato;
```

Serie de «Depósitos del sector público» en la tabla «Pasivos del sistema bancario, segunda parte (1980–2003): cifras anuales»:

```sql
select anio, moneda, dato, valor, preliminar
from 'datos/macroeconomico/monetario/pasivos_sistema_bancario_segunda_parte/pasivos_1980_2003_anual.parquet'
where variable = 'depositos_sector_publico'
order by all;
```

Comprobar la relación Total = Moneda nacional (MN) + Moneda extranjera (ME) + MN con mantenimiento de valor (CMV):

```sql
with t as (
  pivot (select anio, variable, dato, moneda, valor
         from 'datos/macroeconomico/monetario/pasivos_sistema_bancario_segunda_parte/pasivos_1980_2003_anual.parquet')
  on moneda using first(valor)
)
select anio, variable, dato, total as publicado, mn + me + cmv as calculado
from t
order by anio, variable, dato;
```

Serie de «Depósitos del sector público» en la tabla «Pasivos del sistema bancario, segunda parte (desde 2004)»:

```sql
select anio, moneda, mes, dato, valor, preliminar
from 'datos/macroeconomico/monetario/pasivos_sistema_bancario_segunda_parte/pasivos_2004.parquet'
where variable = 'depositos_sector_publico'
order by all;
```

Comprobar la relación Total = Moneda nacional (MN) + Unidad de Fomento a la Vivienda (UFV) + Moneda extranjera (ME) + MN con mantenimiento de valor (CMV):

```sql
with t as (
  pivot (select anio, variable, mes, dato, moneda, valor
         from 'datos/macroeconomico/monetario/pasivos_sistema_bancario_segunda_parte/pasivos_2004.parquet')
  on moneda using first(valor)
)
select anio, variable, mes, dato, total as publicado, mn + ufv + me + cmv as calculado
from t
order by anio, variable, mes, dato;
```

Serie de «Depósitos del sector público» en la tabla «Pasivos del sistema bancario, segunda parte (desde 2004): cifras anuales»:

```sql
select anio, moneda, dato, valor, preliminar
from 'datos/macroeconomico/monetario/pasivos_sistema_bancario_segunda_parte/pasivos_2004_anual.parquet'
where variable = 'depositos_sector_publico'
order by all;
```

Comprobar la relación Total = Moneda nacional (MN) + Unidad de Fomento a la Vivienda (UFV) + Moneda extranjera (ME) + MN con mantenimiento de valor (CMV):

```sql
with t as (
  pivot (select anio, variable, dato, moneda, valor
         from 'datos/macroeconomico/monetario/pasivos_sistema_bancario_segunda_parte/pasivos_2004_anual.parquet')
  on moneda using first(valor)
)
select anio, variable, dato, total as publicado, mn + ufv + me + cmv as calculado
from t
order by anio, variable, dato;
```

## Contenido de las tablas

### Pasivos del sistema bancario, segunda parte (1980–2003)

Archivo [`pasivos_1980_2003.parquet`](pasivos_1980_2003.parquet), con 1440 valores de 1989 a 2003. Cada valor se identifica por `anio`, `mes`, `variable`, `moneda`, `dato`.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año. |
| `variable` | string | Partida del cuadro. Su nombre y tipo están en la lista de partidas (`x-variables`). |
| `moneda` | string | Desglose de la partida por `moneda`. Sus valores se listan debajo. |
| `mes` | integer | Mes (1 = enero, 12 = diciembre). |
| `dato` | string | Desglose por `dato`, que en la hoja va en las columnas. Sus valores se listan debajo. |
| `valor` | number | Valor publicado en la unidad del paquete. |
| `preliminar` | boolean | La fuente marca el año como preliminar. |

Valores de `moneda`: `total` (Total), `mn` (Moneda nacional (MN)), `me` (Moneda extranjera (ME)), `cmv` (MN con mantenimiento de valor (CMV)).

Valores de `dato`: `saldo` (Saldo a fin de periodo).

Notas de la fuente:

- Monetario, Especializados, FONDESIF y NAFIBO.
- Incluye depósitos restringidos.
- Incluye Cuentas netas de resultados.
- Hasta 1984 las cifras están expresadas en millones de Pesos Bolivianos.

#### Partidas

| Nombre | Variable | Tipo | `moneda` | Notas |
| --- | --- | --- | --- | --- |
| Depósitos del sector público | `depositos_sector_publico` | partida | Total, Moneda nacional (MN), Moneda extranjera (ME), MN con mantenimiento de valor (CMV) |  |
| Depósitos de organismos internacionales | `depositos_organismos_internacionales` | partida | Total |  |
| Obligaciones con el exterior a mediano y largo plazo | `obligaciones_exterior_mlp` | partida | Total |  |
| Otras cuentas de pasivo | `otras_cuentas_pasivo` | partida | Total |  |
| Capital y reservas | `capital_reservas` | partida | Total |  |

#### Relaciones entre partidas

Cada relación se comprobó con los valores publicados.

- Total = Moneda nacional (MN) + Moneda extranjera (ME) + MN con mantenimiento de valor (CMV). Vale para cada partida, entre sus valores de `moneda`. Se cumple en los 180 casos con datos.
  Fórmula: `total = mn + me + cmv`

### Pasivos del sistema bancario, segunda parte (1980–2003): cifras anuales

Archivo [`pasivos_1980_2003_anual.parquet`](pasivos_1980_2003_anual.parquet), con 200 valores de 1980 a 2003. Cada valor se identifica por `anio`, `variable`, `moneda`, `dato`.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año. |
| `variable` | string | Partida del cuadro. Su nombre y tipo están en la lista de partidas (`x-variables`). |
| `moneda` | string | Desglose de la partida por `moneda`. Sus valores se listan debajo. |
| `dato` | string | Desglose por `dato`, que en la hoja va en las columnas. Sus valores se listan debajo. |
| `valor` | number | Valor publicado en la unidad del paquete. |
| `preliminar` | boolean | La fuente marca el año como preliminar. |

Valores de `moneda`: `total` (Total), `mn` (Moneda nacional (MN)), `me` (Moneda extranjera (ME)), `cmv` (MN con mantenimiento de valor (CMV)).

Valores de `dato`: `promedio` (Promedio del año), `saldo` (Saldo a fin de periodo).

Notas de la fuente:

- Monetario, Especializados, FONDESIF y NAFIBO.
- Incluye depósitos restringidos.
- Incluye Cuentas netas de resultados.
- Hasta 1984 las cifras están expresadas en millones de Pesos Bolivianos.

#### Partidas

| Nombre | Variable | Tipo | `moneda` | Notas |
| --- | --- | --- | --- | --- |
| Depósitos del sector público | `depositos_sector_publico` | partida | Total, Moneda nacional (MN), Moneda extranjera (ME), MN con mantenimiento de valor (CMV) |  |
| Depósitos de organismos internacionales | `depositos_organismos_internacionales` | partida | Total |  |
| Obligaciones con el exterior a mediano y largo plazo | `obligaciones_exterior_mlp` | partida | Total |  |
| Otras cuentas de pasivo | `otras_cuentas_pasivo` | partida | Total |  |
| Capital y reservas | `capital_reservas` | partida | Total |  |

#### Relaciones entre partidas

Cada relación se comprobó con los valores publicados.

- Total = Moneda nacional (MN) + Moneda extranjera (ME) + MN con mantenimiento de valor (CMV). Vale para cada partida, entre sus valores de `moneda`. Se cumple en los 25 casos con datos.
  Fórmula: `total = mn + me + cmv`

### Pasivos del sistema bancario, segunda parte (desde 2004)

Archivo [`pasivos_2004.parquet`](pasivos_2004.parquet), con 2359 valores de 2004 a 2025. Cada valor se identifica por `anio`, `mes`, `variable`, `moneda`, `dato`.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año. |
| `variable` | string | Partida del cuadro. Su nombre y tipo están en la lista de partidas (`x-variables`). |
| `moneda` | string | Desglose de la partida por `moneda`. Sus valores se listan debajo. |
| `mes` | integer | Mes (1 = enero, 12 = diciembre). |
| `dato` | string | Desglose por `dato`, que en la hoja va en las columnas. Sus valores se listan debajo. |
| `valor` | number | Valor publicado en la unidad del paquete. |
| `preliminar` | boolean | La fuente marca el año como preliminar. |

Valores de `moneda`: `total` (Total), `mn` (Moneda nacional (MN)), `me` (Moneda extranjera (ME)), `cmv` (MN con mantenimiento de valor (CMV)), `ufv` (Unidad de Fomento a la Vivienda (UFV)).

Valores de `dato`: `saldo` (Saldo a fin de periodo).

Notas de la fuente:

- Monetario, Especializados, FONDESIF y NAFIBO.
- Incluye depósitos restringidos.
- Incluye Cuentas netas de resultados.
- Hasta 1984 las cifras están expresadas en millones de Pesos Bolivianos.

#### Partidas

| Nombre | Variable | Tipo | `moneda` | Notas |
| --- | --- | --- | --- | --- |
| Depósitos del sector público | `depositos_sector_publico` | partida | Total, Moneda nacional (MN), Unidad de Fomento a la Vivienda (UFV), Moneda extranjera (ME), MN con mantenimiento de valor (CMV) |  |
| Depósitos de organismos internacionales | `depositos_organismos_internacionales` | partida | Total |  |
| Obligaciones con el exterior a mediano y largo plazo | `obligaciones_exterior_mlp` | partida | Total |  |
| Otras cuentas de pasivo | `otras_cuentas_pasivo` | partida | Total |  |
| Capital y reservas | `capital_reservas` | partida | Total |  |

#### Relaciones entre partidas

Cada relación se comprobó con los valores publicados.

- Total = Moneda nacional (MN) + Unidad de Fomento a la Vivienda (UFV) + Moneda extranjera (ME) + MN con mantenimiento de valor (CMV). Vale para cada partida, entre sus valores de `moneda`. Se cumple en los 264 casos con datos.
  Fórmula: `total = mn + ufv + me + cmv`

### Pasivos del sistema bancario, segunda parte (desde 2004): cifras anuales

Archivo [`pasivos_2004_anual.parquet`](pasivos_2004_anual.parquet), con 197 valores de 2004 a 2025. Cada valor se identifica por `anio`, `variable`, `moneda`, `dato`.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año. |
| `variable` | string | Partida del cuadro. Su nombre y tipo están en la lista de partidas (`x-variables`). |
| `moneda` | string | Desglose de la partida por `moneda`. Sus valores se listan debajo. |
| `dato` | string | Desglose por `dato`, que en la hoja va en las columnas. Sus valores se listan debajo. |
| `valor` | number | Valor publicado en la unidad del paquete. |
| `preliminar` | boolean | La fuente marca el año como preliminar. |

Valores de `moneda`: `total` (Total), `mn` (Moneda nacional (MN)), `me` (Moneda extranjera (ME)), `cmv` (MN con mantenimiento de valor (CMV)), `ufv` (Unidad de Fomento a la Vivienda (UFV)).

Valores de `dato`: `promedio` (Promedio del año).

Notas de la fuente:

- Monetario, Especializados, FONDESIF y NAFIBO.
- Incluye depósitos restringidos.
- Incluye Cuentas netas de resultados.
- Hasta 1984 las cifras están expresadas en millones de Pesos Bolivianos.

#### Partidas

| Nombre | Variable | Tipo | `moneda` | Notas |
| --- | --- | --- | --- | --- |
| Depósitos del sector público | `depositos_sector_publico` | partida | Total, Moneda nacional (MN), Unidad de Fomento a la Vivienda (UFV), Moneda extranjera (ME), MN con mantenimiento de valor (CMV) |  |
| Depósitos de organismos internacionales | `depositos_organismos_internacionales` | partida | Total |  |
| Obligaciones con el exterior a mediano y largo plazo | `obligaciones_exterior_mlp` | partida | Total |  |
| Otras cuentas de pasivo | `otras_cuentas_pasivo` | partida | Total |  |
| Capital y reservas | `capital_reservas` | partida | Total |  |

#### Relaciones entre partidas

Cada relación se comprobó con los valores publicados.

- Total = Moneda nacional (MN) + Unidad de Fomento a la Vivienda (UFV) + Moneda extranjera (ME) + MN con mantenimiento de valor (CMV). Vale para cada partida, entre sus valores de `moneda`. No se cumple en 1 de 22 casos: 2005 (Depósitos del sector público, Promedio del año): publicado 6.813.133, calculado 6.913.405.
  Fórmula: `total = mn + ufv + me + cmv`

## De dónde viene

Es el cuadro `c01040109` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01040109.htm). La fuente lo actualizó el 2026-09-30 y se descargó el 2026-11-29.

El cuadro cita:

- Fuente: Banco Central de Bolivia (BCB).

Las partidas, relaciones y notas están declaradas en `codigo/modelos/c01040109.yaml` y se leen con `codigo/extraccion/modelo.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
