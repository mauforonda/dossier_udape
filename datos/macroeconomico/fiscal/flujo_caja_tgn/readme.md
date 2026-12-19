# Flujo de caja del tesoro general de la nación

## Qué es

Datos de 1990 a 2025, en millones de bolivianos. Cuadro contable en una tabla, con partidas y relaciones comprobadas con los valores publicados.

|  |  |
| --- | --- |
| Periodo | 1990–2025, anual |
| Unidad | En millones de bolivianos |
| Territorio más detallado | nacional |
| Tema | macroeconómico / fiscal / ingresos y egresos del tesoro general de la nación |

### Tablas

- **Flujo de caja del TGN por trimestre** ([`flujo_caja.parquet`](flujo_caja.parquet), 1990–2025). Ingresos, egresos, resultado y financiamiento del Tesoro por trimestre y total del año. El plan de cuentas cambia casi cada año (23 estructuras entre 1990 y 2025), así que una partida puede no existir en todos los años. La única relación declarada es la del total anual con los trimestres; las relaciones entre partidas cambian con cada estructura y no están declaradas.

### Notas de la fuente

- Nota: Los egresos no son comparables con las anteriores gestiones por cambios de metodología en la Secretaría Nacional de Hacienda a partir de 1992.

## Cómo usarlo

- Cuadro contable: sus partidas no forman un árbol de sumas. Hay saldos con signo, resultados en cadena y detalles parciales; use las relaciones declaradas en cada tabla.
- Cada tabla tiene su propio archivo parquet. No combine tablas distintas: usan metodologías o estructuras diferentes.
- Cada fila es un valor identificado por `anio`, `variable` y las demás columnas de `primaryKey`. Fije o agrupe todas esas columnas en cada consulta.
- Para sumar o descomponer, use las relaciones de la tabla (expresiones SQL válidas sobre la tabla pivotada por `variable`, como muestran las consultas de ejemplo).
- Tipo de cada variable: «partida» no se descompone en el cuadro; «total o saldo» se obtiene de otras partidas (el paquete guarda el valor publicado); «detalle parcial» cubre solo parte de su total; «indicador» es un cociente o porcentaje y no se suma.

### Advertencias

- En «Flujo de caja del TGN por trimestre», la relación Total del año = Primer trimestre + Segundo trimestre + Tercer trimestre + Cuarto trimestre no se cumple de 1992 a 2002. Es una diferencia de la fuente; el paquete conserva los valores publicados.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Ingresos corrientes» en la tabla «Flujo de caja del TGN por trimestre»:

```sql
select anio, periodo, valor, preliminar
from 'datos/macroeconomico/fiscal/flujo_caja_tgn/flujo_caja.parquet'
where variable = 'ingresos_corrientes'
order by all;
```

Comprobar la relación Total del año = Primer trimestre + Segundo trimestre + Tercer trimestre + Cuarto trimestre:

```sql
with t as (
  pivot (select anio, variable, periodo, valor
         from 'datos/macroeconomico/fiscal/flujo_caja_tgn/flujo_caja.parquet')
  on periodo using first(valor)
)
select anio, variable, anual as publicado, t1 + t2 + t3 + t4 as calculado
from t
order by anio, variable;
```

## Contenido de las tablas

### Flujo de caja del TGN por trimestre

Archivo [`flujo_caja.parquet`](flujo_caja.parquet), con 10242 valores de 1990 a 2025. Los años 2018, 2019, 2020, 2021, 2022, 2023, 2024 y 2025 son preliminares. Cada valor se identifica por `anio`, `variable`, `periodo`.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año. |
| `variable` | string | Partida del cuadro. Su nombre y tipo están en la lista de partidas (`x-variables`). |
| `periodo` | string | Desglose por `periodo`, que en la hoja va en las columnas. Sus valores se listan debajo. |
| `valor` | number | Valor publicado en la unidad del paquete. |
| `preliminar` | boolean | La fuente marca el año como preliminar. |

Valores de `periodo`: `anual` (Total del año), `t1` (Primer trimestre), `t2` (Segundo trimestre), `t3` (Tercer trimestre), `t4` (Cuarto trimestre).

Notas de la fuente:

- Incluye Donaciones.

#### Partidas

| Nombre | Variable | Tipo | Notas |
| --- | --- | --- | --- |
| Ingresos corrientes | `ingresos_corrientes` | partida |  |
| Renta hidrocarburos | `ingresos_corrientes_renta_hidrocarburos` | partida |  |
| Mercado Interno | `ingresos_corrientes_mercado_interno` | partida |  |
| Mercado externo líquido | `mercado_externo_liquido` | partida |  |
| Counter Trade | `counter_trade` | partida |  |
| Renta interna | `ingresos_corrientes_renta_interna` | partida |  |
| Impuestos (Ley 843) | `ingresos_corrientes_impuestos_ley_843` | partida |  |
| Otros | `ingresos_corrientes_otros` | partida |  |
| Renta aduanera | `ingresos_corrientes_renta_aduanera` | partida |  |
| Regalías mineras | `regalias_mineras` | partida |  |
| Públicas | `publicas` | partida |  |
| Privadas | `privadas` | partida |  |
| Renta empresas estatales | `renta_empresas_estatales` | partida |  |
| Entel | `ingresos_corrientes_entel` | partida |  |
| Varios | `ingresos_corrientes_varios` | partida |  |
| Ingresos extraordinarios | `ingresos_extraordinarios` | partida |  |
| Donaciones | `ingresos_extraordinarios_donaciones` | partida |  |
| Traspasos | `ingresos_extraordinarios_traspasos` | partida |  |
| Aporte Local FFAL | `aporte_local_ffal` | partida |  |
| Total ingresos (i+ii) | `total_ingresos_i_ii` | partida |  |
| Egresos corrientes | `egresos_corrientes` | partida |  |
| Servicios Personales | `egresos_corrientes_servicios_personales` | partida |  |
| Servicios No Personales | `egresos_corrientes_servicios_no_personales` | partida |  |
| Materiales y Suministros | `egresos_corrientes_materiales_suministros` | partida |  |
| Activos Reales | `egresos_corrientes_activos_reales` | partida |  |
| Activos Financieros | `egresos_corrientes_activos_financieros` | partida |  |
| Deuda Pública Interna | `deuda_publica_interna` | partida |  |
| Deuda Pública Externa | `egresos_corrientes_deuda_publica_externa` | partida |  |
| Deuda Pública | `deuda_publica` | partida |  |
| Transferencias | `egresos_corrientes_transferencias` | partida |  |
| Otros Gastos | `egresos_corrientes_otros_gastos` | partida |  |
| Traspasos | `egresos_corrientes_traspasos` | partida |  |
| - oblig. pend. por reg. en el d.s. | `oblig_pend_reg_d_s` | partida |  |
| De Cierre de Gestión | `cierre_gestion` | partida |  |
| Egresos extraordinarios | `egresos_extraordinarios` | partida |  |
| Donaciones AID (Deuda Ext.) | `donaciones_aid_deuda_ext` | partida |  |
| Total egresos (iv + v) | `total_egresos_iv_v` | partida |  |
| Sup.(déf.)cte.(i-iv) | `sup_def_cte_i_iv` | partida |  |
| Sup.(déf.)total(iii-vi) | `sup_def_total_iii_vi` | partida |  |
| Ejecución FFAL | `sup_def_total_iii_vi_ejecucion_ffal` | partida |  |
| Total ingresos | `total_ingresos` | partida |  |
| Ingresos corrientes | `ingresos_corrientes_2` | partida |  |
| Renta hidrocarburos | `ingresos_corrientes_renta_hidrocarburos_2` | partida |  |
| Mercado Interno | `ingresos_corrientes_mercado_interno_2` | partida |  |
| Mercado Externo (Gas) | `ingresos_corrientes_mercado_externo_gas` | partida |  |
| Renta interna | `ingresos_corrientes_renta_interna_2` | partida |  |
| Impuestos (Ley 843) | `ingresos_corrientes_impuestos_ley_843_2` | partida |  |
| Otros | `ingresos_corrientes_otros_2` | partida |  |
| Renta aduanera | `ingresos_corrientes_renta_aduanera_2` | partida |  |
| REGALÍAS MINERAS (Privadas) | `ingresos_corrientes_regalias_mineras_privadas` | partida |  |
| Entel | `ingresos_corrientes_entel_2` | partida |  |
| Varios | `ingresos_corrientes_varios_2` | partida |  |
| Ingresos extraordinarios | `ingresos_extraordinarios_2` | partida |  |
| Donaciones (uso de las) | `ingresos_extraordinarios_donaciones_uso` | partida |  |
| Traspasos | `ingresos_extraordinarios_traspasos_2` | partida |  |
| Crédito Taiwán | `credito_taiwan` | partida |  |
| Desembolso de Donaciones | `desembolso_donaciones` | partida |  |
| Total egresos autorizados | `total_egresos_autorizados` | partida |  |
| Total Servicios Personales | `total_egresos_autorizados_total_servicios_personales` | partida |  |
| Servicios Personales | `total_egresos_autorizados_servicios_personales` | partida |  |
| Acreedores | `total_egresos_autorizados_acreedores` | partida |  |
| Servicios No Personales | `total_egresos_autorizados_servicios_no_personales` | partida |  |
| Materiales y Suministros | `total_egresos_autorizados_materiales_suministros` | partida |  |
| Activos Reales | `total_egresos_autorizados_activos_reales` | partida |  |
| Activos Financieros | `total_egresos_autorizados_activos_financieros` | partida |  |
| Deuda Pública Interna Total | `total_egresos_autorizados_deuda_publica_interna_total` | partida |  |
| C.B. Total | `total_egresos_autorizados_total` | partida |  |
| -Amortización Deuda Interna | `total_egresos_autorizados_amortizacion_deuda_interna` | partida |  |
| -Intereses | `total_egresos_autorizados_intereses` | partida |  |
| Corporaciones | `total_egresos_autorizados_corporaciones` | partida |  |
| Contratistas | `total_egresos_autorizados_contratistas` | partida |  |
| Verificadoras | `total_egresos_autorizados_verificadoras` | partida |  |
| Otros | `total_egresos_autorizados_otros` | partida |  |
| Deuda Pública Externa | `total_egresos_autorizados_deuda_publica_externa` | partida |  |
| Transferencias | `total_egresos_autorizados_transferencias` | partida |  |
| Otros Gastos | `total_egresos_autorizados_otros_gastos` | partida |  |
| Inversión | `total_egresos_autorizados_inversion` | partida |  |
| Amortización Deuda Externa | `total_egresos_autorizados_amortizacion_deuda_externa` | partida |  |
| Egresos regularizados | `egresos_regularizados` | partida |  |
| Egresos con Nota | `egresos_nota` | partida |  |
| Ch. Tránsito Otros Meses | `ch_transito_otros_meses` | partida |  |
| Regularizaciones | `regularizaciones` | partida |  |
| Egresos por Regularizar | `egresos_regularizar` | partida |  |
| Sup. (déf.) cte. (ii-iv) | `sup_def_cte_ii_iv` | partida |  |
| Sup. (déf.) total (i-iv) | `sup_def_total_i_iv` | partida |  |
| FLOTANTE (Inicial Bs126.772.571.31) | `flotante_inicial_bs126_772_571_31` | partida |  |
| CAJA (Inicial 37.568.737.88) | `caja_inicial_37_568_737_88` | partida |  |
| Ejecución FFAL | `sup_def_total_i_iv_ejecucion_ffal` | partida |  |
| Créditos puente | `creditos_puente` | partida |  |
| - ingresos corrientes | `ingresos_corrientes_3` | partida |  |
| Renta hidrocarburos | `ingresos_corrientes_renta_hidrocarburos_3` | partida |  |
| Mercado Interno | `ingresos_corrientes_mercado_interno_3` | partida |  |
| Mercado Externo (Gas) | `ingresos_corrientes_mercado_externo_gas_2` | partida |  |
| Renta interna | `ingresos_corrientes_renta_interna_3` | partida |  |
| Impuestos (Ley 843) | `ingresos_corrientes_impuestos_ley_843_3` | partida |  |
| Otros | `ingresos_corrientes_otros_3` | partida |  |
| Renta aduanera | `ingresos_corrientes_renta_aduanera_3` | partida |  |
| REGALÍAS MINERAS (Privadas) | `ingresos_corrientes_regalias_mineras_privadas_2` | partida |  |
| Renta emp. est. | `renta_emp_est` | partida |  |
| Entel | `ingresos_corrientes_entel_3` | partida |  |
| Varios | `ingresos_corrientes_varios_3` | partida |  |
| Abonos directos 1-170 | `abonos_directos_1_170` | partida |  |
| Letras de tesoreria | `ingresos_corrientes_letras_tesoreria` | partida |  |
| - EGRESOS CORRIENTES(Prog.) | `egresos_corrientes_prog` | partida |  |
| Total Servicios Personales | `egresos_corrientes_prog_total_servicios_personales` | partida |  |
| Servicios Personales | `egresos_corrientes_prog_servicios_personales` | partida |  |
| Acreedores | `egresos_corrientes_prog_acreedores` | partida |  |
| Servicios No Personales | `egresos_corrientes_prog_servicios_no_personales` | partida |  |
| Materiales y Suministros | `egresos_corrientes_prog_materiales_suministros` | partida |  |
| Activos Reales | `egresos_corrientes_prog_activos_reales` | partida |  |
| Activos Financieros | `egresos_corrientes_prog_activos_financieros` | partida |  |
| Deuda Pública Interna Total | `egresos_corrientes_prog_deuda_publica_interna_total` | partida |  |
| C.B. Total | `egresos_corrientes_prog_total` | partida |  |
| -Amortización Deuda Interna | `egresos_corrientes_prog_amortizacion_deuda_interna` | partida |  |
| -Intereses | `egresos_corrientes_prog_intereses` | partida |  |
| Corporaciones | `egresos_corrientes_prog_corporaciones` | partida |  |
| Contratistas | `egresos_corrientes_prog_contratistas` | partida |  |
| Verificadoras | `egresos_corrientes_prog_verificadoras` | partida |  |
| Otros | `egresos_corrientes_prog_otros` | partida |  |
| Deuda Pública Externa | `egresos_corrientes_prog_deuda_publica_externa` | partida |  |
| Transferencias | `egresos_corrientes_prog_transferencias` | partida |  |
| Otros Gastos | `egresos_corrientes_prog_otros_gastos` | partida |  |
| - sup.(def.) cte.(i - ii) | `sup_def_cte_i_ii` | partida |  |
| - ingresos extraordinarios | `ingresos_extraordinarios_3` | partida |  |
| Traspasos Cta.Trans. | `ingresos_extraordinarios_traspasos_cta_trans` | partida |  |
| Crédito Argentino | `credito_argentino` | partida |  |
| Trasp. Fondos Custodia | `ingresos_extraordinarios_trasp_fondos_custodia` | partida |  |
| Créditos B.C.B | `ingresos_extraordinarios_creditos_b_c_b` | partida |  |
| Otros | `ingresos_extraordinarios_otros` | partida |  |
| Letras de Tesorería | `ingresos_extraordinarios_letras_tesoreria` | partida |  |
| - egresos extraordinarios | `egresos_extraordinarios_2` | partida |  |
| Préstamos a COMIBOL | `prestamos_comibol` | partida |  |
| Lts. no Incluidas | `lts_no_incluidas` | partida |  |
| Traspasos Cta.Trans. | `egresos_extraordinarios_traspasos_cta_trans` | partida |  |
| Trasp. Fondos Custodia | `egresos_extraordinarios_trasp_fondos_custodia` | partida |  |
| Créditos B.C.B. | `egresos_extraordinarios_creditos_b_c_b` | partida |  |
| Otros | `egresos_extraordinarios_otros` | partida |  |
| Retención de Lts. | `retencion_lts` | partida |  |
| Egresos p/Regularizar | `egresos_p_regularizar` | partida |  |
| - sup. (déf.) extraord. | `sup_def_extraord` | partida |  |
| - sup.(déf.) del periodo | `sup_def_periodo` | partida |  |
| Caja siif | `caja_siif` | partida |  |
| - sup.(déf.)extraord. | `sup_def_extraord_2` | partida |  |
| - sup. (déf.) del periodo | `sup_def_periodo_2` | partida |  |
| CAJA SIIF(Inic.Bs46.700.000) | `caja_siif_inic_bs46_700_000` | partida |  |
| Donaciones (uso de las) | `sup_def_periodo_donaciones_uso` | partida |  |
| Inversión | `sup_def_periodo_inversion` | partida |  |
| Amortización D. Externa | `amortizacion_d_externa` | partida |  |
| Pagos Cta.650 Egresos | `pagos_cta_650_egresos` | partida |  |
| Ejecución FFAL | `sup_def_periodo_ejecucion_ffal` | partida |  |
| FLOT(Inic.Bs185.883.004.18) | `flot_inic_bs185_883_004_18` | partida |  |
| - ingresos totales | `ingresos_totales` | partida |  |
| Ingresos corrientes | `ingresos_totales_ingresos_corrientes` | partida |  |
| Ingresos Tributarios | `ingresos_tributarios` | partida |  |
| Renta Interna | `ingresos_totales_renta_interna` | partida |  |
| IEHD | `iehd` | partida |  |
| Impuesto Directo a los Hidrocarburos | `impuesto_directo_hidrocarburos` | partida |  |
| Itf | `itf` | partida |  |
| Renta Aduanera | `ingresos_totales_renta_aduanera` | partida |  |
| Sector Hidrocarburos | `sector_hidrocarburos` | partida |  |
| Ingresos Sector Hidrocarburos | `ingresos_sector_hidrocarburos` | partida |  |
| Producción | `produccion` | partida |  |
| Comercialización | `comercializacion` | partida |  |
| % Producción YPFB | `produccion_ypfb` | partida |  |
| Patentes Petroleras | `patentes_petroleras` | partida |  |
| Transferencia Hidrocarburos | `transferencia_hidrocarburos` | partida |  |
| Mercado Interno | `ingresos_totales_mercado_interno` | partida |  |
| ICE - Mercado Interno | `ice_mercado_interno` | partida |  |
| Mercado Externo | `mercado_externo` | partida |  |
| Transferencias otras Empresas | `transferencias_otras_empresas` | partida |  |
| Otros | `ingresos_totales_otros` | partida |  |
| Otros Ingresos | `otros_ingresos` | partida |  |
| Otros Ingresos Seguridad Social | `otros_ingresos_seguridad_social` | partida |  |
| Ingresos de capital | `ingresos_capital` | partida |  |
| Venta de Activos | `venta_activos` | partida |  |
| Donaciones | `ingresos_totales_donaciones` | partida |  |
| Gastos totales | `ingresos_totales_gastos_totales` | partida |  |
| - gastos totales | `gastos_totales` | partida |  |
| Gasto corriente | `gasto_corriente` | partida |  |
| Servicios Personales | `gastos_totales_servicios_personales` | partida |  |
| Sueldos | `sueldos` | partida |  |
| Aporte Laboral | `aporte_laboral` | partida |  |
| Acreedores | `gastos_totales_acreedores` | partida |  |
| Reintegros | `reintegros` | partida |  |
| Indemnizaciones | `indemnizaciones` | partida |  |
| Bienes y Servicios | `bienes_servicios` | partida |  |
| Defensa | `defensa` | partida |  |
| Policía | `policia` | partida |  |
| Relaciones Exteriores | `relaciones_exteriores` | partida |  |
| Congreso | `congreso` | partida |  |
| Otras Entidades | `otras_entidades` | partida |  |
| Renta-Aduana | `renta_aduana` | partida |  |
| Emergencia Nacional | `emergencia_nacional` | partida |  |
| Gastos Específicos | `gastos_especificos` | partida |  |
| Servicio Deuda Externa | `servicio_deuda_externa` | partida |  |
| Servicio Deuda Interna | `servicio_deuda_interna` | partida |  |
| Letras A(BCB) | `gastos_totales_letras_bcb` | partida |  |
| Letras B(BCBC) | `gastos_totales_letras_b_bcbc` | partida |  |
| Letras C | `gastos_totales_letras_c` | partida |  |
| Intereses Deuda Externa | `intereses_deuda_externa` | partida |  |
| Intereses Deuda Interna | `intereses_deuda_interna` | partida |  |
| Letras A (BCB) | `gastos_totales_letras_bcb_2` | partida |  |
| Letras B (BCB) | `gastos_totales_letras_b_bcb` | partida |  |
| Letras A(BCB) | `gastos_totales_letras_bcb_3` | partida |  |
| Letras B(BCB) | `gastos_totales_letras_b_bcb_2` | partida |  |
| Letras B(BCBC) | `gastos_totales_letras_b_bcbc_2` | partida |  |
| Letras C | `gastos_totales_letras_c_2` | partida |  |
| Transferencias | `gastos_totales_transferencias` | partida |  |
| Otros | `gastos_totales_otros` | partida |  |
| Gasto de capital | `gastos_totales_gasto_capital` | partida |  |
| Déficit o superávit corriente | `gastos_totales_deficit_superavit_corriente` | partida |  |
| Déficit o superávit global | `gastos_totales_deficit_superavit_global` | partida |  |
| Financiamiento | `gastos_totales_financiamiento` | partida |  |
| Crédito Interno | `gastos_totales_credito_interno` | partida |  |
| Desembolsos (Préstamos) | `gastos_totales_desembolsos_prestamos` | partida |  |
| Recuperación de Préstamos | `gastos_totales_recuperacion_prestamos` | partida |  |
| BCB | `bcb` | partida |  |
| Desembolso Externo | `desembolso_externo` | partida |  |
| Crédito | `credito` | partida |  |
| Liquidez | `liquidez` | partida |  |
| Recompra LT´s | `recompra_lt_s` | partida |  |
| Depósitos | `gastos_totales_depositos` | partida |  |
| Cta. 1-178 | `gastos_totales_cta_1_178` | partida |  |
| Cta. Transitoria | `gastos_totales_cta_transitoria` | partida |  |
| Cta. Bonos | `gastos_totales_cta_bonos` | partida |  |
| Cta. Lt's | `gastos_totales_cta_lt_s` | partida |  |
| Cta. AFP's | `gastos_totales_cta_afp_s` | partida |  |
| Cta. Seguridad Social | `gastos_totales_cta_seguridad_social` | partida |  |
| Cta. Especial Lt's | `cta_especial_lt_s` | partida |  |
| Cta. SAC | `gastos_totales_cta_sac` | partida |  |
| Ctas. Fondos en Custodia | `gastos_totales_ctas_fondos_custodia` | partida |  |
| Cta. DIFEM | `gastos_totales_cta_difem` | partida |  |
| Cta. Servicio Civil | `gastos_totales_cta_servicio_civil` | partida |  |
| Cta. Emergencia Nacional | `gastos_totales_cta_emergencia_nacional` | partida |  |
| Otras Cuentas | `gastos_totales_otras_cuentas` | partida |  |
| Dpf | `gastos_totales_dpf` | partida |  |
| Amortización Deuda Externa | `gastos_totales_amortizacion_deuda_externa` | partida |  |
| Amortización Deuda Interna | `gastos_totales_amortizacion_deuda_interna` | partida |  |
| Letras del Tesoro | `gastos_totales_letras_tesoro` | partida |  |
| Cd's | `cd_s` | partida |  |
| Amortización Liquidez | `amortizacion_liquidez` | partida |  |
| Amortizaciones Deuda | `amortizaciones_deuda` | partida |  |
| Amortización Bonos | `amortizacion_bonos` | partida |  |
| LTS (Privadas) | `lts_privadas` | partida |  |
| Emisión | `gastos_totales_emision` | partida |  |
| Redención | `gastos_totales_redencion` | partida |  |
| Bonos | `gastos_totales_bonos` | partida |  |
| Otros | `gastos_totales_otros_2` | partida |  |
| Transferencias | `gastos_totales_transferencias_2` | partida |  |
| Universidades | `universidades` | partida |  |
| Beneméritos y Notables | `benemeritos_notables` | partida |  |
| Pago de Rentas: | `gastos_totales_pago_rentas` | partida |  |
| Pago de Rentas | `gastos_totales_pago_rentas_2` | partida |  |
| Programa Nal. Subsidio Vivienda | `programa_nal_subsidio_vivienda` | partida |  |
| Provivienda | `provivienda` | partida |  |
| Aporte Patronal | `aporte_patronal` | partida |  |
| Direco (pdic) | `direco_pdic` | partida |  |
| Direco | `direco` | partida |  |
| Organismos Internacionales | `organismos_internacionales` | partida |  |
| Contravalor Corriente | `contravalor_corriente` | partida |  |
| Copart. IVA-IT YPFB/98 | `copart_iva_it_ypfb_98` | partida |  |
| Copart. IEHD | `copart_iehd` | partida |  |
| DIFEM Corriente | `difem_corriente` | partida |  |
| Servicio Civil | `servicio_civil` | partida |  |
| Otros | `gastos_totales_otros_3` | partida |  |
| Otros Gastos | `gastos_totales_otros_gastos` | partida |  |
| Otros | `gastos_totales_otros_4` | partida |  |
| Gasto de capital | `gastos_totales_gasto_capital_2` | partida |  |
| TGN - Fondo Compensación. | `tgn_fondo_compensacion` | partida |  |
| Contravalor | `contravalor` | partida |  |
| Inversión Recursos SAC | `inversion_recursos_sac` | partida |  |
| Inversión TGN-Fondo de compensación | `inversion_tgn_fondo_compensacion` | partida |  |
| DIFEM Inversión Contravalor | `difem_inversion_contravalor` | partida |  |
| Déficit o superávit corriente | `gastos_totales_deficit_superavit_corriente_2` | partida |  |
| Def. o sup. global | `def_sup_global` | partida |  |
| Déficit o superávit global | `gastos_totales_deficit_superavit_global_2` | partida |  |
| Financiamiento | `gastos_totales_financiamiento_2` | partida |  |
| Crédito interno | `gastos_totales_credito_interno_2` | partida |  |
| Desembolso (Préstamos) | `desembolso_prestamos` | partida |  |
| Desembolsos (Préstamos) | `gastos_totales_desembolsos_prestamos_2` | partida |  |
| Recuperación de Préstamos | `gastos_totales_recuperacion_prestamos_2` | partida |  |
| Depósitos/Usos | `depositos_usos` | partida |  |
| Cta. Recursos CUT | `cta_recursos_cut` | partida |  |
| Cta. Rec. Ordinarios TGN | `cta_rec_ordinarios_tgn` | partida |  |
| Cta. Rec. CUT | `cta_rec_cut` | partida |  |
| Depósitos | `gastos_totales_depositos_2` | partida |  |
| Cta. 1-178 | `gastos_totales_cta_1_178_2` | partida |  |
| Cta. Transitoria | `gastos_totales_cta_transitoria_2` | partida |  |
| Cta. Transitoria MN | `cta_transitoria_mn` | partida |  |
| Cta. Transitoria ME | `cta_transitoria_me` | partida |  |
| Cta. TGN Participación 6% YPFB | `cta_tgn_participacion_6_ypfb` | partida |  |
| Cta. YPFB Participación 6% | `cta_ypfb_participacion_6` | partida |  |
| Cta. Aduana Nacional 10% | `cta_aduana_nacional_10` | partida |  |
| Cta. Transferencias SIN | `cta_transferencias_sin` | partida |  |
| Cta. Nacional Conservación Vial | `cta_nacional_conservacion_vial` | partida |  |
| Cta. Provisión (SNII, SNA,AFP´s) | `cta_provision_snii_sna_afp_s` | partida |  |
| Cta. Bonos | `gastos_totales_cta_bonos_2` | partida |  |
| Cta. Lt's | `gastos_totales_cta_lt_s_2` | partida |  |
| Cta. Bonos | `gastos_totales_cta_bonos_3` | partida |  |
| Cta. AFP's | `gastos_totales_cta_afp_s_2` | partida |  |
| Cta Seguridad Social | `gastos_totales_cta_seguridad_social_2` | partida |  |
| Cta. Seguridad Social | `gastos_totales_cta_seguridad_social_3` | partida |  |
| Cta. SAC | `gastos_totales_cta_sac_2` | partida |  |
| Cuentas Fondos en Custodia | `cuentas_fondos_custodia` | partida |  |
| Cuentas TGN Ingresos IDH | `cuentas_tgn_ingresos_idh` | partida |  |
| Cuenta Contravalor | `cuenta_contravalor` | partida |  |
| Cuenta DIFEM | `cuenta_difem` | partida |  |
| Cuenta Servicio Civil | `cuenta_servicio_civil` | partida |  |
| Cuenta Emergencia Nacional | `cuenta_emergencia_nacional` | partida |  |
| Ctas. Fondos en Custodia | `gastos_totales_ctas_fondos_custodia_2` | partida |  |
| Cta. DIFEM | `gastos_totales_cta_difem_2` | partida |  |
| Cta. Servicio Civil | `gastos_totales_cta_servicio_civil_2` | partida |  |
| Cta. Emergencia Nacional | `gastos_totales_cta_emergencia_nacional_2` | partida |  |
| Otras Cuentas | `gastos_totales_otras_cuentas_2` | partida |  |
| Dpf | `gastos_totales_dpf_2` | partida |  |
| Amortización Deuda Interna | `gastos_totales_amortizacion_deuda_interna_2` | partida |  |
| Títulos Valores del TGN | `titulos_valores_tgn` | partida |  |
| Títulos del Tesoro | `titulos_tesoro` | partida |  |
| Letras del Tesoro | `gastos_totales_letras_tesoro_2` | partida |  |
| Emisión | `gastos_totales_emision_2` | partida |  |
| Emisión (AFP´s) | `gastos_totales_emision_afp_s` | partida |  |
| Redención | `gastos_totales_redencion_2` | partida |  |
| Bonos (AFP's) | `bonos_afp_s` | partida |  |
| Bonos | `gastos_totales_bonos_2` | partida |  |
| Emisión | `gastos_totales_emision_3` | partida |  |
| Emisión (AFP´s) | `gastos_totales_emision_afp_s_2` | partida |  |
| Redención | `gastos_totales_redencion_3` | partida |  |
| Crédito Externo | `credito_externo` | partida |  |
| Aporte Accionario | `aporte_accionario` | partida |  |
| Desembolsos | `desembolsos` | partida |  |
| Desembolsos Externos | `desembolsos_externos` | partida |  |
| Amortización Deuda Externa | `gastos_totales_amortizacion_deuda_externa_2` | partida |  |
| Saldo Inicial Rec. Ordinarios TGN | `saldo_inicial_rec_ordinarios_tgn` | partida |  |
| Saldo Final Rec. Ordinarios TGN | `saldo_final_rec_ordinarios_tgn` | partida |  |
| Amortizaciones | `amortizaciones` | partida |  |
| Saldo de la Cta. 1-178 | `saldo_cta_1_178` | partida |  |
| Saldo Inicial | `saldo_inicial` | partida |  |
| Saldo Final | `saldo_final` | partida |  |

#### Relaciones entre partidas

Cada relación se comprobó con los valores publicados.

- Total del año = Primer trimestre + Segundo trimestre + Tercer trimestre + Cuarto trimestre. Vale para cada partida, entre sus valores de `periodo`. No se cumple en 22 de 2048 casos: 1992 (CAJA (Inicial 37.568.737.88)): publicado 0, calculado 314,3; 1992 (FLOTANTE (Inicial Bs126.772.571.31)): publicado 0, calculado 382,9; 1993 (CAJA SIIF(Inic.Bs46.700.000)): publicado 0, calculado 290,6; 1993 (FLOT(Inic.Bs185.883.004.18)): publicado 0, calculado 668; 1994 (Caja siif): publicado 0, calculado 390,5; y 17 más.
  Fórmula: `anual = t1 + t2 + t3 + t4`

## De dónde viene

Es el cuadro `c01030301` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01030301.htm). La fuente lo actualizó el 2026-10-23 y se descargó el 2026-11-29.

El cuadro cita:

- Fuente: Ministerio de Economía y Finanzas Públicas (MEFP).
- Fuente: Ministerio de Economía y Finanzas Públicas (MEFP)
- Fuente: Ministerio de Economía y Finanzas Públicas (MEFP) - Viceministerio del Tesoro y Crédito Público (VTCP).

Las partidas, relaciones y notas están declaradas en `codigo/modelos/c01030301.yaml` y se leen con `codigo/extraccion/modelo.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
