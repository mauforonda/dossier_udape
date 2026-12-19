# Bancos múltiples - estados financieros por banco

## Qué es

Datos de 2014 a 2025, en miles de bolivianos. Cuadro contable en tres tablas, con partidas y relaciones comprobadas con los valores publicados.

|  |  |
| --- | --- |
| Periodo | 2014–2025, anual |
| Unidad | En miles de bolivianos |
| Territorio más detallado | nacional |
| Tema | macroeconómico / financiero / sistema bancario |

### Tablas

- **Estado de situación patrimonial** ([`situacion_patrimonial.parquet`](situacion_patrimonial.parquet), 2014–2025). Activo, pasivo y patrimonio al cierre de cada año. La previsión para incobrabilidad se publica con signo negativo y se suma.
- **Cuentas contingentes y de orden** ([`fuera_de_balance.parquet`](fuera_de_balance.parquet), 2014–2025). Cuentas fuera de balance: compromisos contingentes y valores de terceros que el banco registra pero que no son activo ni pasivo propios.
- **Estado de resultados** ([`estado_resultados.parquet`](estado_resultados.parquet), 2014–2025). Resultados de la gestión en cadena: cada resultado (=) es el anterior más los ingresos (+) y menos los gastos (-). Los gastos se publican con signo negativo, así que las fórmulas suman. Los abonos y cargos por diferencia de cambio se publican con el signo invertido respecto a su nombre; la suma con el signo publicado cuadra.

### Notas de la fuente

- Nota: La denominación Bancos Múltiples se comenzó a utilizar desde 07.2014, en concordancia con el Artículo 151 de la Ley N° 393 de Servicios Financieros de 21.08.2013, que define los tipos en entidades financieras. Los datos corresponden al 31 de diciembre de cada año.
- Nota: La denominación Bancos Múltiples se comenzó a utilizar desde julio de 2014, en concordancia con el Artículo 151 de la Ley N° 393 de Servicios Financieros de 21.08.2013, que define los tipos en entidades financieras. Los datos corresponden al 31 de diciembre de cada año.

## Cómo usarlo

- Cuadro contable: sus partidas no forman un árbol de sumas. Hay saldos con signo, resultados en cadena y detalles parciales; use las relaciones declaradas en cada tabla.
- Cada tabla tiene su propio archivo parquet. No combine tablas distintas: usan metodologías o estructuras diferentes.
- Cada fila es un valor identificado por `anio`, `variable` y las demás columnas de `primaryKey`. Fije o agrupe todas esas columnas en cada consulta.
- Para sumar o descomponer, use las relaciones de la tabla (expresiones SQL válidas sobre la tabla pivotada por `variable`, como muestran las consultas de ejemplo).
- Tipo de cada variable: «partida» no se descompone en el cuadro; «total o saldo» se obtiene de otras partidas (el paquete guarda el valor publicado); «detalle parcial» cubre solo parte de su total; «indicador» es un cociente o porcentaje y no se suma.

### Advertencias

- En «Estado de situación patrimonial», la relación Total de bancos múltiples = Banco de Crédito de Bolivia + Banco do Brasil + Banco Económico + Banco Fortaleza + Banco Fassil + Banco Ganadero + Banco para el Fomento a Iniciativas Económicas + Banco BISA + Banco Mercantil Santa Cruz + Banco de la Nación Argentina + Banco Nacional de Bolivia + Banco Prodem + Banco Solidario + Banco Unión no se cumple en 2019. Es una diferencia de la fuente; el paquete conserva los valores publicados.
- En «Estado de situación patrimonial», la relación Activo = Disponibilidades + Inversiones temporarias + Cartera + Otras cuentas por cobrar + Bienes realizables + Inversiones permanentes + Bienes de uso + Otros activos no se cumple en 2017 y 2018. Es una diferencia de la fuente; el paquete conserva los valores publicados.
- En «Estado de situación patrimonial», la relación Cartera = Cartera vigente total + Cartera vencida total + Cartera en ejecución total + Productos devengados por cobrar de la cartera + Previsión para incobrabilidad de cartera (negativo) no se cumple en 2019. Es una diferencia de la fuente; el paquete conserva los valores publicados.
- En «Estado de situación patrimonial», la relación Pasivo = Obligaciones con el público + Obligaciones con instituciones fiscales + Obligaciones con empresas con participación estatal + Obligaciones con bancos y entidades de financiamiento + Otras cuentas por pagar + Previsiones + Valores en circulación + Obligaciones subordinadas no se cumple en 2018 y 2019. Es una diferencia de la fuente; el paquete conserva los valores publicados.
- En «Estado de situación patrimonial», la relación Obligaciones con el público = Obligaciones con el público a la vista + Obligaciones con el público por cuentas de ahorro + Obligaciones con el público a plazo + Obligaciones con el público restringidas + Obligaciones con el público a plazo fijo con anotación en cuenta + Cargos devengados por pagar de obligaciones con el público no se cumple en 2019. Es una diferencia de la fuente; el paquete conserva los valores publicados.
- En «Estado de situación patrimonial», la relación Resultados acumulados = Utilidades (pérdidas) acumuladas + Utilidades (pérdidas) de la gestión no se cumple en 2018. Es una diferencia de la fuente; el paquete conserva los valores publicados.
- En «Estado de resultados», la relación Resultado neto antes de ajustes de gestiones anteriores = Resultado después de ajuste por diferencia de cambio + Ingresos (gastos) extraordinarios no se cumple en 2018. Es una diferencia de la fuente; el paquete conserva los valores publicados.
- En «Estado de resultados», la relación Resultado antes de impuestos y ajuste por inflación = Resultado neto antes de ajustes de gestiones anteriores + Ingresos (gastos) de gestiones anteriores no se cumple en 2018. Es una diferencia de la fuente; el paquete conserva los valores publicados.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Activo» en la tabla «Estado de situación patrimonial»:

```sql
select anio, banco, valor, preliminar
from 'datos/macroeconomico/financiero/bancos_multiples_estados_financieros_banco/situacion_patrimonial.parquet'
where variable = 'activo'
order by all;
```

Comprobar la relación Activo = Disponibilidades + Inversiones temporarias + Cartera + Otras cuentas por cobrar + Bienes realizables + Inversiones permanentes + Bienes de uso + Otros activos:

```sql
with t as (
  pivot (select anio, banco, variable, valor
         from 'datos/macroeconomico/financiero/bancos_multiples_estados_financieros_banco/situacion_patrimonial.parquet')
  on variable using first(valor)
)
select anio, banco, activo as publicado, disponibilidades + inversiones_temporarias + cartera + otras_cuentas_cobrar + bienes_realizables + inversiones_permanentes + bienes_uso + otros_activos as calculado
from t
order by anio, banco;
```

Serie de «Cuentas contingentes deudoras» en la tabla «Cuentas contingentes y de orden»:

```sql
select anio, banco, valor, preliminar
from 'datos/macroeconomico/financiero/bancos_multiples_estados_financieros_banco/fuera_de_balance.parquet'
where variable = 'contingentes_deudoras'
order by all;
```

Comprobar la relación Cuentas contingentes deudoras = Cartas de crédito + Garantías otorgadas + Documentos descontados + Líneas de crédito comprometidas + Otras contingencias:

```sql
with t as (
  pivot (select anio, banco, variable, valor
         from 'datos/macroeconomico/financiero/bancos_multiples_estados_financieros_banco/fuera_de_balance.parquet')
  on variable using first(valor)
)
select anio, banco, contingentes_deudoras as publicado, cartas_credito + garantias_otorgadas + documentos_descontados + lineas_credito_comprometidas + otras_contingencias as calculado
from t
order by anio, banco;
```

Serie de «Ingresos financieros» en la tabla «Estado de resultados»:

```sql
select anio, banco, valor, preliminar
from 'datos/macroeconomico/financiero/bancos_multiples_estados_financieros_banco/estado_resultados.parquet'
where variable = 'ingresos_financieros'
order by all;
```

Comprobar la relación Resultado financiero bruto = Ingresos financieros + Gastos financieros (negativo):

```sql
with t as (
  pivot (select anio, banco, variable, valor
         from 'datos/macroeconomico/financiero/bancos_multiples_estados_financieros_banco/estado_resultados.parquet')
  on variable using first(valor)
)
select anio, banco, resultado_financiero_bruto as publicado, ingresos_financieros + gastos_financieros as calculado
from t
order by anio, banco;
```

## Contenido de las tablas

### Estado de situación patrimonial

Archivo [`situacion_patrimonial.parquet`](situacion_patrimonial.parquet), con 6808 valores de 2014 a 2025. Cada valor se identifica por `anio`, `variable`, `banco`.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año. |
| `variable` | string | Partida del cuadro. Su nombre y tipo están en la lista de partidas (`x-variables`). |
| `banco` | string | Desglose por `banco`, que en la hoja va en las columnas. Sus valores se listan debajo. |
| `valor` | number | Valor publicado en la unidad del paquete. |
| `preliminar` | boolean | La fuente marca el año como preliminar. |

Valores de `banco`: `BCR` (Banco de Crédito de Bolivia), `BDB` (Banco do Brasil), `BEC` (Banco Económico), `BFO` (Banco Fortaleza), `BFS` (Banco Fassil), `BGA` (Banco Ganadero), `BIE` (Banco para el Fomento a Iniciativas Económicas), `BIS` (Banco BISA), `BME` (Banco Mercantil Santa Cruz), `BNA` (Banco de la Nación Argentina), `BNB` (Banco Nacional de Bolivia), `BPR` (Banco Prodem), `BSO` (Banco Solidario), `BUN` (Banco Unión), `TOTAL` (Total de bancos múltiples).

#### Partidas

| Nombre | Variable | Tipo | Notas |
| --- | --- | --- | --- |
| Activo | `activo` | total o saldo |  |
| Disponibilidades | `disponibilidades` | partida |  |
| Inversiones temporarias | `inversiones_temporarias` | partida |  |
| Cartera | `cartera` | total o saldo |  |
| Cartera vigente total | `cartera_vigente_total` | total o saldo |  |
| Cartera vigente | `cartera_vigente` | partida |  |
| Cartera reprogramada vigente | `cartera_reprogramada_vigente` | partida |  |
| Cartera reestructurada vigente | `cartera_reestructurada_vigente` | partida |  |
| Cartera vencida total | `cartera_vencida_total` | total o saldo |  |
| Cartera vencida | `cartera_vencida` | partida |  |
| Cartera reprogramada vencida | `cartera_reprogramada_vencida` | partida |  |
| Cartera reestructurada vencida | `cartera_reestructurada_vencida` | partida |  |
| Cartera en ejecución total | `cartera_ejecucion_total` | total o saldo |  |
| Cartera en ejecución | `cartera_ejecucion` | partida |  |
| Cartera reprogramada en ejecución | `cartera_reprogramada_ejecucion` | partida |  |
| Cartera reestructurada en ejecución | `cartera_reestructurada_ejecucion` | partida |  |
| Productos devengados por cobrar de la cartera | `productos_devengados_cartera` | partida |  |
| Previsión para incobrabilidad de cartera (negativo) | `prevision_incobrabilidad` | partida |  |
| Otras cuentas por cobrar | `otras_cuentas_cobrar` | partida |  |
| Bienes realizables | `bienes_realizables` | partida |  |
| Inversiones permanentes | `inversiones_permanentes` | partida |  |
| Bienes de uso | `bienes_uso` | partida |  |
| Otros activos | `otros_activos` | partida |  |
| Pasivo | `pasivo` | total o saldo |  |
| Obligaciones con el público | `obligaciones_publico` | total o saldo |  |
| Obligaciones con el público a la vista | `obligaciones_publico_vista` | partida |  |
| Obligaciones con el público por cuentas de ahorro | `obligaciones_publico_ahorro` | partida |  |
| Obligaciones con el público a plazo | `obligaciones_publico_plazo` | partida |  |
| Obligaciones con el público restringidas | `obligaciones_publico_restringidas` | partida |  |
| Obligaciones con el público a plazo fijo con anotación en cuenta | `obligaciones_publico_plazo_fijo` | partida |  |
| Cargos devengados por pagar de obligaciones con el público | `cargos_devengados_obligaciones_publico` | partida |  |
| Obligaciones con instituciones fiscales | `obligaciones_instituciones_fiscales` | partida |  |
| Obligaciones con empresas con participación estatal | `obligaciones_empresas_estatales` | partida |  |
| Obligaciones con bancos y entidades de financiamiento | `obligaciones_bancos` | partida |  |
| Otras cuentas por pagar | `otras_cuentas_pagar` | partida |  |
| Previsiones | `previsiones` | partida |  |
| Valores en circulación | `valores_circulacion` | partida |  |
| Obligaciones subordinadas | `obligaciones_subordinadas` | partida |  |
| Patrimonio | `patrimonio` | total o saldo |  |
| Capital social | `capital_social` | partida |  |
| Aportes no capitalizados | `aportes_no_capitalizados` | partida |  |
| Ajustes al patrimonio | `ajustes_patrimonio` | partida |  |
| Reservas | `reservas` | partida |  |
| Resultados acumulados | `resultados_acumulados` | total o saldo |  |
| Utilidades (pérdidas) acumuladas | `utilidades_acumuladas` | partida |  |
| Utilidades (pérdidas) de la gestión | `utilidades_gestion` | partida | Es igual a `resultado_neto_gestion` de la tabla `estado_resultados`. |
| Pasivo más patrimonio | `pasivo_patrimonio` | total o saldo |  |

#### Relaciones entre partidas

Cada relación se comprobó con los valores publicados.

- Total de bancos múltiples = Banco de Crédito de Bolivia + Banco do Brasil + Banco Económico + Banco Fortaleza + Banco Fassil + Banco Ganadero + Banco para el Fomento a Iniciativas Económicas + Banco BISA + Banco Mercantil Santa Cruz + Banco de la Nación Argentina + Banco Nacional de Bolivia + Banco Prodem + Banco Solidario + Banco Unión. Vale para cada partida, entre sus valores de `banco`. No se cumple en 2 de 438 casos: 2019 (Cartera en ejecución total): publicado 2.219.458, calculado 2.181.560; 2019 (Obligaciones con el público): publicado 157.409.599, calculado 157.409.661.
  Fórmula: `TOTAL = BCR + BDB + BEC + BFO + BFS + BGA + BIE + BIS + BME + BNA + BNB + BPR + BSO + BUN`
- Activo = Disponibilidades + Inversiones temporarias + Cartera + Otras cuentas por cobrar + Bienes realizables + Inversiones permanentes + Bienes de uso + Otros activos. No se cumple en 4 de 162 casos: 2017 (Banco BISA): publicado 20.691.942, calculado 20.596.816; 2017 (Total de bancos múltiples): publicado 200.119.078, calculado 200.023.953; 2018 (Banco BISA): publicado 213.734.155, calculado 212.782.898; 2018 (Total de bancos múltiples): publicado 2.141.585.607, calculado 2.140.634.347.
  Fórmula: `activo = disponibilidades + inversiones_temporarias + cartera + otras_cuentas_cobrar + bienes_realizables + inversiones_permanentes + bienes_uso + otros_activos`
- Cartera = Cartera vigente total + Cartera vencida total + Cartera en ejecución total + Productos devengados por cobrar de la cartera + Previsión para incobrabilidad de cartera (negativo). No se cumple en 1 de 151 casos: 2019 (Banco Prodem): publicado 8.183.426, calculado 8.145.528.
  Fórmula: `cartera = cartera_vigente_total + cartera_vencida_total + cartera_ejecucion_total + productos_devengados_cartera + prevision_incobrabilidad`
- Cartera = Cartera vigente + Cartera reprogramada vigente + Cartera reestructurada vigente + Cartera vencida + Cartera reprogramada vencida + Cartera reestructurada vencida + Cartera en ejecución + Cartera reprogramada en ejecución + Cartera reestructurada en ejecución + Productos devengados por cobrar de la cartera + Previsión para incobrabilidad de cartera (negativo). Vale solo en 2018. Se cumple en los 15 casos con datos.
  Fórmula: `cartera = cartera_vigente + cartera_reprogramada_vigente + cartera_reestructurada_vigente + cartera_vencida + cartera_reprogramada_vencida + cartera_reestructurada_vencida + cartera_ejecucion + cartera_reprogramada_ejecucion + cartera_reestructurada_ejecucion + productos_devengados_cartera + prevision_incobrabilidad`
- Cartera vigente total = Cartera vigente + Cartera reprogramada vigente + Cartera reestructurada vigente. Se cumple en los 36 casos con datos.
  Fórmula: `cartera_vigente_total = cartera_vigente + cartera_reprogramada_vigente + cartera_reestructurada_vigente`
- Cartera vencida total = Cartera vencida + Cartera reprogramada vencida + Cartera reestructurada vencida. Se cumple en los 33 casos con datos.
  Fórmula: `cartera_vencida_total = cartera_vencida + cartera_reprogramada_vencida + cartera_reestructurada_vencida`
- Cartera en ejecución total = Cartera en ejecución + Cartera reprogramada en ejecución + Cartera reestructurada en ejecución. Se cumple en los 23 casos con datos.
  Fórmula: `cartera_ejecucion_total = cartera_ejecucion + cartera_reprogramada_ejecucion + cartera_reestructurada_ejecucion`
- Pasivo = Obligaciones con el público + Obligaciones con instituciones fiscales + Obligaciones con empresas con participación estatal + Obligaciones con bancos y entidades de financiamiento + Otras cuentas por pagar + Previsiones + Valores en circulación + Obligaciones subordinadas. No se cumple en 14 de 141 casos: 2018 (Banco de Crédito de Bolivia): publicado 189.762.266, calculado 180.532.561; 2018 (Banco Económico): publicado 98.617.192, calculado 98.503.705; 2018 (Banco Fortaleza): publicado 33.803.722, calculado 33.187.400; 2018 (Banco Fassil): publicado 146.717.398, calculado 144.928.443; 2018 (Banco Ganadero): publicado 115.065.041, calculado 112.540.297; y 9 más.
  Fórmula: `pasivo = obligaciones_publico + obligaciones_instituciones_fiscales + obligaciones_empresas_estatales + obligaciones_bancos + otras_cuentas_pagar + previsiones + valores_circulacion + obligaciones_subordinadas`
- Obligaciones con el público = Obligaciones con el público a la vista + Obligaciones con el público por cuentas de ahorro + Obligaciones con el público a plazo + Obligaciones con el público restringidas + Obligaciones con el público a plazo fijo con anotación en cuenta + Cargos devengados por pagar de obligaciones con el público. No se cumple en 2 de 167 casos: 2019 (Banco Fortaleza): publicado 3.001.108, calculado 3.001.071; 2019 (Banco Fassil): publicado 14.127.394, calculado 14.127.369.
  Fórmula: `obligaciones_publico = obligaciones_publico_vista + obligaciones_publico_ahorro + obligaciones_publico_plazo + obligaciones_publico_restringidas + obligaciones_publico_plazo_fijo + cargos_devengados_obligaciones_publico`
- Patrimonio = Capital social + Aportes no capitalizados + Ajustes al patrimonio + Reservas + Resultados acumulados. Se cumple en los 162 casos con datos.
  Fórmula: `patrimonio = capital_social + aportes_no_capitalizados + ajustes_patrimonio + reservas + resultados_acumulados`
- Resultados acumulados = Utilidades (pérdidas) acumuladas + Utilidades (pérdidas) de la gestión. No se cumple en 2 de 159 casos: 2018 (Banco de la Nación Argentina): publicado -89.047, calculado 3.403; 2018 (Total de bancos múltiples): publicado 18.350.259, calculado 18.442.709.
  Fórmula: `resultados_acumulados = utilidades_acumuladas + utilidades_gestion`
- Pasivo más patrimonio = Pasivo + Patrimonio. Se cumple en los 171 casos con datos.
  Fórmula: `pasivo_patrimonio = pasivo + patrimonio`
- Activo = Pasivo más patrimonio. Se cumple en los 171 casos con datos.
  Fórmula: `activo = pasivo_patrimonio`

### Cuentas contingentes y de orden

Archivo [`fuera_de_balance.parquet`](fuera_de_balance.parquet), con 2526 valores de 2014 a 2025. Cada valor se identifica por `anio`, `variable`, `banco`.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año. |
| `variable` | string | Partida del cuadro. Su nombre y tipo están en la lista de partidas (`x-variables`). |
| `banco` | string | Desglose por `banco`, que en la hoja va en las columnas. Sus valores se listan debajo. |
| `valor` | number | Valor publicado en la unidad del paquete. |
| `preliminar` | boolean | La fuente marca el año como preliminar. |

Valores de `banco`: `BCR` (Banco de Crédito de Bolivia), `BDB` (Banco do Brasil), `BEC` (Banco Económico), `BFO` (Banco Fortaleza), `BFS` (Banco Fassil), `BGA` (Banco Ganadero), `BIE` (Banco para el Fomento a Iniciativas Económicas), `BIS` (Banco BISA), `BME` (Banco Mercantil Santa Cruz), `BNA` (Banco de la Nación Argentina), `BNB` (Banco Nacional de Bolivia), `BPR` (Banco Prodem), `BSO` (Banco Solidario), `BUN` (Banco Unión), `TOTAL` (Total de bancos múltiples).

#### Partidas

| Nombre | Variable | Tipo | Notas |
| --- | --- | --- | --- |
| Cuentas contingentes deudoras | `contingentes_deudoras` | total o saldo |  |
| Cartas de crédito | `cartas_credito` | partida |  |
| Garantías otorgadas | `garantias_otorgadas` | partida |  |
| Documentos descontados | `documentos_descontados` | partida |  |
| Líneas de crédito comprometidas | `lineas_credito_comprometidas` | partida |  |
| Otras contingencias | `otras_contingencias` | partida |  |
| Cuentas de orden deudoras | `orden_deudoras` | total o saldo |  |
| Valores y bienes recibidos en custodia | `valores_custodia` | partida |  |
| Valores y bienes recibidos en administración | `valores_administracion` | partida |  |
| Valores en cobranza | `valores_cobranza` | partida |  |
| Valores y bienes recibidos en consignación | `valores_consignacion` | partida |  |
| Garantías recibidas | `garantias_recibidas` | partida |  |
| Cuentas de registro | `cuentas_registro` | partida |  |
| Cuentas deudoras de fideicomisos con recursos privados | `fideicomisos_deudoras_privados` | partida |  |
| Cuentas deudoras de fideicomisos con recursos del Estado | `fideicomisos_deudoras_estado` | partida |  |
| Cuentas acreedoras de fideicomisos con recursos privados | `fideicomisos_acreedoras_privados` | total o saldo | Contrapartida de las cuentas deudoras de fideicomisos; no forman parte de las cuentas de orden deudoras. |
| Cuentas acreedoras de fideicomisos con recursos del Estado | `fideicomisos_acreedoras_estado` | total o saldo | Contrapartida de las cuentas deudoras de fideicomisos; no forman parte de las cuentas de orden deudoras. |

#### Relaciones entre partidas

Cada relación se comprobó con los valores publicados.

- Total de bancos múltiples = Banco de Crédito de Bolivia + Banco do Brasil + Banco Económico + Banco Fortaleza + Banco Fassil + Banco Ganadero + Banco para el Fomento a Iniciativas Económicas + Banco BISA + Banco Mercantil Santa Cruz + Banco de la Nación Argentina + Banco Nacional de Bolivia + Banco Prodem + Banco Solidario + Banco Unión. Vale para cada partida, entre sus valores de `banco`. Se cumple en los 160 casos con datos.
  Fórmula: `TOTAL = BCR + BDB + BEC + BFO + BFS + BGA + BIE + BIS + BME + BNA + BNB + BPR + BSO + BUN`
- Cuentas contingentes deudoras = Cartas de crédito + Garantías otorgadas + Documentos descontados + Líneas de crédito comprometidas + Otras contingencias. Se cumple en los 146 casos con datos.
  Fórmula: `contingentes_deudoras = cartas_credito + garantias_otorgadas + documentos_descontados + lineas_credito_comprometidas + otras_contingencias`
- Cuentas de orden deudoras = Valores y bienes recibidos en custodia + Valores y bienes recibidos en administración + Valores en cobranza + Valores y bienes recibidos en consignación + Garantías recibidas + Cuentas de registro + Cuentas deudoras de fideicomisos con recursos privados + Cuentas deudoras de fideicomisos con recursos del Estado. Se cumple en los 133 casos con datos.
  Fórmula: `orden_deudoras = valores_custodia + valores_administracion + valores_cobranza + valores_consignacion + garantias_recibidas + cuentas_registro + fideicomisos_deudoras_privados + fideicomisos_deudoras_estado`
- Cuentas acreedoras de fideicomisos con recursos privados = Cuentas deudoras de fideicomisos con recursos privados. Se cumple en los 95 casos con datos.
  Fórmula: `fideicomisos_acreedoras_privados = fideicomisos_deudoras_privados`
- Cuentas acreedoras de fideicomisos con recursos del Estado = Cuentas deudoras de fideicomisos con recursos del Estado. Se cumple en los 68 casos con datos.
  Fórmula: `fideicomisos_acreedoras_estado = fideicomisos_deudoras_estado`

#### Ceros que no son datos

En estos años la fuente publica 0 en partidas que no desglosa. El paquete no guarda esos ceros.

- Desde 2021: «Cuentas acreedoras de fideicomisos con recursos privados», «Cuentas acreedoras de fideicomisos con recursos del Estado». Desde 2021 la fuente publica 0 en las cuentas acreedoras de fideicomisos, aunque sus contrapartidas deudoras tienen saldo.

### Estado de resultados

Archivo [`estado_resultados.parquet`](estado_resultados.parquet), con 3677 valores de 2014 a 2025. Cada valor se identifica por `anio`, `variable`, `banco`.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año. |
| `variable` | string | Partida del cuadro. Su nombre y tipo están en la lista de partidas (`x-variables`). |
| `banco` | string | Desglose por `banco`, que en la hoja va en las columnas. Sus valores se listan debajo. |
| `valor` | number | Valor publicado en la unidad del paquete. |
| `preliminar` | boolean | La fuente marca el año como preliminar. |

Valores de `banco`: `BCR` (Banco de Crédito de Bolivia), `BDB` (Banco do Brasil), `BEC` (Banco Económico), `BFO` (Banco Fortaleza), `BFS` (Banco Fassil), `BGA` (Banco Ganadero), `BIE` (Banco para el Fomento a Iniciativas Económicas), `BIS` (Banco BISA), `BME` (Banco Mercantil Santa Cruz), `BNA` (Banco de la Nación Argentina), `BNB` (Banco Nacional de Bolivia), `BPR` (Banco Prodem), `BSO` (Banco Solidario), `BUN` (Banco Unión), `TOTAL` (Total de bancos múltiples).

#### Partidas

| Nombre | Variable | Tipo | Notas |
| --- | --- | --- | --- |
| Ingresos financieros | `ingresos_financieros` | partida |  |
| Gastos financieros (negativo) | `gastos_financieros` | partida |  |
| Resultado financiero bruto | `resultado_financiero_bruto` | total o saldo |  |
| Otros ingresos operativos | `otros_ingresos_operativos` | partida |  |
| Otros gastos operativos (negativo) | `otros_gastos_operativos` | partida |  |
| Resultado de operación bruto | `resultado_operacion_bruto` | total o saldo |  |
| Recuperación de activos financieros | `recuperacion_activos_financieros` | partida |  |
| Cargos por incobrabilidad y desvalorización de activos financieros (negativo) | `cargos_incobrabilidad` | partida |  |
| Resultado de operación después de incobrables | `resultado_despues_incobrables` | total o saldo |  |
| Gastos de administración (negativo) | `gastos_administracion` | partida |  |
| Resultado de operación neto | `resultado_operacion_neto` | total o saldo |  |
| Abonos por diferencia de cambio y mantenimiento de valor | `abonos_diferencia_cambio` | partida |  |
| Cargos por diferencia de cambio y mantenimiento de valor | `cargos_diferencia_cambio` | partida |  |
| Resultado después de ajuste por diferencia de cambio | `resultado_despues_diferencia_cambio` | total o saldo |  |
| Ingresos (gastos) extraordinarios | `extraordinarios` | partida |  |
| Resultado neto antes de ajustes de gestiones anteriores | `resultado_antes_gestiones_anteriores` | total o saldo |  |
| Ingresos (gastos) de gestiones anteriores | `gestiones_anteriores` | partida |  |
| Resultado antes de impuestos y ajuste por inflación | `resultado_antes_impuestos_inflacion` | total o saldo |  |
| Ajuste contable por efecto de la inflación | `ajuste_inflacion` | partida |  |
| Resultado antes de impuestos | `resultado_antes_impuestos` | total o saldo |  |
| Impuesto sobre las utilidades (negativo) | `impuesto_utilidades` | partida |  |
| Resultado neto de la gestión | `resultado_neto_gestion` | total o saldo |  |

#### Relaciones entre partidas

Cada relación se comprobó con los valores publicados.

- Total de bancos múltiples = Banco de Crédito de Bolivia + Banco do Brasil + Banco Económico + Banco Fortaleza + Banco Fassil + Banco Ganadero + Banco para el Fomento a Iniciativas Económicas + Banco BISA + Banco Mercantil Santa Cruz + Banco de la Nación Argentina + Banco Nacional de Bolivia + Banco Prodem + Banco Solidario + Banco Unión. Vale para cada partida, entre sus valores de `banco`. Se cumple en los 250 casos con datos.
  Fórmula: `TOTAL = BCR + BDB + BEC + BFO + BFS + BGA + BIE + BIS + BME + BNA + BNB + BPR + BSO + BUN`
- Resultado financiero bruto = Ingresos financieros + Gastos financieros (negativo). Se cumple en los 171 casos con datos.
  Fórmula: `resultado_financiero_bruto = ingresos_financieros + gastos_financieros`
- Resultado de operación bruto = Resultado financiero bruto + Otros ingresos operativos + Otros gastos operativos (negativo). Se cumple en los 171 casos con datos.
  Fórmula: `resultado_operacion_bruto = resultado_financiero_bruto + otros_ingresos_operativos + otros_gastos_operativos`
- Resultado de operación después de incobrables = Resultado de operación bruto + Recuperación de activos financieros + Cargos por incobrabilidad y desvalorización de activos financieros (negativo). Se cumple en los 171 casos con datos.
  Fórmula: `resultado_despues_incobrables = resultado_operacion_bruto + recuperacion_activos_financieros + cargos_incobrabilidad`
- Resultado de operación neto = Resultado de operación después de incobrables + Gastos de administración (negativo). Se cumple en los 171 casos con datos.
  Fórmula: `resultado_operacion_neto = resultado_despues_incobrables + gastos_administracion`
- Resultado después de ajuste por diferencia de cambio = Resultado de operación neto + Abonos por diferencia de cambio y mantenimiento de valor + Cargos por diferencia de cambio y mantenimiento de valor. Se cumple en los 166 casos con datos.
  Fórmula: `resultado_despues_diferencia_cambio = resultado_operacion_neto + abonos_diferencia_cambio + cargos_diferencia_cambio`
- Resultado neto antes de ajustes de gestiones anteriores = Resultado después de ajuste por diferencia de cambio + Ingresos (gastos) extraordinarios. No se cumple en 3 de 151 casos: 2018 (Banco de Crédito de Bolivia): publicado 2.324.660, calculado 2.326.478; 2018 (Banco Económico): publicado 1.527.934, calculado 1.527.989; 2018 (Total de bancos múltiples): publicado 28.284.369, calculado 28.286.241.
  Fórmula: `resultado_antes_gestiones_anteriores = resultado_despues_diferencia_cambio + extraordinarios`
- Resultado antes de impuestos y ajuste por inflación = Resultado neto antes de ajustes de gestiones anteriores + Ingresos (gastos) de gestiones anteriores. No se cumple en 12 de 166 casos: 2018 (Banco de Crédito de Bolivia): publicado 2.355.804, calculado 2.364.323; 2018 (Banco do Brasil): publicado 45.604, calculado 45.979; 2018 (Banco Económico): publicado 1.515.096, calculado 1.528.827; 2018 (Banco Fortaleza): publicado 437.405, calculado 439.596; 2018 (Banco Fassil): publicado 609.360, calculado 613.735; y 7 más.
  Fórmula: `resultado_antes_impuestos_inflacion = resultado_antes_gestiones_anteriores + gestiones_anteriores`
- Resultado antes de impuestos = Resultado antes de impuestos y ajuste por inflación + Ajuste contable por efecto de la inflación. Se cumple en los 171 casos con datos.
  Fórmula: `resultado_antes_impuestos = resultado_antes_impuestos_inflacion + ajuste_inflacion`
- Resultado neto de la gestión = Resultado antes de impuestos + Impuesto sobre las utilidades (negativo). Se cumple en los 164 casos con datos.
  Fórmula: `resultado_neto_gestion = resultado_antes_impuestos + impuesto_utilidades`

#### Signos invertidos

La fuente cambió su convención de signo en algunos años. En esos años el paquete guarda el valor con el signo contrario al publicado, para que toda la serie use la misma convención.

- Desde 2024: «Gastos financieros (negativo)», «Otros gastos operativos (negativo)», «Cargos por incobrabilidad y desvalorización de activos financieros (negativo)», «Gastos de administración (negativo)», «Cargos por diferencia de cambio y mantenimiento de valor», «Impuesto sobre las utilidades (negativo)». Desde 2024 la fuente publica en positivo las partidas que se restan (-); antes las publicaba en negativo. Con el signo invertido, todos los años cumplen las mismas fórmulas.
- 2018: «Cargos por diferencia de cambio y mantenimiento de valor», «Cargos por incobrabilidad y desvalorización de activos financieros (negativo)», «Gastos de administración (negativo)», «Gastos financieros (negativo)», «Impuesto sobre las utilidades (negativo)», «Otros gastos operativos (negativo)». En 2018 la fuente publica en positivo las partidas que se restan (-); en los demás años, en negativo. Con el signo invertido, todos los años cumplen las mismas fórmulas.

## De dónde viene

Es el cuadro `c01060209` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01060209.htm). La fuente lo actualizó el 2026-09-30 y se descargó el 2026-11-29.

El cuadro cita:

- Fuente: Autoridad de Supervisión del Sistema Financiero (ASFI).

Las partidas, relaciones y notas están declaradas en `codigo/modelos/c01060209.yaml` y se leen con `codigo/extraccion/modelo.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
