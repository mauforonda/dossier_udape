# Estados financieros bancarios

## Qué es

Datos de 1990 a 2013, en miles de dólares. Cuadro contable en tres tablas, con partidas y relaciones comprobadas con los valores publicados.

|  |  |
| --- | --- |
| Periodo | 1990–2013, anual |
| Unidad | En miles de dólares |
| Territorio más detallado | nacional |
| Tema | macroeconómico / financiero / sistema bancario |

### Tablas

- **Estado de situación patrimonial** ([`situacion_patrimonial.parquet`](situacion_patrimonial.parquet), 1990–2013). Activo, pasivo y patrimonio al cierre de cada año. La previsión para incobrabilidad se publica con signo negativo y se suma.
- **Cuentas contingentes y de orden** ([`fuera_de_balance.parquet`](fuera_de_balance.parquet), 1990–2013). Cuentas fuera de balance: compromisos contingentes y valores de terceros que la entidad registra pero que no son activo ni pasivo propios.
- **Estado de resultados** ([`estado_resultados.parquet`](estado_resultados.parquet), 1990–2013). Resultados de la gestión en cadena: cada resultado es el anterior más los ingresos y menos los gastos. Los gastos se publican con signo negativo, así que las fórmulas suman.

### Notas de la fuente

- El tipo de cambio corresponde al último día hábil del mes de diciembre de cada año
- Con la aprobación de la Ley de Servicios Financieros, la estructura del sistema financiero cambia, por tanto, a partir del 2014 los datos del Dossier sobre estados financieros se presentan desagregados por tipo de entidad (Banco Múltiples, PYME, Entidades Financieras de Vivienda y Cooperativas).

## Cómo usarlo

- Cuadro contable: sus partidas no forman un árbol de sumas. Hay saldos con signo, resultados en cadena y detalles parciales; use las relaciones declaradas en cada tabla.
- Cada tabla tiene su propio archivo parquet. No combine tablas distintas: usan metodologías o estructuras diferentes.
- Cada fila es un valor identificado por `anio`, `variable` y las demás columnas de `primaryKey`. Fije o agrupe todas esas columnas en cada consulta.
- Para sumar o descomponer, use las relaciones de la tabla (expresiones SQL válidas sobre la tabla pivotada por `variable`, como muestran las consultas de ejemplo).
- Tipo de cada variable: «partida» no se descompone en el cuadro; «total o saldo» se obtiene de otras partidas (el paquete guarda el valor publicado); «detalle parcial» cubre solo parte de su total; «indicador» es un cociente o porcentaje y no se suma.

### Advertencias

- En «Estado de situación patrimonial», la relación Cartera en ejecución total = Cartera en ejecución + Cartera reprogramada o reestructurada en ejecución no se cumple en 2003. Es una diferencia de la fuente; el paquete conserva los valores publicados.
- En «Estado de situación patrimonial», la relación Pasivo = Obligaciones con el público + Obligaciones con instituciones fiscales + Obligaciones con empresas con participación estatal + Oblig. con bancos y ent. de finan. + Otras cuentas por pagar + Previsiones + Títulos valores en circulación + Obligaciones subordinadas no se cumple en 2003. Es una diferencia de la fuente; el paquete conserva los valores publicados.
- En «Estado de situación patrimonial», la relación Activo = Pasivo y patrimonio no se cumple en 2003. Es una diferencia de la fuente; el paquete conserva los valores publicados.
- En «Estado de resultados», la relación Resultado neto del ejercicio = Resultado de la gestión + Ingresos (gastos) de gestiones anteriores + Ajuste contable por efecto de la inflación no se cumple en 1993 y 1995. Es una diferencia de la fuente; el paquete conserva los valores publicados.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Activo» en la tabla «Estado de situación patrimonial»:

```sql
select anio, valor, preliminar
from 'datos/macroeconomico/financiero/estados_financieros_bancarios/situacion_patrimonial.parquet'
where variable = 'activo'
order by all;
```

Comprobar la relación Activo = Disponibilidades + Inversiones temporarias + Cartera + Otras cuentas por cobrar + Bienes realizables + Inversiones permanentes + Bienes de uso + Otros activos:

```sql
with t as (
  pivot (select anio, variable, valor
         from 'datos/macroeconomico/financiero/estados_financieros_bancarios/situacion_patrimonial.parquet')
  on variable using first(valor)
)
select anio, activo as publicado, disponibilidades + inversiones_temporarias + cartera + otras_cuentas_cobrar + bienes_realizables + inversiones_permanentes + bienes_uso + otros_activos as calculado
from t
order by anio;
```

Serie de «Cuentas contingentes» en la tabla «Cuentas contingentes y de orden»:

```sql
select anio, valor, preliminar
from 'datos/macroeconomico/financiero/estados_financieros_bancarios/fuera_de_balance.parquet'
where variable = 'cuentas_contingentes'
order by all;
```

Comprobar la relación Cuentas contingentes = Cartas de crédito + Garantías otorgadas + Documentos descontados + Líneas de crédito comprometidas + Otras contingencias:

```sql
with t as (
  pivot (select anio, variable, valor
         from 'datos/macroeconomico/financiero/estados_financieros_bancarios/fuera_de_balance.parquet')
  on variable using first(valor)
)
select anio, cuentas_contingentes as publicado, cartas_credito + garantias_otorgadas + documentos_descontados + lineas_credito_comprometidas + otras_contingencias as calculado
from t
order by anio;
```

Serie de «Ingresos financieros» en la tabla «Estado de resultados»:

```sql
select anio, valor, preliminar
from 'datos/macroeconomico/financiero/estados_financieros_bancarios/estado_resultados.parquet'
where variable = 'ingresos_financieros'
order by all;
```

Comprobar la relación Resultado financiero bruto = Ingresos financieros + Gastos financieros (negativo):

```sql
with t as (
  pivot (select anio, variable, valor
         from 'datos/macroeconomico/financiero/estados_financieros_bancarios/estado_resultados.parquet')
  on variable using first(valor)
)
select anio, resultado_financiero_bruto as publicado, ingresos_financieros + gastos_financieros as calculado
from t
order by anio;
```

## Contenido de las tablas

### Estado de situación patrimonial

Archivo [`situacion_patrimonial.parquet`](situacion_patrimonial.parquet), con 986 valores de 1990 a 2013. Cada valor se identifica por `anio`, `variable`.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año. |
| `variable` | string | Partida del cuadro. Su nombre y tipo están en la lista de partidas (`x-variables`). |
| `valor` | number | Valor publicado en la unidad del paquete. |
| `preliminar` | boolean | La fuente marca el año como preliminar. |

Notas de la fuente:

- Incluye para 1993 el traspaso a partidas autorizadas por la SBEF (equivalente a 3.574 miles de dólares)
- Incluye para 1995 la absorción de pérdidas del BBA (equivalente a 19.632 miles de dólares) con capital pagado y reservas, aprobada en Junta Ordinaria y Extraordinaria de Accionistas de fecha 02.12.95 para la fusión con el BIR, autorizada con Resolución SB/020/96 de 29.02.96, con efecto contable al 31.12.95
- En 2005 el manual de cuentas fue modificado, cambiando el orden en el que se registran las cuentas del Estado de Ganancias y Pérdidas. La estructura de registro reportada en este dossier corresponde al anterior Manual de Cuentas.

#### Partidas

| Nombre | Variable | Tipo | Notas |
| --- | --- | --- | --- |
| Activo | `activo` | total o saldo |  |
| Disponibilidades | `disponibilidades` | partida |  |
| Inversiones temporarias | `inversiones_temporarias` | partida |  |
| Cartera | `cartera` | total o saldo |  |
| Cartera vigente total | `cartera_vigente_total` | total o saldo |  |
| Cartera vigente | `cartera_vigente` | partida |  |
| Cartera reprogramada o reestructurada vigente | `cartera_reprogramada_reestructurada_vigente` | partida |  |
| Cartera vencida total | `cartera_vencida_total` | total o saldo |  |
| Cartera vencida | `cartera_vencida` | partida |  |
| Cartera reprogramada o reestructurada vencida | `cartera_reprogramada_reestructurada_vencida` | partida |  |
| Cartera en ejecución total | `cartera_ejecucion_total` | total o saldo |  |
| Cartera en ejecución | `cartera_ejecucion` | partida |  |
| Cartera reprogramada o reestructurada en ejecución | `cartera_reprogramada_reestructurada_ejecucion` | partida |  |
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
| Oblig. con bancos y ent. de finan. | `oblig_bancos_ent_finan` | partida |  |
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
| Pasivo y patrimonio | `pasivo_patrimonio` | total o saldo |  |

#### Relaciones entre partidas

Cada relación se comprobó con los valores publicados.

- Activo = Disponibilidades + Inversiones temporarias + Cartera + Otras cuentas por cobrar + Bienes realizables + Inversiones permanentes + Bienes de uso + Otros activos. Se cumple en los 24 casos con datos.
  Fórmula: `activo = disponibilidades + inversiones_temporarias + cartera + otras_cuentas_cobrar + bienes_realizables + inversiones_permanentes + bienes_uso + otros_activos`
- Cartera = Cartera vigente total + Cartera vencida total + Cartera en ejecución total + Productos devengados por cobrar de la cartera + Previsión para incobrabilidad de cartera (negativo). Se cumple en los 24 casos con datos.
  Fórmula: `cartera = cartera_vigente_total + cartera_vencida_total + cartera_ejecucion_total + productos_devengados_cartera + prevision_incobrabilidad`
- Cartera vigente total = Cartera vigente + Cartera reprogramada o reestructurada vigente. Se cumple en los 14 casos con datos.
  Fórmula: `cartera_vigente_total = cartera_vigente + cartera_reprogramada_reestructurada_vigente`
- Cartera vencida total = Cartera vencida + Cartera reprogramada o reestructurada vencida. Se cumple en los 14 casos con datos.
  Fórmula: `cartera_vencida_total = cartera_vencida + cartera_reprogramada_reestructurada_vencida`
- Cartera en ejecución total = Cartera en ejecución + Cartera reprogramada o reestructurada en ejecución. No se cumple en 1 de 14 casos: 2003: publicado 379.319, calculado 379.324.
  Fórmula: `cartera_ejecucion_total = cartera_ejecucion + cartera_reprogramada_reestructurada_ejecucion`
- Pasivo = Obligaciones con el público + Obligaciones con instituciones fiscales + Obligaciones con empresas con participación estatal + Oblig. con bancos y ent. de finan. + Otras cuentas por pagar + Previsiones + Títulos valores en circulación + Obligaciones subordinadas. No se cumple en 1 de 24 casos: 2003: publicado 3.355.359, calculado 3.355.372.
  Fórmula: `pasivo = obligaciones_publico + obligaciones_instituciones_fiscales + obligaciones_empresas_estatales + oblig_bancos_ent_finan + otras_cuentas_pagar + previsiones + titulos_valores_circulacion + obligaciones_subordinadas`
- Obligaciones con el público = Obligaciones con el público a la vista + Obligaciones con el público por cuentas de ahorro + Obligaciones con el público a plazo + Obligaciones con el público restringidas + Obligaciones con el público a plazo fijo con anotación en cuenta + Cargos devengados por pagar de obligaciones con el público. Se cumple en los 24 casos con datos.
  Fórmula: `obligaciones_publico = obligaciones_publico_vista + obligaciones_publico_ahorro + obligaciones_publico_plazo + obligaciones_publico_restringidas + obligaciones_publico_plazo_fijo + cargos_devengados_obligaciones_publico`
- Patrimonio = Capital social + Aportes no capitalizados + Ajustes al patrimonio + Reservas + Resultados acumulados. Se cumple en los 24 casos con datos.
  Fórmula: `patrimonio = capital_social + aportes_no_capitalizados + ajustes_patrimonio + reservas + resultados_acumulados`
- Resultados acumulados = Utilidades (pérdidas) acumuladas + Utilidades (pérdidas) de la gestión. Se cumple en los 24 casos con datos.
  Fórmula: `resultados_acumulados = utilidades_acumuladas + utilidades_gestion`
- Pasivo y patrimonio = Pasivo + Patrimonio. Se cumple en los 24 casos con datos.
  Fórmula: `pasivo_patrimonio = pasivo + patrimonio`
- Activo = Pasivo y patrimonio. No se cumple en 1 de 24 casos: 2003: publicado 3.817.714, calculado 3.817.689.
  Fórmula: `activo = pasivo_patrimonio`

#### Ceros que no son datos

En estos años la fuente publica 0 en partidas que no desglosa. El paquete no guarda esos ceros.

- 1990–1999: «Cartera vigente», «Cartera reprogramada o reestructurada vigente». De 1990 a 1999 la fuente publica «cartera vigente total» con su detalle en 0.
- 1990–1999: «Cartera vencida», «Cartera reprogramada o reestructurada vencida». De 1990 a 1999 la fuente publica «cartera vencida total» con su detalle en 0.
- 1990–1999: «Cartera en ejecución», «Cartera reprogramada o reestructurada en ejecución». De 1990 a 1999 la fuente publica «cartera en ejecución total» con su detalle en 0.

### Cuentas contingentes y de orden

Archivo [`fuera_de_balance.parquet`](fuera_de_balance.parquet), con 168 valores de 1990 a 2013. Cada valor se identifica por `anio`, `variable`.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año. |
| `variable` | string | Partida del cuadro. Su nombre y tipo están en la lista de partidas (`x-variables`). |
| `valor` | number | Valor publicado en la unidad del paquete. |
| `preliminar` | boolean | La fuente marca el año como preliminar. |

#### Partidas

| Nombre | Variable | Tipo | Notas |
| --- | --- | --- | --- |
| Cuentas contingentes | `cuentas_contingentes` | total o saldo |  |
| Cartas de crédito | `cartas_credito` | partida |  |
| Garantías otorgadas | `garantias_otorgadas` | partida |  |
| Documentos descontados | `documentos_descontados` | partida |  |
| Líneas de crédito comprometidas | `lineas_credito_comprometidas` | partida |  |
| Otras contingencias | `otras_contingencias` | partida |  |
| Cuentas de orden | `cuentas_orden` | partida |  |

#### Relaciones entre partidas

Cada relación se comprobó con los valores publicados.

- Cuentas contingentes = Cartas de crédito + Garantías otorgadas + Documentos descontados + Líneas de crédito comprometidas + Otras contingencias. Se cumple en los 24 casos con datos.
  Fórmula: `cuentas_contingentes = cartas_credito + garantias_otorgadas + documentos_descontados + lineas_credito_comprometidas + otras_contingencias`

### Estado de resultados

Archivo [`estado_resultados.parquet`](estado_resultados.parquet), con 504 valores de 1990 a 2013. Cada valor se identifica por `anio`, `variable`.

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
| Abonos por ajustes por inflación | `abonos_ajustes_inflacion` | partida |  |
| Cargos por ajustes por inflación | `cargos_ajustes_inflacion` | partida |  |
| Resultado financiero antes de incobrables | `resultado_financiero_antes_incobrables` | total o saldo |  |
| Recuperaciones de activos financieros | `recuperaciones_activos_financieros` | partida |  |
| Cargos por incobrabilidad | `cargos_incobrabilidad` | partida |  |
| Resultado financiero después de incobrables | `resultado_financiero_despues_incobrables` | total o saldo |  |
| Otros ingresos operativos | `otros_ingresos_operativos` | partida |  |
| Otros gastos operativos (negativo) | `otros_gastos_operativos` | partida |  |
| Resultado de operación bruto | `resultado_operacion_bruto` | total o saldo |  |
| Gastos de administración (negativo) | `gastos_administracion` | partida |  |
| Resultado de operación neto antes del IUE | `resultado_operacion_neto_antes_iue` | total o saldo |  |
| Impuesto sobre las utilidades (negativo) | `impuesto_utilidades` | partida |  |
| Resultado de operación neto después del IUE | `resultado_operacion_neto_despues_iue` | total o saldo |  |
| Ingresos (gastos) extraordinarios | `extraordinarios` | partida |  |
| Resultado de la gestión | `resultado_gestion` | total o saldo |  |
| Ingresos (gastos) de gestiones anteriores | `gestiones_anteriores` | partida |  |
| Ajuste contable por efecto de la inflación | `ajuste_inflacion` | partida |  |
| Resultado neto del ejercicio | `resultado_neto_ejercicio` | total o saldo |  |

#### Relaciones entre partidas

Cada relación se comprobó con los valores publicados.

- Resultado financiero bruto = Ingresos financieros + Gastos financieros (negativo). Se cumple en los 24 casos con datos.
  Fórmula: `resultado_financiero_bruto = ingresos_financieros + gastos_financieros`
- Resultado financiero antes de incobrables = Resultado financiero bruto + Abonos por ajustes por inflación + Cargos por ajustes por inflación. Se cumple en los 24 casos con datos.
  Fórmula: `resultado_financiero_antes_incobrables = resultado_financiero_bruto + abonos_ajustes_inflacion + cargos_ajustes_inflacion`
- Resultado financiero después de incobrables = Resultado financiero antes de incobrables + Recuperaciones de activos financieros + Cargos por incobrabilidad. Se cumple en los 24 casos con datos.
  Fórmula: `resultado_financiero_despues_incobrables = resultado_financiero_antes_incobrables + recuperaciones_activos_financieros + cargos_incobrabilidad`
- Resultado de operación bruto = Resultado financiero después de incobrables + Otros ingresos operativos + Otros gastos operativos (negativo). Se cumple en los 24 casos con datos.
  Fórmula: `resultado_operacion_bruto = resultado_financiero_despues_incobrables + otros_ingresos_operativos + otros_gastos_operativos`
- Resultado de operación neto antes del IUE = Resultado de operación bruto + Gastos de administración (negativo). Se cumple en los 24 casos con datos.
  Fórmula: `resultado_operacion_neto_antes_iue = resultado_operacion_bruto + gastos_administracion`
- Resultado de operación neto después del IUE = Resultado de operación neto antes del IUE + Impuesto sobre las utilidades (negativo). Se cumple en los 24 casos con datos.
  Fórmula: `resultado_operacion_neto_despues_iue = resultado_operacion_neto_antes_iue + impuesto_utilidades`
- Resultado de la gestión = Resultado de operación neto después del IUE + Ingresos (gastos) extraordinarios. Se cumple en los 24 casos con datos.
  Fórmula: `resultado_gestion = resultado_operacion_neto_despues_iue + extraordinarios`
- Resultado neto del ejercicio = Resultado de la gestión + Ingresos (gastos) de gestiones anteriores + Ajuste contable por efecto de la inflación. No se cumple en 2 de 24 casos: 1993: publicado 24.196, calculado 20.621; 1995: publicado 26.144, calculado 6.512.
  Fórmula: `resultado_neto_ejercicio = resultado_gestion + gestiones_anteriores + ajuste_inflacion`

## De dónde viene

Es el cuadro `c01060201` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01060201.htm). La fuente lo actualizó el 2025-03-05 y se descargó el 2026-11-29.

El cuadro cita:

- Fuente: Autoridad de Supervisión del Sistema Financiero (ASFI) ex-Superintendencia de Bancos y Entidades Financieras (SBEF).

Las partidas, relaciones y notas están declaradas en `codigo/modelos/c01060201.yaml` y se leen con `codigo/extraccion/modelo.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
