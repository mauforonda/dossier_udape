# Reservas y activos externos consolidados

## Qué es

Datos de 1990 a 2025, en millones de dólares. Cuadro contable en tres tablas, con partidas y relaciones comprobadas con los valores publicados.

|  |  |
| --- | --- |
| Periodo | 1990–2025, mensual |
| Unidad | En millones de dólares |
| Territorio más detallado | nacional |
| Tema | macroeconómico / monetario / reservas internacionales del sistema bancario consolidado |

### Tablas

- **Reservas y activos externos consolidados (1990–2012)** ([`reservas_1990_2012.parquet`](reservas_1990_2012.parquet), 1996–2012). Reservas internacionales del BCB y activos externos de las entidades de intermediación financiera y de los fondos públicos: netos, brutos y obligaciones externas, en millones de dólares. Hasta 1995 hay un dato por año, a fin de año; después, uno por mes. Las cifras anuales están en la tabla `reservas_1990_2012_anual`.
- **Reservas y activos externos consolidados (1990–2012): cifras anuales** ([`reservas_1990_2012_anual.parquet`](reservas_1990_2012_anual.parquet), 1990–1996). Reservas internacionales del BCB y activos externos de las entidades de intermediación financiera y de los fondos públicos: netos, brutos y obligaciones externas, en millones de dólares. Hasta 1995 hay un dato por año, a fin de año; después, uno por mes. Una cifra por año: el saldo a fin de año o el promedio del año, según la columna `dato`.
- **Reservas y activos externos consolidados (desde 2013)** ([`reservas_2013.parquet`](reservas_2013.parquet), 2013–2025). Reservas internacionales del BCB y activos externos de las entidades de intermediación financiera y de los fondos públicos: netos, brutos y obligaciones externas, en millones de dólares. Hasta 1995 hay un dato por año, a fin de año; después, uno por mes.

## Cómo usarlo

- Cuadro contable: sus partidas no forman un árbol de sumas. Hay saldos con signo, resultados en cadena y detalles parciales; use las relaciones declaradas en cada tabla.
- Cada tabla tiene su propio archivo parquet. No combine tablas distintas: usan metodologías o estructuras diferentes.
- Cada fila es un valor identificado por `anio`, `variable` y las demás columnas de `primaryKey`. Fije o agrupe todas esas columnas en cada consulta.
- Para sumar o descomponer, use las relaciones de la tabla (expresiones SQL válidas sobre la tabla pivotada por `variable`, como muestran las consultas de ejemplo).
- Tipo de cada variable: «partida» no se descompone en el cuadro; «total o saldo» se obtiene de otras partidas (el paquete guarda el valor publicado); «detalle parcial» cubre solo parte de su total; «indicador» es un cociente o porcentaje y no se suma.

### Advertencias

- En «Reservas y activos externos consolidados (1990–2012)»: De 1990 a 2005 la fuente publica como activos externos netos de las entidades de intermediación financiera la suma de activos brutos y obligaciones, no su diferencia. Por eso esos netos y los del total no cumplen la relación netos = brutos − obligaciones en esos años.
- En «Reservas y activos externos consolidados (1990–2012)», la relación Reservas o activos externos netos = Reservas o activos externos brutos − Obligaciones externas no se cumple de 1996 a 2005. Es una diferencia de la fuente; el paquete conserva los valores publicados.
- En «Reservas y activos externos consolidados (1990–2012): cifras anuales», la relación Reservas o activos externos netos = Reservas o activos externos brutos − Obligaciones externas no se cumple de 1990 a 1996. Es una diferencia de la fuente; el paquete conserva los valores publicados.
- En «Reservas y activos externos consolidados (desde 2013)», la relación Reservas o activos externos netos = Reservas o activos externos brutos − Obligaciones externas no se cumple en 2024 y 2025. Es una diferencia de la fuente; el paquete conserva los valores publicados.
- En «Reservas y activos externos consolidados (desde 2013)», la relación Total de reservas y activos externos = Banco Central de Bolivia + Entidades de intermediación financiera + Fondo para la Revolución Industrial y Productiva + Fondos de protección al ahorrista y al asegurado (FPA y FPAH), en moneda extranjera + Fondo de Promoción para la Inversión en Exploración y Explotación de Hidrocarburos no se cumple en 2025. Es una diferencia de la fuente; el paquete conserva los valores publicados.
- En «Reservas y activos externos consolidados (desde 2013)», la relación Fondos de protección al ahorrista y al asegurado (FPA y FPAH), en moneda extranjera = Fondo de Protección al Ahorrista + Fondo de Protección al Asegurado no se cumple en 2019. Es una diferencia de la fuente; el paquete conserva los valores publicados.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Reservas o activos externos netos» en la tabla «Reservas y activos externos consolidados (1990–2012)»:

```sql
select anio, sector, mes, dato, valor, preliminar
from 'datos/macroeconomico/monetario/reservas_activos_externos_consolidados/reservas_1990_2012.parquet'
where variable = 'netos'
order by all;
```

Comprobar la relación Reservas o activos externos netos = Reservas o activos externos brutos − Obligaciones externas:

```sql
with t as (
  pivot (select anio, sector, mes, dato, variable, valor
         from 'datos/macroeconomico/monetario/reservas_activos_externos_consolidados/reservas_1990_2012.parquet')
  on variable using first(valor)
)
select anio, sector, mes, dato, netos as publicado, brutos - obligaciones as calculado
from t
order by anio, sector, mes, dato;
```

Serie de «Reservas o activos externos netos» en la tabla «Reservas y activos externos consolidados (1990–2012): cifras anuales»:

```sql
select anio, sector, dato, valor, preliminar
from 'datos/macroeconomico/monetario/reservas_activos_externos_consolidados/reservas_1990_2012_anual.parquet'
where variable = 'netos'
order by all;
```

Comprobar la relación Reservas o activos externos netos = Reservas o activos externos brutos − Obligaciones externas:

```sql
with t as (
  pivot (select anio, sector, dato, variable, valor
         from 'datos/macroeconomico/monetario/reservas_activos_externos_consolidados/reservas_1990_2012_anual.parquet')
  on variable using first(valor)
)
select anio, sector, dato, netos as publicado, brutos - obligaciones as calculado
from t
order by anio, sector, dato;
```

Serie de «Reservas o activos externos netos» en la tabla «Reservas y activos externos consolidados (desde 2013)»:

```sql
select anio, sector, mes, dato, valor, preliminar
from 'datos/macroeconomico/monetario/reservas_activos_externos_consolidados/reservas_2013.parquet'
where variable = 'netos'
order by all;
```

Comprobar la relación Reservas o activos externos netos = Reservas o activos externos brutos − Obligaciones externas:

```sql
with t as (
  pivot (select anio, sector, mes, dato, variable, valor
         from 'datos/macroeconomico/monetario/reservas_activos_externos_consolidados/reservas_2013.parquet')
  on variable using first(valor)
)
select anio, sector, mes, dato, netos as publicado, brutos - obligaciones as calculado
from t
order by anio, sector, mes, dato;
```

## Contenido de las tablas

### Reservas y activos externos consolidados (1990–2012)

Archivo [`reservas_1990_2012.parquet`](reservas_1990_2012.parquet), con 2100 valores de 1996 a 2012. Cada valor se identifica por `anio`, `mes`, `variable`, `sector`, `dato`.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año. |
| `variable` | string | Partida del cuadro. Su nombre y tipo están en la lista de partidas (`x-variables`). |
| `sector` | string | Desglose de la partida por `sector`. Sus valores se listan debajo. |
| `mes` | integer | Mes (1 = enero, 12 = diciembre). |
| `dato` | string | Desglose por `dato`, que en la hoja va en las columnas. Sus valores se listan debajo. |
| `valor` | number | Valor publicado en la unidad del paquete. |
| `preliminar` | boolean | La fuente marca el año como preliminar. |

Valores de `sector`: `bcb` (Banco Central de Bolivia), `eif` (Entidades de intermediación financiera), `fpa` (Fondo de Protección al Ahorrista), `firp` (Fondo para la Revolución Industrial y Productiva), `fpas` (Fondo de Protección al Asegurado), `total` (Total de reservas y activos externos).

Valores de `dato`: `saldo` (Saldo a fin de periodo).

Notas de la fuente:

- Corresponde a activos y obligaciones de corto plazo.
- A partir del 30 de junio 2003 se excluyen los Pesos Andinos de los Activos Internacionales de Reserva.
- En fecha 19 de enero 2006, se efectivizó la condonación de la deuda con el FMI en el marco de la Iniciativa Multilateral de Alivio de Deuda del Grupo de los Ocho. En aplicación de Normas Internacionales, a partir del 31 de enero 2006, los aportes al FLAR no forman parte de las RIN y se incorporan a Otros Activos Externos Internacionales del BCB. En fecha 28 de julio 2006, se procedió a la reclasificación de la cuenta "intereses devengados s/asignaciones DEGs", dejando la misma de formar parte de las RIN e incorporándose a la cuenta monetaria patrimonial del BCB "Asignaciones DEG". Esta reclasificación se aplica desde enero 2006.

#### Partidas

| Nombre | Variable | Tipo | `sector` | Notas |
| --- | --- | --- | --- | --- |
| Reservas o activos externos netos | `netos` | total o saldo | Banco Central de Bolivia, Entidades de intermediación financiera, Fondo de Protección al Ahorrista, Fondo para la Revolución Industrial y Productiva, Fondo de Protección al Asegurado, Total de reservas y activos externos |  |
| Reservas o activos externos brutos | `brutos` | partida | Banco Central de Bolivia, Entidades de intermediación financiera, Fondo de Protección al Ahorrista, Fondo para la Revolución Industrial y Productiva, Fondo de Protección al Asegurado, Total de reservas y activos externos |  |
| Obligaciones externas | `obligaciones` | partida | Banco Central de Bolivia, Entidades de intermediación financiera, Fondo de Protección al Ahorrista, Fondo para la Revolución Industrial y Productiva, Fondo de Protección al Asegurado, Total de reservas y activos externos |  |

#### Relaciones entre partidas

Cada relación se comprobó con los valores publicados.

- Reservas o activos externos netos = Reservas o activos externos brutos − Obligaciones externas. No se cumple en 240 de 744 casos: 1996 (Entidades de intermediación financiera, mes 1, Saldo a fin de periodo): publicado 462,1, calculado -304,5; 1996 (Entidades de intermediación financiera, mes 10, Saldo a fin de periodo): publicado 507,5, calculado -298,9; 1996 (Entidades de intermediación financiera, mes 11, Saldo a fin de periodo): publicado 507,9, calculado -310,9; 1996 (Entidades de intermediación financiera, mes 12, Saldo a fin de periodo): publicado 527,2, calculado -315,5; 1996 (Entidades de intermediación financiera, mes 2, Saldo a fin de periodo): publicado 469, calculado -299,4; y 235 más.
  Fórmula: `netos = brutos - obligaciones`
- Total de reservas y activos externos = Banco Central de Bolivia + Entidades de intermediación financiera + Fondo de Protección al Ahorrista + Fondo para la Revolución Industrial y Productiva + Fondo de Protección al Asegurado. Vale para cada partida, entre sus valores de `sector`. Se cumple en los 612 casos con datos.
  Fórmula: `total = bcb + eif + fpa + firp + fpas`

### Reservas y activos externos consolidados (1990–2012): cifras anuales

Archivo [`reservas_1990_2012_anual.parquet`](reservas_1990_2012_anual.parquet), con 63 valores de 1990 a 1996. Cada valor se identifica por `anio`, `variable`, `sector`, `dato`.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año. |
| `variable` | string | Partida del cuadro. Su nombre y tipo están en la lista de partidas (`x-variables`). |
| `sector` | string | Desglose de la partida por `sector`. Sus valores se listan debajo. |
| `dato` | string | Desglose por `dato`, que en la hoja va en las columnas. Sus valores se listan debajo. |
| `valor` | number | Valor publicado en la unidad del paquete. |
| `preliminar` | boolean | La fuente marca el año como preliminar. |

Valores de `sector`: `bcb` (Banco Central de Bolivia), `eif` (Entidades de intermediación financiera), `fpa` (Fondo de Protección al Ahorrista), `firp` (Fondo para la Revolución Industrial y Productiva), `fpas` (Fondo de Protección al Asegurado), `total` (Total de reservas y activos externos).

Valores de `dato`: `saldo` (Saldo a fin de periodo).

Notas de la fuente:

- Corresponde a activos y obligaciones de corto plazo.
- A partir del 30 de junio 2003 se excluyen los Pesos Andinos de los Activos Internacionales de Reserva.
- En fecha 19 de enero 2006, se efectivizó la condonación de la deuda con el FMI en el marco de la Iniciativa Multilateral de Alivio de Deuda del Grupo de los Ocho. En aplicación de Normas Internacionales, a partir del 31 de enero 2006, los aportes al FLAR no forman parte de las RIN y se incorporan a Otros Activos Externos Internacionales del BCB. En fecha 28 de julio 2006, se procedió a la reclasificación de la cuenta "intereses devengados s/asignaciones DEGs", dejando la misma de formar parte de las RIN e incorporándose a la cuenta monetaria patrimonial del BCB "Asignaciones DEG". Esta reclasificación se aplica desde enero 2006.

#### Partidas

| Nombre | Variable | Tipo | `sector` | Notas |
| --- | --- | --- | --- | --- |
| Reservas o activos externos netos | `netos` | total o saldo | Banco Central de Bolivia, Entidades de intermediación financiera, Fondo de Protección al Ahorrista, Fondo para la Revolución Industrial y Productiva, Fondo de Protección al Asegurado, Total de reservas y activos externos |  |
| Reservas o activos externos brutos | `brutos` | partida | Banco Central de Bolivia, Entidades de intermediación financiera, Fondo de Protección al Ahorrista, Fondo para la Revolución Industrial y Productiva, Fondo de Protección al Asegurado, Total de reservas y activos externos |  |
| Obligaciones externas | `obligaciones` | partida | Banco Central de Bolivia, Entidades de intermediación financiera, Fondo de Protección al Ahorrista, Fondo para la Revolución Industrial y Productiva, Fondo de Protección al Asegurado, Total de reservas y activos externos |  |

#### Relaciones entre partidas

Cada relación se comprobó con los valores publicados.

- Reservas o activos externos netos = Reservas o activos externos brutos − Obligaciones externas. No se cumple en 14 de 21 casos: 1990 (Entidades de intermediación financiera, Saldo a fin de periodo): publicado 77,1, calculado 24,7; 1990 (Total de reservas y activos externos, Saldo a fin de periodo): publicado 209,4, calculado 157; 1991 (Entidades de intermediación financiera, Saldo a fin de periodo): publicado 98, calculado 10,6; 1991 (Total de reservas y activos externos, Saldo a fin de periodo): publicado 298,3, calculado 210,8; 1992 (Entidades de intermediación financiera, Saldo a fin de periodo): publicado 169,3, calculado -27,5; y 9 más.
  Fórmula: `netos = brutos - obligaciones`
- Total de reservas y activos externos = Banco Central de Bolivia + Entidades de intermediación financiera + Fondo de Protección al Ahorrista + Fondo para la Revolución Industrial y Productiva + Fondo de Protección al Asegurado. Vale para cada partida, entre sus valores de `sector`. Se cumple en los 21 casos con datos.
  Fórmula: `total = bcb + eif + fpa + firp + fpas`

### Reservas y activos externos consolidados (desde 2013)

Archivo [`reservas_2013.parquet`](reservas_2013.parquet), con 2206 valores de 2013 a 2025. Cada valor se identifica por `anio`, `mes`, `variable`, `sector`, `dato`.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año. |
| `variable` | string | Partida del cuadro. Su nombre y tipo están en la lista de partidas (`x-variables`). |
| `sector` | string | Desglose de la partida por `sector`. Sus valores se listan debajo. |
| `mes` | integer | Mes (1 = enero, 12 = diciembre). |
| `dato` | string | Desglose por `dato`, que en la hoja va en las columnas. Sus valores se listan debajo. |
| `valor` | number | Valor publicado en la unidad del paquete. |
| `preliminar` | boolean | La fuente marca el año como preliminar. |

Valores de `sector`: `bcb` (Banco Central de Bolivia), `eif` (Entidades de intermediación financiera), `fpa` (Fondo de Protección al Ahorrista), `firp` (Fondo para la Revolución Industrial y Productiva), `fondos_proteccion_me` (Fondos de protección al ahorrista y al asegurado (FPA y FPAH), en moneda extranjera), `fpas` (Fondo de Protección al Asegurado), `fpieeh` (Fondo de Promoción para la Inversión en Exploración y Explotación de Hidrocarburos), `total` (Total de reservas y activos externos).

Valores de `dato`: `saldo` (Saldo a fin de periodo).

#### Partidas

| Nombre | Variable | Tipo | `sector` | Notas |
| --- | --- | --- | --- | --- |
| Reservas o activos externos netos | `netos` | total o saldo | Banco Central de Bolivia, Entidades de intermediación financiera, Fondo de Protección al Ahorrista, Fondo para la Revolución Industrial y Productiva, Fondos de protección al ahorrista y al asegurado (FPA y FPAH), en moneda extranjera, Fondo de Protección al Asegurado, Fondo de Promoción para la Inversión en Exploración y Explotación de Hidrocarburos, Total de reservas y activos externos |  |
| Reservas o activos externos brutos | `brutos` | partida | Banco Central de Bolivia, Entidades de intermediación financiera, Fondo de Protección al Ahorrista, Fondo para la Revolución Industrial y Productiva, Fondos de protección al ahorrista y al asegurado (FPA y FPAH), en moneda extranjera, Fondo de Protección al Asegurado, Fondo de Promoción para la Inversión en Exploración y Explotación de Hidrocarburos, Total de reservas y activos externos |  |
| Obligaciones externas | `obligaciones` | partida | Banco Central de Bolivia, Entidades de intermediación financiera, Fondo de Protección al Ahorrista, Fondo para la Revolución Industrial y Productiva, Fondos de protección al ahorrista y al asegurado (FPA y FPAH), en moneda extranjera, Fondo de Protección al Asegurado, Fondo de Promoción para la Inversión en Exploración y Explotación de Hidrocarburos, Total de reservas y activos externos |  |

#### Relaciones entre partidas

Cada relación se comprobó con los valores publicados.

- Reservas o activos externos netos = Reservas o activos externos brutos − Obligaciones externas. No se cumple en 9 de 869 casos: 2024 (Banco Central de Bolivia, mes 12, Saldo a fin de periodo): publicado 1.976, calculado 1.976,5; 2024 (Total de reservas y activos externos, mes 12, Saldo a fin de periodo): publicado 2.434,7, calculado 2.435,2; 2025 (Entidades de intermediación financiera, mes 10, Saldo a fin de periodo): publicado 449,6, calculado 450,5; 2025 (Entidades de intermediación financiera, mes 11, Saldo a fin de periodo): publicado 434,8, calculado 435,8; 2025 (Entidades de intermediación financiera, mes 12, Saldo a fin de periodo): publicado 464,1, calculado 465,1; y 4 más.
  Fórmula: `netos = brutos - obligaciones`
- Total de reservas y activos externos = Banco Central de Bolivia + Entidades de intermediación financiera + Fondo para la Revolución Industrial y Productiva + Fondos de protección al ahorrista y al asegurado (FPA y FPAH), en moneda extranjera + Fondo de Promoción para la Inversión en Exploración y Explotación de Hidrocarburos. Vale para cada partida, entre sus valores de `sector`. No se cumple en 1 de 468 casos: 2025 (Obligaciones externas, mes 9, Saldo a fin de periodo): publicado 7,3, calculado 6,4.
  Fórmula: `total = bcb + eif + firp + fondos_proteccion_me + fpieeh`
- Fondos de protección al ahorrista y al asegurado (FPA y FPAH), en moneda extranjera = Fondo de Protección al Ahorrista + Fondo de Protección al Asegurado. Vale para cada partida, entre sus valores de `sector`. No se cumple en 24 de 240 casos: 2019 (Reservas o activos externos brutos, mes 1, Saldo a fin de periodo): publicado 144,1, calculado 135; 2019 (Reservas o activos externos brutos, mes 10, Saldo a fin de periodo): publicado 160,9, calculado 149,9; 2019 (Reservas o activos externos brutos, mes 11, Saldo a fin de periodo): publicado 161,1, calculado 150,2; 2019 (Reservas o activos externos brutos, mes 12, Saldo a fin de periodo): publicado 161,4, calculado 150,4; 2019 (Reservas o activos externos brutos, mes 2, Saldo a fin de periodo): publicado 144,4, calculado 135,3; y 19 más.
  Fórmula: `fondos_proteccion_me = fpa + fpas`

## De dónde viene

Es el cuadro `c01040502` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01040502.htm). La fuente lo actualizó el 2026-09-30 y se descargó el 2026-11-29.

El cuadro cita:

- Fuente: Banco Central de Bolivia (BCB).

Las partidas, relaciones y notas están declaradas en `codigo/modelos/c01040502.yaml` y se leen con `codigo/extraccion/modelo.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
