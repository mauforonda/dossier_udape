# Balanza cambiaria

## Qué es

Datos de 1985 a 2025, en millones de dólares. Cuadro contable en dos tablas, con partidas y relaciones comprobadas con los valores publicados.

|  |  |
| --- | --- |
| Periodo | 1985–2025, anual |
| Unidad | En millones de dólares |
| Territorio más detallado | nacional |
| Tema | macroeconómico / externo / balanza cambiaria e indicadores bolsín b.c.b. |

### Tablas

- **Balanza cambiaria anual (1985–1995)** ([`anual.parquet`](anual.parquet), 1985–1995). Ingresos y egresos de divisas registrados por el BCB y su flujo neto, en millones de dólares. El detalle de partidas cambia de un periodo a otro; solo están declaradas las relaciones que valen en todas las estructuras.
- **Balanza cambiaria mensual (desde 1996)** ([`mensual.parquet`](mensual.parquet), 1996–2025). Ingresos y egresos de divisas registrados por el BCB y su flujo neto, en millones de dólares. El detalle de partidas cambia de un periodo a otro; solo están declaradas las relaciones que valen en todas las estructuras.

## Cómo usarlo

- Cuadro contable: sus partidas no forman un árbol de sumas. Hay saldos con signo, resultados en cadena y detalles parciales; use las relaciones declaradas en cada tabla.
- Cada tabla tiene su propio archivo parquet. No combine tablas distintas: usan metodologías o estructuras diferentes.
- Cada fila es un valor identificado por `anio`, `variable` y las demás columnas de `primaryKey`. Fije o agrupe todas esas columnas en cada consulta.
- Para sumar o descomponer, use las relaciones de la tabla (expresiones SQL válidas sobre la tabla pivotada por `variable`, como muestran las consultas de ejemplo).
- Tipo de cada variable: «partida» no se descompone en el cuadro; «total o saldo» se obtiene de otras partidas (el paquete guarda el valor publicado); «detalle parcial» cubre solo parte de su total; «indicador» es un cociente o porcentaje y no se suma.

### Advertencias

- En «Balanza cambiaria mensual (desde 1996)», la relación Total del año = Enero + Febrero + Marzo + Abril + Mayo + Junio + Julio + Agosto + Septiembre + Octubre + Noviembre + Diciembre no se cumple en 1999, 2007, 2011 y 2023. Es una diferencia de la fuente; el paquete conserva los valores publicados.
- En «Balanza cambiaria mensual (desde 1996)», la relación Flujo neto de divisas = Ingreso de divisas − Egreso de divisas no se cumple en 1997. Es una diferencia de la fuente; el paquete conserva los valores publicados.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Ingreso de divisas» en la tabla «Balanza cambiaria anual (1985–1995)»:

```sql
select anio, valor, preliminar
from 'datos/macroeconomico/externo/balanza_cambiaria/anual.parquet'
where variable = 'ingreso_divisas'
order by all;
```

Comprobar la relación Flujo neto de divisas = Ingreso de divisas − Egreso de divisas:

```sql
with t as (
  pivot (select anio, variable, valor
         from 'datos/macroeconomico/externo/balanza_cambiaria/anual.parquet')
  on variable using first(valor)
)
select anio, flujo_neto_divisas as publicado, ingreso_divisas - egreso_divisas as calculado
from t
order by anio;
```

Serie de «Ingreso de divisas» en la tabla «Balanza cambiaria mensual (desde 1996)»:

```sql
select anio, periodo, valor, preliminar
from 'datos/macroeconomico/externo/balanza_cambiaria/mensual.parquet'
where variable = 'ingreso_divisas'
order by all;
```

Comprobar la relación Flujo neto de divisas = Ingreso de divisas − Egreso de divisas:

```sql
with t as (
  pivot (select anio, periodo, variable, valor
         from 'datos/macroeconomico/externo/balanza_cambiaria/mensual.parquet')
  on variable using first(valor)
)
select anio, periodo, flujo_neto_divisas as publicado, ingreso_divisas - egreso_divisas as calculado
from t
order by anio, periodo;
```

## Contenido de las tablas

### Balanza cambiaria anual (1985–1995)

Archivo [`anual.parquet`](anual.parquet), con 735 valores de 1985 a 1995. Cada valor se identifica por `anio`, `variable`.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año. |
| `variable` | string | Partida del cuadro. Su nombre y tipo están en la lista de partidas (`x-variables`). |
| `valor` | number | Valor publicado en la unidad del paquete. |
| `preliminar` | boolean | La fuente marca el año como preliminar. |

Notas de la fuente:

- Para el periodo 1985 - 1987 corresponde a retenciones por exportación de gas y pago de obligaciones a la Rep. Argentina.
- Incluye donación de Argentina por compensación en la disminución del precio del gas.
- Mecanismo utilizado por el sector público y privado, incluye negociación con Brasil.
- Mecanismo utilizado por el sector público y privado.
- Mecanismo utilizado tanto por el Sector Público como Privado.
- No incluye operaciones con la República Argentina.
- No incluye operaciones con la Rep. Argentina.
- Incluye remesas.
- Incluye Fondos RAL.
- Incluye el servicio de la deuda a la Rep. Argentina.
- Incluye pago especial por compensación por la disminución del precio del gas a partir de marzo/93.
- Incluye pago especial por compensación de precio del gas a partir de mar/93.
- Incluye transferencias.
- Bonos y Pesos Andinos desde 1989.
- Incluye donación de Argentina de $us54 millones por compensación por la disminución del precio del gas (en cuotas mensuales a partir de mayo/94).
- Incluye donación Argentina $us 54.0 millones por compensación de precio del gas (en cuotas mensuales a partir de may/94).
- A partir de nov/94 se ajustan Inversiones con títulos "T. Notes y T. Bills" del Tesoro americano.
- Incluye entrega directa, bancos-cheques, remesas, encaje legal, captación bancos y prepagos-bancos.
- Incluye redención anticipada y vencimientos de CDDs. en ME, a partir de enero de 1995.
- Incluye redención anticipada y vencimientos de CDDs. en M/E, a partir de enero de 1995.
- Se refiere al monto adjudicado.
- VINTO-COMIBOL desde 1993.
- Incluye redención anticipada y vencimientos de CDDs en M/E, a partir de enero de 1995.
- Incluye compensación por disminución en el precio del gas, pago especial (11 cuotas iguales de $us10 millones a partir de marzo/93).
- Se refiere a valores nominales netos.
- Incluye Donación Argentina $us54 millones, por compensación de la disminución en el precio del gas (en cuotas mensuales a partir de mayo/94).
- A partir de julio/01 incluye Bonos del TGN (BTS).
- Incluye haberes, viáticos, becas, seguros, servicios técnicos, fletes y transportes, gastos portuarios y cuotas a organismos internacionales.

#### Partidas

| Nombre | Variable | Tipo | Notas |
| --- | --- | --- | --- |
| Ingreso de divisas | `ingreso_divisas` | partida |  |
| A exportaciones | `exportaciones` | partida |  |
| Bienes | `bienes` | partida |  |
| .1 Sector Público | `1_sector_publico` | partida |  |
| Enaf-comibol | `exportaciones_enaf_comibol` | partida |  |
| YPFB Libre Disponibilidad | `ypfb_libre_disponibilidad` | partida |  |
| YPFB Otros | `ypfb_otros` | partida |  |
| Bamin | `exportaciones_bamin` | partida |  |
| Otras Empresas | `exportaciones_otras_empresas` | partida |  |
| Sector Privado | `sector_privado` | partida |  |
| Minería Mediana | `mineria_mediana` | partida |  |
| Agropecuarios | `agropecuarios` | partida |  |
| Otros | `sector_privado_otros` | partida |  |
| Convenio Crédito Recíproco | `convenio_credito_reciproco` | partida |  |
| Servicios | `servicios` | partida |  |
| Corrientes | `corrientes` | partida |  |
| .2 Financieros | `2_financieros` | partida |  |
| B donaciones | `b_donaciones` | partida |  |
| C compra ventanilla BCB | `c_compra_ventanilla_bcb` | partida |  |
| D bancos-cheques | `d_bancos_cheques` | partida |  |
| Encaje Legal | `encaje_legal` | partida |  |
| Captación Bancos | `captacion_bancos` | partida |  |
| E desembolso deuda externa | `desembolso_deuda_externa` | partida |  |
| Mediano y Largo Plazo | `desembolso_deuda_mediano_largo_plazo` | partida |  |
| .1 Sect. Púb. no Financiero | `1_sect_pub_no_financiero` | partida |  |
| Sect. Pub. Financiero | `sect_pub_financiero` | partida |  |
| Corto Plazo | `sect_pub_financiero_corto_plazo` | partida |  |
| M.i | `i` | partida |  |
| A.r | `r` | partida |  |
| F otros | `f_otros` | partida |  |
| G agencias | `g_agencias` | partida |  |
| H cedes | `h_cedes` | partida |  |
| I reversion bolsín | `i_reversion_bolsin` | partida |  |
| Egreso de divisas | `egreso_divisas` | partida |  |
| A importación | `importacion` | partida |  |
| I bienes | `i_bienes` | partida |  |
| 1 Sector Público | `sector_publico` | partida |  |
| Enaf-comibol | `sector_publico_enaf_comibol` | partida |  |
| YPFB | `ypfb` | partida |  |
| Bamin | `sector_publico_bamin` | partida |  |
| Otras Empresas | `sector_publico_otras_empresas` | partida |  |
| Sector Privado | `sector_privado_2` | partida |  |
| Bolsín | `bolsin` | partida |  |
| Convenio Cred.Rec. | `convenio_cred_rec` | partida |  |
| Conv.Cred.Rec.-Arg. | `conv_cred_rec_arg` | partida |  |
| I servicios corrientes | `i_servicios_corrientes` | partida |  |
| Varios | `varios` | partida |  |
| Contratistas YPFB | `contratistas_ypfb` | partida |  |
| Otros | `conv_cred_rec_arg_otros` | partida |  |
| B servicio deuda externa | `b_servicio_deuda_externa` | partida |  |
| I Capital | `i_capital` | partida |  |
| Mediano y Largo Plazo | `b_servicio_deuda_mediano_largo_plazo` | partida |  |
| Corto Plazo | `b_servicio_deuda_corto_plazo` | partida |  |
| I Intereses | `i_intereses` | partida |  |
| Mediano y Largo Plazo | `b_servicio_deuda_mediano_largo_plazo_2` | partida |  |
| Corto Plazo | `b_servicio_deuda_corto_plazo_2` | partida |  |
| Otros-Cargos FMI | `otros_cargos_fmi` | partida |  |
| C sector privado | `c_sector_privado` | partida |  |
| D bolsín rezagado | `d_bolsin_rezagado` | partida |  |
| E agencias | `agencias` | partida |  |
| F cedes | `f_cedes` | partida |  |
| G letras de tesorería | `g_letras_tesoreria` | partida |  |
| H otros | `h_otros` | partida |  |
| I Recompra DEG-Bonos-$ Andinos | `i_recompra_deg_bonos_andinos` | partida |  |
| I Otros | `i_otros` | partida |  |
| I fmi | `i_fmi` | partida |  |
| Flujo neto de divisas | `flujo_neto_divisas` | total o saldo |  |

#### Relaciones entre partidas

Cada relación se comprobó con los valores publicados.

- Flujo neto de divisas = Ingreso de divisas − Egreso de divisas. Se cumple en los 11 casos con datos.
  Fórmula: `flujo_neto_divisas = ingreso_divisas - egreso_divisas`

### Balanza cambiaria mensual (desde 1996)

Archivo [`mensual.parquet`](mensual.parquet), con 23595 valores de 1996 a 2025. Cada valor se identifica por `anio`, `variable`, `periodo`.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año. |
| `variable` | string | Partida del cuadro. Su nombre y tipo están en la lista de partidas (`x-variables`). |
| `periodo` | string | Desglose por `periodo`, que en la hoja va en las columnas. Sus valores se listan debajo. |
| `valor` | number | Valor publicado en la unidad del paquete. |
| `preliminar` | boolean | La fuente marca el año como preliminar. |

Valores de `periodo`: `abr` (Abril), `ago` (Agosto), `anual` (Total del año), `dic` (Diciembre), `ene` (Enero), `feb` (Febrero), `jul` (Julio), `jun` (Junio), `mar` (Marzo), `may` (Mayo), `nov` (Noviembre), `oct` (Octubre), `sep` (Septiembre).

Notas de la fuente:

- Para el periodo 1985 - 1987 corresponde a retenciones por exportación de gas y pago de obligaciones a la Rep. Argentina.
- Incluye donación de Argentina por compensación en la disminución del precio del gas.
- Mecanismo utilizado por el sector público y privado, incluye negociación con Brasil.
- Mecanismo utilizado por el sector público y privado.
- Mecanismo utilizado tanto por el Sector Público como Privado.
- No incluye operaciones con la República Argentina.
- No incluye operaciones con la Rep. Argentina.
- Incluye remesas.
- Incluye Fondos RAL.
- Incluye el servicio de la deuda a la Rep. Argentina.
- Incluye pago especial por compensación por la disminución del precio del gas a partir de marzo/93.
- Incluye pago especial por compensación de precio del gas a partir de mar/93.
- Incluye transferencias.
- Bonos y Pesos Andinos desde 1989.
- Incluye donación de Argentina de $us54 millones por compensación por la disminución del precio del gas (en cuotas mensuales a partir de mayo/94).
- Incluye donación Argentina $us 54.0 millones por compensación de precio del gas (en cuotas mensuales a partir de may/94).
- A partir de nov/94 se ajustan Inversiones con títulos "T. Notes y T. Bills" del Tesoro americano.
- Incluye entrega directa, bancos-cheques, remesas, encaje legal, captación bancos y prepagos-bancos.
- Incluye redención anticipada y vencimientos de CDDs. en ME, a partir de enero de 1995.
- Incluye redención anticipada y vencimientos de CDDs. en M/E, a partir de enero de 1995.
- Se refiere al monto adjudicado.
- VINTO-COMIBOL desde 1993.
- Incluye redención anticipada y vencimientos de CDDs en M/E, a partir de enero de 1995.
- Incluye compensación por disminución en el precio del gas, pago especial (11 cuotas iguales de $us10 millones a partir de marzo/93).
- Se refiere a valores nominales netos.
- Incluye Donación Argentina $us54 millones, por compensación de la disminución en el precio del gas (en cuotas mensuales a partir de mayo/94).
- A partir de julio/01 incluye Bonos del TGN (BTS).
- Incluye haberes, viáticos, becas, seguros, servicios técnicos, fletes y transportes, gastos portuarios y cuotas a organismos internacionales.

#### Partidas

| Nombre | Variable | Tipo | Notas |
| --- | --- | --- | --- |
| Ingreso de divisas | `ingreso_divisas` | partida |  |
| A. por exportaciones | `exportaciones` | partida |  |
| . de bienes | `exportaciones_bienes` | partida |  |
| A exportaciones | `exportaciones_2` | partida |  |
| Bienes | `exportaciones_bienes_2` | partida |  |
| .1 Sector Público | `exportaciones_1_sector_publico` | partida |  |
| Enaf-comibol | `enaf_comibol` | partida |  |
| P.F.B. Libre Disponibilidad | `b_libre_disponibilidad` | partida |  |
| P.F.B. Otros | `b_otros` | partida |  |
| Otros Sector Público | `otros_sector_publico` | partida |  |
| Sector Privado | `sector_privado` | partida |  |
| Minería mediana | `mineria_mediana` | partida |  |
| Agropecuarios | `agropecuarios` | partida |  |
| Otros | `sector_privado_otros` | partida |  |
| Convenio Créd. Recíp. | `convenio_cred_recip` | partida |  |
| . de servicios | `convenio_cred_recip_servicios` | partida |  |
| .1 Corrientes | `1_corrientes` | partida |  |
| Servicios | `convenio_cred_recip_servicios_2` | partida |  |
| Corrientes | `corrientes` | partida |  |
| .2 Financieros | `2_financieros` | partida |  |
| B. renta | `renta` | partida |  |
| C donaciones | `c_donaciones` | partida |  |
| B. donaciones | `donaciones` | partida |  |
| D. bancos-cheques | `bancos_cheques` | partida |  |
| Encaje legal | `encaje_legal` | partida |  |
| Captación Bancos | `captacion_bancos` | partida |  |
| E. desembolso deuda externa | `desembolso_deuda_externa` | partida |  |
| . largo plazo | `desembolso_deuda_largo_plazo` | partida |  |
| SPNF | `desembolso_deuda_spnf` | partida |  |
| SPNF. | `desembolso_deuda_spnf_2` | partida |  |
| BCB | `bcb` | partida |  |
| . fmi | `desembolso_deuda_fmi` | partida |  |
| . Corto Plazo | `desembolso_deuda_corto_plazo` | partida |  |
| F. remesas familiares | `remesas_familiares` | partida |  |
| G. certificados de depósito (cd) | `certificados_deposito_cd` | partida |  |
| . fmi-bcb | `fmi_bcb` | partida |  |
| G. cedes | `cedes` | partida |  |
| H. LETRAS DE TESORERÍA (LT's) | `letras_tesoreria_lt_s` | partida |  |
| I. BONOS DE TESORERÍA (LT's) | `bonos_tesoreria_lt_s` | partida |  |
| J. otros | `otros` | partida |  |
| Títulos y valores | `otros_titulos_valores` | partida |  |
| Otros | `otros_2` | partida |  |
| Convenio cred. recip. | `otros_convenio_cred_recip` | partida |  |
| B donaciones | `b_donaciones` | partida |  |
| C encaje legal | `c_encaje_legal` | partida |  |
| D captacion bancos | `d_captacion_bancos` | partida |  |
| E desembolso deuda externa | `desembolso_deuda_externa_2` | partida |  |
| Largo Plazo | `desembolso_deuda_largo_plazo_2` | partida |  |
| .1 Sect.Pub. no Financiero | `1_sect_pub_no_financiero` | partida |  |
| Sect. Pub. Financiero | `sect_pub_financiero` | partida |  |
| Corto Plazo (BCB-Cr.Puente) | `corto_plazo_bcb_cr_puente` | partida |  |
| F títulos y valores | `f_titulos_valores` | partida |  |
| G agencias | `g_agencias` | partida |  |
| H cedes | `h_cedes` | partida |  |
| I letras de tesorería | `i_letras_tesoreria` | partida |  |
| J varios | `j_varios` | partida |  |
| K fmi-saf-esaf | `k_fmi_saf_esaf` | partida |  |
| Egreso de divisas | `egreso_divisas` | partida |  |
| A. por importación | `importacion` | partida |  |
| De bienes | `bienes` | partida |  |
| 1 sector público | `sector_publico` | partida |  |
| Comibol-enaf | `comibol_enaf` | partida |  |
| P.f.b. | `b` | partida |  |
| Otras empresas | `otras_empresas` | partida |  |
| Conv.cred.recip.(1), | `sector_publico_conv_cred_recip_1` | partida |  |
| A importación | `importacion_2` | partida |  |
| I bienes | `i_bienes` | partida |  |
| .1 Sector Público | `importacion_1_sector_publico` | partida |  |
| Bolsín | `bolsin` | partida |  |
| Conv.cred.recip.(1), | `conv_cred_recip_1` | partida |  |
| De servicios corrientes | `servicios_corrientes` | partida |  |
| Haberes | `haberes` | partida |  |
| Servicio Técnico | `servicio_tecnico` | partida |  |
| Fletes y transportes | `fletes_transportes` | partida |  |
| Gastos portuarios | `gastos_portuarios` | partida |  |
| Cuota a Organismos Internacionales | `cuota_organismos_internacionales` | partida |  |
| Otros | `servicios_corrientes_otros` | partida |  |
| B. servicio deuda externa | `servicio_deuda_externa` | partida |  |
| Capital | `capital` | partida |  |
| I servicios corrientes | `i_servicios_corrientes` | partida |  |
| B servicio deuda externa | `b_servicio_deuda_externa` | partida |  |
| I Capital | `i_capital` | partida |  |
| Mediano y Largo Plazo | `b_servicio_deuda_mediano_largo_plazo` | partida |  |
| Corto plazo | `b_servicio_deuda_corto_plazo` | partida |  |
| Fmi | `b_servicio_deuda_fmi` | partida |  |
| Intereses | `intereses` | partida |  |
| Corto Plazo - BCB | `intereses_corto_plazo_bcb` | partida |  |
| I Intereses | `i_intereses` | partida |  |
| Mediano y Largo Plazo | `intereses_mediano_largo_plazo` | partida |  |
| Corto plazo | `intereses_corto_plazo` | partida |  |
| Fmi | `intereses_fmi` | partida |  |
| Corto Plazo - BCB | `intereses_corto_plazo_bcb_2` | partida |  |
| C sector privado-bancos | `c_sector_privado_bancos` | partida |  |
| Retiro encaje legal | `retiro_encaje_legal` | partida |  |
| Operaciones bancarias | `operaciones_bancarias` | partida |  |
| F certificados de depósito | `f_certificados_deposito` | partida |  |
| C operaciones bancarias | `c_operaciones_bancarias` | partida |  |
| D agencias | `d_agencias` | partida |  |
| E títulos y valores | `titulos_valores` | partida |  |
| F cedes | `f_cedes` | partida |  |
| G LETRAS DE TESORERÍA (LT's) | `g_letras_tesoreria_lt_s` | partida |  |
| H Bonos de Tesorería (LT's) | `h_bonos_tesoreria_lt_s` | partida |  |
| H otros | `h_otros` | partida |  |
| Títulos valores | `h_otros_titulos_valores` | partida |  |
| Otros | `h_otros_otros` | partida |  |
| J YPFB Costos Recuperables | `j_ypfb_costos_recuperables` | partida |  |
| Y Retribuciones a Empresas | `retribuciones_empresas` | partida |  |
| F.m.i - s.a.f. | `i_s_f` | partida |  |
| F.m.i -e.s.a.f. | `i_s_f_2` | partida |  |
| G letras de tesorería | `g_letras_tesoreria` | partida |  |
| H VARIOS (Incluye FMI) | `h_varios_incluye_fmi` | partida |  |
| Flujo neto de divisas | `flujo_neto_divisas` | total o saldo |  |

#### Relaciones entre partidas

Cada relación se comprobó con los valores publicados.

- Total del año = Enero + Febrero + Marzo + Abril + Mayo + Junio + Julio + Agosto + Septiembre + Octubre + Noviembre + Diciembre. Vale para cada partida, entre sus valores de `periodo`. No se cumple en 5 de 1777 casos: 1999 (P.F.B. Libre Disponibilidad): publicado 18, calculado 28,5; 2007 (Y Retribuciones a Empresas): publicado 57,3, calculado 0; 2011 (Otros): publicado 245,9, calculado 269; 2011 (Otros): publicado 132,6, calculado 141,4; 2023 (De bienes): publicado 2.848,7, calculado 2.814,6.
  Fórmula: `anual = ene + feb + mar + abr + may + jun + jul + ago + sep + oct + nov + dic`
- Flujo neto de divisas = Ingreso de divisas − Egreso de divisas. No se cumple en 2 de 390 casos: 1997 (Total del año): publicado 85,5, calculado 85,7; 1997 (Diciembre): publicado -34,1, calculado -33,9.
  Fórmula: `flujo_neto_divisas = ingreso_divisas - egreso_divisas`

## De dónde viene

Es el cuadro `c01020301` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01020301.htm). La fuente lo actualizó el 2026-09-30 y se descargó el 2026-11-29.

El cuadro cita:

- Fuente: Banco Central de Bolivia (BCB).
- Fuente: Banco Central de Bolivia (BCB). Continúa……

Las partidas, relaciones y notas están declaradas en `codigo/modelos/c01020301.yaml` y se leen con `codigo/extraccion/modelo.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
