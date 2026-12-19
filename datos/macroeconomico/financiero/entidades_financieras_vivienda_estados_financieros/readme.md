# Entidades financieras de vivienda - estados financieros

## Qué es

Datos de 2015 a 2025, en bolivianos. Cuadro contable en tres tablas, con partidas y relaciones comprobadas con los valores publicados.

|  |  |
| --- | --- |
| Periodo | 2015–2025, anual |
| Unidad | En bolivianos |
| Territorio más detallado | nacional |
| Tema | macroeconómico / financiero / sistema no bancario |

### Tablas

- **Estado de situación patrimonial** ([`situacion_patrimonial.parquet`](situacion_patrimonial.parquet), 2015–2025). Activo, pasivo y patrimonio al cierre de cada año. La previsión para incobrabilidad se publica con signo negativo y se suma.
- **Cuentas contingentes y de orden** ([`fuera_de_balance.parquet`](fuera_de_balance.parquet), 2015–2025). Cuentas fuera de balance: compromisos contingentes y valores de terceros que la entidad registra pero que no son activo ni pasivo propios.
- **Estado de resultados** ([`estado_resultados.parquet`](estado_resultados.parquet), 2015–2025). Resultados de la gestión en cadena: cada resultado es el anterior más los ingresos y menos los gastos. Los gastos se publican con signo negativo, así que las fórmulas suman.

### Notas de la fuente

- Nota: La información corresponde al 31 de diciembre de cada año

## Cómo usarlo

- Cuadro contable: sus partidas no forman un árbol de sumas. Hay saldos con signo, resultados en cadena y detalles parciales; use las relaciones declaradas en cada tabla.
- Cada tabla tiene su propio archivo parquet. No combine tablas distintas: usan metodologías o estructuras diferentes.
- Cada fila es un valor identificado por `anio`, `variable` y las demás columnas de `primaryKey`. Fije o agrupe todas esas columnas en cada consulta.
- Para sumar o descomponer, use las relaciones de la tabla (expresiones SQL válidas sobre la tabla pivotada por `variable`, como muestran las consultas de ejemplo).
- Tipo de cada variable: «partida» no se descompone en el cuadro; «total o saldo» se obtiene de otras partidas (el paquete guarda el valor publicado); «detalle parcial» cubre solo parte de su total; «indicador» es un cociente o porcentaje y no se suma.

### Advertencias

- En «Estado de resultados», la relación Resultado de operación neto = Resultado de operación después de incobrables + Gastos de administración (negativo) no se cumple en 2018. Es una diferencia de la fuente; el paquete conserva los valores publicados.
- En «Estado de resultados», la relación Resultado después de ajuste por diferencia de cambio = Resultado de operación neto + Abonos por diferencia de cambio y mantenimiento de valor + Cargos por diferencia de cambio y mantenimiento de valor no se cumple en 2018 y 2020. Es una diferencia de la fuente; el paquete conserva los valores publicados.
- En «Estado de resultados», la relación Cargos por diferencia de cambio y mantenimiento de valor = Cargos por diferencia de cambio (sin mantenimiento de valor) + Cargos por mantenimiento de valor no se cumple en 2020. Es una diferencia de la fuente; el paquete conserva los valores publicados.
- En «Estado de resultados», la relación Resultado antes de impuestos y ajuste por inflación = Resultado neto antes de ajustes de gestiones anteriores + Ingresos (gastos) de gestiones anteriores no se cumple en 2018. Es una diferencia de la fuente; el paquete conserva los valores publicados.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Activo» en la tabla «Estado de situación patrimonial»:

```sql
select anio, valor, preliminar
from 'datos/macroeconomico/financiero/entidades_financieras_vivienda_estados_financieros/situacion_patrimonial.parquet'
where variable = 'activo'
order by all;
```

Comprobar la relación Activo = Disponibilidades + Inversiones temporarias + Cartera + Otras cuentas por cobrar + Bienes realizables + Inversiones permanentes + Bienes de uso + Otros activos:

```sql
with t as (
  pivot (select anio, variable, valor
         from 'datos/macroeconomico/financiero/entidades_financieras_vivienda_estados_financieros/situacion_patrimonial.parquet')
  on variable using first(valor)
)
select anio, activo as publicado, disponibilidades + inversiones_temporarias + cartera + otras_cuentas_cobrar + bienes_realizables + inversiones_permanentes + bienes_uso + otros_activos as calculado
from t
order by anio;
```

Serie de «Cuentas contingentes deudoras» en la tabla «Cuentas contingentes y de orden»:

```sql
select anio, valor, preliminar
from 'datos/macroeconomico/financiero/entidades_financieras_vivienda_estados_financieros/fuera_de_balance.parquet'
where variable = 'contingentes_deudoras'
order by all;
```

Serie de «Ingresos financieros» en la tabla «Estado de resultados»:

```sql
select anio, valor, preliminar
from 'datos/macroeconomico/financiero/entidades_financieras_vivienda_estados_financieros/estado_resultados.parquet'
where variable = 'ingresos_financieros'
order by all;
```

Comprobar la relación Resultado financiero bruto = Ingresos financieros + Gastos financieros (negativo):

```sql
with t as (
  pivot (select anio, variable, valor
         from 'datos/macroeconomico/financiero/entidades_financieras_vivienda_estados_financieros/estado_resultados.parquet')
  on variable using first(valor)
)
select anio, resultado_financiero_bruto as publicado, ingresos_financieros + gastos_financieros as calculado
from t
order by anio;
```

## Contenido de las tablas

### Estado de situación patrimonial

Archivo [`situacion_patrimonial.parquet`](situacion_patrimonial.parquet), con 363 valores de 2015 a 2025. Cada valor se identifica por `anio`, `variable`.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año. |
| `variable` | string | Partida del cuadro. Su nombre y tipo están en la lista de partidas (`x-variables`). |
| `valor` | number | Valor publicado en la unidad del paquete. |
| `preliminar` | boolean | La fuente marca el año como preliminar. |

Notas de la fuente:

- A partir del 23.11.2015 se transformaron de Mutuales de Ahorro y Préstamo a Entidades Financieras de Vivienda.

#### Partidas

| Nombre | Variable | Tipo | Notas |
| --- | --- | --- | --- |
| Activo | `activo` | total o saldo |  |
| Disponibilidades | `disponibilidades` | partida |  |
| Inversiones temporarias | `inversiones_temporarias` | partida |  |
| Cartera | `cartera` | partida |  |
| Cartera vigente total | `cartera_vigente_total` | detalle parcial de «Cartera» |  |
| Cartera vencida total | `cartera_vencida_total` | detalle parcial de «Cartera» |  |
| Cartera en ejecución total | `cartera_ejecucion_total` | detalle parcial de «Cartera» |  |
| Otras cuentas por cobrar | `otras_cuentas_cobrar` | partida |  |
| Bienes realizables | `bienes_realizables` | partida |  |
| Inversiones permanentes | `inversiones_permanentes` | partida |  |
| Bienes de uso | `bienes_uso` | partida |  |
| Otros activos | `otros_activos` | partida |  |
| Pasivo | `pasivo` | partida |  |
| Obligaciones con el público | `obligaciones_publico` | total o saldo de «Pasivo» |  |
| Obligaciones con el público a la vista | `obligaciones_publico_vista` | partida |  |
| Obligaciones con el público por cuentas de ahorro | `obligaciones_publico_ahorro` | partida |  |
| Obligaciones con el público a plazo | `obligaciones_publico_plazo` | partida |  |
| Obligaciones con el público restringidas | `obligaciones_publico_restringidas` | partida |  |
| Obligaciones con el público a plazo fijo con anotación en cuenta | `obligaciones_publico_plazo_fijo` | partida |  |
| Cargos devengados por pagar de obligaciones con el público | `cargos_devengados_obligaciones_publico` | partida |  |
| Otras cuentas por pagar | `otras_cuentas_pagar` | detalle parcial de «Pasivo» |  |
| Previsiones | `previsiones` | detalle parcial de «Pasivo» |  |
| Valores en circulación | `valores_circulacion` | detalle parcial de «Pasivo» |  |
| Obligaciones subordinadas | `obligaciones_subordinadas` | detalle parcial de «Pasivo» |  |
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

- Activo = Disponibilidades + Inversiones temporarias + Cartera + Otras cuentas por cobrar + Bienes realizables + Inversiones permanentes + Bienes de uso + Otros activos. Se cumple en los 11 casos con datos.
  Fórmula: `activo = disponibilidades + inversiones_temporarias + cartera + otras_cuentas_cobrar + bienes_realizables + inversiones_permanentes + bienes_uso + otros_activos`
- Obligaciones con el público = Obligaciones con el público a la vista + Obligaciones con el público por cuentas de ahorro + Obligaciones con el público a plazo + Obligaciones con el público restringidas + Obligaciones con el público a plazo fijo con anotación en cuenta + Cargos devengados por pagar de obligaciones con el público. Se cumple en los 11 casos con datos.
  Fórmula: `obligaciones_publico = obligaciones_publico_vista + obligaciones_publico_ahorro + obligaciones_publico_plazo + obligaciones_publico_restringidas + obligaciones_publico_plazo_fijo + cargos_devengados_obligaciones_publico`
- Patrimonio = Capital social + Aportes no capitalizados + Ajustes al patrimonio + Reservas + Resultados acumulados. Se cumple en los 11 casos con datos.
  Fórmula: `patrimonio = capital_social + aportes_no_capitalizados + ajustes_patrimonio + reservas + resultados_acumulados`
- Resultados acumulados = Utilidades (pérdidas) acumuladas + Utilidades (pérdidas) de la gestión. Se cumple en los 11 casos con datos.
  Fórmula: `resultados_acumulados = utilidades_acumuladas + utilidades_gestion`
- Pasivo + patrimonio = Pasivo + Patrimonio. Se cumple en los 11 casos con datos.
  Fórmula: `pasivo_patrimonio = pasivo + patrimonio`
- Activo = Pasivo + patrimonio. Se cumple en los 11 casos con datos.
  Fórmula: `activo = pasivo_patrimonio`

#### Detalles parciales

Estos detalles no cubren todo su total: la diferencia es lo que la fuente no detalla.

- «Obligaciones con el público» es parte de «Pasivo».
- «Otras cuentas por pagar» es parte de «Pasivo».
- «Previsiones» es parte de «Pasivo».
- «Valores en circulación» es parte de «Pasivo».
- «Obligaciones subordinadas» es parte de «Pasivo».
- «Cartera vigente total» es parte de «Cartera».
- «Cartera vencida total» es parte de «Cartera».
- «Cartera en ejecución total» es parte de «Cartera».

### Cuentas contingentes y de orden

Archivo [`fuera_de_balance.parquet`](fuera_de_balance.parquet), con 46 valores de 2015 a 2025. Cada valor se identifica por `anio`, `variable`.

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
| Cuentas deudoras de los fideicomisos | `cuentas_deudoras_fideicomisos` | detalle parcial de «Cuentas de orden deudoras» |  |
| Cuentas deudoras de fideicomisos con recursos del Estado | `fideicomisos_deudoras_estado` | detalle parcial de «Cuentas de orden deudoras» |  |
| Cuentas acreedoras de fideicomisos con recursos privados | `fideicomisos_acreedoras_privados` | detalle parcial de «Cuentas de orden deudoras» |  |
| Cuentas acreedoras de fideicomisos con recursos del Estado | `fideicomisos_acreedoras_estado` | detalle parcial de «Cuentas de orden deudoras» |  |

#### Detalles parciales

Estos detalles no cubren todo su total: la diferencia es lo que la fuente no detalla.

- «Cuentas deudoras de los fideicomisos» es parte de «Cuentas de orden deudoras».
- «Cuentas deudoras de fideicomisos con recursos del Estado» es parte de «Cuentas de orden deudoras».
- «Cuentas acreedoras de fideicomisos con recursos privados» es parte de «Cuentas de orden deudoras».
- «Cuentas acreedoras de fideicomisos con recursos del Estado» es parte de «Cuentas de orden deudoras».

#### Ceros que no son datos

En estos años la fuente publica 0 en partidas que no desglosa. El paquete no guarda esos ceros.

- Desde 2021: «Cuentas deudoras de los fideicomisos», «Cuentas deudoras de fideicomisos con recursos del Estado», «Cuentas acreedoras de fideicomisos con recursos privados», «Cuentas acreedoras de fideicomisos con recursos del Estado». Desde 2021 la fuente publica «cuentas de orden deudoras» con su detalle en 0.

### Estado de resultados

Archivo [`estado_resultados.parquet`](estado_resultados.parquet), con 253 valores de 2015 a 2025. Cada valor se identifica por `anio`, `variable`.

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
| Cargos por diferencia de cambio y mantenimiento de valor | `cargos_diferencia_cambio` | total o saldo |  |
| Cargos por diferencia de cambio (sin mantenimiento de valor) | `cargos_diferencia_cambio_solo` | partida |  |
| Cargos por mantenimiento de valor | `cargos_mantenimiento_valor` | partida |  |
| Resultado después de ajuste por diferencia de cambio | `resultado_despues_diferencia_cambio` | total o saldo |  |
| Ingresos (gastos) extraordinarios | `extraordinarios` | partida |  |
| Resultado neto antes de ajustes de gestiones anteriores | `resultado_antes_gestiones_anteriores` | total o saldo |  |
| Ingresos (gastos) de gestiones anteriores | `gestiones_anteriores` | partida |  |
| Resultado antes de impuestos y ajuste por inflación | `resultado_antes_impuestos_inflacion` | total o saldo |  |
| Resultado antes de impuestos | `resultado_antes_impuestos` | total o saldo |  |
| Impuesto sobre las utilidades (negativo) | `impuesto_utilidades` | partida |  |
| Resultado neto de la gestión | `resultado_neto_gestion` | total o saldo |  |

#### Relaciones entre partidas

Cada relación se comprobó con los valores publicados.

- Resultado financiero bruto = Ingresos financieros + Gastos financieros (negativo). Se cumple en los 11 casos con datos.
  Fórmula: `resultado_financiero_bruto = ingresos_financieros + gastos_financieros`
- Resultado de operación bruto = Resultado financiero bruto + Otros ingresos operativos + Otros gastos operativos (negativo). Se cumple en los 11 casos con datos.
  Fórmula: `resultado_operacion_bruto = resultado_financiero_bruto + otros_ingresos_operativos + otros_gastos_operativos`
- Resultado de operación después de incobrables = Resultado de operación bruto + Recuperación de activos financieros + Cargos por incobrabilidad y desvalorización de activos financieros (negativo). Se cumple en los 11 casos con datos.
  Fórmula: `resultado_despues_incobrables = resultado_operacion_bruto + recuperacion_activos_financieros + cargos_incobrabilidad`
- Resultado de operación neto = Resultado de operación después de incobrables + Gastos de administración (negativo). No se cumple en 1 de 11 casos: 2018: publicado 87.986, calculado 30.261.848.
  Fórmula: `resultado_operacion_neto = resultado_despues_incobrables + gastos_administracion`
- Resultado después de ajuste por diferencia de cambio = Resultado de operación neto + Abonos por diferencia de cambio y mantenimiento de valor + Cargos por diferencia de cambio y mantenimiento de valor. No se cumple en 2 de 11 casos: 2018: publicado 30.768.422, calculado 594.559; 2020: publicado 52.816.821, calculado 52.816.760.
  Fórmula: `resultado_despues_diferencia_cambio = resultado_operacion_neto + abonos_diferencia_cambio + cargos_diferencia_cambio`
- Cargos por diferencia de cambio y mantenimiento de valor = Cargos por diferencia de cambio (sin mantenimiento de valor) + Cargos por mantenimiento de valor. No se cumple en 1 de 11 casos: 2020: publicado 0,06, calculado 0.
  Fórmula: `cargos_diferencia_cambio = cargos_diferencia_cambio_solo + cargos_mantenimiento_valor`
- Resultado neto antes de ajustes de gestiones anteriores = Resultado después de ajuste por diferencia de cambio + Ingresos (gastos) extraordinarios. Se cumple en los 11 casos con datos.
  Fórmula: `resultado_antes_gestiones_anteriores = resultado_despues_diferencia_cambio + extraordinarios`
- Resultado antes de impuestos y ajuste por inflación = Resultado neto antes de ajustes de gestiones anteriores + Ingresos (gastos) de gestiones anteriores. No se cumple en 1 de 11 casos: 2018: publicado 30.192.394, calculado 31.110.664.
  Fórmula: `resultado_antes_impuestos_inflacion = resultado_antes_gestiones_anteriores + gestiones_anteriores`
- Resultado antes de impuestos = Resultado antes de impuestos y ajuste por inflación. Se cumple en los 11 casos con datos.
  Fórmula: `resultado_antes_impuestos = resultado_antes_impuestos_inflacion`
- Resultado neto de la gestión = Resultado antes de impuestos + Impuesto sobre las utilidades (negativo). Se cumple en los 11 casos con datos.
  Fórmula: `resultado_neto_gestion = resultado_antes_impuestos + impuesto_utilidades`

#### Signos invertidos

La fuente cambió su convención de signo en algunos años. En esos años el paquete guarda el valor con el signo contrario al publicado, para que toda la serie use la misma convención.

- Desde 2024: «Cargos por diferencia de cambio y mantenimiento de valor», «Cargos por incobrabilidad y desvalorización de activos financieros (negativo)», «Gastos de administración (negativo)», «Gastos financieros (negativo)», «Impuesto sobre las utilidades (negativo)», «Otros gastos operativos (negativo)». Desde 2024 la fuente publica en positivo las partidas que se restan (-); en los demás años, en negativo. Con el signo invertido, todos los años cumplen las mismas fórmulas.
- 2018: «Cargos por diferencia de cambio y mantenimiento de valor», «Cargos por incobrabilidad y desvalorización de activos financieros (negativo)», «Gastos de administración (negativo)», «Gastos financieros (negativo)», «Impuesto sobre las utilidades (negativo)», «Otros gastos operativos (negativo)». En 2018 la fuente publica en positivo las partidas que se restan (-). Con el signo invertido, 2018 cumple las fórmulas salvo el resultado de operación neto (87.986), una errata: el resultado siguiente cuadra con 30.261.848.

## De dónde viene

Es el cuadro `c01060308` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01060308.htm). La fuente lo actualizó el 2026-09-30 y se descargó el 2026-11-29.

El cuadro cita:

- Fuente: Autoridad de Supervisión del Sistema Financiero (ASFI).

Las partidas, relaciones y notas están declaradas en `codigo/modelos/c01060308.yaml` y se leen con `codigo/extraccion/modelo.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
