# Deuda pública externa de mediano y largo plazo según acreedor

## Qué es

Datos de 2021 a 2025, en millones de dólares. Cuadro contable en una tabla, con partidas y relaciones comprobadas con los valores publicados.

|  |  |
| --- | --- |
| Periodo | 2021–2025, anual |
| Unidad | En millones de dólares |
| Territorio más detallado | nacional |
| Tema | macroeconómico / externo / deuda externa |

### Tablas

- **Deuda pública externa de mediano y largo plazo por acreedor (versión desde 2021)** ([`deuda.parquet`](deuda.parquet), 2021–2025). Saldo de la deuda pública externa de mediano y largo plazo y sus movimientos en el año, en millones de dólares. La lista de filas cambia de un año a otro. Los intereses y comisiones se pagan pero no cambian el saldo. Por acreedor.

## Cómo usarlo

- Cuadro contable: sus partidas no forman un árbol de sumas. Hay saldos con signo, resultados en cadena y detalles parciales; use las relaciones declaradas en cada tabla.
- Cada tabla tiene su propio archivo parquet. No combine tablas distintas: usan metodologías o estructuras diferentes.
- Cada fila es un valor identificado por `anio`, `variable` y las demás columnas de `primaryKey`. Fije o agrupe todas esas columnas en cada consulta.
- Para sumar o descomponer, use las relaciones de la tabla (expresiones SQL válidas sobre la tabla pivotada por `variable`, como muestran las consultas de ejemplo).
- Tipo de cada variable: «partida» no se descompone en el cuadro; «total o saldo» se obtiene de otras partidas (el paquete guarda el valor publicado); «detalle parcial» cubre solo parte de su total; «indicador» es un cociente o porcentaje y no se suma.

### Advertencias

- En «Deuda pública externa de mediano y largo plazo por acreedor (versión desde 2021)», la relación Saldo adeudado al final del año = Saldo adeudado al inicio del año + Desembolsos − Amortizaciones + Variaciones cambiarias no se cumple en 2021, 2023 y 2024. Es una diferencia de la fuente; el paquete conserva los valores publicados.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Préstamos» en la tabla «Deuda pública externa de mediano y largo plazo por acreedor (versión desde 2021)»:

```sql
select anio, concepto, valor, preliminar
from 'datos/macroeconomico/externo/deuda_publica_externa_mediano_largo_plazo_acreedor__millones_usd__2021_2025/deuda.parquet'
where variable = 'prestamos'
order by all;
```

Comprobar la relación Saldo adeudado al final del año = Saldo adeudado al inicio del año + Desembolsos − Amortizaciones + Variaciones cambiarias:

```sql
with t as (
  pivot (select anio, variable, concepto, valor
         from 'datos/macroeconomico/externo/deuda_publica_externa_mediano_largo_plazo_acreedor__millones_usd__2021_2025/deuda.parquet')
  on concepto using first(valor)
)
select anio, variable, saldo_final as publicado, saldo_inicial + desembolsos - amortizaciones + variaciones_cambiarias as calculado
from t
order by anio, variable;
```

## Contenido de las tablas

### Deuda pública externa de mediano y largo plazo por acreedor (versión desde 2021)

Archivo [`deuda.parquet`](deuda.parquet), con 690 valores de 2021 a 2025. Los años 2021, 2022, 2023, 2024 y 2025 son preliminares. Cada valor se identifica por `anio`, `variable`, `concepto`.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año. |
| `variable` | string | Partida del cuadro. Su nombre y tipo están en la lista de partidas (`x-variables`). |
| `concepto` | string | Desglose por `concepto`, que en la hoja va en las columnas. Sus valores se listan debajo. |
| `valor` | number | Valor publicado en la unidad del paquete. |
| `preliminar` | boolean | La fuente marca el año como preliminar. |

Valores de `concepto`: `amortizaciones` (Amortizaciones), `desembolsos` (Desembolsos), `intereses_comisiones` (Intereses y comisiones pagados), `saldo_final` (Saldo adeudado al final del año), `saldo_inicial` (Saldo adeudado al inicio del año), `variaciones_cambiarias` (Variaciones cambiarias).

Notas de la fuente:

- El registro de la deuda pública externa de mediano y largo plazo, corresponde a préstamos, emisión de títulos u otros instrumentos de financiamiento, que por su naturaleza fueron aprobados por la Asamblea Legislativa Plurinacional conforme a la Constitución Política del Estado.
- Los desembolsos y servicio corresponden al manejo de pasivos por la emisión de bonos soberanos de marzo de 2022.

#### Partidas

| Nombre | Variable | Tipo | Notas |
| --- | --- | --- | --- |
| Préstamos | `prestamos` | partida |  |
| Multilateral | `multilateral` | partida |  |
| Bid | `multilateral_bid` | partida |  |
| Caf | `multilateral_caf` | partida |  |
| Banco mundial | `multilateral_banco_mundial` | partida |  |
| Fonplata | `multilateral_fonplata` | partida |  |
| Opep | `multilateral_opep` | partida |  |
| Bei | `multilateral_bei` | partida |  |
| Fida | `multilateral_fida` | partida |  |
| Fnd | `multilateral_fnd` | partida |  |
| Bilateral | `bilateral` | partida |  |
| Alemania | `bilateral_alemania` | partida |  |
| Brasil | `bilateral_brasil` | partida |  |
| Rep. Popular de China | `bilateral_rep_popular_china` | partida |  |
| Rep. Corea del Sur | `bilateral_rep_corea_sur` | partida |  |
| España | `bilateral_espana` | partida |  |
| Francia | `bilateral_francia` | partida |  |
| Italia | `bilateral_italia` | partida |  |
| Japón | `bilateral_japon` | partida |  |
| Venezuela | `bilateral_venezuela` | partida |  |
| Privados | `privados` | partida |  |
| Títulos de deuda | `titulos_deuda` | partida |  |
| Total | `total` | partida |  |

#### Relaciones entre partidas

Cada relación se comprobó con los valores publicados.

- Saldo adeudado al final del año = Saldo adeudado al inicio del año + Desembolsos − Amortizaciones + Variaciones cambiarias. Vale para cada partida, entre sus valores de `concepto`. No se cumple en 3 de 115 casos: 2021 (Préstamos): publicado 9.901, calculado 10.794,5; 2023 (Fnd): publicado 21,7, calculado 23,3; 2024 (Privados): publicado 60,5, calculado 120,9.
  Fórmula: `saldo_final = saldo_inicial + desembolsos - amortizaciones + variaciones_cambiarias`

## De dónde viene

Es el cuadro `c01020405` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01020405.htm). La fuente lo actualizó el 2026-09-30 y se descargó el 2026-11-29.

El cuadro cita:

- Fuente: Banco Central de Bolivia (BCB).

Las partidas, relaciones y notas están declaradas en `codigo/modelos/c01020405.yaml` y se leen con `codigo/extraccion/modelo.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
