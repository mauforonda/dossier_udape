# Base monetaria por origen y destino

## Qué es

Datos de 1980 a 2025, en miles de bolivianos. Cuadro contable en dos tablas, con partidas y relaciones comprobadas con los valores publicados.

|  |  |
| --- | --- |
| Periodo | 1980–2025, mensual |
| Unidad | En miles de bolivianos |
| Territorio más detallado | nacional |
| Tema | macroeconómico / monetario / base y variables monetarias |

### Tablas

- **Base monetaria por origen y destino** ([`base_monetaria.parquet`](base_monetaria.parquet), 1980–2025). Base monetaria del Banco Central de Bolivia según su origen (reservas internacionales netas, crédito neto al sector público, crédito a bancos y otras cuentas) y su destino (billetes y monedas en poder del público y reservas bancarias), en miles de bolivianos. Hasta 1988 o 1989 hay un dato por año, a fin de año; después, uno por mes y el promedio del año. Las cifras anuales están en la tabla `base_monetaria_anual`.
- **Base monetaria por origen y destino: cifras anuales** ([`base_monetaria_anual.parquet`](base_monetaria_anual.parquet), 1980–2025). Base monetaria del Banco Central de Bolivia según su origen (reservas internacionales netas, crédito neto al sector público, crédito a bancos y otras cuentas) y su destino (billetes y monedas en poder del público y reservas bancarias), en miles de bolivianos. Hasta 1988 o 1989 hay un dato por año, a fin de año; después, uno por mes y el promedio del año. Una cifra por año: el saldo a fin de año o el promedio del año, según la columna `dato`.

## Cómo usarlo

- Cuadro contable: sus partidas no forman un árbol de sumas. Hay saldos con signo, resultados en cadena y detalles parciales; use las relaciones declaradas en cada tabla.
- Cada tabla tiene su propio archivo parquet. No combine tablas distintas: usan metodologías o estructuras diferentes.
- Cada fila es un valor identificado por `anio`, `variable` y las demás columnas de `primaryKey`. Fije o agrupe todas esas columnas en cada consulta.
- Para sumar o descomponer, use las relaciones de la tabla (expresiones SQL válidas sobre la tabla pivotada por `variable`, como muestran las consultas de ejemplo).
- Tipo de cada variable: «partida» no se descompone en el cuadro; «total o saldo» se obtiene de otras partidas (el paquete guarda el valor publicado); «detalle parcial» cubre solo parte de su total; «indicador» es un cociente o porcentaje y no se suma.

### Advertencias

- En «Base monetaria por origen y destino»: En 2013 y 2014 las columnas del origen de la base monetaria no son coherentes: la del crédito neto al sector público repite casi el valor de las reservas internacionales. Es un error de la fuente; el paquete conserva los valores publicados.
- En «Base monetaria por origen y destino», la relación Base monetaria = Reservas internacionales netas + Crédito neto al sector público + Crédito a bancos − CLB y SRD (pasivos del BCB que reducen la base monetaria) + Otras cuentas netas no se cumple en 2013 y 2014. Es una diferencia de la fuente; el paquete conserva los valores publicados.
- En «Base monetaria por origen y destino: cifras anuales», la relación Base monetaria = Reservas internacionales netas + Crédito neto al sector público + Crédito a bancos − CLB y SRD (pasivos del BCB que reducen la base monetaria) + Otras cuentas netas no se cumple en 2013 y 2014. Es una diferencia de la fuente; el paquete conserva los valores publicados.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Reservas internacionales netas» en la tabla «Base monetaria por origen y destino»:

```sql
select anio, mes, dato, valor, preliminar
from 'datos/macroeconomico/monetario/base_monetaria_origen_destino/base_monetaria.parquet'
where variable = 'rin'
order by all;
```

Comprobar la relación Base monetaria = Reservas internacionales netas + Crédito neto al sector público + Crédito a bancos − CLB y SRD (pasivos del BCB que reducen la base monetaria) + Otras cuentas netas:

```sql
with t as (
  pivot (select anio, mes, dato, variable, valor
         from 'datos/macroeconomico/monetario/base_monetaria_origen_destino/base_monetaria.parquet')
  on variable using first(valor)
)
select anio, mes, dato, base_monetaria as publicado, rin + credito_neto_sector_publico + credito_bancos - clb_srd + otras_cuentas_netas as calculado
from t
order by anio, mes, dato;
```

Serie de «Reservas internacionales netas» en la tabla «Base monetaria por origen y destino: cifras anuales»:

```sql
select anio, dato, valor, preliminar
from 'datos/macroeconomico/monetario/base_monetaria_origen_destino/base_monetaria_anual.parquet'
where variable = 'rin'
order by all;
```

Comprobar la relación Base monetaria = Reservas internacionales netas + Crédito neto al sector público + Crédito a bancos − CLB y SRD (pasivos del BCB que reducen la base monetaria) + Otras cuentas netas:

```sql
with t as (
  pivot (select anio, dato, variable, valor
         from 'datos/macroeconomico/monetario/base_monetaria_origen_destino/base_monetaria_anual.parquet')
  on variable using first(valor)
)
select anio, dato, base_monetaria as publicado, rin + credito_neto_sector_publico + credito_bancos - clb_srd + otras_cuentas_netas as calculado
from t
order by anio, dato;
```

## Contenido de las tablas

### Base monetaria por origen y destino

Archivo [`base_monetaria.parquet`](base_monetaria.parquet), con 4332 valores de 1980 a 2025. Cada valor se identifica por `anio`, `mes`, `variable`, `dato`.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año. |
| `variable` | string | Partida del cuadro. Su nombre y tipo están en la lista de partidas (`x-variables`). |
| `mes` | integer | Mes (1 = enero, 12 = diciembre). |
| `dato` | string | Desglose por `dato`, que en la hoja va en las columnas. Sus valores se listan debajo. |
| `valor` | number | Valor publicado en la unidad del paquete. |
| `preliminar` | boolean | La fuente marca el año como preliminar. |

Valores de `dato`: `saldo` (Saldo a fin de periodo).

Notas de la fuente:

- CLB (CD's + Letras del Tesoro + Bonos). SRD Servicio Restringido de Depósitos.
- A partir de mayo de 1998, parte del encaje requerido por depósitos en moneda extranjera y con mantenimiento de valor se constituye en títulos en el exterior. Éstos no forman parte de las reservas bancarias en el BCB.
- Devolución de los activos y pasivos al TGN, de la línea 1925 BO.

#### Partidas

| Nombre | Variable | Tipo | Notas |
| --- | --- | --- | --- |
| Reservas internacionales netas | `rin` | partida |  |
| Crédito neto al sector público | `credito_neto_sector_publico` | partida |  |
| Crédito a bancos | `credito_bancos` | partida |  |
| CLB y SRD (pasivos del BCB que reducen la base monetaria) | `clb_srd` | partida |  |
| Otras cuentas netas | `otras_cuentas_netas` | partida |  |
| Base monetaria | `base_monetaria` | total o saldo |  |
| Billetes y monedas en poder del público | `billetes_monedas_publico` | partida |  |
| Reservas bancarias | `reservas_bancarias` | partida |  |

#### Relaciones entre partidas

Cada relación se comprobó con los valores publicados.

- Base monetaria = Reservas internacionales netas + Crédito neto al sector público + Crédito a bancos − CLB y SRD (pasivos del BCB que reducen la base monetaria) + Otras cuentas netas. No se cumple en 24 de 552 casos: 2013 (mes 1, Saldo a fin de periodo): publicado 45.853.153, calculado 173.769.100; 2013 (mes 10, Saldo a fin de periodo): publicado 43.193.946, calculado 182.618.085; 2013 (mes 11, Saldo a fin de periodo): publicado 43.378.119, calculado 182.183.770; 2013 (mes 12, Saldo a fin de periodo): publicado 51.605.915, calculado 184.410.013; 2013 (mes 2, Saldo a fin de periodo): publicado 45.106.015, calculado 175.093.157; y 19 más.
  Fórmula: `base_monetaria = rin + credito_neto_sector_publico + credito_bancos - clb_srd + otras_cuentas_netas`
- Base monetaria = Billetes y monedas en poder del público + Reservas bancarias. Se cumple en los 552 casos con datos.
  Fórmula: `base_monetaria = billetes_monedas_publico + reservas_bancarias`

### Base monetaria por origen y destino: cifras anuales

Archivo [`base_monetaria_anual.parquet`](base_monetaria_anual.parquet), con 361 valores de 1980 a 2025. Cada valor se identifica por `anio`, `variable`, `dato`.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año. |
| `variable` | string | Partida del cuadro. Su nombre y tipo están en la lista de partidas (`x-variables`). |
| `dato` | string | Desglose por `dato`, que en la hoja va en las columnas. Sus valores se listan debajo. |
| `valor` | number | Valor publicado en la unidad del paquete. |
| `preliminar` | boolean | La fuente marca el año como preliminar. |

Valores de `dato`: `promedio` (Promedio del año).

Notas de la fuente:

- CLB (CD's + Letras del Tesoro + Bonos). SRD Servicio Restringido de Depósitos.
- A partir de mayo de 1998, parte del encaje requerido por depósitos en moneda extranjera y con mantenimiento de valor se constituye en títulos en el exterior. Éstos no forman parte de las reservas bancarias en el BCB.
- Devolución de los activos y pasivos al TGN, de la línea 1925 BO.

#### Partidas

| Nombre | Variable | Tipo | Notas |
| --- | --- | --- | --- |
| Reservas internacionales netas | `rin` | partida |  |
| Crédito neto al sector público | `credito_neto_sector_publico` | partida |  |
| Crédito a bancos | `credito_bancos` | partida |  |
| CLB y SRD (pasivos del BCB que reducen la base monetaria) | `clb_srd` | partida |  |
| Otras cuentas netas | `otras_cuentas_netas` | partida |  |
| Base monetaria | `base_monetaria` | total o saldo |  |
| Billetes y monedas en poder del público | `billetes_monedas_publico` | partida |  |
| Reservas bancarias | `reservas_bancarias` | partida |  |

#### Relaciones entre partidas

Cada relación se comprobó con los valores publicados.

- Base monetaria = Reservas internacionales netas + Crédito neto al sector público + Crédito a bancos − CLB y SRD (pasivos del BCB que reducen la base monetaria) + Otras cuentas netas. No se cumple en 2 de 46 casos: 2013 (Promedio del año): publicado 43.988.073, calculado 178.642.419; 2014 (Promedio del año): publicado 48.186.461, calculado 241.362.246.
  Fórmula: `base_monetaria = rin + credito_neto_sector_publico + credito_bancos - clb_srd + otras_cuentas_netas`
- Base monetaria = Billetes y monedas en poder del público + Reservas bancarias. Se cumple en los 46 casos con datos.
  Fórmula: `base_monetaria = billetes_monedas_publico + reservas_bancarias`

## De dónde viene

Es el cuadro `c01040101` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01040101.htm). La fuente lo actualizó el 2026-09-30 y se descargó el 2026-11-29.

El cuadro cita:

- Fuente: Banco Central de Bolivia (BCB).

Las partidas, relaciones y notas están declaradas en `codigo/modelos/c01040101.yaml` y se leen con `codigo/extraccion/modelo.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
