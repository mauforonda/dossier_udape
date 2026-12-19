# Instituciones financieras de desarrollo (ifds) autoreguladas - estados financieros por IFD

## Qué es

Datos de 2008 a 2013, en dólares. Cuadro contable en dos tablas, con partidas y relaciones comprobadas con los valores publicados.

|  |  |
| --- | --- |
| Periodo | 2008–2013, anual |
| Unidad | En dólares |
| Territorio más detallado | nacional |
| Tema | macroeconómico / financiero / instituciones financieras de desarrollo (ifd’s) |

### Tablas

- **Estado de situación patrimonial** ([`situacion_patrimonial.parquet`](situacion_patrimonial.parquet), 2008–2013). Activo, pasivo y patrimonio al cierre de cada año. La previsión para incobrabilidad se publica con signo negativo y se suma.
- **Estado de resultados** ([`estado_resultados.parquet`](estado_resultados.parquet), 2008–2013). Resultados de la gestión en cadena: cada resultado es el anterior más los ingresos y menos los gastos. Los gastos se publican con signo negativo, así que las fórmulas suman.

## Cómo usarlo

- Cuadro contable: sus partidas no forman un árbol de sumas. Hay saldos con signo, resultados en cadena y detalles parciales; use las relaciones declaradas en cada tabla.
- Cada tabla tiene su propio archivo parquet. No combine tablas distintas: usan metodologías o estructuras diferentes.
- Cada fila es un valor identificado por `anio`, `variable` y las demás columnas de `primaryKey`. Fije o agrupe todas esas columnas en cada consulta.
- Para sumar o descomponer, use las relaciones de la tabla (expresiones SQL válidas sobre la tabla pivotada por `variable`, como muestran las consultas de ejemplo).
- Tipo de cada variable: «partida» no se descompone en el cuadro; «total o saldo» se obtiene de otras partidas (el paquete guarda el valor publicado); «detalle parcial» cubre solo parte de su total; «indicador» es un cociente o porcentaje y no se suma.

### Advertencias

- En «Estado de situación patrimonial», la relación Total activo = Total del pasivo y patrimonio no se cumple en 2013 y de 2009 a 2011. Es una diferencia de la fuente; el paquete conserva los valores publicados.
- En «Estado de resultados», la relación Resultado neto de la gestión = Resultado antes de impuestos + Impuesto sobre las utilidades de las empresas no se cumple en 2012. Es una diferencia de la fuente; el paquete conserva los valores publicados.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Disponibilidades» en la tabla «Estado de situación patrimonial»:

```sql
select anio, ifd, valor, preliminar
from 'datos/macroeconomico/financiero/instituciones_financieras_desarrollo_ifds_autoreguladas_estados__usd__2008_2013/situacion_patrimonial.parquet'
where variable = 'disponibilidades'
order by all;
```

Comprobar la relación Cartera = Cartera vigente + Cartera vencida + Cartera en ejecución + Cartera reprogramada o reestructurada vigente + Cartera reprogramada o reestructurada vencida + Cartera reprogramada o reestructurada en ejecución + Productos devengados por cobrar de la cartera + Previsión para incobrabilidad de cartera (negativo):

```sql
with t as (
  pivot (select anio, ifd, variable, valor
         from 'datos/macroeconomico/financiero/instituciones_financieras_desarrollo_ifds_autoreguladas_estados__usd__2008_2013/situacion_patrimonial.parquet')
  on variable using first(valor)
)
select anio, ifd, cartera as publicado, cartera_vigente + cartera_vencida + cartera_ejecucion + cartera_reprogramada_reestructurada_vigente + cartera_reprogramada_reestructurada_vencida + cartera_reprogramada_reestructurada_ejecucion + productos_devengados_cartera + prevision_incobrabilidad as calculado
from t
order by anio, ifd;
```

Serie de «Ingresos financieros» en la tabla «Estado de resultados»:

```sql
select anio, ifd, valor, preliminar
from 'datos/macroeconomico/financiero/instituciones_financieras_desarrollo_ifds_autoreguladas_estados__usd__2008_2013/estado_resultados.parquet'
where variable = 'ingresos_financieros'
order by all;
```

Comprobar la relación Resultado financiero bruto = Ingresos financieros + Gastos financieros:

```sql
with t as (
  pivot (select anio, ifd, variable, valor
         from 'datos/macroeconomico/financiero/instituciones_financieras_desarrollo_ifds_autoreguladas_estados__usd__2008_2013/estado_resultados.parquet')
  on variable using first(valor)
)
select anio, ifd, resultado_financiero_bruto as publicado, ingresos_financieros + gastos_financieros as calculado
from t
order by anio, ifd;
```

## Contenido de las tablas

### Estado de situación patrimonial

Archivo [`situacion_patrimonial.parquet`](situacion_patrimonial.parquet), con 2410 valores de 2008 a 2013. Cada valor se identifica por `anio`, `variable`, `ifd`.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año. |
| `variable` | string | Partida del cuadro. Su nombre y tipo están en la lista de partidas (`x-variables`). |
| `ifd` | string | Desglose por `ifd`, que en la hoja va en las columnas. Sus valores se listan debajo. |
| `valor` | number | Valor publicado en la unidad del paquete. |
| `preliminar` | boolean | La fuente marca el año como preliminar. |

Valores de `ifd`: `ANED`, `CIDRE`, `CRECER`, `DIACONIA`, `EMPRENDER`, `FONCRESOL`, `FONDECO`, `FUBODE`, `FUNBODEM`, `IDEPRO`, `IMPRO`, `PROMUJER`, `SARTAWI`.

Notas de la fuente:

- Los datos corresponden a las IFD u ONG financieras asociadas a FINRURAL, dedicadas fundamentalmente al Microcrédito y Autoreguladas.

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
| Patrimonio | `patrimonio` | total o saldo |  |
| Total del pasivo y patrimonio | `pasivo_patrimonio` | total o saldo |  |

#### Relaciones entre partidas

Cada relación se comprobó con los valores publicados.

- Cartera = Cartera vigente + Cartera vencida + Cartera en ejecución + Cartera reprogramada o reestructurada vigente + Cartera reprogramada o reestructurada vencida + Cartera reprogramada o reestructurada en ejecución + Productos devengados por cobrar de la cartera + Previsión para incobrabilidad de cartera (negativo). Se cumple en los 76 casos con datos.
  Fórmula: `cartera = cartera_vigente + cartera_vencida + cartera_ejecucion + cartera_reprogramada_reestructurada_vigente + cartera_reprogramada_reestructurada_vencida + cartera_reprogramada_reestructurada_ejecucion + productos_devengados_cartera + prevision_incobrabilidad`
- Total activo = Disponibilidades + Inversiones temporarias + Cartera + Otras cuentas por cobrar + Bienes realizables + Inversiones permanentes + Bienes de uso + Otros activos. Se cumple en los 74 casos con datos.
  Fórmula: `activo = disponibilidades + inversiones_temporarias + cartera + otras_cuentas_cobrar + bienes_realizables + inversiones_permanentes + bienes_uso + otros_activos`
- Total pasivo = Obligaciones con el público + Obligaciones con instituciones fiscales + Obligaciones con bancos y entidades de financiamiento + Otras cuentas por pagar + Previsiones + Valores en circulación + Obligaciones subordinadas. Se cumple en los 55 casos con datos.
  Fórmula: `pasivo = obligaciones_publico + obligaciones_instituciones_fiscales + obligaciones_bancos + otras_cuentas_pagar + previsiones + valores_circulacion + obligaciones_subordinadas`
- Patrimonio = Capital social + Aportes no capitalizados + Ajustes al patrimonio + Reservas + Resultados acumulados. Se cumple en los 68 casos con datos.
  Fórmula: `patrimonio = capital_social + aportes_no_capitalizados + ajustes_patrimonio + reservas + resultados_acumulados`
- Total del pasivo y patrimonio = Total pasivo + Patrimonio. Se cumple en los 78 casos con datos.
  Fórmula: `pasivo_patrimonio = pasivo + patrimonio`
- Total activo = Total del pasivo y patrimonio. No se cumple en 6 de 78 casos: 2009 (FONDECO): publicado 12.366.675, calculado 12.382.967; 2010 (CIDRE): publicado 21.057.702,5, calculado 21.057.702,7; 2010 (FUNBODEM): publicado 16.385.602,2, calculado 16.385.602; 2011 (FUNBODEM): publicado 19.940.606, calculado 19.940.606,1; 2013 (IDEPRO): publicado 51.878.045,8, calculado 51.878.045,9; y 1 más.
  Fórmula: `activo = pasivo_patrimonio`

#### Ceros que no son datos

En estos años la fuente publica 0 en partidas que no desglosa. El paquete no guarda esos ceros.

- Desde 2008: «patrimonio_titulo». Es el título de la sección; la fuente solo publica 0 en esa fila en 2011.

### Estado de resultados

Archivo [`estado_resultados.parquet`](estado_resultados.parquet), con 1930 valores de 2008 a 2013. Cada valor se identifica por `anio`, `variable`, `ifd`.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año. |
| `variable` | string | Partida del cuadro. Su nombre y tipo están en la lista de partidas (`x-variables`). |
| `ifd` | string | Desglose por `ifd`, que en la hoja va en las columnas. Sus valores se listan debajo. |
| `valor` | number | Valor publicado en la unidad del paquete. |
| `preliminar` | boolean | La fuente marca el año como preliminar. |

Valores de `ifd`: `ANED`, `CIDRE`, `CRECER`, `DIACONIA`, `EMPRENDER`, `FONCRESOL`, `FONDECO`, `FUBODE`, `FUNBODEM`, `IDEPRO`, `IMPRO`, `PROMUJER`, `SARTAWI`.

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

- Resultado financiero bruto = Ingresos financieros + Gastos financieros. Se cumple en los 78 casos con datos.
  Fórmula: `resultado_financiero_bruto = ingresos_financieros + gastos_financieros`
- Resultado de operación bruto = Resultado financiero bruto + Otros ingresos operativos + Otros gastos operativos. Se cumple en los 73 casos con datos.
  Fórmula: `resultado_operacion_bruto = resultado_financiero_bruto + otros_ingresos_operativos + otros_gastos_operativos`
- Resultado de operación después de incobrables = Resultado de operación bruto + Recuperación de activos financieros + Cargos por incob.y desvalorización de activos financieros. Se cumple en los 76 casos con datos.
  Fórmula: `resultado_operacion_despues_incobrables = resultado_operacion_bruto + recuperacion_activos_financieros + cargos_incob_desvalorizacion_activos`
- Resultado de operación neto = Resultado de operación después de incobrables + Gastos de administración. Se cumple en los 78 casos con datos.
  Fórmula: `resultado_operacion_neto = resultado_operacion_despues_incobrables + gastos_administracion`
- Resultado después de ajuste por diferencia de cambio y mantenimiento de valor = Resultado de operación neto + Abonos por diferencia de cambio y mantenimiento de valor + Cargos por diferencia de cambio y mantenimiento de valor. Se cumple en los 77 casos con datos.
  Fórmula: `resultado_despues_ajuste_diferencia_cambio = resultado_operacion_neto + abonos_diferencia_cambio_mantenimiento_valor + cargos_diferencia_cambio_mantenimiento_valor`
- Resultado neto del ejercicio antes de ajustes de gestiones anteriores = Resultado después de ajuste por diferencia de cambio y mantenimiento de valor + Ingresos extraordinarios + Gastos extraordinarios. Se cumple en los 72 casos con datos.
  Fórmula: `resultado_neto_ejercicio_antes_ajustes = resultado_despues_ajuste_diferencia_cambio + ingresos_extraordinarios + gastos_extraordinarios`
- Resultado antes de impuestos y ajustes contable por efecto de inflación = Resultado neto del ejercicio antes de ajustes de gestiones anteriores + Ingresos de gestiones anteriores + Gastos de gestiones anteriores. Se cumple en los 75 casos con datos.
  Fórmula: `resultado_antes_impuestos_ajustes_contable = resultado_neto_ejercicio_antes_ajustes + ingresos_gestiones_anteriores + gastos_gestiones_anteriores`
- Resultado antes de impuestos = Resultado antes de impuestos y ajustes contable por efecto de inflación + Abonos por ajuste por inflación + Cargos por ajuste por inflación. Se cumple en los 77 casos con datos.
  Fórmula: `resultado_antes_impuestos = resultado_antes_impuestos_ajustes_contable + abonos_ajuste_inflacion + cargos_ajuste_inflacion`
- Resultado neto de la gestión = Resultado antes de impuestos + Impuesto sobre las utilidades de las empresas. No se cumple en 1 de 78 casos: 2012 (PROMUJER): publicado 1.737.686,7, calculado 2.101.524,9.
  Fórmula: `resultado_neto_gestion = resultado_antes_impuestos + impuesto_sobre_utilidades_empresas`

## De dónde viene

Es el cuadro `c01060402` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01060402.htm). La fuente lo actualizó el 2025-03-05 y se descargó el 2026-11-29.

El cuadro cita:

- Fuente: Asociación de Instituciones Financieras de Desarrollo (FINRURAL).
- Fuente: FINRURAL

Las partidas, relaciones y notas están declaradas en `codigo/modelos/c01060402.yaml` y se leen con `codigo/extraccion/modelo.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
