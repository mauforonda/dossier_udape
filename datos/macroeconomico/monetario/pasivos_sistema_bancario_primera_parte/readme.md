# PASIVOS DEL SISTEMA BANCARIO (Primera Parte)

## Qué es

Datos de 1980 a 2025, en miles de bolivianos. Cuadro contable en cuatro tablas, con partidas y relaciones comprobadas con los valores publicados.

|  |  |
| --- | --- |
| Periodo | 1980–2025, mensual |
| Unidad | En miles de bolivianos |
| Territorio más detallado | nacional |
| Tema | macroeconómico / monetario / base y variables monetarias |

### Tablas

- **Pasivos del sistema bancario (1980–1999)** ([`pasivos_1980_1999.parquet`](pasivos_1980_1999.parquet), 1989–1999). Obligaciones del sistema bancario con el sector privado: medio circulante (billetes y monedas en poder del público y depósitos a la vista) y cuasidinero (caja de ahorro, plazo fijo y otras obligaciones), por moneda, en miles de bolivianos. Hasta 1988 hay un dato por año, a fin de año; desde 1989, uno por mes y el promedio del año. Las cifras anuales están en la tabla `pasivos_1980_1999_anual`.
- **Pasivos del sistema bancario (1980–1999): cifras anuales** ([`pasivos_1980_1999_anual.parquet`](pasivos_1980_1999_anual.parquet), 1980–1999). Obligaciones del sistema bancario con el sector privado: medio circulante (billetes y monedas en poder del público y depósitos a la vista) y cuasidinero (caja de ahorro, plazo fijo y otras obligaciones), por moneda, en miles de bolivianos. Hasta 1988 hay un dato por año, a fin de año; desde 1989, uno por mes y el promedio del año. Una cifra por año: el saldo a fin de año o el promedio del año, según la columna `dato`.
- **Pasivos del sistema bancario (desde 2000)** ([`pasivos_2000.parquet`](pasivos_2000.parquet), 2000–2025). Obligaciones del sistema bancario con el sector privado: medio circulante (billetes y monedas en poder del público y depósitos a la vista) y cuasidinero (caja de ahorro, plazo fijo y otras obligaciones), por moneda, en miles de bolivianos. Hasta 1988 hay un dato por año, a fin de año; desde 1989, uno por mes y el promedio del año. Las cifras anuales están en la tabla `pasivos_2000_anual`.
- **Pasivos del sistema bancario (desde 2000): cifras anuales** ([`pasivos_2000_anual.parquet`](pasivos_2000_anual.parquet), 2000–2025). Obligaciones del sistema bancario con el sector privado: medio circulante (billetes y monedas en poder del público y depósitos a la vista) y cuasidinero (caja de ahorro, plazo fijo y otras obligaciones), por moneda, en miles de bolivianos. Hasta 1988 hay un dato por año, a fin de año; desde 1989, uno por mes y el promedio del año. Una cifra por año: el saldo a fin de año o el promedio del año, según la columna `dato`.

## Cómo usarlo

- Cuadro contable: sus partidas no forman un árbol de sumas. Hay saldos con signo, resultados en cadena y detalles parciales; use las relaciones declaradas en cada tabla.
- Cada tabla tiene su propio archivo parquet. No combine tablas distintas: usan metodologías o estructuras diferentes.
- Cada fila es un valor identificado por `anio`, `variable` y las demás columnas de `primaryKey`. Fije o agrupe todas esas columnas en cada consulta.
- Para sumar o descomponer, use las relaciones de la tabla (expresiones SQL válidas sobre la tabla pivotada por `variable`, como muestran las consultas de ejemplo).
- Tipo de cada variable: «partida» no se descompone en el cuadro; «total o saldo» se obtiene de otras partidas (el paquete guarda el valor publicado); «detalle parcial» cubre solo parte de su total; «indicador» es un cociente o porcentaje y no se suma.

### Advertencias

- En «Pasivos del sistema bancario (desde 2000)», la relación Total = Moneda nacional (MN) + Moneda extranjera (ME) + Moneda nacional con mantenimiento de valor (CMV) + Unidad de Fomento a la Vivienda (UFV) no se cumple en 2005. Es una diferencia de la fuente; el paquete conserva los valores publicados.
- En «Pasivos del sistema bancario (desde 2000): cifras anuales», la relación Total = Moneda nacional (MN) + Moneda extranjera (ME) + Moneda nacional con mantenimiento de valor (CMV) + Unidad de Fomento a la Vivienda (UFV) no se cumple en 2002, 2004 y 2005. Es una diferencia de la fuente; el paquete conserva los valores publicados.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Medio circulante» en la tabla «Pasivos del sistema bancario (1980–1999)»:

```sql
select anio, moneda, mes, dato, valor, preliminar
from 'datos/macroeconomico/monetario/pasivos_sistema_bancario_primera_parte/pasivos_1980_1999.parquet'
where variable = 'medio_circulante'
order by all;
```

Comprobar la relación Medio circulante = Billetes y monedas en poder del público + Depósitos a la vista:

```sql
with t as (
  pivot (select anio, mes, dato, variable, valor
         from 'datos/macroeconomico/monetario/pasivos_sistema_bancario_primera_parte/pasivos_1980_1999.parquet'
         where moneda = 'total')
  on variable using first(valor)
)
select anio, mes, dato, medio_circulante as publicado, billetes_monedas + depositos_vista as calculado
from t
order by anio, mes, dato;
```

Serie de «Medio circulante» en la tabla «Pasivos del sistema bancario (1980–1999): cifras anuales»:

```sql
select anio, moneda, dato, valor, preliminar
from 'datos/macroeconomico/monetario/pasivos_sistema_bancario_primera_parte/pasivos_1980_1999_anual.parquet'
where variable = 'medio_circulante'
order by all;
```

Comprobar la relación Medio circulante = Billetes y monedas en poder del público + Depósitos a la vista:

```sql
with t as (
  pivot (select anio, dato, variable, valor
         from 'datos/macroeconomico/monetario/pasivos_sistema_bancario_primera_parte/pasivos_1980_1999_anual.parquet'
         where moneda = 'total')
  on variable using first(valor)
)
select anio, dato, medio_circulante as publicado, billetes_monedas + depositos_vista as calculado
from t
order by anio, dato;
```

Serie de «Medio circulante» en la tabla «Pasivos del sistema bancario (desde 2000)»:

```sql
select anio, moneda, mes, dato, valor, preliminar
from 'datos/macroeconomico/monetario/pasivos_sistema_bancario_primera_parte/pasivos_2000.parquet'
where variable = 'medio_circulante'
order by all;
```

Comprobar la relación Medio circulante = Billetes y monedas en poder del público + Depósitos a la vista:

```sql
with t as (
  pivot (select anio, mes, dato, variable, valor
         from 'datos/macroeconomico/monetario/pasivos_sistema_bancario_primera_parte/pasivos_2000.parquet'
         where moneda = 'total')
  on variable using first(valor)
)
select anio, mes, dato, medio_circulante as publicado, billetes_monedas + depositos_vista as calculado
from t
order by anio, mes, dato;
```

Serie de «Medio circulante» en la tabla «Pasivos del sistema bancario (desde 2000): cifras anuales»:

```sql
select anio, moneda, dato, valor, preliminar
from 'datos/macroeconomico/monetario/pasivos_sistema_bancario_primera_parte/pasivos_2000_anual.parquet'
where variable = 'medio_circulante'
order by all;
```

Comprobar la relación Medio circulante = Billetes y monedas en poder del público + Depósitos a la vista:

```sql
with t as (
  pivot (select anio, dato, variable, valor
         from 'datos/macroeconomico/monetario/pasivos_sistema_bancario_primera_parte/pasivos_2000_anual.parquet'
         where moneda = 'total')
  on variable using first(valor)
)
select anio, dato, medio_circulante as publicado, billetes_monedas + depositos_vista as calculado
from t
order by anio, dato;
```

## Contenido de las tablas

### Pasivos del sistema bancario (1980–1999)

Archivo [`pasivos_1980_1999.parquet`](pasivos_1980_1999.parquet), con 2505 valores de 1989 a 1999. Cada valor se identifica por `anio`, `mes`, `variable`, `moneda`, `dato`.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año. |
| `variable` | string | Partida del cuadro. Su nombre y tipo están en la lista de partidas (`x-variables`). |
| `moneda` | string | Desglose de la partida por `moneda`. Sus valores se listan debajo. |
| `mes` | integer | Mes (1 = enero, 12 = diciembre). |
| `dato` | string | Desglose por `dato`, que en la hoja va en las columnas. Sus valores se listan debajo. |
| `valor` | number | Valor publicado en la unidad del paquete. |
| `preliminar` | boolean | La fuente marca el año como preliminar. |

Valores de `moneda`: `total` (Total), `mn` (Moneda nacional (MN)), `me` (Moneda extranjera (ME)), `cmv` (Moneda nacional con mantenimiento de valor (CMV)).

Valores de `dato`: `saldo` (Saldo a fin de periodo).

Notas de la fuente:

- Monetario, Especializados, FONDESIF y NAFIBO.
- Hasta noviembre de 1987 esta cuenta estaba conformada solamente por cuentas corrientes, después se agregaron los depósitos vista y cheques certificados.
- Incluye Certificados de Devolución de Depósitos (CDD).
- Hasta 1984 las cifras están expresadas en millones de Pesos Bolivianos.

#### Partidas

| Nombre | Variable | Tipo | `moneda` | Notas |
| --- | --- | --- | --- | --- |
| Medio circulante | `medio_circulante` | total o saldo | Total |  |
| Billetes y monedas en poder del público | `billetes_monedas` | partida | Total |  |
| Depósitos a la vista | `depositos_vista` | partida | Total, Moneda nacional (MN), Moneda extranjera (ME), Moneda nacional con mantenimiento de valor (CMV) |  |
| Cuasidinero | `cuasidinero` | total o saldo | Total |  |
| Depósitos en caja de ahorro | `depositos_ahorro` | partida | Total, Moneda nacional (MN), Moneda extranjera (ME), Moneda nacional con mantenimiento de valor (CMV) |  |
| Depósitos a plazo fijo | `depositos_plazo_fijo` | partida | Total, Moneda nacional (MN), Moneda extranjera (ME), Moneda nacional con mantenimiento de valor (CMV) |  |
| Otras obligaciones | `otras_obligaciones` | partida | Total, Moneda nacional (MN), Moneda extranjera (ME), Moneda nacional con mantenimiento de valor (CMV) |  |

#### Relaciones entre partidas

Cada relación se comprobó con los valores publicados.

- Medio circulante = Billetes y monedas en poder del público + Depósitos a la vista. Solo para «Total». Se cumple en los 132 casos con datos.
  Fórmula: `medio_circulante = billetes_monedas + depositos_vista`
- Cuasidinero = Depósitos en caja de ahorro + Depósitos a plazo fijo + Otras obligaciones. Solo para «Total». Se cumple en los 132 casos con datos.
  Fórmula: `cuasidinero = depositos_ahorro + depositos_plazo_fijo + otras_obligaciones`
- Total = Moneda nacional (MN) + Moneda extranjera (ME) + Moneda nacional con mantenimiento de valor (CMV). Vale para cada partida, entre sus valores de `moneda`. Se cumple en los 528 casos con datos.
  Fórmula: `total = mn + me + cmv`

### Pasivos del sistema bancario (1980–1999): cifras anuales

Archivo [`pasivos_1980_1999_anual.parquet`](pasivos_1980_1999_anual.parquet), con 399 valores de 1980 a 1999. Cada valor se identifica por `anio`, `variable`, `moneda`, `dato`.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año. |
| `variable` | string | Partida del cuadro. Su nombre y tipo están en la lista de partidas (`x-variables`). |
| `moneda` | string | Desglose de la partida por `moneda`. Sus valores se listan debajo. |
| `dato` | string | Desglose por `dato`, que en la hoja va en las columnas. Sus valores se listan debajo. |
| `valor` | number | Valor publicado en la unidad del paquete. |
| `preliminar` | boolean | La fuente marca el año como preliminar. |

Valores de `moneda`: `total` (Total), `mn` (Moneda nacional (MN)), `me` (Moneda extranjera (ME)), `cmv` (Moneda nacional con mantenimiento de valor (CMV)).

Valores de `dato`: `promedio` (Promedio del año), `saldo` (Saldo a fin de periodo).

Notas de la fuente:

- Monetario, Especializados, FONDESIF y NAFIBO.
- Hasta noviembre de 1987 esta cuenta estaba conformada solamente por cuentas corrientes, después se agregaron los depósitos vista y cheques certificados.
- Incluye Certificados de Devolución de Depósitos (CDD).
- Hasta 1984 las cifras están expresadas en millones de Pesos Bolivianos.

#### Partidas

| Nombre | Variable | Tipo | `moneda` | Notas |
| --- | --- | --- | --- | --- |
| Medio circulante | `medio_circulante` | total o saldo | Total |  |
| Billetes y monedas en poder del público | `billetes_monedas` | partida | Total |  |
| Depósitos a la vista | `depositos_vista` | partida | Total, Moneda nacional (MN), Moneda extranjera (ME), Moneda nacional con mantenimiento de valor (CMV) |  |
| Cuasidinero | `cuasidinero` | total o saldo | Total |  |
| Depósitos en caja de ahorro | `depositos_ahorro` | partida | Total, Moneda nacional (MN), Moneda extranjera (ME), Moneda nacional con mantenimiento de valor (CMV) |  |
| Depósitos a plazo fijo | `depositos_plazo_fijo` | partida | Total, Moneda nacional (MN), Moneda extranjera (ME), Moneda nacional con mantenimiento de valor (CMV) |  |
| Otras obligaciones | `otras_obligaciones` | partida | Total, Moneda nacional (MN), Moneda extranjera (ME), Moneda nacional con mantenimiento de valor (CMV) |  |

#### Relaciones entre partidas

Cada relación se comprobó con los valores publicados.

- Medio circulante = Billetes y monedas en poder del público + Depósitos a la vista. Solo para «Total». Se cumple en los 21 casos con datos.
  Fórmula: `medio_circulante = billetes_monedas + depositos_vista`
- Cuasidinero = Depósitos en caja de ahorro + Depósitos a plazo fijo + Otras obligaciones. Solo para «Total». Se cumple en los 21 casos con datos.
  Fórmula: `cuasidinero = depositos_ahorro + depositos_plazo_fijo + otras_obligaciones`
- Total = Moneda nacional (MN) + Moneda extranjera (ME) + Moneda nacional con mantenimiento de valor (CMV). Vale para cada partida, entre sus valores de `moneda`. Se cumple en los 84 casos con datos.
  Fórmula: `total = mn + me + cmv`

### Pasivos del sistema bancario (desde 2000)

Archivo [`pasivos_2000.parquet`](pasivos_2000.parquet), con 6646 valores de 2000 a 2025. Cada valor se identifica por `anio`, `mes`, `variable`, `moneda`, `dato`.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año. |
| `variable` | string | Partida del cuadro. Su nombre y tipo están en la lista de partidas (`x-variables`). |
| `moneda` | string | Desglose de la partida por `moneda`. Sus valores se listan debajo. |
| `mes` | integer | Mes (1 = enero, 12 = diciembre). |
| `dato` | string | Desglose por `dato`, que en la hoja va en las columnas. Sus valores se listan debajo. |
| `valor` | number | Valor publicado en la unidad del paquete. |
| `preliminar` | boolean | La fuente marca el año como preliminar. |

Valores de `moneda`: `total` (Total), `mn` (Moneda nacional (MN)), `me` (Moneda extranjera (ME)), `cmv` (Moneda nacional con mantenimiento de valor (CMV)), `ufv` (Unidad de Fomento a la Vivienda (UFV)).

Valores de `dato`: `saldo` (Saldo a fin de periodo).

Notas de la fuente:

- Monetario, Especializados, FONDESIF y NAFIBO.
- Hasta noviembre de 1987 esta cuenta estaba conformada solamente por cuentas corrientes, después se agregaron los depósitos vista y cheques certificados.
- Incluye Certificados de Devolución de Depósitos (CDD).
- Hasta 1984 las cifras están expresadas en millones de Pesos Bolivianos.

#### Partidas

| Nombre | Variable | Tipo | `moneda` | Notas |
| --- | --- | --- | --- | --- |
| Medio circulante | `medio_circulante` | total o saldo | Total |  |
| Billetes y monedas en poder del público | `billetes_monedas` | partida | Total |  |
| Depósitos a la vista | `depositos_vista` | partida | Total, Moneda nacional (MN), Moneda extranjera (ME), Moneda nacional con mantenimiento de valor (CMV), Unidad de Fomento a la Vivienda (UFV) |  |
| Cuasidinero | `cuasidinero` | total o saldo | Total |  |
| Depósitos en caja de ahorro | `depositos_ahorro` | partida | Total, Moneda nacional (MN), Moneda extranjera (ME), Moneda nacional con mantenimiento de valor (CMV), Unidad de Fomento a la Vivienda (UFV) |  |
| Depósitos a plazo fijo | `depositos_plazo_fijo` | partida | Total, Moneda nacional (MN), Moneda extranjera (ME), Moneda nacional con mantenimiento de valor (CMV), Unidad de Fomento a la Vivienda (UFV) |  |
| Otras obligaciones | `otras_obligaciones` | partida | Total, Moneda nacional (MN), Moneda extranjera (ME), Moneda nacional con mantenimiento de valor (CMV), Unidad de Fomento a la Vivienda (UFV) |  |

#### Relaciones entre partidas

Cada relación se comprobó con los valores publicados.

- Medio circulante = Billetes y monedas en poder del público + Depósitos a la vista. Solo para «Total». Se cumple en los 312 casos con datos.
  Fórmula: `medio_circulante = billetes_monedas + depositos_vista`
- Cuasidinero = Depósitos en caja de ahorro + Depósitos a plazo fijo + Otras obligaciones. Solo para «Total». Se cumple en los 312 casos con datos.
  Fórmula: `cuasidinero = depositos_ahorro + depositos_plazo_fijo + otras_obligaciones`
- Total = Moneda nacional (MN) + Moneda extranjera (ME) + Moneda nacional con mantenimiento de valor (CMV) + Unidad de Fomento a la Vivienda (UFV). Vale para cada partida, entre sus valores de `moneda`. No se cumple en 1 de 1248 casos: 2005 (Depósitos a la vista, mes 4, Saldo a fin de periodo): publicado 5.299.017, calculado 5.359.015.
  Fórmula: `total = mn + me + cmv + ufv`

### Pasivos del sistema bancario (desde 2000): cifras anuales

Archivo [`pasivos_2000_anual.parquet`](pasivos_2000_anual.parquet), con 560 valores de 2000 a 2025. Cada valor se identifica por `anio`, `variable`, `moneda`, `dato`.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año. |
| `variable` | string | Partida del cuadro. Su nombre y tipo están en la lista de partidas (`x-variables`). |
| `moneda` | string | Desglose de la partida por `moneda`. Sus valores se listan debajo. |
| `dato` | string | Desglose por `dato`, que en la hoja va en las columnas. Sus valores se listan debajo. |
| `valor` | number | Valor publicado en la unidad del paquete. |
| `preliminar` | boolean | La fuente marca el año como preliminar. |

Valores de `moneda`: `total` (Total), `mn` (Moneda nacional (MN)), `me` (Moneda extranjera (ME)), `cmv` (Moneda nacional con mantenimiento de valor (CMV)), `ufv` (Unidad de Fomento a la Vivienda (UFV)).

Valores de `dato`: `promedio` (Promedio del año).

Notas de la fuente:

- Monetario, Especializados, FONDESIF y NAFIBO.
- Hasta noviembre de 1987 esta cuenta estaba conformada solamente por cuentas corrientes, después se agregaron los depósitos vista y cheques certificados.
- Incluye Certificados de Devolución de Depósitos (CDD).
- Hasta 1984 las cifras están expresadas en millones de Pesos Bolivianos.

#### Partidas

| Nombre | Variable | Tipo | `moneda` | Notas |
| --- | --- | --- | --- | --- |
| Medio circulante | `medio_circulante` | total o saldo | Total |  |
| Billetes y monedas en poder del público | `billetes_monedas` | partida | Total |  |
| Depósitos a la vista | `depositos_vista` | partida | Total, Moneda nacional (MN), Moneda extranjera (ME), Moneda nacional con mantenimiento de valor (CMV), Unidad de Fomento a la Vivienda (UFV) |  |
| Cuasidinero | `cuasidinero` | total o saldo | Total |  |
| Depósitos en caja de ahorro | `depositos_ahorro` | partida | Total, Moneda nacional (MN), Moneda extranjera (ME), Moneda nacional con mantenimiento de valor (CMV), Unidad de Fomento a la Vivienda (UFV) |  |
| Depósitos a plazo fijo | `depositos_plazo_fijo` | partida | Total, Moneda nacional (MN), Moneda extranjera (ME), Moneda nacional con mantenimiento de valor (CMV), Unidad de Fomento a la Vivienda (UFV) |  |
| Otras obligaciones | `otras_obligaciones` | partida | Total, Moneda nacional (MN), Moneda extranjera (ME), Moneda nacional con mantenimiento de valor (CMV), Unidad de Fomento a la Vivienda (UFV) |  |

#### Relaciones entre partidas

Cada relación se comprobó con los valores publicados.

- Medio circulante = Billetes y monedas en poder del público + Depósitos a la vista. Solo para «Total». Se cumple en los 26 casos con datos.
  Fórmula: `medio_circulante = billetes_monedas + depositos_vista`
- Cuasidinero = Depósitos en caja de ahorro + Depósitos a plazo fijo + Otras obligaciones. Solo para «Total». Se cumple en los 26 casos con datos.
  Fórmula: `cuasidinero = depositos_ahorro + depositos_plazo_fijo + otras_obligaciones`
- Total = Moneda nacional (MN) + Moneda extranjera (ME) + Moneda nacional con mantenimiento de valor (CMV) + Unidad de Fomento a la Vivienda (UFV). Vale para cada partida, entre sus valores de `moneda`. No se cumple en 4 de 104 casos: 2002 (Depósitos a plazo fijo, Promedio del año): publicado 9.674.997, calculado 9.679.838; 2004 (Depósitos en caja de ahorro, Promedio del año): publicado 4.898.170, calculado 4.917.653; 2005 (Depósitos a la vista, Promedio del año): publicado 5.663.748, calculado 5.675.792; 2005 (Otras obligaciones, Promedio del año): publicado 221.747, calculado 221.752.
  Fórmula: `total = mn + me + cmv + ufv`

## De dónde viene

Es el cuadro `c01040108` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01040108.htm). La fuente lo actualizó el 2026-09-30 y se descargó el 2026-11-29.

El cuadro cita:

- Fuente: Banco Central de Bolivia (BCB).

Las partidas, relaciones y notas están declaradas en `codigo/modelos/c01040108.yaml` y se leen con `codigo/extraccion/modelo.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
