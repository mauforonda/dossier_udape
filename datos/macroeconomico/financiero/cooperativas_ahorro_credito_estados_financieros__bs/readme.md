# Cooperativas de ahorro y crédito - estados financieros

## Qué es

Datos de 2014 a 2025, en bolivianos. Cuadro contable en seis tablas, con partidas y relaciones comprobadas con los valores publicados.

|  |  |
| --- | --- |
| Periodo | 2014–2025, anual |
| Unidad | En bolivianos |
| Territorio más detallado | nacional |
| Tema | macroeconómico / financiero / sistema no bancario |

### Tablas

- **Estado de situación patrimonial (2014–2020)** ([`situacion_patrimonial_2014_2020.parquet`](situacion_patrimonial_2014_2020.parquet), 2014–2020). Activo, pasivo y patrimonio al cierre de cada año. La previsión para incobrabilidad se publica con signo negativo y se suma.
- **Cuentas contingentes y de orden (2014–2020)** ([`fuera_de_balance_2014_2020.parquet`](fuera_de_balance_2014_2020.parquet), 2014–2020). Cuentas fuera de balance: compromisos contingentes y valores de terceros que la entidad registra pero que no son activo ni pasivo propios.
- **Estado de resultados (2014–2020)** ([`estado_resultados_2014_2020.parquet`](estado_resultados_2014_2020.parquet), 2014–2020). Resultados de la gestión en cadena: cada resultado es el anterior más los ingresos y menos los gastos. Los gastos se publican con signo negativo, así que las fórmulas suman.
- **Estado de situación patrimonial (desde 2021)** ([`situacion_patrimonial_2021.parquet`](situacion_patrimonial_2021.parquet), 2021–2025). Activo, pasivo y patrimonio al cierre de cada año. La previsión para incobrabilidad se publica con signo negativo y se suma.
- **Cuentas contingentes y de orden (desde 2021)** ([`fuera_de_balance_2021.parquet`](fuera_de_balance_2021.parquet), 2021–2025). Cuentas fuera de balance: compromisos contingentes y valores de terceros que la entidad registra pero que no son activo ni pasivo propios.
- **Estado de resultados (desde 2021)** ([`estado_resultados_2021.parquet`](estado_resultados_2021.parquet), 2021–2025). Resultados de la gestión en cadena: cada resultado es el anterior más los ingresos y menos los gastos. Los gastos se publican con signo negativo, así que las fórmulas suman.

### Notas de la fuente

- Nota: La información corresponde al 31 de diciembre de cada año

## Cómo usarlo

- Cuadro contable: sus partidas no forman un árbol de sumas. Hay saldos con signo, resultados en cadena y detalles parciales; use las relaciones declaradas en cada tabla.
- Cada tabla tiene su propio archivo parquet. No combine tablas distintas: usan metodologías o estructuras diferentes.
- Cada fila es un valor identificado por `anio`, `variable` y las demás columnas de `primaryKey`. Fije o agrupe todas esas columnas en cada consulta.
- Para sumar o descomponer, use las relaciones de la tabla (expresiones SQL válidas sobre la tabla pivotada por `variable`, como muestran las consultas de ejemplo).
- Tipo de cada variable: «partida» no se descompone en el cuadro; «total o saldo» se obtiene de otras partidas (el paquete guarda el valor publicado); «detalle parcial» cubre solo parte de su total; «indicador» es un cociente o porcentaje y no se suma.

### Advertencias

- En «Estado de situación patrimonial (2014–2020)», la relación Pasivo = Obligaciones con el público + Obligaciones con instituciones fiscales + Obligaciones con bancos y entidades de financiamiento + Otras cuentas por pagar + Previsiones + Valores en circulación + Obligaciones subordinadas + Obligaciones con empresas con participación estatal no se cumple en 2020. Es una diferencia de la fuente; el paquete conserva los valores publicados.
- En «Estado de situación patrimonial (2014–2020)», la relación Resultados acumulados = Utilidades (pérdidas) acumuladas + Utilidades (pérdidas) de la gestión no se cumple en 2018. Es una diferencia de la fuente; el paquete conserva los valores publicados.
- En «Estado de situación patrimonial (2014–2020)», la relación Activo = Pasivo + patrimonio no se cumple en 2014 y 2015. Es una diferencia de la fuente; el paquete conserva los valores publicados.
- En «Estado de situación patrimonial (desde 2021)», la relación Activo = Disponibilidades + Inversiones temporarias + Cartera + Otras cuentas por cobrar + Bienes realizables + Inversiones permanentes + Bienes de uso + Otros activos no se cumple en 2021. Es una diferencia de la fuente; el paquete conserva los valores publicados.
- En «Estado de situación patrimonial (desde 2021)», la relación Cartera = Cartera vigente total + Cartera vencida total + Cartera en ejecución total + Productos devengados por cobrar de la cartera + Previsión para incobrabilidad de cartera (negativo) no se cumple en 2021. Es una diferencia de la fuente; el paquete conserva los valores publicados.
- En «Estado de resultados (desde 2021)», la relación Resultado neto de la gestión = Resultado antes de impuestos + Impuesto sobre las utilidades (negativo) no se cumple en 2023. Es una diferencia de la fuente; el paquete conserva los valores publicados.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Activo» en la tabla «Estado de situación patrimonial (2014–2020)»:

```sql
select anio, valor, preliminar
from 'datos/macroeconomico/financiero/cooperativas_ahorro_credito_estados_financieros__bs/situacion_patrimonial_2014_2020.parquet'
where variable = 'activo'
order by all;
```

Comprobar la relación Activo = Disponibilidades + Inversiones temporarias + Cartera + Otras cuentas por cobrar + Bienes realizables + Inversiones permanentes + Bienes de uso + Otros activos:

```sql
with t as (
  pivot (select anio, variable, valor
         from 'datos/macroeconomico/financiero/cooperativas_ahorro_credito_estados_financieros__bs/situacion_patrimonial_2014_2020.parquet')
  on variable using first(valor)
)
select anio, activo as publicado, disponibilidades + inversiones_temporarias + cartera + otras_cuentas_cobrar + bienes_realizables + inversiones_permanentes + bienes_uso + otros_activos as calculado
from t
order by anio;
```

Serie de «Cuentas contingentes deudoras» en la tabla «Cuentas contingentes y de orden (2014–2020)»:

```sql
select anio, valor, preliminar
from 'datos/macroeconomico/financiero/cooperativas_ahorro_credito_estados_financieros__bs/fuera_de_balance_2014_2020.parquet'
where variable = 'contingentes_deudoras'
order by all;
```

Serie de «Estado de ganancias y pérdidas» en la tabla «Estado de resultados (2014–2020)»:

```sql
select anio, valor, preliminar
from 'datos/macroeconomico/financiero/cooperativas_ahorro_credito_estados_financieros__bs/estado_resultados_2014_2020.parquet'
where variable = 'estado_ganancias_perdidas'
order by all;
```

Comprobar la relación Resultado financiero bruto = Estado de ganancias y pérdidas + Ingresos financieros + Gastos financieros (negativo):

```sql
with t as (
  pivot (select anio, variable, valor
         from 'datos/macroeconomico/financiero/cooperativas_ahorro_credito_estados_financieros__bs/estado_resultados_2014_2020.parquet')
  on variable using first(valor)
)
select anio, resultado_financiero_bruto as publicado, estado_ganancias_perdidas + ingresos_financieros + gastos_financieros as calculado
from t
order by anio;
```

Serie de «Activo» en la tabla «Estado de situación patrimonial (desde 2021)»:

```sql
select anio, valor, preliminar
from 'datos/macroeconomico/financiero/cooperativas_ahorro_credito_estados_financieros__bs/situacion_patrimonial_2021.parquet'
where variable = 'activo'
order by all;
```

Comprobar la relación Activo = Disponibilidades + Inversiones temporarias + Cartera + Otras cuentas por cobrar + Bienes realizables + Inversiones permanentes + Bienes de uso + Otros activos:

```sql
with t as (
  pivot (select anio, variable, valor
         from 'datos/macroeconomico/financiero/cooperativas_ahorro_credito_estados_financieros__bs/situacion_patrimonial_2021.parquet')
  on variable using first(valor)
)
select anio, activo as publicado, disponibilidades + inversiones_temporarias + cartera + otras_cuentas_cobrar + bienes_realizables + inversiones_permanentes + bienes_uso + otros_activos as calculado
from t
order by anio;
```

Serie de «Cuentas contingentes deudoras» en la tabla «Cuentas contingentes y de orden (desde 2021)»:

```sql
select anio, valor, preliminar
from 'datos/macroeconomico/financiero/cooperativas_ahorro_credito_estados_financieros__bs/fuera_de_balance_2021.parquet'
where variable = 'contingentes_deudoras'
order by all;
```

Serie de «Ingresos financieros» en la tabla «Estado de resultados (desde 2021)»:

```sql
select anio, valor, preliminar
from 'datos/macroeconomico/financiero/cooperativas_ahorro_credito_estados_financieros__bs/estado_resultados_2021.parquet'
where variable = 'ingresos_financieros'
order by all;
```

Comprobar la relación Resultado financiero bruto = Ingresos financieros + Gastos financieros (negativo):

```sql
with t as (
  pivot (select anio, variable, valor
         from 'datos/macroeconomico/financiero/cooperativas_ahorro_credito_estados_financieros__bs/estado_resultados_2021.parquet')
  on variable using first(valor)
)
select anio, resultado_financiero_bruto as publicado, ingresos_financieros + gastos_financieros as calculado
from t
order by anio;
```

## Contenido de las tablas

### Estado de situación patrimonial (2014–2020)

Archivo [`situacion_patrimonial_2014_2020.parquet`](situacion_patrimonial_2014_2020.parquet), con 272 valores de 2014 a 2020. Cada valor se identifica por `anio`, `variable`.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año. |
| `variable` | string | Partida del cuadro. Su nombre y tipo están en la lista de partidas (`x-variables`). |
| `valor` | number | Valor publicado en la unidad del paquete. |
| `preliminar` | boolean | La fuente marca el año como preliminar. |

#### Partidas

| Nombre | Variable | Tipo | Notas |
| --- | --- | --- | --- |
| Activo | `activo` | total o saldo |  |
| Disponibilidades | `disponibilidades` | partida |  |
| Inversiones temporarias | `inversiones_temporarias` | partida |  |
| Cartera | `cartera` | partida |  |
| Cartera vigente | `cartera_vigente` | detalle parcial de «Cartera» |  |
| Cartera reprogramada o reestructurada vigente | `cartera_reprogramada_reestructurada_vigente` | detalle parcial de «Cartera» |  |
| Cartera reprogramada o reestructurada vencida | `cartera_reprogramada_reestructurada_vencida` | detalle parcial de «Cartera» |  |
| Cartera reprogramada o reestructurada en ejecución | `cartera_reprogramada_reestructurada_ejecucion` | detalle parcial de «Cartera» |  |
| Productos devengados por cobrar de la cartera | `productos_devengados_cartera` | detalle parcial de «Cartera» |  |
| Previsión para incobrabilidad de cartera (negativo) | `prevision_incobrabilidad` | detalle parcial de «Cartera» |  |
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
| Obligaciones con bancos y entidades de financiamiento | `obligaciones_bancos` | partida |  |
| Otras cuentas por pagar | `otras_cuentas_pagar` | partida |  |
| Previsiones | `previsiones` | partida |  |
| Valores en circulación | `valores_circulacion` | partida |  |
| Obligaciones subordinadas | `obligaciones_subordinadas` | partida |  |
| Obligaciones con empresas con participación estatal | `obligaciones_empresas_estatales` | partida |  |
| Patrimonio | `patrimonio` | total o saldo |  |
| Capital social | `capital_social` | partida |  |
| Aportes no capitalizados | `aportes_no_capitalizados` | partida |  |
| Ajustes al patrimonio | `ajustes_patrimonio` | partida |  |
| Reservas | `reservas` | partida |  |
| Resultados acumulados | `resultados_acumulados` | total o saldo |  |
| Utilidades (pérdidas) acumuladas | `utilidades_acumuladas` | partida |  |
| Utilidades (pérdidas) de la gestión | `utilidades_gestion` | partida |  |
| Pasivo + patrimonio | `pasivo_patrimonio` | total o saldo |  |

#### Relaciones entre partidas

Cada relación se comprobó con los valores publicados.

- Activo = Disponibilidades + Inversiones temporarias + Cartera + Otras cuentas por cobrar + Bienes realizables + Inversiones permanentes + Bienes de uso + Otros activos. Se cumple en los 7 casos con datos.
  Fórmula: `activo = disponibilidades + inversiones_temporarias + cartera + otras_cuentas_cobrar + bienes_realizables + inversiones_permanentes + bienes_uso + otros_activos`
- Pasivo = Obligaciones con el público + Obligaciones con instituciones fiscales + Obligaciones con bancos y entidades de financiamiento + Otras cuentas por pagar + Previsiones + Valores en circulación + Obligaciones subordinadas + Obligaciones con empresas con participación estatal. No se cumple en 1 de 6 casos: 2020: publicado 7.611.010.914, calculado 7.605.946.162.
  Fórmula: `pasivo = obligaciones_publico + obligaciones_instituciones_fiscales + obligaciones_bancos + otras_cuentas_pagar + previsiones + valores_circulacion + obligaciones_subordinadas + obligaciones_empresas_estatales`
- Obligaciones con el público = Obligaciones con el público a la vista + Obligaciones con el público por cuentas de ahorro + Obligaciones con el público a plazo + Obligaciones con el público restringidas + Obligaciones con el público a plazo fijo con anotación en cuenta + Cargos devengados por pagar de obligaciones con el público. Se cumple en los 7 casos con datos.
  Fórmula: `obligaciones_publico = obligaciones_publico_vista + obligaciones_publico_ahorro + obligaciones_publico_plazo + obligaciones_publico_restringidas + obligaciones_publico_plazo_fijo + cargos_devengados_obligaciones_publico`
- Patrimonio = Capital social + Aportes no capitalizados + Ajustes al patrimonio + Reservas + Resultados acumulados. Se cumple en los 7 casos con datos.
  Fórmula: `patrimonio = capital_social + aportes_no_capitalizados + ajustes_patrimonio + reservas + resultados_acumulados`
- Resultados acumulados = Utilidades (pérdidas) acumuladas + Utilidades (pérdidas) de la gestión. No se cumple en 1 de 7 casos: 2018: publicado 36.540.675, calculado 42.207.894.
  Fórmula: `resultados_acumulados = utilidades_acumuladas + utilidades_gestion`
- Pasivo + patrimonio = Pasivo + Patrimonio. Se cumple en los 7 casos con datos.
  Fórmula: `pasivo_patrimonio = pasivo + patrimonio`
- Activo = Pasivo + patrimonio. No se cumple en 2 de 7 casos: 2014: publicado 6.346.780.986, calculado 6.346.780.988; 2015: publicado 6.742.531.657, calculado 6.742.531.659.
  Fórmula: `activo = pasivo_patrimonio`

#### Detalles parciales

Estos detalles no cubren todo su total: la diferencia es lo que la fuente no detalla.

- «Cartera vigente» es parte de «Cartera».
- «Cartera reprogramada o reestructurada vigente» es parte de «Cartera».
- «Cartera reprogramada o reestructurada vencida» es parte de «Cartera».
- «Cartera reprogramada o reestructurada en ejecución» es parte de «Cartera».
- «Productos devengados por cobrar de la cartera» es parte de «Cartera».
- «Previsión para incobrabilidad de cartera (negativo)» es parte de «Cartera».

### Cuentas contingentes y de orden (2014–2020)

Archivo [`fuera_de_balance_2014_2020.parquet`](fuera_de_balance_2014_2020.parquet), con 14 valores de 2014 a 2020. Cada valor se identifica por `anio`, `variable`.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año. |
| `variable` | string | Partida del cuadro. Su nombre y tipo están en la lista de partidas (`x-variables`). |
| `valor` | number | Valor publicado en la unidad del paquete. |
| `preliminar` | boolean | La fuente marca el año como preliminar. |

#### Partidas

| Nombre | Variable | Tipo | Notas |
| --- | --- | --- | --- |
| Cuentas contingentes deudoras | `contingentes_deudoras` | partida |  |
| Cuentas de orden deudoras | `orden_deudoras` | partida |  |

### Estado de resultados (2014–2020)

Archivo [`estado_resultados_2014_2020.parquet`](estado_resultados_2014_2020.parquet), con 175 valores de 2014 a 2020. Cada valor se identifica por `anio`, `variable`.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año. |
| `variable` | string | Partida del cuadro. Su nombre y tipo están en la lista de partidas (`x-variables`). |
| `valor` | number | Valor publicado en la unidad del paquete. |
| `preliminar` | boolean | La fuente marca el año como preliminar. |

#### Partidas

| Nombre | Variable | Tipo | Notas |
| --- | --- | --- | --- |
| Estado de ganancias y pérdidas | `estado_ganancias_perdidas` | partida |  |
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
| Ingresos extraordinarios | `ingresos_extraordinarios` | partida |  |
| Gastos extraordinarios | `gastos_extraordinarios` | partida |  |
| Resultado neto antes de ajustes de gestiones anteriores | `resultado_antes_gestiones_anteriores` | total o saldo |  |
| Ingresos de gestiones anteriores | `ingresos_gestiones_anteriores` | partida |  |
| Gastos de gestiones anteriores | `gastos_gestiones_anteriores` | partida |  |
| Resultado antes de impuestos y ajuste por inflación | `resultado_antes_impuestos_inflacion` | total o saldo |  |
| Ajuste contable por efecto de la inflación | `ajuste_inflacion` | partida |  |
| Resultado antes de impuestos | `resultado_antes_impuestos` | total o saldo |  |
| Impuesto sobre las utilidades (negativo) | `impuesto_utilidades` | partida |  |
| Resultado neto de la gestión | `resultado_neto_gestion` | total o saldo |  |

#### Relaciones entre partidas

Cada relación se comprobó con los valores publicados.

- Resultado financiero bruto = Estado de ganancias y pérdidas + Ingresos financieros + Gastos financieros (negativo). Se cumple en los 7 casos con datos.
  Fórmula: `resultado_financiero_bruto = estado_ganancias_perdidas + ingresos_financieros + gastos_financieros`
- Resultado de operación bruto = Resultado financiero bruto + Otros ingresos operativos + Otros gastos operativos (negativo). Se cumple en los 7 casos con datos.
  Fórmula: `resultado_operacion_bruto = resultado_financiero_bruto + otros_ingresos_operativos + otros_gastos_operativos`
- Resultado de operación después de incobrables = Resultado de operación bruto + Recuperación de activos financieros + Cargos por incobrabilidad y desvalorización de activos financieros (negativo). Se cumple en los 7 casos con datos.
  Fórmula: `resultado_despues_incobrables = resultado_operacion_bruto + recuperacion_activos_financieros + cargos_incobrabilidad`
- Resultado de operación neto = Resultado de operación después de incobrables + Gastos de administración (negativo). Se cumple en los 7 casos con datos.
  Fórmula: `resultado_operacion_neto = resultado_despues_incobrables + gastos_administracion`
- Resultado después de ajuste por diferencia de cambio = Resultado de operación neto + Abonos por diferencia de cambio y mantenimiento de valor + Cargos por diferencia de cambio y mantenimiento de valor. Se cumple en los 7 casos con datos.
  Fórmula: `resultado_despues_diferencia_cambio = resultado_operacion_neto + abonos_diferencia_cambio + cargos_diferencia_cambio`
- Resultado neto antes de ajustes de gestiones anteriores = Resultado después de ajuste por diferencia de cambio + Ingresos extraordinarios + Gastos extraordinarios. Se cumple en los 7 casos con datos.
  Fórmula: `resultado_antes_gestiones_anteriores = resultado_despues_diferencia_cambio + ingresos_extraordinarios + gastos_extraordinarios`
- Resultado antes de impuestos y ajuste por inflación = Resultado neto antes de ajustes de gestiones anteriores + Ingresos de gestiones anteriores + Gastos de gestiones anteriores. Se cumple en los 7 casos con datos.
  Fórmula: `resultado_antes_impuestos_inflacion = resultado_antes_gestiones_anteriores + ingresos_gestiones_anteriores + gastos_gestiones_anteriores`
- Resultado antes de impuestos = Resultado antes de impuestos y ajuste por inflación + Ajuste contable por efecto de la inflación. Se cumple en los 7 casos con datos.
  Fórmula: `resultado_antes_impuestos = resultado_antes_impuestos_inflacion + ajuste_inflacion`
- Resultado neto de la gestión = Resultado antes de impuestos + Impuesto sobre las utilidades (negativo). Se cumple en los 7 casos con datos.
  Fórmula: `resultado_neto_gestion = resultado_antes_impuestos + impuesto_utilidades`

#### Signos invertidos

La fuente cambió su convención de signo en algunos años. En esos años el paquete guarda el valor con el signo contrario al publicado, para que toda la serie use la misma convención.

- 2018: «Cargos por diferencia de cambio y mantenimiento de valor», «Cargos por incobrabilidad y desvalorización de activos financieros (negativo)», «Gastos de administración (negativo)», «Gastos extraordinarios», «Gastos financieros (negativo)», «Gastos de gestiones anteriores», «Impuesto sobre las utilidades (negativo)», «Otros gastos operativos (negativo)». En 2018 la fuente publica en positivo las partidas que se restan (-); en los demás años, en negativo. Con el signo invertido, todos los años cumplen las mismas fórmulas.

### Estado de situación patrimonial (desde 2021)

Archivo [`situacion_patrimonial_2021.parquet`](situacion_patrimonial_2021.parquet), con 190 valores de 2021 a 2025. Cada valor se identifica por `anio`, `variable`.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año. |
| `variable` | string | Partida del cuadro. Su nombre y tipo están en la lista de partidas (`x-variables`). |
| `valor` | number | Valor publicado en la unidad del paquete. |
| `preliminar` | boolean | La fuente marca el año como preliminar. |

#### Partidas

| Nombre | Variable | Tipo | Notas |
| --- | --- | --- | --- |
| Activo | `activo` | total o saldo |  |
| Disponibilidades | `disponibilidades` | partida |  |
| Inversiones temporarias | `inversiones_temporarias` | partida |  |
| Cartera | `cartera` | total o saldo |  |
| Cartera vigente total | `cartera_vigente_total` | partida |  |
| Cartera vencida total | `cartera_vencida_total` | partida |  |
| Cartera en ejecución total | `cartera_ejecucion_total` | partida |  |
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
| Obligaciones con bancos y entidades de financiamiento | `obligaciones_bancos` | partida |  |
| Otras cuentas por pagar | `otras_cuentas_pagar` | partida |  |
| Previsiones | `previsiones` | partida |  |
| Valores en circulación | `valores_circulacion` | partida |  |
| Obligaciones subordinadas | `obligaciones_subordinadas` | partida |  |
| Obligaciones con empresas con participación estatal | `obligaciones_empresas_estatales` | partida |  |
| Patrimonio | `patrimonio` | total o saldo |  |
| Capital social | `capital_social` | partida |  |
| Aportes no capitalizados | `aportes_no_capitalizados` | partida |  |
| Ajustes al patrimonio | `ajustes_patrimonio` | partida |  |
| Reservas | `reservas` | partida |  |
| Resultados acumulados | `resultados_acumulados` | total o saldo |  |
| Utilidades (pérdidas) acumuladas | `utilidades_acumuladas` | partida |  |
| Utilidades (pérdidas) de la gestión | `utilidades_gestion` | partida |  |
| Pasivo + patrimonio | `pasivo_patrimonio` | total o saldo |  |

#### Relaciones entre partidas

Cada relación se comprobó con los valores publicados.

- Activo = Disponibilidades + Inversiones temporarias + Cartera + Otras cuentas por cobrar + Bienes realizables + Inversiones permanentes + Bienes de uso + Otros activos. No se cumple en 1 de 5 casos: 2021: publicado 9.465.708.484, calculado 2.477.332.553.
  Fórmula: `activo = disponibilidades + inversiones_temporarias + cartera + otras_cuentas_cobrar + bienes_realizables + inversiones_permanentes + bienes_uso + otros_activos`
- Cartera = Cartera vigente total + Cartera vencida total + Cartera en ejecución total + Productos devengados por cobrar de la cartera + Previsión para incobrabilidad de cartera (negativo). No se cumple en 1 de 5 casos: 2021: publicado 6.995.371, calculado 304.384.061.
  Fórmula: `cartera = cartera_vigente_total + cartera_vencida_total + cartera_ejecucion_total + productos_devengados_cartera + prevision_incobrabilidad`
- Pasivo = Obligaciones con el público + Obligaciones con instituciones fiscales + Obligaciones con bancos y entidades de financiamiento + Otras cuentas por pagar + Previsiones + Valores en circulación + Obligaciones subordinadas + Obligaciones con empresas con participación estatal. Se cumple en los 5 casos con datos.
  Fórmula: `pasivo = obligaciones_publico + obligaciones_instituciones_fiscales + obligaciones_bancos + otras_cuentas_pagar + previsiones + valores_circulacion + obligaciones_subordinadas + obligaciones_empresas_estatales`
- Obligaciones con el público = Obligaciones con el público a la vista + Obligaciones con el público por cuentas de ahorro + Obligaciones con el público a plazo + Obligaciones con el público restringidas + Obligaciones con el público a plazo fijo con anotación en cuenta + Cargos devengados por pagar de obligaciones con el público. Se cumple en los 5 casos con datos.
  Fórmula: `obligaciones_publico = obligaciones_publico_vista + obligaciones_publico_ahorro + obligaciones_publico_plazo + obligaciones_publico_restringidas + obligaciones_publico_plazo_fijo + cargos_devengados_obligaciones_publico`
- Patrimonio = Capital social + Aportes no capitalizados + Ajustes al patrimonio + Reservas + Resultados acumulados. Se cumple en los 5 casos con datos.
  Fórmula: `patrimonio = capital_social + aportes_no_capitalizados + ajustes_patrimonio + reservas + resultados_acumulados`
- Resultados acumulados = Utilidades (pérdidas) acumuladas + Utilidades (pérdidas) de la gestión. Se cumple en los 5 casos con datos.
  Fórmula: `resultados_acumulados = utilidades_acumuladas + utilidades_gestion`
- Pasivo + patrimonio = Pasivo + Patrimonio. Se cumple en los 5 casos con datos.
  Fórmula: `pasivo_patrimonio = pasivo + patrimonio`
- Activo = Pasivo + patrimonio. Se cumple en los 5 casos con datos.
  Fórmula: `activo = pasivo_patrimonio`

### Cuentas contingentes y de orden (desde 2021)

Archivo [`fuera_de_balance_2021.parquet`](fuera_de_balance_2021.parquet), con 10 valores de 2021 a 2025. Cada valor se identifica por `anio`, `variable`.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año. |
| `variable` | string | Partida del cuadro. Su nombre y tipo están en la lista de partidas (`x-variables`). |
| `valor` | number | Valor publicado en la unidad del paquete. |
| `preliminar` | boolean | La fuente marca el año como preliminar. |

#### Partidas

| Nombre | Variable | Tipo | Notas |
| --- | --- | --- | --- |
| Cuentas contingentes deudoras | `contingentes_deudoras` | partida |  |
| Cuentas de orden deudoras | `orden_deudoras` | partida |  |

### Estado de resultados (desde 2021)

Archivo [`estado_resultados_2021.parquet`](estado_resultados_2021.parquet), con 115 valores de 2021 a 2025. Cada valor se identifica por `anio`, `variable`.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año. |
| `variable` | string | Partida del cuadro. Su nombre y tipo están en la lista de partidas (`x-variables`). |
| `valor` | number | Valor publicado en la unidad del paquete. |
| `preliminar` | boolean | La fuente marca el año como preliminar. |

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
| Ingresos extraordinarios | `ingresos_extraordinarios` | partida |  |
| Gastos extraordinarios | `gastos_extraordinarios` | partida |  |
| Resultado neto antes de ajustes de gestiones anteriores | `resultado_antes_gestiones_anteriores` | total o saldo |  |
| Ingresos de gestiones anteriores | `ingresos_gestiones_anteriores` | partida |  |
| Gastos de gestiones anteriores | `gastos_gestiones_anteriores` | partida |  |
| Resultado antes de impuestos y ajuste por inflación | `resultado_antes_impuestos_inflacion` | total o saldo |  |
| Ajuste contable por efecto de la inflación | `ajuste_inflacion` | partida |  |
| Resultado antes de impuestos | `resultado_antes_impuestos` | total o saldo |  |
| Impuesto sobre las utilidades (negativo) | `impuesto_utilidades` | partida |  |
| Resultado neto de la gestión | `resultado_neto_gestion` | total o saldo |  |

#### Relaciones entre partidas

Cada relación se comprobó con los valores publicados.

- Resultado financiero bruto = Ingresos financieros + Gastos financieros (negativo). Se cumple en los 5 casos con datos.
  Fórmula: `resultado_financiero_bruto = ingresos_financieros + gastos_financieros`
- Resultado de operación bruto = Resultado financiero bruto + Otros ingresos operativos + Otros gastos operativos (negativo). Se cumple en los 5 casos con datos.
  Fórmula: `resultado_operacion_bruto = resultado_financiero_bruto + otros_ingresos_operativos + otros_gastos_operativos`
- Resultado de operación después de incobrables = Resultado de operación bruto + Recuperación de activos financieros + Cargos por incobrabilidad y desvalorización de activos financieros (negativo). Se cumple en los 5 casos con datos.
  Fórmula: `resultado_despues_incobrables = resultado_operacion_bruto + recuperacion_activos_financieros + cargos_incobrabilidad`
- Resultado de operación neto = Resultado de operación después de incobrables + Gastos de administración (negativo). Se cumple en los 5 casos con datos.
  Fórmula: `resultado_operacion_neto = resultado_despues_incobrables + gastos_administracion`
- Resultado después de ajuste por diferencia de cambio = Resultado de operación neto + Abonos por diferencia de cambio y mantenimiento de valor + Cargos por diferencia de cambio y mantenimiento de valor. Se cumple en los 5 casos con datos.
  Fórmula: `resultado_despues_diferencia_cambio = resultado_operacion_neto + abonos_diferencia_cambio + cargos_diferencia_cambio`
- Resultado neto antes de ajustes de gestiones anteriores = Resultado después de ajuste por diferencia de cambio + Ingresos extraordinarios + Gastos extraordinarios. Se cumple en los 2 casos con datos.
  Fórmula: `resultado_antes_gestiones_anteriores = resultado_despues_diferencia_cambio + ingresos_extraordinarios + gastos_extraordinarios`
- Resultado antes de impuestos y ajuste por inflación = Resultado neto antes de ajustes de gestiones anteriores + Ingresos de gestiones anteriores + Gastos de gestiones anteriores. Se cumple en los 3 casos con datos.
  Fórmula: `resultado_antes_impuestos_inflacion = resultado_antes_gestiones_anteriores + ingresos_gestiones_anteriores + gastos_gestiones_anteriores`
- Resultado antes de impuestos = Resultado antes de impuestos y ajuste por inflación + Ajuste contable por efecto de la inflación. Se cumple en los 5 casos con datos.
  Fórmula: `resultado_antes_impuestos = resultado_antes_impuestos_inflacion + ajuste_inflacion`
- Resultado neto de la gestión = Resultado antes de impuestos + Impuesto sobre las utilidades (negativo). No se cumple en 1 de 5 casos: 2023: publicado 15.808.662, calculado 40.112.770.
  Fórmula: `resultado_neto_gestion = resultado_antes_impuestos + impuesto_utilidades`

#### Signos invertidos

La fuente cambió su convención de signo en algunos años. En esos años el paquete guarda el valor con el signo contrario al publicado, para que toda la serie use la misma convención.

- Desde 2024: «Cargos por diferencia de cambio y mantenimiento de valor», «Cargos por incobrabilidad y desvalorización de activos financieros (negativo)», «Gastos de administración (negativo)», «Gastos extraordinarios», «Gastos financieros (negativo)», «Gastos de gestiones anteriores», «Impuesto sobre las utilidades (negativo)», «Otros gastos operativos (negativo)». Desde 2024 la fuente publica en positivo las partidas que se restan (-); en los demás años, en negativo. Con el signo invertido, todos los años cumplen las mismas fórmulas.

## De dónde viene

Es el cuadro `c01060310` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01060310.htm). La fuente lo actualizó el 2026-09-30 y se descargó el 2026-11-29.

El cuadro cita:

- Fuente: Autoridad de Supervisión del Sistema Financiero (ASFI).

Las partidas, relaciones y notas están declaradas en `codigo/modelos/c01060310.yaml` y se leen con `codigo/extraccion/modelo.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
