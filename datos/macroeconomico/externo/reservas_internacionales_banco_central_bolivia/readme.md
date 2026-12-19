# Reservas internacionales del banco central de Bolivia

## Qué es

Datos de 1980 a 2025, en millones de dólares. Cuadro contable en tres tablas, con partidas y relaciones comprobadas con los valores publicados.

|  |  |
| --- | --- |
| Periodo | 1980–2025, anual |
| Unidad | En millones de dólares |
| Territorio más detallado | nacional |
| Tema | macroeconómico / externo / balanza cambiaria e indicadores bolsín b.c.b. |

### Tablas

- **Reservas internacionales del BCB (1980–1999)** ([`reservas_1980_1999.parquet`](reservas_1980_1999.parquet), 1980–1999). Activos de reserva brutos del BCB, sus obligaciones de corto plazo y las reservas internacionales netas (RIN = brutas - obligaciones). Las variaciones y los cocientes son indicadores, no partidas.
- **Reservas internacionales del BCB (2000–2019)** ([`reservas_2000_2019.parquet`](reservas_2000_2019.parquet), 2000–2019). Activos de reserva brutos del BCB, sus obligaciones de corto plazo y las reservas internacionales netas (RIN = brutas - obligaciones). Las variaciones y los cocientes son indicadores, no partidas.
- **Reservas internacionales del BCB (2020–)** ([`reservas_2020.parquet`](reservas_2020.parquet), 2020–2025). Activos de reserva brutos del BCB, sus obligaciones de corto plazo y las reservas internacionales netas (RIN = brutas - obligaciones). Las variaciones y los cocientes son indicadores, no partidas.

## Cómo usarlo

- Cuadro contable: sus partidas no forman un árbol de sumas. Hay saldos con signo, resultados en cadena y detalles parciales; use las relaciones declaradas en cada tabla.
- Cada tabla tiene su propio archivo parquet. No combine tablas distintas: usan metodologías o estructuras diferentes.
- Cada fila es un valor identificado por `anio`, `variable` y las demás columnas de `primaryKey`. Fije o agrupe todas esas columnas en cada consulta.
- Para sumar o descomponer, use las relaciones de la tabla (expresiones SQL válidas sobre la tabla pivotada por `variable`, como muestran las consultas de ejemplo).
- Tipo de cada variable: «partida» no se descompone en el cuadro; «total o saldo» se obtiene de otras partidas (el paquete guarda el valor publicado); «detalle parcial» cubre solo parte de su total; «indicador» es un cociente o porcentaje y no se suma.

### Advertencias

- En «Reservas internacionales del BCB (1980–1999)», la relación Reservas brutas = Divisas + Oro + Derechos especiales de giro (DEG) + Bonos + Retención por exportación de gas + Pesos andinos + Convenio de crédito recíproco + Swaps con el Tesoro de EE.UU. + Fondo de Integración y Desarrollo (Bolivia-Argentina) + Ajustes en títulos y valores + Tramo de reservas en el FMI no se cumple en 1994 y de 1996 a 1998. Es una diferencia de la fuente; el paquete conserva los valores publicados.
- En «Reservas internacionales del BCB (2000–2019)», la relación Reservas brutas = Divisas + Tramo de reservas en el FMI + Oro + Derechos especiales de giro (DEG) + Bonos de agencias internacionales + Ajustes en títulos y valores + Swap con el Tesoro de EE.UU. + Retención por exportación de gas + Fondo de Integración y Desarrollo (Bolivia-Argentina) + Pesos andinos no se cumple en 2004. Es una diferencia de la fuente; el paquete conserva los valores publicados.
- En «Reservas internacionales del BCB (2000–2019)», la relación Moneda y depósitos = Billetes y monedas + Depósitos a la vista + Depósitos overnight + Depósitos a plazo no se cumple en 2018. Es una diferencia de la fuente; el paquete conserva los valores publicados.
- En «Reservas internacionales del BCB (2000–2019)», la relación Billetes y monedas = Billetes y monedas en custodia en bancos + Billetes y monedas en bóveda no se cumple en 2018. Es una diferencia de la fuente; el paquete conserva los valores publicados.
- En «Reservas internacionales del BCB (2000–2019)», la relación Obligaciones = Obligaciones con el FMI + Obligaciones con el FLAR + Crédito swap de 100 millones de USD con el Tesoro de EE.UU. + Otras obligaciones de corto plazo + Obligaciones por el convenio de crédito recíproco ALADI no se cumple en 2004. Es una diferencia de la fuente; el paquete conserva los valores publicados.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Reservas brutas» en la tabla «Reservas internacionales del BCB (1980–1999)»:

```sql
select anio, valor, preliminar
from 'datos/macroeconomico/externo/reservas_internacionales_banco_central_bolivia/reservas_1980_1999.parquet'
where variable = 'reservas_brutas'
order by all;
```

Comprobar la relación Reservas brutas = Divisas + Oro + Derechos especiales de giro (DEG) + Bonos + Retención por exportación de gas + Pesos andinos + Convenio de crédito recíproco + Swaps con el Tesoro de EE.UU. + Fondo de Integración y Desarrollo (Bolivia-Argentina) + Ajustes en títulos y valores + Tramo de reservas en el FMI:

```sql
with t as (
  pivot (select anio, variable, valor
         from 'datos/macroeconomico/externo/reservas_internacionales_banco_central_bolivia/reservas_1980_1999.parquet')
  on variable using first(valor)
)
select anio, reservas_brutas as publicado, divisas + oro + deg + bonos + retencion_gas + pesos_andinos + convenio_credito_reciproco + swap_tesoro_eeuu + fondo_integracion_desarrollo + ajustes_titulos_valores + tramo_reservas as calculado
from t
order by anio;
```

Serie de «Reservas brutas» en la tabla «Reservas internacionales del BCB (2000–2019)»:

```sql
select anio, valor, preliminar
from 'datos/macroeconomico/externo/reservas_internacionales_banco_central_bolivia/reservas_2000_2019.parquet'
where variable = 'reservas_brutas'
order by all;
```

Comprobar la relación Reservas brutas = Divisas + Tramo de reservas en el FMI + Oro + Derechos especiales de giro (DEG) + Bonos de agencias internacionales + Ajustes en títulos y valores + Swap con el Tesoro de EE.UU. + Retención por exportación de gas + Fondo de Integración y Desarrollo (Bolivia-Argentina) + Pesos andinos:

```sql
with t as (
  pivot (select anio, variable, valor
         from 'datos/macroeconomico/externo/reservas_internacionales_banco_central_bolivia/reservas_2000_2019.parquet')
  on variable using first(valor)
)
select anio, reservas_brutas as publicado, divisas + tramo_reservas + oro + deg + bonos + ajustes_titulos_valores + swap_tesoro_eeuu + retencion_gas + fondo_integracion_desarrollo + pesos_andinos as calculado
from t
order by anio;
```

Serie de «Reservas brutas» en la tabla «Reservas internacionales del BCB (2020–)»:

```sql
select anio, valor, preliminar
from 'datos/macroeconomico/externo/reservas_internacionales_banco_central_bolivia/reservas_2020.parquet'
where variable = 'reservas_brutas'
order by all;
```

Comprobar la relación Reservas brutas = Divisas + Tramo de reservas en el FMI + Oro + Derechos especiales de giro (DEG) + Bonos de agencias internacionales + Retención por exportación de gas + Ajustes en títulos y valores + Pesos andinos (FAR) + Convenio de crédito recíproco + Fondo de Integración y Desarrollo (Bolivia-Argentina):

```sql
with t as (
  pivot (select anio, variable, valor
         from 'datos/macroeconomico/externo/reservas_internacionales_banco_central_bolivia/reservas_2020.parquet')
  on variable using first(valor)
)
select anio, reservas_brutas as publicado, divisas + tramo_reservas + oro + deg + bonos + retencion_gas + ajustes_titulos_valores + pesos_andinos + convenio_credito_reciproco + fondo_integracion_desarrollo as calculado
from t
order by anio;
```

## Contenido de las tablas

### Reservas internacionales del BCB (1980–1999)

Archivo [`reservas_1980_1999.parquet`](reservas_1980_1999.parquet), con 648 valores de 1980 a 1999. Cada valor se identifica por `anio`, `variable`.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año. |
| `variable` | string | Partida del cuadro. Su nombre y tipo están en la lista de partidas (`x-variables`). |
| `valor` | number | Valor publicado en la unidad del paquete. |
| `preliminar` | boolean | La fuente marca el año como preliminar. |

#### Partidas

| Nombre | Variable | Tipo | Notas |
| --- | --- | --- | --- |
| Reservas brutas | `reservas_brutas` | total o saldo |  |
| Divisas | `divisas` | total o saldo |  |
| Depósitos a la vista | `depositos_vista` | partida |  |
| Depósitos overnight | `depositos_overnight` | partida |  |
| Depósitos a plazo | `depositos_plazo` | partida |  |
| Treasury notes | `treasury_note` | partida |  |
| Treasury bills | `treasury_bill` | partida |  |
| Billetes y monedas | `billetes_monedas` | partida |  |
| Certificados de depósito | `certificados_deposito` | partida |  |
| Títulos de agencias | `agencias` | partida |  |
| Títulos varios | `titulos_varios` | partida |  |
| Oro | `oro` | partida | Excluye monedas y medallas. |
| Derechos especiales de giro (DEG) | `deg` | partida |  |
| Bonos | `bonos` | partida |  |
| Retención por exportación de gas | `retencion_gas` | partida |  |
| Pesos andinos | `pesos_andinos` | partida |  |
| Convenio de crédito recíproco | `convenio_credito_reciproco` | partida |  |
| Swaps con el Tesoro de EE.UU. | `swap_tesoro_eeuu` | partida |  |
| Fondo de Integración y Desarrollo (Bolivia-Argentina) | `fondo_integracion_desarrollo` | partida |  |
| Ajustes en títulos y valores | `ajustes_titulos_valores` | partida |  |
| Tramo de reservas en el FMI | `tramo_reservas` | partida |  |
| Obligaciones | `obligaciones` | total o saldo |  |
| Obligaciones con el FMI | `obligaciones_fmi` | partida |  |
| Otras obligaciones de corto plazo | `obligaciones_otros_corto_plazo` | partida |  |
| Obligaciones con el FLAR | `obligaciones_flar` | partida | En 1993 el Fondo Andino de Reservas (FAR) se convirtió en Fondo Latinoamericano de Reservas (FLAR). |
| Obligaciones por el convenio de crédito recíproco ALADI | `obligaciones_aladi` | partida |  |
| Obligaciones por swaps con el Tesoro de EE.UU. | `obligaciones_swap_tesoro_eeuu` | partida |  |
| Encaje legal en moneda extranjera (efectivo) | `obligaciones_encaje_legal_me` | partida |  |
| Reservas internacionales netas | `rin` | total o saldo |  |
| Variación anual de las RIN | `variacion_anual` | partida | Indicador: no se suma con las demás variables. |
| Variación acumulada de las RIN | `variacion_acumulada` | partida | Indicador: no se suma con las demás variables. |
| RIN en meses de importación | `rin_meses_importacion` | partida | Reservas suficientes para cubrir meses de importación. Indicador: no se suma con las demás variables. |
| RIN como porcentaje de M4' | `rin_m4` | partida | Se cuenta con el agregado monetario M4' a partir de 1990. Indicador: no se suma con las demás variables. |

#### Relaciones entre partidas

Cada relación se comprobó con los valores publicados.

- Reservas brutas = Divisas + Oro + Derechos especiales de giro (DEG) + Bonos + Retención por exportación de gas + Pesos andinos + Convenio de crédito recíproco + Swaps con el Tesoro de EE.UU. + Fondo de Integración y Desarrollo (Bolivia-Argentina) + Ajustes en títulos y valores + Tramo de reservas en el FMI. No se cumple en 4 de 20 casos: 1994: publicado 659, calculado 667,8; 1996: publicado 1.107,1, calculado 1.117,1; 1997: publicado 1.189,6, calculado 1.198,7; 1998: publicado 1.192,8, calculado 1.219,3.
  Fórmula: `reservas_brutas = divisas + oro + deg + bonos + retencion_gas + pesos_andinos + convenio_credito_reciproco + swap_tesoro_eeuu + fondo_integracion_desarrollo + ajustes_titulos_valores + tramo_reservas`
- Divisas = Depósitos a la vista + Depósitos overnight + Depósitos a plazo + Treasury notes + Treasury bills + Billetes y monedas + Certificados de depósito + Títulos de agencias + Títulos varios. Se cumple en los 20 casos con datos.
  Fórmula: `divisas = depositos_vista + depositos_overnight + depositos_plazo + treasury_note + treasury_bill + billetes_monedas + certificados_deposito + agencias + titulos_varios`
- Obligaciones = Obligaciones con el FMI + Otras obligaciones de corto plazo + Obligaciones con el FLAR + Obligaciones por el convenio de crédito recíproco ALADI + Obligaciones por swaps con el Tesoro de EE.UU. + Encaje legal en moneda extranjera (efectivo). Se cumple en los 20 casos con datos.
  Fórmula: `obligaciones = obligaciones_fmi + obligaciones_otros_corto_plazo + obligaciones_flar + obligaciones_aladi + obligaciones_swap_tesoro_eeuu + obligaciones_encaje_legal_me`
- Reservas internacionales netas = Reservas brutas − Obligaciones. Se cumple en los 20 casos con datos.
  Fórmula: `rin = reservas_brutas - obligaciones`

### Reservas internacionales del BCB (2000–2019)

Archivo [`reservas_2000_2019.parquet`](reservas_2000_2019.parquet), con 710 valores de 2000 a 2019. Cada valor se identifica por `anio`, `variable`.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año. |
| `variable` | string | Partida del cuadro. Su nombre y tipo están en la lista de partidas (`x-variables`). |
| `valor` | number | Valor publicado en la unidad del paquete. |
| `preliminar` | boolean | La fuente marca el año como preliminar. |

#### Partidas

| Nombre | Variable | Tipo | Notas |
| --- | --- | --- | --- |
| Reservas brutas | `reservas_brutas` | total o saldo |  |
| Divisas | `divisas` | total o saldo |  |
| Moneda y depósitos | `moneda_depositos` | total o saldo |  |
| Billetes y monedas | `billetes_monedas` | total o saldo |  |
| Billetes y monedas en custodia en bancos | `billetes_custodia_bancos` | partida |  |
| Billetes y monedas en bóveda | `billetes_boveda` | partida |  |
| Depósitos a la vista | `depositos_vista` | partida |  |
| Depósitos overnight | `depositos_overnight` | partida |  |
| Depósitos a plazo | `depositos_plazo` | partida |  |
| Valores | `valores` | total o saldo |  |
| Treasury notes | `treasury_note` | partida |  |
| Treasury bills | `treasury_bill` | partida |  |
| Certificados de depósito | `certificados_deposito` | partida |  |
| Títulos de agencias | `agencias` | partida |  |
| Otros valores | `valores_otros` | partida |  |
| Otros activos en divisas | `divisas_otros_activos` | partida |  |
| Tramo de reservas en el FMI | `tramo_reservas` | partida |  |
| Oro | `oro` | partida | Excluye monedas y medallas. |
| Derechos especiales de giro (DEG) | `deg` | partida |  |
| Bonos de agencias internacionales | `bonos` | partida |  |
| Ajustes en títulos y valores | `ajustes_titulos_valores` | partida |  |
| Swap con el Tesoro de EE.UU. | `swap_tesoro_eeuu` | partida |  |
| Retención por exportación de gas | `retencion_gas` | partida |  |
| Fondo de Integración y Desarrollo (Bolivia-Argentina) | `fondo_integracion_desarrollo` | partida |  |
| Pesos andinos | `pesos_andinos` | partida |  |
| Obligaciones | `obligaciones` | total o saldo |  |
| Obligaciones con el FMI | `obligaciones_fmi` | partida |  |
| Obligaciones con el FLAR | `obligaciones_flar` | partida | En 1993 el Fondo Andino de Reservas (FAR) se convirtió en Fondo Latinoamericano de Reservas (FLAR). |
| Crédito swap de 100 millones de USD con el Tesoro de EE.UU. | `obligaciones_swap_tesoro_eeuu` | partida |  |
| Otras obligaciones de corto plazo | `obligaciones_otros_corto_plazo` | partida |  |
| Obligaciones por el convenio de crédito recíproco ALADI | `obligaciones_aladi` | partida |  |
| Reservas internacionales netas | `rin` | total o saldo |  |
| Variación anual de las RIN | `variacion_anual` | partida | Indicador: no se suma con las demás variables. |
| Variación acumulada de las RIN | `variacion_acumulada` | partida | Indicador: no se suma con las demás variables. |
| RIN en meses de importación | `rin_meses_importacion` | partida | Reservas suficientes para cubrir meses de importación. Indicador: no se suma con las demás variables. |
| RIN como porcentaje de M4' | `rin_m4` | partida | Se cuenta con el agregado monetario M4' a partir de 1990. Indicador: no se suma con las demás variables. |

#### Relaciones entre partidas

Cada relación se comprobó con los valores publicados.

- Reservas brutas = Divisas + Tramo de reservas en el FMI + Oro + Derechos especiales de giro (DEG) + Bonos de agencias internacionales + Ajustes en títulos y valores + Swap con el Tesoro de EE.UU. + Retención por exportación de gas + Fondo de Integración y Desarrollo (Bolivia-Argentina) + Pesos andinos. No se cumple en 1 de 20 casos: 2004: publicado 1.271,7, calculado 42.525,7.
  Fórmula: `reservas_brutas = divisas + tramo_reservas + oro + deg + bonos + ajustes_titulos_valores + swap_tesoro_eeuu + retencion_gas + fondo_integracion_desarrollo + pesos_andinos`
- Divisas = Moneda y depósitos + Valores + Otros activos en divisas. Se cumple en los 20 casos con datos.
  Fórmula: `divisas = moneda_depositos + valores + divisas_otros_activos`
- Moneda y depósitos = Billetes y monedas + Depósitos a la vista + Depósitos overnight + Depósitos a plazo. No se cumple en 1 de 20 casos: 2018: publicado 681,7, calculado 393,5.
  Fórmula: `moneda_depositos = billetes_monedas + depositos_vista + depositos_overnight + depositos_plazo`
- Billetes y monedas = Billetes y monedas en custodia en bancos + Billetes y monedas en bóveda. No se cumple en 1 de 15 casos: 2018: publicado 0, calculado 288,2.
  Fórmula: `billetes_monedas = billetes_custodia_bancos + billetes_boveda`
- Valores = Treasury notes + Treasury bills + Certificados de depósito + Títulos de agencias + Otros valores. Se cumple en los 20 casos con datos.
  Fórmula: `valores = treasury_note + treasury_bill + certificados_deposito + agencias + valores_otros`
- Obligaciones = Obligaciones con el FMI + Obligaciones con el FLAR + Crédito swap de 100 millones de USD con el Tesoro de EE.UU. + Otras obligaciones de corto plazo + Obligaciones por el convenio de crédito recíproco ALADI. No se cumple en 1 de 20 casos: 2004: publicado 148,4, calculado 149,9.
  Fórmula: `obligaciones = obligaciones_fmi + obligaciones_flar + obligaciones_swap_tesoro_eeuu + obligaciones_otros_corto_plazo + obligaciones_aladi`
- Reservas internacionales netas = Reservas brutas − Obligaciones. Se cumple en los 20 casos con datos.
  Fórmula: `rin = reservas_brutas - obligaciones`

#### Ceros que no son datos

En estos años la fuente publica 0 en partidas que no desglosa. El paquete no guarda esos ceros.

- 2000–2004: «Billetes y monedas en custodia en bancos», «Billetes y monedas en bóveda». De 2000 a 2004 la fuente publica «billetes y monedas» con su detalle en 0.

### Reservas internacionales del BCB (2020–)

Archivo [`reservas_2020.parquet`](reservas_2020.parquet), con 216 valores de 2020 a 2025. Cada valor se identifica por `anio`, `variable`.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año. |
| `variable` | string | Partida del cuadro. Su nombre y tipo están en la lista de partidas (`x-variables`). |
| `valor` | number | Valor publicado en la unidad del paquete. |
| `preliminar` | boolean | La fuente marca el año como preliminar. |

#### Partidas

| Nombre | Variable | Tipo | Notas |
| --- | --- | --- | --- |
| Reservas brutas | `reservas_brutas` | total o saldo |  |
| Divisas | `divisas` | total o saldo |  |
| Moneda y depósitos | `moneda_depositos` | total o saldo |  |
| Billetes y monedas | `billetes_monedas` | total o saldo |  |
| Billetes y monedas en custodia en bancos | `billetes_custodia_bancos` | partida |  |
| Billetes y monedas en bóveda | `billetes_boveda` | partida |  |
| Depósitos a la vista | `depositos_vista` | partida |  |
| Depósitos overnight | `depositos_overnight` | partida |  |
| Depósitos a plazo | `depositos_plazo` | partida |  |
| Valores | `valores` | total o saldo |  |
| Treasury notes | `treasury_note` | partida |  |
| Treasury bills | `treasury_bill` | partida |  |
| Certificados de depósito | `certificados_deposito` | partida |  |
| Títulos de agencias | `agencias` | partida |  |
| Otros valores | `valores_otros` | partida |  |
| Otros activos en divisas | `divisas_otros_activos` | partida |  |
| Tramo de reservas en el FMI | `tramo_reservas` | partida |  |
| Oro | `oro` | partida |  |
| Derechos especiales de giro (DEG) | `deg` | partida |  |
| Bonos de agencias internacionales | `bonos` | partida |  |
| Retención por exportación de gas | `retencion_gas` | partida |  |
| Ajustes en títulos y valores | `ajustes_titulos_valores` | partida |  |
| Pesos andinos (FAR) | `pesos_andinos` | partida |  |
| Convenio de crédito recíproco | `convenio_credito_reciproco` | partida |  |
| Fondo de Integración y Desarrollo (Bolivia-Argentina) | `fondo_integracion_desarrollo` | partida |  |
| Obligaciones | `obligaciones` | total o saldo |  |
| Obligaciones con el FMI | `obligaciones_fmi` | partida |  |
| Obligaciones con el FLAR | `obligaciones_flar` | partida | En 1993 el Fondo Andino de Reservas (FAR) se convirtió en Fondo Latinoamericano de Reservas (FLAR). |
| Crédito swap de 100 millones de USD con el Tesoro de EE.UU. | `obligaciones_swap_tesoro_eeuu` | partida |  |
| Otras obligaciones de corto plazo | `obligaciones_otros_corto_plazo` | partida |  |
| Obligaciones por el convenio de crédito recíproco ALADI | `obligaciones_aladi` | partida |  |
| Reservas internacionales netas | `rin` | total o saldo |  |
| Variación anual de las RIN | `variacion_anual` | partida | Indicador: no se suma con las demás variables. |
| Variación acumulada de las RIN | `variacion_acumulada` | partida | Indicador: no se suma con las demás variables. |
| RIN en meses de importación | `rin_meses_importacion` | partida | Reservas suficientes para cubrir meses de importación. Indicador: no se suma con las demás variables. |
| RIN como porcentaje de M4' | `rin_m4` | partida | Se cuenta con el agregado monetario M4' a partir de 1990. Indicador: no se suma con las demás variables. |

#### Relaciones entre partidas

Cada relación se comprobó con los valores publicados.

- Reservas brutas = Divisas + Tramo de reservas en el FMI + Oro + Derechos especiales de giro (DEG) + Bonos de agencias internacionales + Retención por exportación de gas + Ajustes en títulos y valores + Pesos andinos (FAR) + Convenio de crédito recíproco + Fondo de Integración y Desarrollo (Bolivia-Argentina). Se cumple en los 6 casos con datos.
  Fórmula: `reservas_brutas = divisas + tramo_reservas + oro + deg + bonos + retencion_gas + ajustes_titulos_valores + pesos_andinos + convenio_credito_reciproco + fondo_integracion_desarrollo`
- Divisas = Moneda y depósitos + Valores + Otros activos en divisas. Se cumple en los 6 casos con datos.
  Fórmula: `divisas = moneda_depositos + valores + divisas_otros_activos`
- Moneda y depósitos = Billetes y monedas + Depósitos a la vista + Depósitos overnight + Depósitos a plazo. Se cumple en los 6 casos con datos.
  Fórmula: `moneda_depositos = billetes_monedas + depositos_vista + depositos_overnight + depositos_plazo`
- Billetes y monedas = Billetes y monedas en custodia en bancos + Billetes y monedas en bóveda. Se cumple en los 6 casos con datos.
  Fórmula: `billetes_monedas = billetes_custodia_bancos + billetes_boveda`
- Valores = Treasury notes + Treasury bills + Certificados de depósito + Títulos de agencias + Otros valores. Se cumple en los 6 casos con datos.
  Fórmula: `valores = treasury_note + treasury_bill + certificados_deposito + agencias + valores_otros`
- Obligaciones = Obligaciones con el FMI + Obligaciones con el FLAR + Crédito swap de 100 millones de USD con el Tesoro de EE.UU. + Otras obligaciones de corto plazo + Obligaciones por el convenio de crédito recíproco ALADI. Se cumple en los 6 casos con datos.
  Fórmula: `obligaciones = obligaciones_fmi + obligaciones_flar + obligaciones_swap_tesoro_eeuu + obligaciones_otros_corto_plazo + obligaciones_aladi`
- Reservas internacionales netas = Reservas brutas − Obligaciones. Se cumple en los 6 casos con datos.
  Fórmula: `rin = reservas_brutas - obligaciones`

## De dónde viene

Es el cuadro `c01020302` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01020302.htm). La fuente lo actualizó el 2026-09-30 y se descargó el 2026-11-29.

El cuadro cita:

- Fuente: Banco Central de Bolivia (BCB).

Las partidas, relaciones y notas están declaradas en `codigo/modelos/c01020302.yaml` y se leen con `codigo/extraccion/modelo.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
