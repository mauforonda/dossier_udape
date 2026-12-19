# Operaciones consolidadas del gobierno general

## Qué es

Datos de 1990 a 2025, en millones de bolivianos. Cuadro contable en una tabla, con partidas y relaciones comprobadas con los valores publicados.

|  |  |
| --- | --- |
| Periodo | 1990–2025, anual |
| Unidad | En millones de bolivianos |
| Territorio más detallado | nacional |
| Tema | macroeconómico / fiscal / operaciones consolidadas s.p.n.f. y gobierno |

### Tablas

- **Operaciones consolidadas del gobierno general** ([`operaciones.parquet`](operaciones.parquet), 1990–2025). Ingresos, egresos, resultado y financiamiento del gobierno general. Las amortizaciones, el pago de mora y el alivio HIPC se publican con signo negativo dentro del crédito externo neto.

### Notas de la fuente

- Nota: A partir de mayo de 2005 se implementó el IDH.

## Cómo usarlo

- Cuadro contable: sus partidas no forman un árbol de sumas. Hay saldos con signo, resultados en cadena y detalles parciales; use las relaciones declaradas en cada tabla.
- Cada tabla tiene su propio archivo parquet. No combine tablas distintas: usan metodologías o estructuras diferentes.
- Cada fila es un valor identificado por `anio`, `variable` y las demás columnas de `primaryKey`. Fije o agrupe todas esas columnas en cada consulta.
- Para sumar o descomponer, use las relaciones de la tabla (expresiones SQL válidas sobre la tabla pivotada por `variable`, como muestran las consultas de ejemplo).
- Tipo de cada variable: «partida» no se descompone en el cuadro; «total o saldo» se obtiene de otras partidas (el paquete guarda el valor publicado); «detalle parcial» cubre solo parte de su total; «indicador» es un cociente o porcentaje y no se suma.

### Advertencias

- En «Operaciones consolidadas del gobierno general», la relación Superávit (déficit) corriente = Ingresos corrientes − Egresos corrientes no se cumple en 1997. Es una diferencia de la fuente; el paquete conserva los valores publicados.
- En «Operaciones consolidadas del gobierno general», la relación Superávit (déficit) global = Superávit (déficit) sin pensiones + Resultado de pensiones no se cumple en 2022. Es una diferencia de la fuente; el paquete conserva los valores publicados.
- En «Operaciones consolidadas del gobierno general», la relación Crédito interno del Banco Central = Crédito del Banco Central: cuasifiscal + Crédito del Banco Central: resto no se cumple en 1997. Es una diferencia de la fuente; el paquete conserva los valores publicados.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Ingresos totales» en la tabla «Operaciones consolidadas del gobierno general»:

```sql
select anio, valor, preliminar
from 'datos/macroeconomico/fiscal/operaciones_consolidadas_gobierno_general/operaciones.parquet'
where variable = 'ingresos_totales'
order by all;
```

Comprobar la relación Ingresos totales = Ingresos corrientes + Ingresos de capital:

```sql
with t as (
  pivot (select anio, variable, valor
         from 'datos/macroeconomico/fiscal/operaciones_consolidadas_gobierno_general/operaciones.parquet')
  on variable using first(valor)
)
select anio, ingresos_totales as publicado, ingresos_corrientes + ingresos_capital as calculado
from t
order by anio;
```

## Contenido de las tablas

### Operaciones consolidadas del gobierno general

Archivo [`operaciones.parquet`](operaciones.parquet), con 2928 valores de 1990 a 2025. Los años 2020, 2021, 2022, 2023, 2024 y 2025 son preliminares. Cada valor se identifica por `anio`, `variable`.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año. |
| `variable` | string | Partida del cuadro. Su nombre y tipo están en la lista de partidas (`x-variables`). |
| `valor` | number | Valor publicado en la unidad del paquete. |
| `preliminar` | boolean | La fuente marca el año como preliminar. |

#### Partidas

| Nombre | Variable | Tipo | Notas |
| --- | --- | --- | --- |
| Ingresos totales | `ingresos_totales` | total o saldo |  |
| Ingresos corrientes | `ingresos_corrientes` | total o saldo |  |
| Ingresos tributarios | `ingresos_tributarios` | total o saldo |  |
| Renta interna | `renta_interna` | total o saldo | La web no muestra esta fila. |
| Renta interna del sector privado | `renta_interna_sector_privado` | partida | La web no muestra esta fila. |
| Renta interna de empresas públicas | `renta_interna_empresas_publicas` | partida | La web no muestra esta fila. |
| Renta aduanera | `renta_aduanera` | total o saldo | La web no muestra esta fila. |
| Renta aduanera del sector privado | `renta_aduanera_sector_privado` | partida | La web no muestra esta fila. |
| Renta aduanera de empresas públicas | `renta_aduanera_empresas_publicas` | partida | La web no muestra esta fila. |
| Regalías mineras | `regalias_mineras` | partida | La web no muestra esta fila. |
| Impuestos sobre hidrocarburos | `impuestos_hidrocarburos` | total o saldo |  |
| IVA e IT sobre hidrocarburos | `hidrocarburos_iva_it` | partida |  |
| Impuesto directo a los hidrocarburos (IDH) | `hidrocarburos_idh` | partida | La web no muestra esta fila. |
| Impuesto especial a los hidrocarburos (IEHD) | `hidrocarburos_iehd` | partida | La web no muestra esta fila. |
| Regalías hidrocarburíferas | `hidrocarburos_regalias` | partida | La web no muestra esta fila. |
| Venta de bienes y servicios | `venta_bienes_servicios` | total o saldo |  |
| Venta en el mercado interno | `venta_mercado_interno` | partida |  |
| Venta en el mercado externo | `venta_mercado_externo` | partida |  |
| Transferencias corrientes recibidas | `ingresos_tc` | total o saldo |  |
| Transferencias corrientes recibidas de empresas | `ingresos_tc_empresas` | partida | La web no muestra esta fila. |
| Transferencias corrientes recibidas del sector privado | `ingresos_tc_sector_privado` | partida | La web no muestra esta fila. |
| Otros ingresos corrientes | `otros_ingresos_corrientes` | total o saldo |  |
| Recuperación de préstamos | `recuperacion_prestamos` | partida | La web no muestra esta fila. |
| Otros ingresos | `otros_ingresos` | partida | La web no muestra esta fila. |
| Ingresos de capital | `ingresos_capital` | total o saldo |  |
| Donaciones | `donaciones` | partida | La web no muestra esta fila. |
| Transferencias de capital recibidas de empresas | `ingresos_capital_transferencias_empresas` | partida | La web no muestra esta fila. |
| Otros ingresos de capital | `otros_ingresos_capital` | partida | La web no muestra esta fila. |
| Egresos totales | `egresos_totales` | total o saldo |  |
| Egresos corrientes | `egresos_corrientes` | total o saldo |  |
| Servicios personales | `servicios_personales` | total o saldo |  |
| Indemnizaciones | `indemnizaciones` | partida | La web no muestra esta fila. |
| Beneméritos | `benemeritos` | partida | La web no muestra esta fila. |
| Resto de remuneraciones | `resto_remuneraciones` | partida | La web no muestra esta fila. |
| Bienes y servicios | `bienes_servicios` | partida |  |
| Intereses de la deuda externa | `intereses_deuda_externa` | partida |  |
| Intereses de la deuda interna | `intereses_deuda_interna` | partida |  |
| Transferencias corrientes otorgadas | `egresos_tc` | total o saldo |  |
| Emisión de certificados fiscales al sector público | `egresos_tc_cert_fiscales_publicos` | partida | La web no muestra esta fila. |
| Emisión de certificados fiscales al sector privado | `egresos_tc_cert_fiscales_privados` | partida | La web no muestra esta fila. |
| Otras transferencias corrientes a empresas | `egresos_tc_otras_empresas` | partida | La web no muestra esta fila. |
| Transferencias corrientes a rentistas | `egresos_tc_rentistas` | partida | La web no muestra esta fila. |
| Otras transferencias corrientes al sector privado | `egresos_tc_otras_sector_privado` | partida | La web no muestra esta fila. |
| Otros egresos corrientes | `otros_egresos_corrientes` | total o saldo |  |
| Otros egresos corrientes a universidades | `otros_egresos_universidades` | partida |  |
| Créditos de ajuste estructural (SAC) | `otros_egresos_sac` | partida |  |
| Concesión de préstamos | `otros_egresos_concesion_prestamos` | partida |  |
| DIFEM | `otros_egresos_difem` | partida |  |
| Otros egresos corrientes no clasificados | `otros_egresos_otros` | partida |  |
| Gastos no identificados | `gastos_no_identificados` | partida |  |
| Egresos de capital | `egresos_capital` | total o saldo |  |
| Formación bruta de capital | `formacion_bruta_capital` | partida | La web no muestra esta fila. |
| Transferencias de capital a empresas | `egresos_capital_transferencias_empresas` | partida | La web no muestra esta fila. |
| Superávit (déficit) sin pensiones | `sup_def_sin_pensiones` | partida |  |
| Resultado de pensiones | `pensiones` | total o saldo | La web no muestra esta fila. |
| Ingresos corrientes de pensiones | `pensiones_ingresos` | total o saldo |  |
| Aportes privados a pensiones | `pensiones_aportes_privados` | partida |  |
| Gastos corrientes de pensiones | `pensiones_gastos` | total o saldo | La web no muestra esta fila. |
| Rentas de pensiones | `pensiones_rentas` | partida | La web no muestra esta fila. |
| Superávit (déficit) corriente | `sup_def_corriente` | total o saldo | La web no muestra esta fila. |
| Superávit (déficit) global | `sup_def_global` | total o saldo |  |
| Financiamiento | `financiamiento` | total o saldo |  |
| Crédito externo neto | `credito_externo_neto` | total o saldo |  |
| Desembolsos | `desembolsos` | partida | La web no muestra esta fila. |
| Desembolsos por línea de financiamiento | `desembolsos_linea_financiamiento` | partida |  |
| Pago especial de Argentina | `pago_especial_argentina` | partida |  |
| Amortizaciones (negativo) | `amortizaciones` | partida | La web no muestra esta fila. |
| Intereses no pagados | `intereses_no_pagados` | partida |  |
| Pago de mora (negativo) | `pago_mora` | partida |  |
| Alivio de deuda externa HIPC | `alivio_hipc` | partida |  |
| Otros (depósitos ENTEL) | `credito_externo_otros_entel` | partida | La web no muestra esta fila. |
| Crédito interno neto | `credito_interno_neto` | total o saldo |  |
| Crédito interno del Banco Central | `credito_interno_bcb` | total o saldo | La web no muestra esta fila. |
| Crédito del Banco Central: cuasifiscal | `credito_interno_bcb_cuasifiscal` | partida | La web no muestra esta fila. |
| Crédito del Banco Central: resto | `credito_interno_bcb_resto` | partida | La web no muestra esta fila. |
| Deuda flotante | `deuda_flotante` | partida | La web no muestra esta fila. |
| Otro crédito interno | `credito_interno_otros` | total o saldo | La web no muestra esta fila. |
| Certificados fiscales | `credito_interno_certificados_fiscales` | partida | La web no muestra esta fila. |
| Depósitos no corrientes | `credito_interno_depositos_no_corrientes` | partida |  |
| Letras | `credito_interno_letras_bonos` | partida | La web no muestra esta fila. |
| Bonos AFP | `credito_interno_bonos_afp` | partida |  |
| Otro crédito interno no clasificado | `credito_interno_otros_otros` | partida | La web no muestra esta fila. |
| Otro tipo de financiamiento | `otro_financiamiento` | total o saldo | Incluye el registro de los abonos y débitos por el Instrumento de Financiamiento Rápido (IFR) del FMI, que según la fuente incumple los artículos 158 y 322 de la Constitución y no fue reconocido como crédito. |
| Otro financiamiento por clasificar | `otro_financiamiento_por_clasificar` | partida |  |

#### Relaciones entre partidas

Cada relación se comprobó con los valores publicados.

- Ingresos totales = Ingresos corrientes + Ingresos de capital. Se cumple en los 36 casos con datos.
  Fórmula: `ingresos_totales = ingresos_corrientes + ingresos_capital`
- Ingresos corrientes = Ingresos tributarios + Impuestos sobre hidrocarburos + Venta de bienes y servicios + Transferencias corrientes recibidas + Otros ingresos corrientes. Se cumple en los 36 casos con datos.
  Fórmula: `ingresos_corrientes = ingresos_tributarios + impuestos_hidrocarburos + venta_bienes_servicios + ingresos_tc + otros_ingresos_corrientes`
- Ingresos tributarios = Renta interna + Renta aduanera + Regalías mineras. Se cumple en los 34 casos con datos.
  Fórmula: `ingresos_tributarios = renta_interna + renta_aduanera + regalias_mineras`
- Renta interna = Renta interna del sector privado + Renta interna de empresas públicas. Se cumple en los 34 casos con datos.
  Fórmula: `renta_interna = renta_interna_sector_privado + renta_interna_empresas_publicas`
- Renta aduanera = Renta aduanera del sector privado + Renta aduanera de empresas públicas. Se cumple en los 34 casos con datos.
  Fórmula: `renta_aduanera = renta_aduanera_sector_privado + renta_aduanera_empresas_publicas`
- Impuestos sobre hidrocarburos = IVA e IT sobre hidrocarburos + Impuesto directo a los hidrocarburos (IDH) + Impuesto especial a los hidrocarburos (IEHD) + Regalías hidrocarburíferas. Se cumple en los 34 casos con datos.
  Fórmula: `impuestos_hidrocarburos = hidrocarburos_iva_it + hidrocarburos_idh + hidrocarburos_iehd + hidrocarburos_regalias`
- Venta de bienes y servicios = Venta en el mercado interno + Venta en el mercado externo. Se cumple en los 36 casos con datos.
  Fórmula: `venta_bienes_servicios = venta_mercado_interno + venta_mercado_externo`
- Transferencias corrientes recibidas = Transferencias corrientes recibidas de empresas + Transferencias corrientes recibidas del sector privado. Se cumple en los 34 casos con datos.
  Fórmula: `ingresos_tc = ingresos_tc_empresas + ingresos_tc_sector_privado`
- Otros ingresos corrientes = Recuperación de préstamos + Otros ingresos. Se cumple en los 34 casos con datos.
  Fórmula: `otros_ingresos_corrientes = recuperacion_prestamos + otros_ingresos`
- Ingresos de capital = Donaciones + Transferencias de capital recibidas de empresas + Otros ingresos de capital. Se cumple en los 34 casos con datos.
  Fórmula: `ingresos_capital = donaciones + ingresos_capital_transferencias_empresas + otros_ingresos_capital`
- Egresos totales = Egresos corrientes + Egresos de capital. Se cumple en los 36 casos con datos.
  Fórmula: `egresos_totales = egresos_corrientes + egresos_capital`
- Egresos corrientes = Servicios personales + Bienes y servicios + Intereses de la deuda externa + Intereses de la deuda interna + Transferencias corrientes otorgadas + Otros egresos corrientes + Gastos no identificados. Se cumple en los 36 casos con datos.
  Fórmula: `egresos_corrientes = servicios_personales + bienes_servicios + intereses_deuda_externa + intereses_deuda_interna + egresos_tc + otros_egresos_corrientes + gastos_no_identificados`
- Servicios personales = Indemnizaciones + Beneméritos + Resto de remuneraciones. Se cumple en los 34 casos con datos.
  Fórmula: `servicios_personales = indemnizaciones + benemeritos + resto_remuneraciones`
- Transferencias corrientes otorgadas = Emisión de certificados fiscales al sector público + Emisión de certificados fiscales al sector privado + Otras transferencias corrientes a empresas + Transferencias corrientes a rentistas + Otras transferencias corrientes al sector privado. Se cumple en los 34 casos con datos.
  Fórmula: `egresos_tc = egresos_tc_cert_fiscales_publicos + egresos_tc_cert_fiscales_privados + egresos_tc_otras_empresas + egresos_tc_rentistas + egresos_tc_otras_sector_privado`
- Otros egresos corrientes = Otros egresos corrientes a universidades + Créditos de ajuste estructural (SAC) + Concesión de préstamos + DIFEM + Otros egresos corrientes no clasificados. Se cumple en los 36 casos con datos.
  Fórmula: `otros_egresos_corrientes = otros_egresos_universidades + otros_egresos_sac + otros_egresos_concesion_prestamos + otros_egresos_difem + otros_egresos_otros`
- Egresos de capital = Formación bruta de capital + Transferencias de capital a empresas. Se cumple en los 34 casos con datos.
  Fórmula: `egresos_capital = formacion_bruta_capital + egresos_capital_transferencias_empresas`
- Superávit (déficit) global = Ingresos totales − Egresos totales. Se cumple en los 36 casos con datos.
  Fórmula: `sup_def_global = ingresos_totales - egresos_totales`
- Resultado de pensiones = Ingresos corrientes de pensiones − Gastos corrientes de pensiones. Se cumple en los 34 casos con datos.
  Fórmula: `pensiones = pensiones_ingresos - pensiones_gastos`
- Ingresos corrientes de pensiones = Aportes privados a pensiones. Se cumple en los 36 casos con datos.
  Fórmula: `pensiones_ingresos = pensiones_aportes_privados`
- Gastos corrientes de pensiones = Rentas de pensiones. Se cumple en los 34 casos con datos.
  Fórmula: `pensiones_gastos = pensiones_rentas`
- Superávit (déficit) corriente = Ingresos corrientes − Egresos corrientes. No se cumple en 1 de 34 casos: 1997: publicado 320,4, calculado 320,1.
  Fórmula: `sup_def_corriente = ingresos_corrientes - egresos_corrientes`
- Superávit (déficit) global = Superávit (déficit) sin pensiones + Resultado de pensiones. No se cumple en 1 de 34 casos: 2022: publicado -17.730,3, calculado -32.925.
  Fórmula: `sup_def_global = sup_def_sin_pensiones + pensiones`
- Financiamiento = − Superávit (déficit) global. Se cumple en los 36 casos con datos.
  Fórmula: `financiamiento = - sup_def_global`
- Financiamiento = Crédito externo neto + Crédito interno neto + Otro tipo de financiamiento. Se cumple en los 36 casos con datos.
  Fórmula: `financiamiento = credito_externo_neto + credito_interno_neto + otro_financiamiento`
- Crédito externo neto = Desembolsos + Desembolsos por línea de financiamiento + Pago especial de Argentina + Amortizaciones (negativo) + Intereses no pagados + Pago de mora (negativo) + Alivio de deuda externa HIPC + Otros (depósitos ENTEL). Se cumple en los 34 casos con datos.
  Fórmula: `credito_externo_neto = desembolsos + desembolsos_linea_financiamiento + pago_especial_argentina + amortizaciones + intereses_no_pagados + pago_mora + alivio_hipc + credito_externo_otros_entel`
- Crédito interno neto = Crédito interno del Banco Central + Deuda flotante + Otro crédito interno. Se cumple en los 34 casos con datos.
  Fórmula: `credito_interno_neto = credito_interno_bcb + deuda_flotante + credito_interno_otros`
- Crédito interno del Banco Central = Crédito del Banco Central: cuasifiscal + Crédito del Banco Central: resto. No se cumple en 1 de 34 casos: 1997: publicado -279,3, calculado -279,9.
  Fórmula: `credito_interno_bcb = credito_interno_bcb_cuasifiscal + credito_interno_bcb_resto`
- Otro crédito interno = Certificados fiscales + Depósitos no corrientes + Letras + Bonos AFP + Otro crédito interno no clasificado. Se cumple en los 34 casos con datos.
  Fórmula: `credito_interno_otros = credito_interno_certificados_fiscales + credito_interno_depositos_no_corrientes + credito_interno_letras_bonos + credito_interno_bonos_afp + credito_interno_otros_otros`
- Otro tipo de financiamiento = Otro financiamiento por clasificar. Se cumple en los 36 casos con datos.
  Fórmula: `otro_financiamiento = otro_financiamiento_por_clasificar`

#### Ceros que no son datos

En estos años la fuente publica 0 en partidas que no desglosa. El paquete no guarda esos ceros.

- Desde 2024: «IVA e IT sobre hidrocarburos», «Impuesto directo a los hidrocarburos (IDH)», «Impuesto especial a los hidrocarburos (IEHD)», «Regalías hidrocarburíferas». Desde 2024 la fuente publica el total de impuestos sobre hidrocarburos con su detalle en 0.
- Desde 2024: «Desembolsos», «Desembolsos por línea de financiamiento», «Pago especial de Argentina», «Amortizaciones (negativo)», «Intereses no pagados», «Pago de mora (negativo)», «Alivio de deuda externa HIPC», «Otros (depósitos ENTEL)». Desde 2024 la fuente publica el crédito externo neto con su detalle en 0.

## De dónde viene

Es el cuadro `c01030102` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01030102.htm). La fuente lo actualizó el 2026-10-23 y se descargó el 2026-11-29.

El cuadro cita:

- Fuente: Ministerio de Economía y Finanzas Públicas (MEFP).

Las partidas, relaciones y notas están declaradas en `codigo/modelos/c01030102.yaml` y se leen con `codigo/extraccion/modelo.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
