# Balanza de pagos

## Qué es

Datos de 1980 a 2025, en millones de dólares. Cuadro contable en dos tablas, con partidas y relaciones comprobadas con los valores publicados.

|  |  |
| --- | --- |
| Periodo | 1980–2025, anual |
| Unidad | En millones de dólares |
| Territorio más detallado | nacional |
| Tema | macroeconómico / externo / balanza de pagos |

### Tablas

- **Balanza de pagos según el Quinto Manual (1980–2013)** ([`mbp5.parquet`](mbp5.parquet), 1980–2013). Presentación analítica del Quinto Manual de Balanza de Pagos del FMI. Los débitos (importaciones, intereses debidos, amortizaciones) se publican con signo negativo, por lo que todas las identidades son sumas.
- **Balanza de pagos según el Sexto Manual (desde 2014)** ([`mbp6.parquet`](mbp6.parquet), 2014–2025). Presentación del Sexto Manual de Balanza de Pagos del FMI. En bienes y servicios, el crédito son las exportaciones y el débito las importaciones. Créditos y débitos se publican en positivo; en la cuenta financiera el saldo es préstamo neto (+) o endeudamiento neto (-), igual a la adquisición neta de activos menos los pasivos netos incurridos.

## Cómo usarlo

- Cuadro contable: sus partidas no forman un árbol de sumas. Hay saldos con signo, resultados en cadena y detalles parciales; use las relaciones declaradas en cada tabla.
- Cada tabla tiene su propio archivo parquet. No combine tablas distintas: usan metodologías o estructuras diferentes.
- Cada fila es un valor identificado por `anio`, `variable` y las demás columnas de `primaryKey`. Fije o agrupe todas esas columnas en cada consulta.
- Para sumar o descomponer, use las relaciones de la tabla (expresiones SQL válidas sobre la tabla pivotada por `variable`, como muestran las consultas de ejemplo).
- Tipo de cada variable: «partida» no se descompone en el cuadro; «total o saldo» se obtiene de otras partidas (el paquete guarda el valor publicado); «detalle parcial» cubre solo parte de su total; «indicador» es un cociente o porcentaje y no se suma.

### Advertencias

- En «Balanza de pagos según el Sexto Manual (desde 2014)», la relación Saldo neto = Crédito − Débito no se cumple en 2024 y 2025. Es una diferencia de la fuente; el paquete conserva los valores publicados.
- En «Balanza de pagos según el Sexto Manual (desde 2014)», la relación Cuenta corriente = Bienes y servicios + Ingreso primario + Ingreso secundario no se cumple de 2023 a 2025. Es una diferencia de la fuente; el paquete conserva los valores publicados.
- En «Balanza de pagos según el Sexto Manual (desde 2014)», la relación Bienes y servicios = Bienes + Servicios no se cumple de 2023 a 2025. Es una diferencia de la fuente; el paquete conserva los valores publicados.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Cuenta corriente» en la tabla «Balanza de pagos según el Quinto Manual (1980–2013)»:

```sql
select anio, valor, preliminar
from 'datos/macroeconomico/externo/balanza_pagos__millones_usd/mbp5.parquet'
where variable = 'cuenta_corriente'
order by all;
```

Comprobar la relación Cuenta corriente = Balanza comercial de bienes + Servicios factoriales (renta) + Servicios no factoriales + Transferencias unilaterales netas:

```sql
with t as (
  pivot (select anio, variable, valor
         from 'datos/macroeconomico/externo/balanza_pagos__millones_usd/mbp5.parquet')
  on variable using first(valor)
)
select anio, cuenta_corriente as publicado, balanza_comercial + servicios_factoriales + servicios_no_factoriales + transferencias_unilaterales as calculado
from t
order by anio;
```

Serie de «Cuenta corriente» en la tabla «Balanza de pagos según el Sexto Manual (desde 2014)»:

```sql
select anio, asiento, valor, preliminar
from 'datos/macroeconomico/externo/balanza_pagos__millones_usd/mbp6.parquet'
where variable = 'cuenta_corriente'
order by all;
```

Comprobar la relación Cuenta corriente = Bienes y servicios + Ingreso primario + Ingreso secundario:

```sql
with t as (
  pivot (select anio, variable, valor
         from 'datos/macroeconomico/externo/balanza_pagos__millones_usd/mbp6.parquet'
         where asiento = 'neto')
  on variable using first(valor)
)
select anio, cuenta_corriente as publicado, bienes_servicios + ingreso_primario + ingreso_secundario as calculado
from t
order by anio;
```

## Contenido de las tablas

### Balanza de pagos según el Quinto Manual (1980–2013)

Archivo [`mbp5.parquet`](mbp5.parquet), con 1010 valores de 1980 a 2013. Cada valor se identifica por `anio`, `variable`.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año. |
| `variable` | string | Partida del cuadro. Su nombre y tipo están en la lista de partidas (`x-variables`). |
| `valor` | number | Valor publicado en la unidad del paquete. |
| `preliminar` | boolean | La fuente marca el año como preliminar. |

Notas de la fuente:

- Desde 1993, según los lineamientos del Quinto Manual de Balanza de Pagos.

#### Partidas

| Nombre | Variable | Tipo | Notas |
| --- | --- | --- | --- |
| Cuenta corriente | `cuenta_corriente` | total o saldo |  |
| Balanza comercial de bienes | `balanza_comercial` | total o saldo |  |
| Exportaciones de bienes FOB | `exportaciones_fob` | partida | No incluye gastos de realización ni reexportaciones. |
| Importaciones de bienes CIF ajustado (negativo) | `importaciones_cif` | partida | Valor CIF menos las importaciones temporales, considerando la venta de combustible a aerolíneas bolivianas en el exterior y otros. |
| Servicios factoriales (renta) | `servicios_factoriales` | total o saldo |  |
| Intereses netos | `intereses_netos` | total o saldo |  |
| Intereses recibidos | `intereses_recibidos` | partida |  |
| Intereses debidos (negativo) | `intereses_debidos` | partida |  |
| Otra renta de la inversión (neta) | `otra_renta_inversion` | partida |  |
| Renta del trabajo (neta) | `renta_trabajo` | partida |  |
| Servicios no factoriales | `servicios_no_factoriales` | total o saldo |  |
| Exportaciones de servicios | `exportaciones_servicios` | partida |  |
| Importaciones de servicios (negativo) | `importaciones_servicios` | partida |  |
| Transferencias unilaterales netas | `transferencias_unilaterales` | partida |  |
| Cuenta capital y financiera | `cuenta_capital` | total o saldo |  |
| Inversión directa | `inversion_directa` | partida |  |
| Inversión de cartera | `inversion_cartera` | partida |  |
| Endeudamiento público de mediano y largo plazo | `endeudamiento_publico_mlp` | total o saldo |  |
| Desembolsos de deuda pública de mediano y largo plazo | `desembolsos` | partida |  |
| Amortizaciones de deuda pública de mediano y largo plazo (negativo) | `amortizaciones` | partida |  |
| Endeudamiento público de corto plazo (neto) | `endeudamiento_publico_cp` | partida |  |
| Endeudamiento privado neto | `endeudamiento_privado` | partida |  |
| Bancos comerciales (RIN) | `bancos_comerciales_rin` | partida |  |
| Transferencias de capital | `transferencias_capital` | partida |  |
| Errores y omisiones | `errores_omisiones` | partida |  |
| Superávit o déficit de la balanza de pagos | `resultado_global` | total o saldo |  |
| Financiamiento | `financiamiento` | total o saldo |  |
| Financiamiento excepcional | `financiamiento_excepcional` | partida |  |
| Alivio HIPC | `alivio_hipc` | partida |  |
| Cambio de reservas netas del BCB | `cambio_reservas_bcb` | partida |  |

#### Relaciones entre partidas

Cada relación se comprobó con los valores publicados.

- Cuenta corriente = Balanza comercial de bienes + Servicios factoriales (renta) + Servicios no factoriales + Transferencias unilaterales netas. Se cumple en los 34 casos con datos.
  Fórmula: `cuenta_corriente = balanza_comercial + servicios_factoriales + servicios_no_factoriales + transferencias_unilaterales`
- Balanza comercial de bienes = Exportaciones de bienes FOB + Importaciones de bienes CIF ajustado (negativo). Se cumple en los 34 casos con datos.
  Fórmula: `balanza_comercial = exportaciones_fob + importaciones_cif`
- Servicios factoriales (renta) = Intereses netos + Otra renta de la inversión (neta) + Renta del trabajo (neta). Se cumple en los 34 casos con datos.
  Fórmula: `servicios_factoriales = intereses_netos + otra_renta_inversion + renta_trabajo`
- Intereses netos = Intereses recibidos + Intereses debidos (negativo). Se cumple en los 34 casos con datos.
  Fórmula: `intereses_netos = intereses_recibidos + intereses_debidos`
- Servicios no factoriales = Exportaciones de servicios + Importaciones de servicios (negativo). Se cumple en los 34 casos con datos.
  Fórmula: `servicios_no_factoriales = exportaciones_servicios + importaciones_servicios`
- Cuenta capital y financiera = Inversión directa + Inversión de cartera + Endeudamiento público de mediano y largo plazo + Endeudamiento público de corto plazo (neto) + Endeudamiento privado neto + Bancos comerciales (RIN) + Transferencias de capital. Se cumple en los 34 casos con datos.
  Fórmula: `cuenta_capital = inversion_directa + inversion_cartera + endeudamiento_publico_mlp + endeudamiento_publico_cp + endeudamiento_privado + bancos_comerciales_rin + transferencias_capital`
- Endeudamiento público de mediano y largo plazo = Desembolsos de deuda pública de mediano y largo plazo + Amortizaciones de deuda pública de mediano y largo plazo (negativo). Se cumple en los 34 casos con datos.
  Fórmula: `endeudamiento_publico_mlp = desembolsos + amortizaciones`
- Superávit o déficit de la balanza de pagos = Cuenta corriente + Cuenta capital y financiera + Errores y omisiones. Se cumple en los 34 casos con datos.
  Fórmula: `resultado_global = cuenta_corriente + cuenta_capital + errores_omisiones`
- Financiamiento = Financiamiento excepcional + Alivio HIPC + Cambio de reservas netas del BCB. Se cumple en los 34 casos con datos.
  Fórmula: `financiamiento = financiamiento_excepcional + alivio_hipc + cambio_reservas_bcb`
- Financiamiento = − Superávit o déficit de la balanza de pagos. Se cumple en los 34 casos con datos.
  Fórmula: `financiamiento = - resultado_global`

### Balanza de pagos según el Sexto Manual (desde 2014)

Archivo [`mbp6.parquet`](mbp6.parquet), con 540 valores de 2014 a 2025. Los años 2023, 2024 y 2025 son preliminares. Cada valor se identifica por `anio`, `variable`, `asiento`.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año. |
| `variable` | string | Partida del cuadro. Su nombre y tipo están en la lista de partidas (`x-variables`). |
| `asiento` | string | Desglose de la partida por `asiento`. Sus valores se listan debajo. |
| `valor` | number | Valor publicado en la unidad del paquete. |
| `preliminar` | boolean | La fuente marca el año como preliminar. |

Valores de `asiento`: `neto` (Saldo neto), `credito` (Crédito), `debito` (Débito), `activos` (Adquisición neta de activos financieros), `pasivos` (Pasivos netos incurridos).

Notas de la fuente:

- A partir del 2016, el Banco Central de Bolivia adopta los lineamientos del Sexto Manual de Balanza de Pagos y Posición de Inversión Internacional (MBP6) del FMI. La serie remitida por el BCB bajo esta nueva metodología inicia en el año 2014.

#### Partidas

| Nombre | Variable | Tipo | `asiento` | Notas |
| --- | --- | --- | --- | --- |
| Cuenta corriente | `cuenta_corriente` | total o saldo | Saldo neto, Crédito, Débito |  |
| Bienes y servicios | `bienes_servicios` | total o saldo | Saldo neto, Crédito, Débito |  |
| Bienes | `bienes` | partida | Saldo neto, Crédito, Débito |  |
| Servicios | `servicios` | partida | Saldo neto, Crédito, Débito |  |
| Ingreso primario | `ingreso_primario` | partida | Saldo neto, Crédito, Débito |  |
| Ingreso secundario | `ingreso_secundario` | partida | Saldo neto, Crédito, Débito |  |
| Cuenta capital | `cuenta_capital` | partida | Saldo neto, Crédito, Débito |  |
| Capacidad (+) o necesidad (-) de financiamiento | `capacidad_financiamiento` | total o saldo | Saldo neto |  |
| Cuenta financiera (préstamo neto (+) / endeudamiento neto (-)) | `cuenta_financiera` | total o saldo | Saldo neto |  |
| Inversión directa | `inversion_directa` | total o saldo | Saldo neto, Adquisición neta de activos financieros, Pasivos netos incurridos |  |
| Inversión directa en participaciones de capital y reinversión de utilidades | `id_participaciones_capital` | detalle parcial de «Inversión directa» | Adquisición neta de activos financieros, Pasivos netos incurridos |  |
| Inversión directa en instrumentos de deuda | `id_instrumentos_deuda` | partida | Pasivos netos incurridos |  |
| Inversión de cartera | `inversion_cartera` | total o saldo | Saldo neto, Adquisición neta de activos financieros, Pasivos netos incurridos |  |
| Inversión de cartera en participaciones de capital y fondos de inversión | `cartera_participaciones_capital` | partida | Adquisición neta de activos financieros |  |
| Inversión de cartera en títulos de deuda | `cartera_titulos_deuda` | partida | Adquisición neta de activos financieros |  |
| Derivados financieros | `derivados_financieros` | partida | Saldo neto, Adquisición neta de activos financieros, Pasivos netos incurridos |  |
| Otra inversión | `otra_inversion` | partida | Saldo neto, Adquisición neta de activos financieros, Pasivos netos incurridos |  |
| Otra inversión en moneda y depósitos | `oi_moneda_depositos` | detalle parcial de «Otra inversión» | Adquisición neta de activos financieros |  |
| Otra inversión en créditos comerciales | `oi_creditos_comerciales` | detalle parcial de «Otra inversión» | Adquisición neta de activos financieros |  |
| Otra inversión en préstamos | `oi_prestamos` | detalle parcial de «Otra inversión» | Pasivos netos incurridos |  |
| Activos de reserva | `activos_reserva` | partida | Saldo neto | Las transacciones se valoran al precio de mercado de la fecha de operación, por lo que la variación de reservas en la balanza de pagos puede diferir de la diferencia de saldos de fin de periodo, valorados a precios de la fecha de referencia. |
| Errores y omisiones | `errores_omisiones` | total o saldo | Saldo neto |  |

#### Relaciones entre partidas

Cada relación se comprobó con los valores publicados.

- Saldo neto = Crédito − Débito. Vale para cada partida, entre sus valores de `asiento`. No se cumple en 2 de 84 casos: 2024 (Ingreso secundario): publicado 1.110,3, calculado 1.113,9; 2025 (Ingreso secundario): publicado 1.197,9, calculado 1.170,3.
  Fórmula: `neto = credito - debito`
- Saldo neto = Adquisición neta de activos financieros − Pasivos netos incurridos. Vale para cada partida, entre sus valores de `asiento`. Se cumple en los 48 casos con datos.
  Fórmula: `neto = activos - pasivos`
- Cuenta corriente = Bienes y servicios + Ingreso primario + Ingreso secundario. No se cumple en 8 de 36 casos: 2023 (Crédito): publicado 14.683,1, calculado 13.556,8; 2023 (Saldo neto): publicado -32,7, calculado -1.159; 2024 (Crédito): publicado 12.633,4, calculado 11.684,9; 2024 (Débito): publicado 13.335,8, calculado 13.091,3; 2024 (Saldo neto): publicado -702,4, calculado -1.410; y 3 más.
  Fórmula: `cuenta_corriente = bienes_servicios + ingreso_primario + ingreso_secundario`
- Bienes y servicios = Bienes + Servicios. No se cumple en 8 de 36 casos: 2023 (Crédito): publicado 11.916,7, calculado 13.042,9; 2023 (Saldo neto): publicado -1.105,5, calculado 20,8; 2024 (Crédito): publicado 10.081,3, calculado 11.029,8; 2024 (Débito): publicado 11.455,9, calculado 11.700,3; 2024 (Saldo neto): publicado -1.374,6, calculado -670,5; y 3 más.
  Fórmula: `bienes_servicios = bienes + servicios`
- Capacidad (+) o necesidad (-) de financiamiento = Cuenta corriente + Cuenta capital. Se cumple en los 12 casos con datos.
  Fórmula: `capacidad_financiamiento = cuenta_corriente + cuenta_capital`
- Cuenta financiera (préstamo neto (+) / endeudamiento neto (-)) = Inversión directa + Inversión de cartera + Derivados financieros + Otra inversión + Activos de reserva. Se cumple en los 12 casos con datos.
  Fórmula: `cuenta_financiera = inversion_directa + inversion_cartera + derivados_financieros + otra_inversion + activos_reserva`
- Errores y omisiones = Cuenta financiera (préstamo neto (+) / endeudamiento neto (-)) − Capacidad (+) o necesidad (-) de financiamiento. Se cumple en los 12 casos con datos.
  Fórmula: `errores_omisiones = cuenta_financiera - capacidad_financiamiento`
- Inversión directa = Inversión directa en participaciones de capital y reinversión de utilidades + Inversión directa en instrumentos de deuda. Solo para «Pasivos netos incurridos». Se cumple en los 12 casos con datos.
  Fórmula: `inversion_directa = id_participaciones_capital + id_instrumentos_deuda`
- Inversión de cartera = Inversión de cartera en participaciones de capital y fondos de inversión + Inversión de cartera en títulos de deuda. Solo para «Adquisición neta de activos financieros». Se cumple en los 12 casos con datos.
  Fórmula: `inversion_cartera = cartera_participaciones_capital + cartera_titulos_deuda`

#### Detalles parciales

Estos detalles no cubren todo su total: la diferencia es lo que la fuente no detalla.

- «Inversión directa en participaciones de capital y reinversión de utilidades» es parte de «Inversión directa».
- «Otra inversión en moneda y depósitos» es parte de «Otra inversión».
- «Otra inversión en créditos comerciales» es parte de «Otra inversión».
- «Otra inversión en préstamos» es parte de «Otra inversión».

## De dónde viene

Es el cuadro `c01020501` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01020501.htm). La fuente lo actualizó el 2026-09-30 y se descargó el 2026-11-29.

El cuadro cita:

- Fuente: Banco Central de Bolivia (BCB).
- Elaboración: Asesoría de Política Económica - Sector Externo

Las partidas, relaciones y notas están declaradas en `codigo/modelos/c01020501.yaml` y se leen con `codigo/extraccion/modelo.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
