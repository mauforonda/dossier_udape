# Instituciones financieras de desarrollo (ifds) autoreguladas - estados financieros

## Qué es

Datos de 2000 a 2013, en dólares. Cuadro contable en dos tablas, con partidas y relaciones comprobadas con los valores publicados.

|  |  |
| --- | --- |
| Periodo | 2000–2013, mensual |
| Unidad | En dólares |
| Territorio más detallado | nacional |
| Tema | macroeconómico / financiero / instituciones financieras de desarrollo (ifd’s) |

### Tablas

- **Estado de situación patrimonial** ([`situacion_patrimonial.parquet`](situacion_patrimonial.parquet), 2000–2013). Activo, pasivo y patrimonio al cierre de cada año. La previsión para incobrabilidad se publica con signo negativo y se suma.
- **Estado de resultados** ([`estado_resultados.parquet`](estado_resultados.parquet), 2000–2013). Resultados de la gestión en cadena: cada resultado es el anterior más los ingresos y menos los gastos. Los gastos se publican con signo negativo, así que las fórmulas suman.

### Notas de la fuente

- Mediante Resolución SBEF Nº034//08 de 10.3.2008 incorpora a las IFD al ámbito de la Ley de Bancos y Entidades Financieras, estableciendo un procedimiento de incorporación de estas mediante un mecanismo de adecuación, el cual a la fecha todavía se encuentra en proceso de incorporación.

## Cómo usarlo

- Cuadro contable: sus partidas no forman un árbol de sumas. Hay saldos con signo, resultados en cadena y detalles parciales; use las relaciones declaradas en cada tabla.
- Cada tabla tiene su propio archivo parquet. No combine tablas distintas: usan metodologías o estructuras diferentes.
- Cada fila es un valor identificado por `anio`, `variable` y las demás columnas de `primaryKey`. Fije o agrupe todas esas columnas en cada consulta.
- Para sumar o descomponer, use las relaciones de la tabla (expresiones SQL válidas sobre la tabla pivotada por `variable`, como muestran las consultas de ejemplo).
- Tipo de cada variable: «partida» no se descompone en el cuadro; «total o saldo» se obtiene de otras partidas (el paquete guarda el valor publicado); «detalle parcial» cubre solo parte de su total; «indicador» es un cociente o porcentaje y no se suma.

### Advertencias

- En «Estado de situación patrimonial», la relación Cartera = Cartera vigente + Cartera vencida + Cartera en ejecución + Cartera reprogramada o reestructurada vigente + Cartera reprogramada o reestructurada vencida + Cartera reprogramada o reestructurada en ejecución + Productos devengados por cobrar de la cartera + Previsión para incobrabilidad de cartera (negativo) no se cumple en 2001, 2003 y 2004. Es una diferencia de la fuente; el paquete conserva los valores publicados.
- En «Estado de situación patrimonial», la relación Total activo = Disponibilidades + Inversiones temporarias + Cartera + Otras cuentas por cobrar + Bienes realizables + Inversiones permanentes + Bienes de uso + Otros activos no se cumple en 2003. Es una diferencia de la fuente; el paquete conserva los valores publicados.
- En «Estado de situación patrimonial», la relación Total pasivo = Obligaciones con el público + Obligaciones con instituciones fiscales + Obligaciones con bancos y entidades de financiamiento + Otras cuentas por pagar + Previsiones + Valores en circulación + Obligaciones subordinadas no se cumple en 2003 y 2008. Es una diferencia de la fuente; el paquete conserva los valores publicados.
- En «Estado de situación patrimonial», la relación Total patrimonio = Capital social + Aportes no capitalizados + Ajustes al patrimonio + Reservas + Resultados acumulados no se cumple en 2000 y 2001. Es una diferencia de la fuente; el paquete conserva los valores publicados.
- En «Estado de resultados», la relación Resultado financiero bruto = Ingresos financieros + Gastos financieros no se cumple de 2003 a 2006. Es una diferencia de la fuente; el paquete conserva los valores publicados.
- En «Estado de resultados», la relación Resultado de operación bruto = Resultado financiero bruto + Otros ingresos operativos + Otros gastos operativos no se cumple en 2005 y 2006. Es una diferencia de la fuente; el paquete conserva los valores publicados.
- En «Estado de resultados», la relación Resultado de operación después de incobrables = Resultado de operación bruto + Recuperación de activos financieros + Cargos por incob.y desvalorización de activos financieros no se cumple en 2005 y 2006. Es una diferencia de la fuente; el paquete conserva los valores publicados.
- En «Estado de resultados», la relación Resultado de operación neto = Resultado de operación después de incobrables + Gastos de administración no se cumple en 2005 y 2006. Es una diferencia de la fuente; el paquete conserva los valores publicados.
- En «Estado de resultados», la relación Resultado después de ajuste por diferencia de cambio y mantenimiento de valor = Resultado de operación neto + Abonos por diferencia de cambio y mantenimiento de valor + Cargos por diferencia de cambio y mantenimiento de valor no se cumple en 2005. Es una diferencia de la fuente; el paquete conserva los valores publicados.
- En «Estado de resultados», la relación Resultado neto del ejercicio antes de ajustes de gestiones anteriores = Resultado después de ajuste por diferencia de cambio y mantenimiento de valor + Ingresos extraordinarios + Gastos extraordinarios no se cumple en 2000 y de 2003 a 2005. Es una diferencia de la fuente; el paquete conserva los valores publicados.
- En «Estado de resultados», la relación Resultado antes de impuestos y ajustes contable por efecto de inflación = Resultado neto del ejercicio antes de ajustes de gestiones anteriores + Ingresos de gestiones anteriores + Gastos de gestiones anteriores no se cumple de 2002 a 2004. Es una diferencia de la fuente; el paquete conserva los valores publicados.
- En «Estado de resultados», la relación Resultado antes de impuestos = Resultado antes de impuestos y ajustes contable por efecto de inflación + Abonos por ajuste por inflación + Cargos por ajuste por inflación no se cumple en 2005 y 2006. Es una diferencia de la fuente; el paquete conserva los valores publicados.
- En «Estado de resultados», la relación Resultado neto de la gestión = Resultado antes de impuestos + Impuesto sobre las utilidades de las empresas no se cumple en 2002 y 2003. Es una diferencia de la fuente; el paquete conserva los valores publicados.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Disponibilidades» en la tabla «Estado de situación patrimonial»:

```sql
select anio, mes, valor, preliminar
from 'datos/macroeconomico/financiero/instituciones_financieras_desarrollo_ifds_autoreguladas_estados__usd__2000_2013/situacion_patrimonial.parquet'
where variable = 'disponibilidades'
order by all;
```

Comprobar la relación Cartera = Cartera vigente + Cartera vencida + Cartera en ejecución + Cartera reprogramada o reestructurada vigente + Cartera reprogramada o reestructurada vencida + Cartera reprogramada o reestructurada en ejecución + Productos devengados por cobrar de la cartera + Previsión para incobrabilidad de cartera (negativo):

```sql
with t as (
  pivot (select anio, mes, variable, valor
         from 'datos/macroeconomico/financiero/instituciones_financieras_desarrollo_ifds_autoreguladas_estados__usd__2000_2013/situacion_patrimonial.parquet')
  on variable using first(valor)
)
select anio, mes, cartera as publicado, cartera_vigente + cartera_vencida + cartera_ejecucion + cartera_reprogramada_reestructurada_vigente + cartera_reprogramada_reestructurada_vencida + cartera_reprogramada_reestructurada_ejecucion + productos_devengados_cartera + prevision_incobrabilidad as calculado
from t
order by anio, mes;
```

Serie de «Ingresos financieros» en la tabla «Estado de resultados»:

```sql
select anio, mes, valor, preliminar
from 'datos/macroeconomico/financiero/instituciones_financieras_desarrollo_ifds_autoreguladas_estados__usd__2000_2013/estado_resultados.parquet'
where variable = 'ingresos_financieros'
order by all;
```

Comprobar la relación Resultado financiero bruto = Ingresos financieros + Gastos financieros:

```sql
with t as (
  pivot (select anio, mes, variable, valor
         from 'datos/macroeconomico/financiero/instituciones_financieras_desarrollo_ifds_autoreguladas_estados__usd__2000_2013/estado_resultados.parquet')
  on variable using first(valor)
)
select anio, mes, resultado_financiero_bruto as publicado, ingresos_financieros + gastos_financieros as calculado
from t
order by anio, mes;
```

## Contenido de las tablas

### Estado de situación patrimonial

Archivo [`situacion_patrimonial.parquet`](situacion_patrimonial.parquet), con 860 valores de 2000 a 2013. Cada valor se identifica por `anio`, `mes`, `variable`.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año. |
| `variable` | string | Partida del cuadro. Su nombre y tipo están en la lista de partidas (`x-variables`). |
| `mes` | integer | Mes (1 = enero, 12 = diciembre). |
| `valor` | number | Valor publicado en la unidad del paquete. |
| `preliminar` | boolean | La fuente marca el año como preliminar. |

Notas de la fuente:

- Los datos corresponden a las IFD u ONG financieras asociadas a FINRURAL, dedicadas fundamentalmente al Microcrédito y Autorreguladas.

#### Partidas

| Nombre | Variable | Tipo | Notas |
| --- | --- | --- | --- |
| Disponibilidades | `disponibilidades` | partida |  |
| Inversiones temporarias | `inversiones_temporarias` | partida |  |
| Cartera | `cartera` | total o saldo |  |
| Cartera vigente | `cartera_vigente` | partida |  |
| Cartera vencida | `cartera_vencida` | partida |  |
| Cartera en ejecución | `cartera_ejecucion` | partida |  |
| Cartera reprogramada o reestructurada vigente | `cartera_reprogramada_reestructurada_vigente` | partida |  |
| Cartera reprogramada o reestructurada vencida | `cartera_reprogramada_reestructurada_vencida` | partida |  |
| Cartera reprogramada o reestructurada en ejecución | `cartera_reprogramada_reestructurada_ejecucion` | partida |  |
| Productos devengados por cobrar de la cartera | `productos_devengados_cartera` | partida |  |
| Previsión para incobrabilidad de cartera (negativo) | `prevision_incobrabilidad` | partida |  |
| Otras cuentas por cobrar | `otras_cuentas_cobrar` | partida |  |
| Bienes realizables | `bienes_realizables` | partida |  |
| Inversiones permanentes | `inversiones_permanentes` | partida |  |
| Bienes de uso | `bienes_uso` | partida |  |
| Otros activos | `otros_activos` | partida |  |
| Total activo | `activo` | total o saldo |  |
| Obligaciones con el público | `obligaciones_publico` | partida |  |
| Obligaciones con instituciones fiscales | `obligaciones_instituciones_fiscales` | partida |  |
| Obligaciones con bancos y entidades de financiamiento | `obligaciones_bancos` | partida |  |
| Otras cuentas por pagar | `otras_cuentas_pagar` | partida |  |
| Previsiones | `previsiones` | partida |  |
| Valores en circulación | `valores_circulacion` | partida |  |
| Obligaciones subordinadas | `obligaciones_subordinadas` | partida |  |
| Total pasivo | `pasivo` | total o saldo |  |
| Capital social | `capital_social` | partida |  |
| Aportes no capitalizados | `aportes_no_capitalizados` | partida |  |
| Ajustes al patrimonio | `ajustes_patrimonio` | partida |  |
| Reservas | `reservas` | partida |  |
| Resultados acumulados | `resultados_acumulados` | partida |  |
| Total patrimonio | `patrimonio_2` | total o saldo |  |
| Total del pasivo y patrimonio | `pasivo_patrimonio` | partida |  |

#### Relaciones entre partidas

Cada relación se comprobó con los valores publicados.

- Cartera = Cartera vigente + Cartera vencida + Cartera en ejecución + Cartera reprogramada o reestructurada vigente + Cartera reprogramada o reestructurada vencida + Cartera reprogramada o reestructurada en ejecución + Productos devengados por cobrar de la cartera + Previsión para incobrabilidad de cartera (negativo). No se cumple en 3 de 27 casos: 2001 (mes 6): publicado 37.678.096, calculado 39.418.205; 2003 (mes 6): publicado 45.367.908, calculado 52.259.401; 2004 (mes 12): publicado 47.982.885, calculado 47.602.985.
  Fórmula: `cartera = cartera_vigente + cartera_vencida + cartera_ejecucion + cartera_reprogramada_reestructurada_vigente + cartera_reprogramada_reestructurada_vencida + cartera_reprogramada_reestructurada_ejecucion + productos_devengados_cartera + prevision_incobrabilidad`
- Total activo = Disponibilidades + Inversiones temporarias + Cartera + Otras cuentas por cobrar + Bienes realizables + Inversiones permanentes + Bienes de uso + Otros activos. No se cumple en 1 de 27 casos: 2003 (mes 6): publicado 77.831.960, calculado 69.680.783.
  Fórmula: `activo = disponibilidades + inversiones_temporarias + cartera + otras_cuentas_cobrar + bienes_realizables + inversiones_permanentes + bienes_uso + otros_activos`
- Total pasivo = Obligaciones con el público + Obligaciones con instituciones fiscales + Obligaciones con bancos y entidades de financiamiento + Otras cuentas por pagar + Previsiones + Valores en circulación + Obligaciones subordinadas. No se cumple en 2 de 25 casos: 2003 (mes 6): publicado 58.027.310, calculado 45.026.724; 2008 (mes 12): publicado 102.693.941, calculado 102.693.883.
  Fórmula: `pasivo = obligaciones_publico + obligaciones_instituciones_fiscales + obligaciones_bancos + otras_cuentas_pagar + previsiones + valores_circulacion + obligaciones_subordinadas`
- Total patrimonio = Capital social + Aportes no capitalizados + Ajustes al patrimonio + Reservas + Resultados acumulados. No se cumple en 2 de 25 casos: 2000 (mes 12): publicado 26.658.137, calculado 26.719.862; 2001 (mes 6): publicado 27.344.224, calculado 25.468.535.
  Fórmula: `patrimonio_2 = capital_social + aportes_no_capitalizados + ajustes_patrimonio + reservas + resultados_acumulados`

### Estado de resultados

Archivo [`estado_resultados.parquet`](estado_resultados.parquet), con 673 valores de 2000 a 2013. Cada valor se identifica por `anio`, `mes`, `variable`.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año. |
| `variable` | string | Partida del cuadro. Su nombre y tipo están en la lista de partidas (`x-variables`). |
| `mes` | integer | Mes (1 = enero, 12 = diciembre). |
| `valor` | number | Valor publicado en la unidad del paquete. |
| `preliminar` | boolean | La fuente marca el año como preliminar. |

#### Partidas

| Nombre | Variable | Tipo | Notas |
| --- | --- | --- | --- |
| Ingresos financieros | `ingresos_financieros` | partida |  |
| Gastos financieros | `gastos_financieros` | partida |  |
| Resultado financiero bruto | `resultado_financiero_bruto` | total o saldo |  |
| Otros ingresos operativos | `otros_ingresos_operativos` | partida |  |
| Otros gastos operativos | `otros_gastos_operativos` | partida |  |
| Resultado de operación bruto | `resultado_operacion_bruto` | total o saldo |  |
| Recuperación de activos financieros | `recuperacion_activos_financieros` | partida |  |
| Cargos por incob.y desvalorización de activos financieros | `cargos_incob_desvalorizacion_activos` | partida |  |
| Resultado de operación después de incobrables | `resultado_operacion_despues_incobrables` | total o saldo |  |
| Gastos de administración | `gastos_administracion` | partida |  |
| Resultado de operación neto | `resultado_operacion_neto` | total o saldo |  |
| Abonos por diferencia de cambio y mantenimiento de valor | `abonos_diferencia_cambio_mantenimiento_valor` | partida |  |
| Cargos por diferencia de cambio y mantenimiento de valor | `cargos_diferencia_cambio_mantenimiento_valor` | partida |  |
| Resultado después de ajuste por diferencia de cambio y mantenimiento de valor | `resultado_despues_ajuste_diferencia_cambio` | total o saldo |  |
| Ingresos extraordinarios | `ingresos_extraordinarios` | partida |  |
| Gastos extraordinarios | `gastos_extraordinarios` | partida |  |
| Resultado neto del ejercicio antes de ajustes de gestiones anteriores | `resultado_neto_ejercicio_antes_ajustes` | total o saldo |  |
| Ingresos de gestiones anteriores | `ingresos_gestiones_anteriores` | partida |  |
| Gastos de gestiones anteriores | `gastos_gestiones_anteriores` | partida |  |
| Resultado antes de impuestos y ajustes contable por efecto de inflación | `resultado_antes_impuestos_ajustes_contable` | total o saldo |  |
| Abonos por ajuste por inflación | `abonos_ajuste_inflacion` | partida |  |
| Cargos por ajuste por inflación | `cargos_ajuste_inflacion` | partida |  |
| Resultado antes de impuestos | `resultado_antes_impuestos` | total o saldo |  |
| Impuesto sobre las utilidades de las empresas | `impuesto_sobre_utilidades_empresas` | partida |  |
| Resultado neto de la gestión | `resultado_neto_gestion` | total o saldo |  |

#### Relaciones entre partidas

Cada relación se comprobó con los valores publicados.

- Resultado financiero bruto = Ingresos financieros + Gastos financieros. No se cumple en 5 de 27 casos: 2003 (mes 6): publicado 6.200.552, calculado 4.551.469; 2004 (mes 12): publicado 10.622.316, calculado 11.205.819; 2005 (mes 12): publicado 17.218.449, calculado 19.170.113; 2005 (mes 6): publicado 7.647.385, calculado 7.623.888; 2006 (mes 6): publicado 9.208.863, calculado 9.698.552.
  Fórmula: `resultado_financiero_bruto = ingresos_financieros + gastos_financieros`
- Resultado de operación bruto = Resultado financiero bruto + Otros ingresos operativos + Otros gastos operativos. No se cumple en 3 de 27 casos: 2005 (mes 12): publicado 18.257.427, calculado 18.657.350; 2005 (mes 6): publicado 8.301.972, calculado 8.298.514; 2006 (mes 6): publicado 9.817.746, calculado 9.841.791.
  Fórmula: `resultado_operacion_bruto = resultado_financiero_bruto + otros_ingresos_operativos + otros_gastos_operativos`
- Resultado de operación después de incobrables = Resultado de operación bruto + Recuperación de activos financieros + Cargos por incob.y desvalorización de activos financieros. No se cumple en 3 de 27 casos: 2005 (mes 12): publicado 16.609.720, calculado 18.626.078; 2005 (mes 6): publicado 7.926.858, calculado 8.032.386; 2006 (mes 6): publicado 9.024.751, calculado 9.257.970.
  Fórmula: `resultado_operacion_despues_incobrables = resultado_operacion_bruto + recuperacion_activos_financieros + cargos_incob_desvalorizacion_activos`
- Resultado de operación neto = Resultado de operación después de incobrables + Gastos de administración. No se cumple en 3 de 27 casos: 2005 (mes 12): publicado 4.755.276, calculado 14.155.156; 2005 (mes 6): publicado 5.358.933, calculado 3.731.866; 2006 (mes 6): publicado 2.882.011, calculado 4.008.885.
  Fórmula: `resultado_operacion_neto = resultado_operacion_despues_incobrables + gastos_administracion`
- Resultado después de ajuste por diferencia de cambio y mantenimiento de valor = Resultado de operación neto + Abonos por diferencia de cambio y mantenimiento de valor + Cargos por diferencia de cambio y mantenimiento de valor. No se cumple en 2 de 27 casos: 2005 (mes 12): publicado 4.839.325, calculado 4.690.127; 2005 (mes 6): publicado 5.359.838, calculado 5.312.207.
  Fórmula: `resultado_despues_ajuste_diferencia_cambio = resultado_operacion_neto + abonos_diferencia_cambio_mantenimiento_valor + cargos_diferencia_cambio_mantenimiento_valor`
- Resultado neto del ejercicio antes de ajustes de gestiones anteriores = Resultado después de ajuste por diferencia de cambio y mantenimiento de valor + Ingresos extraordinarios + Gastos extraordinarios. No se cumple en 7 de 27 casos: 2000 (mes 12): publicado 1.090.631, calculado 1.284.518; 2003 (mes 12): publicado 2.801.137, calculado 2.801.133; 2003 (mes 6): publicado 2.368.162, calculado 2.368.159; 2004 (mes 12): publicado 3.481.486, calculado 3.481.479; 2004 (mes 6): publicado 2.145.533, calculado 2.145.528; y 2 más.
  Fórmula: `resultado_neto_ejercicio_antes_ajustes = resultado_despues_ajuste_diferencia_cambio + ingresos_extraordinarios + gastos_extraordinarios`
- Resultado antes de impuestos y ajustes contable por efecto de inflación = Resultado neto del ejercicio antes de ajustes de gestiones anteriores + Ingresos de gestiones anteriores + Gastos de gestiones anteriores. No se cumple en 5 de 27 casos: 2002 (mes 12): publicado 2.283.508, calculado 2.283.505; 2003 (mes 12): publicado 2.771.308, calculado 2.771.304; 2003 (mes 6): publicado 2.421.928, calculado 2.421.925; 2004 (mes 12): publicado 3.390.877, calculado 3.390.869; 2004 (mes 6): publicado 1.974.111, calculado 1.974.107.
  Fórmula: `resultado_antes_impuestos_ajustes_contable = resultado_neto_ejercicio_antes_ajustes + ingresos_gestiones_anteriores + gastos_gestiones_anteriores`
- Resultado antes de impuestos = Resultado antes de impuestos y ajustes contable por efecto de inflación + Abonos por ajuste por inflación + Cargos por ajuste por inflación. No se cumple en 3 de 27 casos: 2005 (mes 12): publicado 4.917.426, calculado 4.972.912; 2005 (mes 6): publicado 5.426.484, calculado 5.421.698; 2006 (mes 6): publicado 2.774.665, calculado 2.775.051.
  Fórmula: `resultado_antes_impuestos = resultado_antes_impuestos_ajustes_contable + abonos_ajuste_inflacion + cargos_ajuste_inflacion`
- Resultado neto de la gestión = Resultado antes de impuestos + Impuesto sobre las utilidades de las empresas. No se cumple en 2 de 25 casos: 2002 (mes 6): publicado 1.370.726, calculado 1.413.975; 2003 (mes 12): publicado 2.379.987, calculado 2.379.989.
  Fórmula: `resultado_neto_gestion = resultado_antes_impuestos + impuesto_sobre_utilidades_empresas`

## De dónde viene

Es el cuadro `c01060401` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01060401.htm). La fuente lo actualizó el 2025-03-05 y se descargó el 2026-11-29.

El cuadro cita:

- Fuente: Asociación de Instituciones Financieras de Desarrollo (FINRURAL).

Las partidas, relaciones y notas están declaradas en `codigo/modelos/c01060401.yaml` y se leen con `codigo/extraccion/modelo.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
