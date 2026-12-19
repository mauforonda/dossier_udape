# Deuda pública externa de mediano y largo plazo según acreedor

## Qué es

Datos de 1996 a 2025, en millones de dólares. Cuadro contable en una tabla, con partidas y relaciones comprobadas con los valores publicados.

|  |  |
| --- | --- |
| Periodo | 1996–2025, anual |
| Unidad | En millones de dólares |
| Territorio más detallado | nacional |
| Tema | macroeconómico / externo / deuda externa |

### Tablas

- **Deuda pública externa de mediano y largo plazo por acreedor** ([`deuda.parquet`](deuda.parquet), 1996–2025). Saldo de la deuda pública externa por acreedor y sus movimientos en el año, en millones de dólares: desembolsos, amortizaciones, intereses y variaciones cambiarias. La lista de acreedores cambia de un año a otro. Desde 2009 los préstamos se agrupan bajo «Préstamos» y aparecen los títulos de deuda.

## Cómo usarlo

- Cuadro contable: sus partidas no forman un árbol de sumas. Hay saldos con signo, resultados en cadena y detalles parciales; use las relaciones declaradas en cada tabla.
- Cada tabla tiene su propio archivo parquet. No combine tablas distintas: usan metodologías o estructuras diferentes.
- Cada fila es un valor identificado por `anio`, `variable` y las demás columnas de `primaryKey`. Fije o agrupe todas esas columnas en cada consulta.
- Para sumar o descomponer, use las relaciones de la tabla (expresiones SQL válidas sobre la tabla pivotada por `variable`, como muestran las consultas de ejemplo).
- Tipo de cada variable: «partida» no se descompone en el cuadro; «total o saldo» se obtiene de otras partidas (el paquete guarda el valor publicado); «detalle parcial» cubre solo parte de su total; «indicador» es un cociente o porcentaje y no se suma.

### Advertencias

- En «Deuda pública externa de mediano y largo plazo por acreedor», la relación Saldo adeudado al final del año = Saldo adeudado al inicio del año + Desembolsos efectivos + Desembolsos por reprogramación − Amortizaciones pagadas − Amortizaciones reprogramadas o condonadas + Variaciones cambiarias no se cumple en 2008, 2009, 2021 y 2024. Es una diferencia de la fuente; el paquete conserva los valores publicados.
- En «Deuda pública externa de mediano y largo plazo por acreedor», la relación Acreedores multilaterales = Banco Interamericano de Desarrollo (BID) + Banco Internacional de Reconstrucción y Fomento (BIRF) + Corporación Andina de Fomento (CAF) + Fondo Internacional de Desarrollo Agrícola (FIDA) + Fondo Nórdico de Desarrollo (FND) + FONPLATA + Asociación Internacional de Fomento (IDA) + Fondo OPEP + BIAPE + Banco Europeo de Inversiones (BEI) + Banco Mundial no se cumple en 2021. Es una diferencia de la fuente; el paquete conserva los valores publicados.
- En «Deuda pública externa de mediano y largo plazo por acreedor», la relación Préstamos = Acreedores multilaterales + Acreedores bilaterales + Acreedores privados no se cumple en 2024. Es una diferencia de la fuente; el paquete conserva los valores publicados.
- En «Deuda pública externa de mediano y largo plazo por acreedor», la relación Deuda pública externa de mediano y largo plazo = Fondo Monetario Internacional (FMI) + Acreedores multilaterales + Acreedores bilaterales + Acreedores privados + Títulos de deuda + Asignaciones del FMI + Moneda y depósitos no se cumple en 2024. Es una diferencia de la fuente; el paquete conserva los valores publicados.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Préstamos» en la tabla «Deuda pública externa de mediano y largo plazo por acreedor»:

```sql
select anio, concepto, valor, preliminar
from 'datos/macroeconomico/externo/deuda_publica_externa_mediano_largo_plazo_acreedor__millones_usd__1996_2025/deuda.parquet'
where variable = 'prestamos'
order by all;
```

Comprobar la relación Acreedores multilaterales = Banco Interamericano de Desarrollo (BID) + Banco Internacional de Reconstrucción y Fomento (BIRF) + Corporación Andina de Fomento (CAF) + Fondo Internacional de Desarrollo Agrícola (FIDA) + Fondo Nórdico de Desarrollo (FND) + FONPLATA + Asociación Internacional de Fomento (IDA) + Fondo OPEP + BIAPE + Banco Europeo de Inversiones (BEI) + Banco Mundial:

```sql
with t as (
  pivot (select anio, concepto, variable, valor
         from 'datos/macroeconomico/externo/deuda_publica_externa_mediano_largo_plazo_acreedor__millones_usd__1996_2025/deuda.parquet')
  on variable using first(valor)
)
select anio, concepto, multilateral as publicado, bid + birf + caf + fida + fnd + fonplata + ida + opep + biape + bei + banco_mundial as calculado
from t
order by anio, concepto;
```

## Contenido de las tablas

### Deuda pública externa de mediano y largo plazo por acreedor

Archivo [`deuda.parquet`](deuda.parquet), con 7310 valores de 1996 a 2025. Los años 2022, 2023, 2024 y 2025 son preliminares. Cada valor se identifica por `anio`, `variable`, `concepto`.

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
- De acuerdo al Quinto Manual de Balanza de Pagos no incluye: i) Asignaciones DEG otorgadas por el FMI, ii) Asignaciones de Sucres o Pesos Andinos (FLAR), iii) Depósitos de organismos internacionales que mantienen en el BCB.
- El registro de la Deuda Pública Externa de Mediano y Largo Plazo se realiza en el marco de la implementación del Sexto Manual de Balanza de Pagos (MBP6)
- Los desembolsos y servicio corresponden al manejo de pasivos por la emisión de bonos soberanos de marzo de 2022.
- La información de amortización para moneda y depósitos no corresponde a pagos en efectivo sino a un ajuste por diferencia de saldo.
- Corresponde a préstamos, emisión de títulos u otros instrumentos de financiamiento, que por su naturaleza fueron aprobados por la Asamblea Legislativa Plurinacional conforme a la Constitución Política del Estado.

#### Partidas

| Nombre | Variable | Tipo | Notas |
| --- | --- | --- | --- |
| Préstamos | `prestamos` | total o saldo |  |
| Fondo Monetario Internacional (FMI) | `fmi` | partida |  |
| Acreedores multilaterales | `multilateral` | total o saldo |  |
| Banco Interamericano de Desarrollo (BID) | `bid` | partida |  |
| Banco Internacional de Reconstrucción y Fomento (BIRF) | `birf` | partida |  |
| Corporación Andina de Fomento (CAF) | `caf` | partida |  |
| Fondo Internacional de Desarrollo Agrícola (FIDA) | `fida` | partida |  |
| Fondo Nórdico de Desarrollo (FND) | `fnd` | partida |  |
| FONPLATA | `fonplata` | partida |  |
| Asociación Internacional de Fomento (IDA) | `ida` | partida |  |
| Fondo OPEP | `opep` | partida |  |
| BIAPE | `biape` | partida |  |
| Banco Europeo de Inversiones (BEI) | `bei` | partida |  |
| Banco Mundial | `banco_mundial` | partida |  |
| Acreedores bilaterales | `bilateral` | total o saldo |  |
| Alemania | `alemania` | partida |  |
| Austria | `austria` | partida |  |
| Bélgica | `belgica` | partida |  |
| Brasil | `brasil` | partida |  |
| Canadá | `canada` | partida |  |
| Dinamarca | `dinamarca` | partida |  |
| España | `espana` | partida |  |
| Estados Unidos | `estados_unidos` | partida |  |
| Francia | `francia` | partida |  |
| Gran Bretaña | `gran_bretana` | partida |  |
| Holanda | `holanda` | partida |  |
| Italia | `italia` | partida |  |
| Japón | `japon` | partida |  |
| Suecia | `suecia` | partida |  |
| Venezuela | `venezuela` | partida |  |
| Argentina | `argentina` | partida |  |
| Corea del Sur | `corea_sur` | partida |  |
| China | `china` | partida |  |
| Taiwán | `taiwan` | partida |  |
| Otros acreedores bilaterales | `bilateral_otros` | partida |  |
| Acreedores privados | `privados` | partida |  |
| Títulos de deuda | `titulos_deuda` | partida |  |
| Asignaciones del FMI | `fmi_asignaciones` | partida |  |
| Moneda y depósitos | `moneda_depositos` | partida |  |
| Deuda pública externa de mediano y largo plazo | `total` | total o saldo |  |

#### Relaciones entre partidas

Cada relación se comprobó con los valores publicados.

- Saldo adeudado al final del año = Saldo adeudado al inicio del año + Desembolsos efectivos + Desembolsos por reprogramación − Amortizaciones pagadas − Amortizaciones reprogramadas o condonadas + Variaciones cambiarias. Vale para cada partida, entre sus valores de `concepto`. No se cumple en 8 de 913 casos: 2008 (Corporación Andina de Fomento (CAF)): publicado 947, calculado 945,1; 2008 (Acreedores multilaterales): publicado 1.819,9, calculado 1.818,1; 2008 (Deuda pública externa de mediano y largo plazo): publicado 2.442,8, calculado 2.440,9; 2009 (Asignaciones del FMI): publicado 256,4, calculado 0; 2009 (Moneda y depósitos): publicado 61,4, calculado 0; y 3 más.
  Fórmula: `saldo_final = saldo_inicial + desembolsos_efectivos + desembolsos_reprogramacion - amortizaciones_pagadas - amortizaciones_reprogramadas + variaciones_cambiarias`
- Acreedores multilaterales = Banco Interamericano de Desarrollo (BID) + Banco Internacional de Reconstrucción y Fomento (BIRF) + Corporación Andina de Fomento (CAF) + Fondo Internacional de Desarrollo Agrícola (FIDA) + Fondo Nórdico de Desarrollo (FND) + FONPLATA + Asociación Internacional de Fomento (IDA) + Fondo OPEP + BIAPE + Banco Europeo de Inversiones (BEI) + Banco Mundial. No se cumple en 1 de 238 casos: 2021 (Variaciones cambiarias): publicado -24,2, calculado -20,4.
  Fórmula: `multilateral = bid + birf + caf + fida + fnd + fonplata + ida + opep + biape + bei + banco_mundial`
- Acreedores bilaterales = Alemania + Austria + Bélgica + Brasil + Canadá + Dinamarca + España + Estados Unidos + Francia + Gran Bretaña + Holanda + Italia + Japón + Suecia + Venezuela + Argentina + Corea del Sur + China + Taiwán + Otros acreedores bilaterales. Se cumple en los 240 casos con datos.
  Fórmula: `bilateral = alemania + austria + belgica + brasil + canada + dinamarca + espana + estados_unidos + francia + gran_bretana + holanda + italia + japon + suecia + venezuela + argentina + corea_sur + china + taiwan + bilateral_otros`
- Préstamos = Acreedores multilaterales + Acreedores bilaterales + Acreedores privados. No se cumple en 1 de 136 casos: 2024 (Desembolsos efectivos): publicado 673,9, calculado 734,4.
  Fórmula: `prestamos = multilateral + bilateral + privados`
- Deuda pública externa de mediano y largo plazo = Fondo Monetario Internacional (FMI) + Acreedores multilaterales + Acreedores bilaterales + Acreedores privados + Títulos de deuda + Asignaciones del FMI + Moneda y depósitos. No se cumple en 1 de 240 casos: 2024 (Desembolsos efectivos): publicado 673,9, calculado 734,4.
  Fórmula: `total = fmi + multilateral + bilateral + privados + titulos_deuda + fmi_asignaciones + moneda_depositos`

## De dónde viene

Es el cuadro `c01020401` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01020401.htm). La fuente lo actualizó el 2026-09-30 y se descargó el 2026-11-29.

El cuadro cita:

- Fuente: Banco Central de Bolivia (BCB).

Las partidas, relaciones y notas están declaradas en `codigo/modelos/c01020401.yaml` y se leen con `codigo/extraccion/modelo.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
