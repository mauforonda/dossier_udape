# Mutuales de ahorro y préstamo - estados financieros

## Qué es

Datos de 2014 a 2014, en miles de bolivianos. Cuadro contable en tres tablas, con partidas y relaciones comprobadas con los valores publicados.

|  |  |
| --- | --- |
| Periodo | 2014, anual |
| Unidad | En miles de bolivianos |
| Territorio más detallado | nacional |
| Tema | macroeconómico / financiero / sistema no bancario |

### Tablas

- **Estado de situación patrimonial** ([`situacion_patrimonial.parquet`](situacion_patrimonial.parquet), 2014–2014). Activo, pasivo y patrimonio al cierre de cada año. La previsión para incobrabilidad se publica con signo negativo y se suma.
- **Cuentas contingentes y de orden** ([`fuera_de_balance.parquet`](fuera_de_balance.parquet), 2014–2014). Cuentas fuera de balance: compromisos contingentes y valores de terceros que la entidad registra pero que no son activo ni pasivo propios.
- **Estado de resultados** ([`estado_resultados.parquet`](estado_resultados.parquet), 2014–2014). Resultados de la gestión en cadena: cada resultado es el anterior más los ingresos y menos los gastos. Los gastos se publican con signo negativo, así que las fórmulas suman.

### Notas de la fuente

- Nota: La información corresponde al 31.12.2014.

## Cómo usarlo

- Cuadro contable: sus partidas no forman un árbol de sumas. Hay saldos con signo, resultados en cadena y detalles parciales; use las relaciones declaradas en cada tabla.
- Cada tabla tiene su propio archivo parquet. No combine tablas distintas: usan metodologías o estructuras diferentes.
- Cada fila es un valor identificado por `anio`, `variable` y las demás columnas de `primaryKey`. Fije o agrupe todas esas columnas en cada consulta.
- Para sumar o descomponer, use las relaciones de la tabla (expresiones SQL válidas sobre la tabla pivotada por `variable`, como muestran las consultas de ejemplo).
- Tipo de cada variable: «partida» no se descompone en el cuadro; «total o saldo» se obtiene de otras partidas (el paquete guarda el valor publicado); «detalle parcial» cubre solo parte de su total; «indicador» es un cociente o porcentaje y no se suma.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Activo» en la tabla «Estado de situación patrimonial»:

```sql
select anio, valor, preliminar
from 'datos/macroeconomico/financiero/mutuales_ahorro_prestamo_estados_financieros__miles_bs/situacion_patrimonial.parquet'
where variable = 'activo'
order by all;
```

Comprobar la relación Activo = Disponibilidades + Inversiones temporarias + Cartera + Otras cuentas por cobrar + Bienes realizables + Inversiones permanentes + Bienes de uso + Otros activos:

```sql
with t as (
  pivot (select anio, variable, valor
         from 'datos/macroeconomico/financiero/mutuales_ahorro_prestamo_estados_financieros__miles_bs/situacion_patrimonial.parquet')
  on variable using first(valor)
)
select anio, activo as publicado, disponibilidades + inversiones_temporarias + cartera + otras_cuentas_cobrar + bienes_realizables + inversiones_permanentes + bienes_uso + otros_activos as calculado
from t
order by anio;
```

Serie de «Cuentas contingentes deudoras» en la tabla «Cuentas contingentes y de orden»:

```sql
select anio, valor, preliminar
from 'datos/macroeconomico/financiero/mutuales_ahorro_prestamo_estados_financieros__miles_bs/fuera_de_balance.parquet'
where variable = 'contingentes_deudoras'
order by all;
```

Serie de «Ingresos financieros» en la tabla «Estado de resultados»:

```sql
select anio, valor, preliminar
from 'datos/macroeconomico/financiero/mutuales_ahorro_prestamo_estados_financieros__miles_bs/estado_resultados.parquet'
where variable = 'ingresos_financieros'
order by all;
```

Comprobar la relación Resultado financiero bruto = Ingresos financieros + Gastos financieros (negativo):

```sql
with t as (
  pivot (select anio, variable, valor
         from 'datos/macroeconomico/financiero/mutuales_ahorro_prestamo_estados_financieros__miles_bs/estado_resultados.parquet')
  on variable using first(valor)
)
select anio, resultado_financiero_bruto as publicado, ingresos_financieros + gastos_financieros as calculado
from t
order by anio;
```

## Contenido de las tablas

### Estado de situación patrimonial

Archivo [`situacion_patrimonial.parquet`](situacion_patrimonial.parquet), con 47 valores de 2014 a 2014. Cada valor se identifica por `anio`, `variable`.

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
| Utilidades (pérdidas) de la gestión | `utilidades_gestion` | partida |  |
| Pasivo + patrimonio | `pasivo_patrimonio` | total o saldo |  |

#### Relaciones entre partidas

Cada relación se comprobó con los valores publicados.

- Activo = Disponibilidades + Inversiones temporarias + Cartera + Otras cuentas por cobrar + Bienes realizables + Inversiones permanentes + Bienes de uso + Otros activos. Se cumple en los 1 casos con datos.
  Fórmula: `activo = disponibilidades + inversiones_temporarias + cartera + otras_cuentas_cobrar + bienes_realizables + inversiones_permanentes + bienes_uso + otros_activos`
- Cartera = Cartera vigente total + Cartera vencida total + Cartera en ejecución total + Productos devengados por cobrar de la cartera + Previsión para incobrabilidad de cartera (negativo). Se cumple en los 1 casos con datos.
  Fórmula: `cartera = cartera_vigente_total + cartera_vencida_total + cartera_ejecucion_total + productos_devengados_cartera + prevision_incobrabilidad`
- Cartera vigente total = Cartera vigente + Cartera reprogramada vigente + Cartera reestructurada vigente. Se cumple en los 1 casos con datos.
  Fórmula: `cartera_vigente_total = cartera_vigente + cartera_reprogramada_vigente + cartera_reestructurada_vigente`
- Cartera vencida total = Cartera vencida + Cartera reprogramada vencida + Cartera reestructurada vencida. Se cumple en los 1 casos con datos.
  Fórmula: `cartera_vencida_total = cartera_vencida + cartera_reprogramada_vencida + cartera_reestructurada_vencida`
- Cartera en ejecución total = Cartera en ejecución + Cartera reprogramada en ejecución + Cartera reestructurada en ejecución. Se cumple en los 1 casos con datos.
  Fórmula: `cartera_ejecucion_total = cartera_ejecucion + cartera_reprogramada_ejecucion + cartera_reestructurada_ejecucion`
- Pasivo = Obligaciones con el público + Obligaciones con instituciones fiscales + Obligaciones con empresas con participación estatal + Obligaciones con bancos y entidades de financiamiento + Otras cuentas por pagar + Previsiones + Valores en circulación + Obligaciones subordinadas. Se cumple en los 1 casos con datos.
  Fórmula: `pasivo = obligaciones_publico + obligaciones_instituciones_fiscales + obligaciones_empresas_estatales + obligaciones_bancos + otras_cuentas_pagar + previsiones + valores_circulacion + obligaciones_subordinadas`
- Obligaciones con el público = Obligaciones con el público a la vista + Obligaciones con el público por cuentas de ahorro + Obligaciones con el público a plazo + Obligaciones con el público restringidas + Obligaciones con el público a plazo fijo con anotación en cuenta + Cargos devengados por pagar de obligaciones con el público. Se cumple en los 1 casos con datos.
  Fórmula: `obligaciones_publico = obligaciones_publico_vista + obligaciones_publico_ahorro + obligaciones_publico_plazo + obligaciones_publico_restringidas + obligaciones_publico_plazo_fijo + cargos_devengados_obligaciones_publico`
- Patrimonio = Capital social + Aportes no capitalizados + Ajustes al patrimonio + Reservas + Resultados acumulados. Se cumple en los 1 casos con datos.
  Fórmula: `patrimonio = capital_social + aportes_no_capitalizados + ajustes_patrimonio + reservas + resultados_acumulados`
- Resultados acumulados = Utilidades (pérdidas) acumuladas + Utilidades (pérdidas) de la gestión. Se cumple en los 1 casos con datos.
  Fórmula: `resultados_acumulados = utilidades_acumuladas + utilidades_gestion`
- Pasivo + patrimonio = Pasivo + Patrimonio. Se cumple en los 1 casos con datos.
  Fórmula: `pasivo_patrimonio = pasivo + patrimonio`
- Activo = Pasivo + patrimonio. Se cumple en los 1 casos con datos.
  Fórmula: `activo = pasivo_patrimonio`

### Cuentas contingentes y de orden

Archivo [`fuera_de_balance.parquet`](fuera_de_balance.parquet), con 6 valores de 2014 a 2014. Cada valor se identifica por `anio`, `variable`.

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

### Estado de resultados

Archivo [`estado_resultados.parquet`](estado_resultados.parquet), con 26 valores de 2014 a 2014. Cada valor se identifica por `anio`, `variable`.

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
| Abonos por diferencia de cambio y mantenimiento de valor | `abonos_diferencia_cambio` | total o saldo |  |
| Abonos por diferencia de cambio | `abonos_diferencia_cambio_2` | partida |  |
| Abonos por mantenimiento de valor | `abonos_mantenimiento_valor` | partida |  |
| Cargos por diferencia de cambio y mantenimiento de valor | `cargos_diferencia_cambio` | total o saldo |  |
| Cargos por diferencia de cambio (sin mantenimiento de valor) | `cargos_diferencia_cambio_solo` | partida |  |
| Cargos por mantenimiento de valor | `cargos_mantenimiento_valor` | partida |  |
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

- Resultado financiero bruto = Ingresos financieros + Gastos financieros (negativo). Se cumple en los 1 casos con datos.
  Fórmula: `resultado_financiero_bruto = ingresos_financieros + gastos_financieros`
- Resultado de operación bruto = Resultado financiero bruto + Otros ingresos operativos + Otros gastos operativos (negativo). Se cumple en los 1 casos con datos.
  Fórmula: `resultado_operacion_bruto = resultado_financiero_bruto + otros_ingresos_operativos + otros_gastos_operativos`
- Resultado de operación después de incobrables = Resultado de operación bruto + Recuperación de activos financieros + Cargos por incobrabilidad y desvalorización de activos financieros (negativo). Se cumple en los 1 casos con datos.
  Fórmula: `resultado_despues_incobrables = resultado_operacion_bruto + recuperacion_activos_financieros + cargos_incobrabilidad`
- Resultado de operación neto = Resultado de operación después de incobrables + Gastos de administración (negativo). Se cumple en los 1 casos con datos.
  Fórmula: `resultado_operacion_neto = resultado_despues_incobrables + gastos_administracion`
- Resultado después de ajuste por diferencia de cambio = Resultado de operación neto + Abonos por diferencia de cambio y mantenimiento de valor + Cargos por diferencia de cambio y mantenimiento de valor. Se cumple en los 1 casos con datos.
  Fórmula: `resultado_despues_diferencia_cambio = resultado_operacion_neto + abonos_diferencia_cambio + cargos_diferencia_cambio`
- Resultado neto antes de ajustes de gestiones anteriores = Resultado después de ajuste por diferencia de cambio + Ingresos (gastos) extraordinarios. Se cumple en los 1 casos con datos.
  Fórmula: `resultado_antes_gestiones_anteriores = resultado_despues_diferencia_cambio + extraordinarios`
- Resultado antes de impuestos y ajuste por inflación = Resultado neto antes de ajustes de gestiones anteriores + Ingresos (gastos) de gestiones anteriores. Se cumple en los 1 casos con datos.
  Fórmula: `resultado_antes_impuestos_inflacion = resultado_antes_gestiones_anteriores + gestiones_anteriores`
- Resultado antes de impuestos = Resultado antes de impuestos y ajuste por inflación + Ajuste contable por efecto de la inflación. Se cumple en los 1 casos con datos.
  Fórmula: `resultado_antes_impuestos = resultado_antes_impuestos_inflacion + ajuste_inflacion`
- Resultado neto de la gestión = Resultado antes de impuestos + Impuesto sobre las utilidades (negativo). Se cumple en los 1 casos con datos.
  Fórmula: `resultado_neto_gestion = resultado_antes_impuestos + impuesto_utilidades`
- Abonos por diferencia de cambio y mantenimiento de valor = Abonos por diferencia de cambio + Abonos por mantenimiento de valor. Se cumple en los 1 casos con datos.
  Fórmula: `abonos_diferencia_cambio = abonos_diferencia_cambio_2 + abonos_mantenimiento_valor`
- Cargos por diferencia de cambio y mantenimiento de valor = Cargos por diferencia de cambio (sin mantenimiento de valor) + Cargos por mantenimiento de valor. Se cumple en los 1 casos con datos.
  Fórmula: `cargos_diferencia_cambio = cargos_diferencia_cambio_solo + cargos_mantenimiento_valor`

## De dónde viene

Es el cuadro `c01060306` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01060306.htm). La fuente lo actualizó el 2025-03-05 y se descargó el 2026-11-29.

El cuadro cita:

- Fuente: Autoridad de Supervisión del Sistema Financiero (ASFI).

Las partidas, relaciones y notas están declaradas en `codigo/modelos/c01060306.yaml` y se leen con `codigo/extraccion/modelo.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
