# Cooperativas de ahorro y crédito - estados financieros

## Qué es

Datos de 1993 a 2013, en miles de dólares. Cuadro contable en tres tablas, con partidas y relaciones comprobadas con los valores publicados.

|  |  |
| --- | --- |
| Periodo | 1993–2013, anual |
| Unidad | En miles de dólares |
| Territorio más detallado | nacional |
| Tema | macroeconómico / financiero / sistema no bancario |

### Tablas

- **Estado de situación patrimonial** ([`situacion_patrimonial.parquet`](situacion_patrimonial.parquet), 1993–2013). Activo, pasivo y patrimonio al cierre de cada año. La previsión para incobrabilidad se publica con signo negativo y se suma.
- **Cuentas contingentes y de orden** ([`fuera_de_balance.parquet`](fuera_de_balance.parquet), 1993–2013). Cuentas fuera de balance: compromisos contingentes y valores de terceros que la entidad registra pero que no son activo ni pasivo propios.
- **Estado de resultados** ([`estado_resultados.parquet`](estado_resultados.parquet), 1993–2013). Resultados de la gestión en cadena: cada resultado es el anterior más los ingresos y menos los gastos. Los gastos se publican con signo negativo, así que las fórmulas suman.

### Notas de la fuente

- A partir de 31.12.02 excluye Cartera con atraso hasta 30 días de acuerdo al D.S. 26838.
- En 2005 el manual de cuentas fue modificado, cambiando el orden en el que se registran las cuentas del Estado de Ganancias y Pérdidas. La estructura de registro reportada en este dossier corresponde al anterior Manual de Cuentas.
- El 18.06.2008 se promulgó Ley Nº 3892, mediante la cual las Cooperativas de Ahorro y Crédito son Abiertas o Societarias (Cerradas) y la exSBEF en Octubre emite la RB Nº 198/2008 (14.10.08) sobre Reglamento para Cooperativas de Ahorro y Crédito.
- Los datos a partir de 2008 corresponden únicamente a las Cooperativas "Abiertas" y reguladas por la ex SBEF, ya que las Cooperativas "Societarias" (antes denominadas Cerradas) estan en proceso de incorporación al ámbito de supervision de la ASFI.
- El 18.06.2008 se promulgó Ley Nº 3892, mediante la cual las Cooperativas de Ahorro y Crédito son Abiertas o Societarias (Cerradas) y la exSBEF en octubre emite la RB Nº 198/2008 (14.10.08) sobre Reglamento para Cooperativas de Ahorro y Crédito.
- A partir de 31.12.02 excluye Cartera con atraso hasta 30 días, de acuerdo al D.S. 26838.
- En 2005, el manual de cuentas fue modificado, cambiando el orden en el que se registran las cuentas del Estado de Ganancias y Pérdidas. La estructura de registro reportada en este dossier corresponde al anterior Manual de Cuentas.
- Los datos a partir de 2008 corresponden únicamente a las Cooperativas "Abiertas" y reguladas por la ex SBEF, ya que las Cooperativas "Societarias" (antes denominadas Cerradas) están en proceso de incorporación al ámbito de supervisión de la ASFI.

## Cómo usarlo

- Cuadro contable: sus partidas no forman un árbol de sumas. Hay saldos con signo, resultados en cadena y detalles parciales; use las relaciones declaradas en cada tabla.
- Cada tabla tiene su propio archivo parquet. No combine tablas distintas: usan metodologías o estructuras diferentes.
- Cada fila es un valor identificado por `anio`, `variable` y las demás columnas de `primaryKey`. Fije o agrupe todas esas columnas en cada consulta.
- Para sumar o descomponer, use las relaciones de la tabla (expresiones SQL válidas sobre la tabla pivotada por `variable`, como muestran las consultas de ejemplo).
- Tipo de cada variable: «partida» no se descompone en el cuadro; «total o saldo» se obtiene de otras partidas (el paquete guarda el valor publicado); «detalle parcial» cubre solo parte de su total; «indicador» es un cociente o porcentaje y no se suma.

### Advertencias

- En «Estado de situación patrimonial», la relación Cartera = Cartera vigente total + Cartera con atraso hasta 30 días + Cartera vencida total + Cartera en ejecución total + Productos devengados por cobrar de la cartera − (previsión para cartera incobrable) no se cumple en 2004. Es una diferencia de la fuente; el paquete conserva los valores publicados.
- En «Estado de situación patrimonial», la relación Patrimonio = Capital social + Aportes no capitalizados + Ajustes al patrimonio + Reservas + Resultados acumulados no se cumple de 1993 a 1995 y de 1999 a 2003. Es una diferencia de la fuente; el paquete conserva los valores publicados.
- En «Estado de situación patrimonial», la relación Resultados acumulados = Utilidades (pérdidas) acumuladas + Utilidades (pérdidas) de la gestión no se cumple en 1998 y 2013, de 1993 a 1996 y de 2002 a 2006. Es una diferencia de la fuente; el paquete conserva los valores publicados.
- En «Estado de situación patrimonial», la relación Pasivo + patrimonio = Pasivo + Patrimonio no se cumple en 2001. Es una diferencia de la fuente; el paquete conserva los valores publicados.
- En «Estado de situación patrimonial», la relación Activo = Pasivo + patrimonio no se cumple en 2001. Es una diferencia de la fuente; el paquete conserva los valores publicados.
- En «Estado de resultados», la relación Resultado financiero antes de incobrables = Resultado financiero bruto + Abonos por diferencia de cambio y mantenimiento de valor − () cargos por diferencia de cambio y mantenimiento de valor no se cumple en 2010 y 2011 y de 2005 a 2008. Es una diferencia de la fuente; el paquete conserva los valores publicados.
- En «Estado de resultados», la relación Resultado de operación neto antes del IUE = Resultado de operación bruto − () gastos de administración no se cumple en 1994 y de 1999 a 2001. Es una diferencia de la fuente; el paquete conserva los valores publicados.
- En «Estado de resultados», la relación Resultado de operación neto después del IUE = Resultado de operación neto antes del IUE − () impuesto sobre las utilidades de las empresas no se cumple de 1999 a 2001. Es una diferencia de la fuente; el paquete conserva los valores publicados.
- En «Estado de resultados», la relación Resultado de la gestión = Resultado de operación neto después del IUE + Ingresos (gastos) extraordinarios no se cumple en 1994, 2011 y 2012, de 1999 a 2002 y de 2006 a 2009. Es una diferencia de la fuente; el paquete conserva los valores publicados.
- En «Estado de resultados», la relación Resultado neto del ejercicio = Resultado de la gestión + Ingresos (gastos) de gestiones anteriores + Ajuste contable por efecto de la inflación no se cumple en 1993, 1996, 2002, 2008 y 2013 y de 1998 a 2000. Es una diferencia de la fuente; el paquete conserva los valores publicados.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Activo» en la tabla «Estado de situación patrimonial»:

```sql
select anio, valor, preliminar
from 'datos/macroeconomico/financiero/cooperativas_ahorro_credito_estados_financieros__miles_usd/situacion_patrimonial.parquet'
where variable = 'activo'
order by all;
```

Comprobar la relación Activo = Disponibilidades + Inversiones temporarias + Cartera + Otras cuentas por cobrar + Bienes realizables + Inversiones permanentes + Bienes de uso + Otros activos:

```sql
with t as (
  pivot (select anio, variable, valor
         from 'datos/macroeconomico/financiero/cooperativas_ahorro_credito_estados_financieros__miles_usd/situacion_patrimonial.parquet')
  on variable using first(valor)
)
select anio, activo as publicado, disponibilidades + inversiones_temporarias + cartera + otras_cuentas_cobrar + bienes_realizables + inversiones_permanentes + bienes_uso + otros_activos as calculado
from t
order by anio;
```

Serie de «Cuentas contingentes deudoras» en la tabla «Cuentas contingentes y de orden»:

```sql
select anio, valor, preliminar
from 'datos/macroeconomico/financiero/cooperativas_ahorro_credito_estados_financieros__miles_usd/fuera_de_balance.parquet'
where variable = 'contingentes_deudoras'
order by all;
```

Serie de «Ingresos financieros» en la tabla «Estado de resultados»:

```sql
select anio, valor, preliminar
from 'datos/macroeconomico/financiero/cooperativas_ahorro_credito_estados_financieros__miles_usd/estado_resultados.parquet'
where variable = 'ingresos_financieros'
order by all;
```

Comprobar la relación Resultado financiero bruto = Ingresos financieros − () gastos financieros:

```sql
with t as (
  pivot (select anio, variable, valor
         from 'datos/macroeconomico/financiero/cooperativas_ahorro_credito_estados_financieros__miles_usd/estado_resultados.parquet')
  on variable using first(valor)
)
select anio, resultado_financiero_bruto as publicado, ingresos_financieros - gastos_financieros as calculado
from t
order by anio;
```

## Contenido de las tablas

### Estado de situación patrimonial

Archivo [`situacion_patrimonial.parquet`](situacion_patrimonial.parquet), con 840 valores de 1993 a 2013. Cada valor se identifica por `anio`, `variable`.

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
| Cartera | `cartera` | indicador |  |
| Cartera vigente total | `cartera_vigente_total` | total o saldo |  |
| Cartera vigente | `cartera_vigente` | partida |  |
| Cartera reprogramada o reestructurada vigente | `cartera_reprogramada_reestructurada_vigente` | partida |  |
| Cartera con atraso hasta 30 días | `cartera_atraso_hasta_30_dias` | partida |  |
| Cartera vencida total | `cartera_vencida_total` | total o saldo |  |
| Cartera vencida | `cartera_vencida` | partida |  |
| Cartera reprogramada o reestructurada vencida | `cartera_reprogramada_reestructurada_vencida` | partida |  |
| Cartera en ejecución total | `cartera_ejecucion_total` | total o saldo |  |
| Cartera en ejecución | `cartera_ejecucion` | partida |  |
| Cartera reprogramada o reestructurada en ejecución | `cartera_reprogramada_reestructurada_ejecucion` | partida |  |
| Productos devengados por cobrar de la cartera | `productos_devengados_cartera` | partida |  |
| (previsión para cartera incobrable) | `prevision_cartera_incobrable` | partida |  |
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
| Obligaciones con el Público a plazo con anotación en cuenta | `obligaciones_publico_plazo_anotacion_cuenta` | partida |  |
| Cargos devengados por pagar de obligaciones con el público | `cargos_devengados_obligaciones_publico` | partida |  |
| Obligaciones con instituciones fiscales | `obligaciones_instituciones_fiscales` | partida |  |
| Obligaciones con bancos y entidades de financiamiento | `obligaciones_bancos` | partida |  |
| Otras cuentas por pagar | `otras_cuentas_pagar` | partida |  |
| Previsiones | `previsiones` | partida |  |
| Títulos valores en circulación | `titulos_valores_circulacion` | partida |  |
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

- Activo = Disponibilidades + Inversiones temporarias + Cartera + Otras cuentas por cobrar + Bienes realizables + Inversiones permanentes + Bienes de uso + Otros activos. Se cumple en los 21 casos con datos.
  Fórmula: `activo = disponibilidades + inversiones_temporarias + cartera + otras_cuentas_cobrar + bienes_realizables + inversiones_permanentes + bienes_uso + otros_activos`
- Cartera = Cartera vigente total + Cartera con atraso hasta 30 días + Cartera vencida total + Cartera en ejecución total + Productos devengados por cobrar de la cartera − (previsión para cartera incobrable). No se cumple en 1 de 20 casos: 2004: publicado 193.265, calculado 170.788.
  Fórmula: `cartera = cartera_vigente_total + cartera_atraso_hasta_30_dias + cartera_vencida_total + cartera_ejecucion_total + productos_devengados_cartera - prevision_cartera_incobrable`
- Cartera vigente total = Cartera vigente + Cartera reprogramada o reestructurada vigente. Se cumple en los 10 casos con datos.
  Fórmula: `cartera_vigente_total = cartera_vigente + cartera_reprogramada_reestructurada_vigente`
- Cartera vencida total = Cartera vencida + Cartera reprogramada o reestructurada vencida. Se cumple en los 10 casos con datos.
  Fórmula: `cartera_vencida_total = cartera_vencida + cartera_reprogramada_reestructurada_vencida`
- Cartera en ejecución total = Cartera en ejecución + Cartera reprogramada o reestructurada en ejecución. Se cumple en los 10 casos con datos.
  Fórmula: `cartera_ejecucion_total = cartera_ejecucion + cartera_reprogramada_reestructurada_ejecucion`
- Pasivo = Obligaciones con el público + Obligaciones con instituciones fiscales + Obligaciones con bancos y entidades de financiamiento + Otras cuentas por pagar + Previsiones + Títulos valores en circulación + Obligaciones subordinadas. Se cumple en los 21 casos con datos.
  Fórmula: `pasivo = obligaciones_publico + obligaciones_instituciones_fiscales + obligaciones_bancos + otras_cuentas_pagar + previsiones + titulos_valores_circulacion + obligaciones_subordinadas`
- Obligaciones con el público = Obligaciones con el público a la vista + Obligaciones con el público por cuentas de ahorro + Obligaciones con el público a plazo + Obligaciones con el público restringidas + Obligaciones con el Público a plazo con anotación en cuenta + Cargos devengados por pagar de obligaciones con el público. Se cumple en los 19 casos con datos.
  Fórmula: `obligaciones_publico = obligaciones_publico_vista + obligaciones_publico_ahorro + obligaciones_publico_plazo + obligaciones_publico_restringidas + obligaciones_publico_plazo_anotacion_cuenta + cargos_devengados_obligaciones_publico`
- Patrimonio = Capital social + Aportes no capitalizados + Ajustes al patrimonio + Reservas + Resultados acumulados. No se cumple en 8 de 18 casos: 1993: publicado 12.538, calculado 12.979; 1994: publicado 19.080, calculado 19.480; 1995: publicado 21.372, calculado 23.075; 1999: publicado 34.131, calculado 39.535; 2000: publicado 33.884, calculado 41.020; y 3 más.
  Fórmula: `patrimonio = capital_social + aportes_no_capitalizados + ajustes_patrimonio + reservas + resultados_acumulados`
- Resultados acumulados = Utilidades (pérdidas) acumuladas + Utilidades (pérdidas) de la gestión. No se cumple en 11 de 21 casos: 1993: publicado 221, calculado 431; 1994: publicado 200, calculado 369; 1995: publicado 852, calculado 1.406; 1996: publicado 187, calculado 3.159; 1998: publicado 3.382, calculado 4.714; y 6 más.
  Fórmula: `resultados_acumulados = utilidades_acumuladas + utilidades_gestion`
- Pasivo + patrimonio = Pasivo + Patrimonio. No se cumple en 1 de 21 casos: 2001: publicado 987, calculado 292.379.
  Fórmula: `pasivo_patrimonio = pasivo + patrimonio`
- Activo = Pasivo + patrimonio. No se cumple en 1 de 21 casos: 2001: publicado 292.379, calculado 987.
  Fórmula: `activo = pasivo_patrimonio`

#### Ceros que no son datos

En estos años la fuente publica 0 en partidas que no desglosa. El paquete no guarda esos ceros.

- 1993–2003: «Cartera vigente», «Cartera reprogramada o reestructurada vigente». De 1993 a 2003 la fuente publica «cartera vigente total» con su detalle en 0.
- 1993–2003: «Cartera vencida», «Cartera reprogramada o reestructurada vencida». De 1993 a 2003 la fuente publica «cartera vencida total» con su detalle en 0.
- 1993–2003: «Cartera en ejecución», «Cartera reprogramada o reestructurada en ejecución». De 1993 a 2003 la fuente publica «cartera en ejecución total» con su detalle en 0.
- 1993–1994: «Obligaciones con el público a la vista», «Obligaciones con el público por cuentas de ahorro», «Obligaciones con el público a plazo», «Obligaciones con el público restringidas», «Obligaciones con el Público a plazo con anotación en cuenta», «Cargos devengados por pagar de obligaciones con el público». De 1993 a 1994 la fuente publica «obligaciones con el público» con su detalle en 0.

### Cuentas contingentes y de orden

Archivo [`fuera_de_balance.parquet`](fuera_de_balance.parquet), con 41 valores de 1993 a 2013. Cada valor se identifica por `anio`, `variable`.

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

### Estado de resultados

Archivo [`estado_resultados.parquet`](estado_resultados.parquet), con 434 valores de 1993 a 2013. Cada valor se identifica por `anio`, `variable`.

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
| () gastos financieros | `gastos_financieros` | partida |  |
| Resultado financiero bruto | `resultado_financiero_bruto` | total o saldo |  |
| Abonos por diferencia de cambio y mantenimiento de valor | `abonos_diferencia_cambio` | partida |  |
| () cargos por diferencia de cambio y mantenimiento de valor | `cargos_diferencia_cambio_mantenimiento_valor` | partida |  |
| Resultado financiero antes de incobrables | `resultado_financiero_antes_incobrables` | total o saldo |  |
| Recuperaciones de activos financieros | `recuperaciones_activos_financieros` | partida |  |
| () cargos por incobrabilidad y desv. de act. financ. | `cargos_incobrabilidad_desv_act_financ` | partida |  |
| Resultado financiero después de incobrables | `resultado_financiero_despues_incobrables` | total o saldo |  |
| Otros ingresos operativos | `otros_ingresos_operativos` | partida |  |
| () otros gastos operativos | `otros_gastos_operativos` | partida |  |
| Resultado de operación bruto | `resultado_operacion_bruto` | total o saldo |  |
| () gastos de administración | `gastos_administracion` | partida |  |
| Resultado de operación neto antes del IUE | `resultado_operacion_neto_antes_iue` | total o saldo |  |
| () impuesto sobre las utilidades de las empresas | `impuesto_sobre_utilidades_empresas` | partida |  |
| Resultado de operación neto después del IUE | `resultado_operacion_neto_despues_iue` | total o saldo |  |
| Ingresos (gastos) extraordinarios | `ingresos_gastos_extraordinarios` | partida |  |
| Resultado de la gestión | `resultado_gestion` | total o saldo |  |
| Ingresos (gastos) de gestiones anteriores | `ingresos_gastos_gestiones_anteriores` | partida |  |
| Ajuste contable por efecto de la inflación | `ajuste_contable_efecto_inflacion` | partida |  |
| Resultado neto del ejercicio | `resultado_neto_ejercicio` | total o saldo |  |

#### Relaciones entre partidas

Cada relación se comprobó con los valores publicados.

- Resultado financiero bruto = Ingresos financieros − () gastos financieros. Se cumple en los 21 casos con datos.
  Fórmula: `resultado_financiero_bruto = ingresos_financieros - gastos_financieros`
- Resultado financiero antes de incobrables = Resultado financiero bruto + Abonos por diferencia de cambio y mantenimiento de valor − () cargos por diferencia de cambio y mantenimiento de valor. No se cumple en 6 de 21 casos: 2005: publicado 24.441, calculado 24.831; 2006: publicado 27.705, calculado 28.231; 2007: publicado 30.303, calculado 29.649; 2008: publicado 30.776, calculado 36.591; 2010: publicado 46.871, calculado 47.069; y 1 más.
  Fórmula: `resultado_financiero_antes_incobrables = resultado_financiero_bruto + abonos_diferencia_cambio - cargos_diferencia_cambio_mantenimiento_valor`
- Resultado financiero después de incobrables = Resultado financiero antes de incobrables + Recuperaciones de activos financieros − () cargos por incobrabilidad y desv. de act. financ.. Se cumple en los 21 casos con datos.
  Fórmula: `resultado_financiero_despues_incobrables = resultado_financiero_antes_incobrables + recuperaciones_activos_financieros - cargos_incobrabilidad_desv_act_financ`
- Resultado de operación bruto = Resultado financiero después de incobrables + Otros ingresos operativos − () otros gastos operativos. Se cumple en los 21 casos con datos.
  Fórmula: `resultado_operacion_bruto = resultado_financiero_despues_incobrables + otros_ingresos_operativos - otros_gastos_operativos`
- Resultado de operación neto antes del IUE = Resultado de operación bruto − () gastos de administración. No se cumple en 4 de 21 casos: 1994: publicado 400, calculado -400; 1999: publicado 3.150, calculado -3.150; 2000: publicado 2.794, calculado -2.794; 2001: publicado 1.294, calculado -1.293.
  Fórmula: `resultado_operacion_neto_antes_iue = resultado_operacion_bruto - gastos_administracion`
- Resultado de operación neto después del IUE = Resultado de operación neto antes del IUE − () impuesto sobre las utilidades de las empresas. No se cumple en 3 de 21 casos: 1999: publicado 3.270, calculado 3.030; 2000: publicado 2.821, calculado 2.767; 2001: publicado 1.565, calculado 1.023.
  Fórmula: `resultado_operacion_neto_despues_iue = resultado_operacion_neto_antes_iue - impuesto_sobre_utilidades_empresas`
- Resultado de la gestión = Resultado de operación neto después del IUE + Ingresos (gastos) extraordinarios. No se cumple en 11 de 21 casos: 1994: publicado 275, calculado 525; 1999: publicado 3.216, calculado 3.324; 2000: publicado 2.564, calculado 3.078; 2001: publicado 1.557, calculado 1.573; 2002: publicado 646, calculado 844; y 6 más.
  Fórmula: `resultado_gestion = resultado_operacion_neto_despues_iue + ingresos_gastos_extraordinarios`
- Resultado neto del ejercicio = Resultado de la gestión + Ingresos (gastos) de gestiones anteriores + Ajuste contable por efecto de la inflación. No se cumple en 8 de 15 casos: 1993: publicado 105, calculado 196; 1996: publicado 1.673, calculado 2.331; 1998: publicado 4.048, calculado 4.767; 1999: publicado 2.539, calculado 3.893; 2000: publicado 2.536, calculado 2.591; y 3 más.
  Fórmula: `resultado_neto_ejercicio = resultado_gestion + ingresos_gastos_gestiones_anteriores + ajuste_contable_efecto_inflacion`

## De dónde viene

Es el cuadro `c01060303` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01060303.htm). La fuente lo actualizó el 2025-03-05 y se descargó el 2026-11-29.

El cuadro cita:

- Fuente: Autoridad de Supervisión del Sistema Financiero (ASFI) ex Superintendencia de Bancos y Entidades Financieras (SBEF).
- Fuente: Autoridad de Supervisión del Sistema Financiero ex Superintendencia de Bancos y Entidades Financieras

Las partidas, relaciones y notas están declaradas en `codigo/modelos/c01060303.yaml` y se leen con `codigo/extraccion/modelo.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
