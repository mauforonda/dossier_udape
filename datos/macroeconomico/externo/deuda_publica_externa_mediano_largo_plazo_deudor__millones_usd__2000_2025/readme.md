# Deuda pública externa de mediano y largo plazo según deudor

## Qué es

Datos de 2000 a 2025, en millones de dólares. Cuadro contable en una tabla, con partidas y relaciones comprobadas con los valores publicados.

|  |  |
| --- | --- |
| Periodo | 2000–2025, anual |
| Unidad | En millones de dólares |
| Territorio más detallado | nacional |
| Tema | macroeconómico / externo / deuda externa |

### Tablas

- **Deuda pública externa de mediano y largo plazo por deudor** ([`deuda.parquet`](deuda.parquet), 2000–2025). Saldo de la deuda pública externa de mediano y largo plazo y sus movimientos en el año, en millones de dólares. La lista de filas cambia de un año a otro. Los intereses y comisiones se pagan pero no cambian el saldo. Por deudor.

## Cómo usarlo

- Cuadro contable: sus partidas no forman un árbol de sumas. Hay saldos con signo, resultados en cadena y detalles parciales; use las relaciones declaradas en cada tabla.
- Cada tabla tiene su propio archivo parquet. No combine tablas distintas: usan metodologías o estructuras diferentes.
- Cada fila es un valor identificado por `anio`, `variable` y las demás columnas de `primaryKey`. Fije o agrupe todas esas columnas en cada consulta.
- Para sumar o descomponer, use las relaciones de la tabla (expresiones SQL válidas sobre la tabla pivotada por `variable`, como muestran las consultas de ejemplo).
- Tipo de cada variable: «partida» no se descompone en el cuadro; «total o saldo» se obtiene de otras partidas (el paquete guarda el valor publicado); «detalle parcial» cubre solo parte de su total; «indicador» es un cociente o porcentaje y no se suma.

### Advertencias

- En «Deuda pública externa de mediano y largo plazo por deudor», la relación Saldo adeudado al final del año = Saldo adeudado al inicio del año + Desembolsos efectivos + Desembolsos por reprogramación − Amortizaciones pagadas − Amortizaciones reprogramadas o condonadas + Variaciones cambiarias no se cumple en 2008, 2009, 2015, 2017 y 2021. Es una diferencia de la fuente; el paquete conserva los valores publicados.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Sector público no financiero» en la tabla «Deuda pública externa de mediano y largo plazo por deudor»:

```sql
select anio, concepto, valor, preliminar
from 'datos/macroeconomico/externo/deuda_publica_externa_mediano_largo_plazo_deudor__millones_usd__2000_2025/deuda.parquet'
where variable = 'sector_publico_no_financiero'
order by all;
```

Comprobar la relación Saldo adeudado al final del año = Saldo adeudado al inicio del año + Desembolsos efectivos + Desembolsos por reprogramación − Amortizaciones pagadas − Amortizaciones reprogramadas o condonadas + Variaciones cambiarias:

```sql
with t as (
  pivot (select anio, variable, concepto, valor
         from 'datos/macroeconomico/externo/deuda_publica_externa_mediano_largo_plazo_deudor__millones_usd__2000_2025/deuda.parquet')
  on concepto using first(valor)
)
select anio, variable, saldo_final as publicado, saldo_inicial + desembolsos_efectivos + desembolsos_reprogramacion - amortizaciones_pagadas - amortizaciones_reprogramadas + variaciones_cambiarias as calculado
from t
order by anio, variable;
```

## Contenido de las tablas

### Deuda pública externa de mediano y largo plazo por deudor

Archivo [`deuda.parquet`](deuda.parquet), con 3600 valores de 2000 a 2025. Los años 2022, 2023, 2024 y 2025 son preliminares. Cada valor se identifica por `anio`, `variable`, `concepto`.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año. |
| `variable` | string | Partida del cuadro. Su nombre y tipo están en la lista de partidas (`x-variables`). |
| `concepto` | string | Desglose por `concepto`, que en la hoja va en las columnas. Sus valores se listan debajo. |
| `valor` | number | Valor publicado en la unidad del paquete. |
| `preliminar` | boolean | La fuente marca el año como preliminar. |

Valores de `concepto`: `amortizaciones_pagadas` (Amortizaciones pagadas), `amortizaciones_reprogramadas` (Amortizaciones reprogramadas o condonadas), `desembolsos_efectivos` (Desembolsos efectivos), `desembolsos_reprogramacion` (Desembolsos por reprogramación), `intereses_comisiones` (Intereses y comisiones pagados), `saldo_final` (Saldo adeudado al final del año), `saldo_inicial` (Saldo adeudado al inicio del año), `variaciones_cambiarias` (Variaciones cambiarias).

Notas de la fuente:

- De acuerdo al Quinto Manual de Balanza de Pagos no incluye: i) Asignaciones DEG otorgadas por el FMI, ii) Asignaciones de Pesos Andinos (FLAR), iii) Depósitos de organismos internacionales que mantienen en el BCB.
- El registro de la deuda pública externa de mediano y largo plazo se realiza en el marco de la implementación del Sexto Manual de Balanza de Pagos (MBP6).
- Con garantía pública.

#### Partidas

| Nombre | Variable | Tipo | Notas |
| --- | --- | --- | --- |
| Sector público no financiero | `sector_publico_no_financiero` | partida |  |
| Gobierno Central | `sector_publico_no_gobierno_central` | partida |  |
| Gobiernos Locales | `sector_publico_no_gobiernos_locales` | partida |  |
| Instituciones Públicas No Financieras | `sector_publico_no_instituciones_publicas_no` | partida |  |
| Empresas Públicas: | `sector_publico_no_empresas_publicas` | partida |  |
| COMIBOL | `sector_publico_no_comibol` | partida |  |
| Elapas | `sector_publico_no_elapas` | partida |  |
| ENDE | `sector_publico_no_ende` | partida |  |
| Entel | `sector_publico_no_entel` | partida |  |
| Samapa | `sector_publico_no_samapa` | partida |  |
| Semapa | `sector_publico_no_semapa` | partida |  |
| YPFB | `sector_publico_no_ypfb` | partida |  |
| Otros | `sector_publico_no_otros` | partida |  |
| Sector público financiero | `sector_publico_financiero` | partida |  |
| Banco Central de Bolivia | `sector_publico_banco_central_bolivia` | partida |  |
| Otros | `sector_publico_otros` | partida |  |
| Sector privado | `sector_privado` | partida |  |
| Total | `total` | partida |  |

#### Relaciones entre partidas

Cada relación se comprobó con los valores publicados.

- Saldo adeudado al final del año = Saldo adeudado al inicio del año + Desembolsos efectivos + Desembolsos por reprogramación − Amortizaciones pagadas − Amortizaciones reprogramadas o condonadas + Variaciones cambiarias. Vale para cada partida, entre sus valores de `concepto`. No se cumple en 35 de 450 casos: 2008 (Sector público no financiero): publicado 2.336,8, calculado 2.334,9; 2008 (Gobierno Central): publicado 1.947, calculado 1.945,1; 2008 (Total): publicado 2.442,8, calculado 2.440,9; 2009 (Banco Central de Bolivia): publicado 317,8, calculado 0; 2009 (Sector público financiero): publicado 391, calculado 73,2; y 30 más.
  Fórmula: `saldo_final = saldo_inicial + desembolsos_efectivos + desembolsos_reprogramacion - amortizaciones_pagadas - amortizaciones_reprogramadas + variaciones_cambiarias`

## De dónde viene

Es el cuadro `c01020402` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01020402.htm). La fuente lo actualizó el 2026-09-30 y se descargó el 2026-11-29.

El cuadro cita:

- Fuente: Banco Central de Bolivia (BCB).

Las partidas, relaciones y notas están declaradas en `codigo/modelos/c01020402.yaml` y se leen con `codigo/extraccion/modelo.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
