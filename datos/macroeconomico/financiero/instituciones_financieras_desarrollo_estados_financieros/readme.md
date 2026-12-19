# Instituciones financieras de desarrollo - estados financieros

## Qué es

Datos de 2014 a 2025, en miles de bolivianos. Cuadro contable en dos tablas, con partidas y relaciones comprobadas con los valores publicados.

|  |  |
| --- | --- |
| Periodo | 2014–2025, anual |
| Unidad | En miles de bolivianos |
| Territorio más detallado | nacional |
| Tema | macroeconómico / financiero / instituciones financieras de desarrollo (ifd’s) |

### Tablas

- **Estado de situación patrimonial** ([`situacion_patrimonial.parquet`](situacion_patrimonial.parquet), 2014–2025). Activo, pasivo y patrimonio al cierre de cada año. La previsión para incobrabilidad se publica con signo negativo y se suma.
- **Estado de resultados** ([`estado_resultados.parquet`](estado_resultados.parquet), 2014–2025). Resultados de la gestión en cadena: cada resultado es el anterior más los ingresos y menos los gastos. Los gastos se publican con signo negativo, así que las fórmulas suman.

### Notas de la fuente

- En 06.2023 la Fundación Pro Mujer IFD concretó la compra de cartera con Sembrar Sartawi IFD por un valor total de Bs 30.8 millones. Para efectos contables, con relación al precio pactado y de acuerdo al esquema del manual de cuentas de ASFI, se tiene registrada una 'ganancia pendiente de realización' que al cierre de septiembre representa Bs 2 millones. Estas ganancias pendientes de realización irán disminuyendo mensualmente conforme vayan ocurriendo los pagos de los créditos de este stock de cartera que fue adquirida de Sembrar Sartawi.
- Nota: La información corresponde al 31 de diciembre de cada año.

## Cómo usarlo

- Cuadro contable: sus partidas no forman un árbol de sumas. Hay saldos con signo, resultados en cadena y detalles parciales; use las relaciones declaradas en cada tabla.
- Cada tabla tiene su propio archivo parquet. No combine tablas distintas: usan metodologías o estructuras diferentes.
- Cada fila es un valor identificado por `anio`, `variable` y las demás columnas de `primaryKey`. Fije o agrupe todas esas columnas en cada consulta.
- Para sumar o descomponer, use las relaciones de la tabla (expresiones SQL válidas sobre la tabla pivotada por `variable`, como muestran las consultas de ejemplo).
- Tipo de cada variable: «partida» no se descompone en el cuadro; «total o saldo» se obtiene de otras partidas (el paquete guarda el valor publicado); «detalle parcial» cubre solo parte de su total; «indicador» es un cociente o porcentaje y no se suma.

### Advertencias

- En «Estado de situación patrimonial», la relación Pasivo = Obligaciones con el público + Obligaciones con instituciones fiscales + Obligaciones con bancos y entidades de financiamiento + Obligaciones con empresas con participación estatal + Otras cuentas por pagar + Previsiones + Títulos de deuda en circulación + Obligaciones subordinadas no se cumple en 2018, 2022 y 2023. Es una diferencia de la fuente; el paquete conserva los valores publicados.
- En «Estado de situación patrimonial», la relación Activo = Pasivo + patrimonio no se cumple en 2014 y 2015. Es una diferencia de la fuente; el paquete conserva los valores publicados.
- En «Estado de resultados», la relación Resultado neto antes de ajustes de gestiones anteriores = Resultado después de ajuste por diferencia de cambio + Ingresos (gastos) extraordinarios no se cumple en 2018. Es una diferencia de la fuente; el paquete conserva los valores publicados.
- En «Estado de resultados», la relación Resultado antes de impuestos y ajuste por inflación = Resultado neto antes de ajustes de gestiones anteriores + Ingresos (gastos) de gestiones anteriores no se cumple en 2018. Es una diferencia de la fuente; el paquete conserva los valores publicados.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Activo» en la tabla «Estado de situación patrimonial»:

```sql
select anio, valor, preliminar
from 'datos/macroeconomico/financiero/instituciones_financieras_desarrollo_estados_financieros/situacion_patrimonial.parquet'
where variable = 'activo'
order by all;
```

Comprobar la relación Activo = Disponibilidades + Inversiones temporarias + Cartera + Otras cuentas por cobrar + Bienes realizables + Inversiones permanentes + Bienes de uso + Otros activos:

```sql
with t as (
  pivot (select anio, variable, valor
         from 'datos/macroeconomico/financiero/instituciones_financieras_desarrollo_estados_financieros/situacion_patrimonial.parquet')
  on variable using first(valor)
)
select anio, activo as publicado, disponibilidades + inversiones_temporarias + cartera + otras_cuentas_cobrar + bienes_realizables + inversiones_permanentes + bienes_uso + otros_activos as calculado
from t
order by anio;
```

Serie de «Ingresos financieros» en la tabla «Estado de resultados»:

```sql
select anio, valor, preliminar
from 'datos/macroeconomico/financiero/instituciones_financieras_desarrollo_estados_financieros/estado_resultados.parquet'
where variable = 'ingresos_financieros'
order by all;
```

Comprobar la relación Resultado financiero bruto = Ingresos financieros + Gastos financieros (negativo):

```sql
with t as (
  pivot (select anio, variable, valor
         from 'datos/macroeconomico/financiero/instituciones_financieras_desarrollo_estados_financieros/estado_resultados.parquet')
  on variable using first(valor)
)
select anio, resultado_financiero_bruto as publicado, ingresos_financieros + gastos_financieros as calculado
from t
order by anio;
```

## Contenido de las tablas

### Estado de situación patrimonial

Archivo [`situacion_patrimonial.parquet`](situacion_patrimonial.parquet), con 360 valores de 2014 a 2025. Cada valor se identifica por `anio`, `variable`.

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
| Cartera vencida | `cartera_vencida` | detalle parcial de «Cartera» |  |
| Cartera en ejecución | `cartera_ejecucion` | detalle parcial de «Cartera» |  |
| Productos devengados por cobrar de la cartera | `productos_devengados_cartera` | detalle parcial de «Cartera» |  |
| Previsión para incobrabilidad de cartera (negativo) | `prevision_incobrabilidad` | detalle parcial de «Cartera» |  |
| Otras cuentas por cobrar | `otras_cuentas_cobrar` | partida |  |
| Bienes realizables | `bienes_realizables` | partida |  |
| Inversiones permanentes | `inversiones_permanentes` | partida |  |
| Bienes de uso | `bienes_uso` | partida |  |
| Otros activos | `otros_activos` | partida |  |
| Pasivo | `pasivo` | total o saldo |  |
| Obligaciones con el público | `obligaciones_publico` | partida |  |
| Obligaciones con instituciones fiscales | `obligaciones_instituciones_fiscales` | partida |  |
| Obligaciones con bancos y entidades de financiamiento | `obligaciones_bancos` | partida |  |
| Obligaciones con empresas con participación estatal | `obligaciones_empresas_estatales` | partida |  |
| Otras cuentas por pagar | `otras_cuentas_pagar` | partida |  |
| Previsiones | `previsiones` | partida |  |
| Títulos de deuda en circulación | `titulos_deuda_circulacion` | partida |  |
| Obligaciones subordinadas | `obligaciones_subordinadas` | partida |  |
| Patrimonio | `patrimonio` | total o saldo |  |
| Capital social | `capital_social` | partida |  |
| Aportes no capitalizados | `aportes_no_capitalizados` | partida |  |
| Ajustes al patrimonio | `ajustes_patrimonio` | partida |  |
| Reservas | `reservas` | partida |  |
| Resultados acumulados | `resultados_acumulados` | partida |  |
| Pasivo + patrimonio | `pasivo_patrimonio` | total o saldo |  |

#### Relaciones entre partidas

Cada relación se comprobó con los valores publicados.

- Activo = Disponibilidades + Inversiones temporarias + Cartera + Otras cuentas por cobrar + Bienes realizables + Inversiones permanentes + Bienes de uso + Otros activos. Se cumple en los 12 casos con datos.
  Fórmula: `activo = disponibilidades + inversiones_temporarias + cartera + otras_cuentas_cobrar + bienes_realizables + inversiones_permanentes + bienes_uso + otros_activos`
- Pasivo = Obligaciones con el público + Obligaciones con instituciones fiscales + Obligaciones con bancos y entidades de financiamiento + Obligaciones con empresas con participación estatal + Otras cuentas por pagar + Previsiones + Títulos de deuda en circulación + Obligaciones subordinadas. No se cumple en 3 de 12 casos: 2018: publicado 4.303.495, calculado 4.269.685; 2022: publicado 9.016.444, calculado 9.014.147; 2023: publicado 9.039.528, calculado 8.729.377.
  Fórmula: `pasivo = obligaciones_publico + obligaciones_instituciones_fiscales + obligaciones_bancos + obligaciones_empresas_estatales + otras_cuentas_pagar + previsiones + titulos_deuda_circulacion + obligaciones_subordinadas`
- Patrimonio = Capital social + Aportes no capitalizados + Ajustes al patrimonio + Reservas + Resultados acumulados. Se cumple en los 12 casos con datos.
  Fórmula: `patrimonio = capital_social + aportes_no_capitalizados + ajustes_patrimonio + reservas + resultados_acumulados`
- Pasivo + patrimonio = Pasivo + Patrimonio. Se cumple en los 12 casos con datos.
  Fórmula: `pasivo_patrimonio = pasivo + patrimonio`
- Activo = Pasivo + patrimonio. No se cumple en 2 de 12 casos: 2014: publicado 4.480.431, calculado 4.514.166; 2015: publicado 4.666.463, calculado 4.706.532.
  Fórmula: `activo = pasivo_patrimonio`

#### Detalles parciales

Estos detalles no cubren todo su total: la diferencia es lo que la fuente no detalla.

- «Cartera vigente» es parte de «Cartera».
- «Cartera vencida» es parte de «Cartera».
- «Cartera en ejecución» es parte de «Cartera».
- «Productos devengados por cobrar de la cartera» es parte de «Cartera».
- «Previsión para incobrabilidad de cartera (negativo)» es parte de «Cartera».

### Estado de resultados

Archivo [`estado_resultados.parquet`](estado_resultados.parquet), con 264 valores de 2014 a 2025. Cada valor se identifica por `anio`, `variable`.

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

- Resultado financiero bruto = Ingresos financieros + Gastos financieros (negativo). Se cumple en los 12 casos con datos.
  Fórmula: `resultado_financiero_bruto = ingresos_financieros + gastos_financieros`
- Resultado de operación bruto = Resultado financiero bruto + Otros ingresos operativos + Otros gastos operativos (negativo). Se cumple en los 12 casos con datos.
  Fórmula: `resultado_operacion_bruto = resultado_financiero_bruto + otros_ingresos_operativos + otros_gastos_operativos`
- Resultado de operación después de incobrables = Resultado de operación bruto + Recuperación de activos financieros + Cargos por incobrabilidad y desvalorización de activos financieros (negativo). Se cumple en los 12 casos con datos.
  Fórmula: `resultado_despues_incobrables = resultado_operacion_bruto + recuperacion_activos_financieros + cargos_incobrabilidad`
- Resultado de operación neto = Resultado de operación después de incobrables + Gastos de administración (negativo). Se cumple en los 12 casos con datos.
  Fórmula: `resultado_operacion_neto = resultado_despues_incobrables + gastos_administracion`
- Resultado después de ajuste por diferencia de cambio = Resultado de operación neto + Abonos por diferencia de cambio y mantenimiento de valor + Cargos por diferencia de cambio y mantenimiento de valor. Se cumple en los 12 casos con datos.
  Fórmula: `resultado_despues_diferencia_cambio = resultado_operacion_neto + abonos_diferencia_cambio + cargos_diferencia_cambio`
- Resultado neto antes de ajustes de gestiones anteriores = Resultado después de ajuste por diferencia de cambio + Ingresos (gastos) extraordinarios. No se cumple en 1 de 12 casos: 2018: publicado 144.151, calculado 149.013.
  Fórmula: `resultado_antes_gestiones_anteriores = resultado_despues_diferencia_cambio + extraordinarios`
- Resultado antes de impuestos y ajuste por inflación = Resultado neto antes de ajustes de gestiones anteriores + Ingresos (gastos) de gestiones anteriores. No se cumple en 1 de 12 casos: 2018: publicado 145.403, calculado 146.867.
  Fórmula: `resultado_antes_impuestos_inflacion = resultado_antes_gestiones_anteriores + gestiones_anteriores`
- Resultado antes de impuestos = Resultado antes de impuestos y ajuste por inflación + Ajuste contable por efecto de la inflación. Se cumple en los 12 casos con datos.
  Fórmula: `resultado_antes_impuestos = resultado_antes_impuestos_inflacion + ajuste_inflacion`
- Resultado neto de la gestión = Resultado antes de impuestos + Impuesto sobre las utilidades (negativo). Se cumple en los 12 casos con datos.
  Fórmula: `resultado_neto_gestion = resultado_antes_impuestos + impuesto_utilidades`

#### Signos invertidos

La fuente cambió su convención de signo en algunos años. En esos años el paquete guarda el valor con el signo contrario al publicado, para que toda la serie use la misma convención.

- 2018: «Cargos por diferencia de cambio y mantenimiento de valor», «Cargos por incobrabilidad y desvalorización de activos financieros (negativo)», «Gastos de administración (negativo)», «Gastos financieros (negativo)», «Impuesto sobre las utilidades (negativo)», «Otros gastos operativos (negativo)». En 2018 la fuente publica en positivo las partidas que se restan (-); en los demás años, en negativo. Con el signo invertido, todos los años cumplen las mismas fórmulas.

## De dónde viene

Es el cuadro `c01060405` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01060405.htm). La fuente lo actualizó el 2026-09-30 y se descargó el 2026-11-29.

El cuadro cita:

- Fuente: Asociación de Instituciones Financieras de Desarrollo (FINRURAL).

Las partidas, relaciones y notas están declaradas en `codigo/modelos/c01060405.yaml` y se leen con `codigo/extraccion/modelo.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
