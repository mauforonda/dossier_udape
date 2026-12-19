# Deuda pública externa de mediano y largo plazo según deudor

## Qué es

Datos de 2021 a 2025, en millones de dólares. Cuadro contable en una tabla, con partidas y relaciones comprobadas con los valores publicados.

|  |  |
| --- | --- |
| Periodo | 2021–2025, anual |
| Unidad | En millones de dólares |
| Territorio más detallado | nacional |
| Tema | macroeconómico / externo / deuda externa |

### Tablas

- **Deuda pública externa de mediano y largo plazo por deudor (versión desde 2021)** ([`deuda.parquet`](deuda.parquet), 2021–2025). Saldo de la deuda pública externa de mediano y largo plazo y sus movimientos en el año, en millones de dólares. La lista de filas cambia de un año a otro. Los intereses y comisiones se pagan pero no cambian el saldo. Por deudor.

## Cómo usarlo

- Cuadro contable: sus partidas no forman un árbol de sumas. Hay saldos con signo, resultados en cadena y detalles parciales; use las relaciones declaradas en cada tabla.
- Cada tabla tiene su propio archivo parquet. No combine tablas distintas: usan metodologías o estructuras diferentes.
- Cada fila es un valor identificado por `anio`, `variable` y las demás columnas de `primaryKey`. Fije o agrupe todas esas columnas en cada consulta.
- Para sumar o descomponer, use las relaciones de la tabla (expresiones SQL válidas sobre la tabla pivotada por `variable`, como muestran las consultas de ejemplo).
- Tipo de cada variable: «partida» no se descompone en el cuadro; «total o saldo» se obtiene de otras partidas (el paquete guarda el valor publicado); «detalle parcial» cubre solo parte de su total; «indicador» es un cociente o porcentaje y no se suma.

### Advertencias

- En «Deuda pública externa de mediano y largo plazo por deudor (versión desde 2021)», la relación Saldo adeudado al final del año = Saldo adeudado al inicio del año + Desembolsos − Amortizaciones + Variaciones cambiarias no se cumple de 2023 a 2025. Es una diferencia de la fuente; el paquete conserva los valores publicados.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «TGN» en la tabla «Deuda pública externa de mediano y largo plazo por deudor (versión desde 2021)»:

```sql
select anio, concepto, valor, preliminar
from 'datos/macroeconomico/externo/deuda_publica_externa_mediano_largo_plazo_deudor__millones_usd__2021_2025/deuda.parquet'
where variable = 'tgn'
order by all;
```

Comprobar la relación Saldo adeudado al final del año = Saldo adeudado al inicio del año + Desembolsos − Amortizaciones + Variaciones cambiarias:

```sql
with t as (
  pivot (select anio, variable, concepto, valor
         from 'datos/macroeconomico/externo/deuda_publica_externa_mediano_largo_plazo_deudor__millones_usd__2021_2025/deuda.parquet')
  on concepto using first(valor)
)
select anio, variable, saldo_final as publicado, saldo_inicial + desembolsos - amortizaciones + variaciones_cambiarias as calculado
from t
order by anio, variable;
```

## Contenido de las tablas

### Deuda pública externa de mediano y largo plazo por deudor (versión desde 2021)

Archivo [`deuda.parquet`](deuda.parquet), con 768 valores de 2021 a 2025. Los años 2021, 2022, 2023, 2024 y 2025 son preliminares. Cada valor se identifica por `anio`, `variable`, `concepto`.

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

#### Partidas

| Nombre | Variable | Tipo | Notas |
| --- | --- | --- | --- |
| TGN | `tgn` | partida |  |
| ENDE | `ende` | partida |  |
| Gob. aut. mun. la paz | `gob_aut_mun_paz` | partida |  |
| Empresa siderúrgica del mutún | `empresa_siderurgica_mutun` | partida |  |
| YPFB | `ypfb` | partida |  |
| Gob. aut. mun. santa cruz | `gob_aut_mun_santa_cruz` | partida |  |
| Gob. aut. mun. el alto | `gob_aut_mun_alto` | partida |  |
| Gob. aut. dept. santa cruz | `gob_aut_dept_santa_cruz` | partida |  |
| Banco de desarrollo | `banco_desarrollo` | partida |  |
| Gob. aut. dept. chuquisaca | `gob_aut_dept_chuquisaca` | partida |  |
| Gob. aut. dept. cochabamba | `gob_aut_dept_cochabamba` | partida |  |
| Gob. aut. dept. beni | `gob_aut_dept_beni` | partida |  |
| Fndr | `fndr` | partida |  |
| Saguapac | `saguapac` | partida |  |
| Gob. aut. dept. potosí | `gob_aut_dept_potosi` | partida |  |
| Gob. aut. dept. la paz | `gob_aut_dept_paz` | partida |  |
| Gob. aut. mun. tarija | `gob_aut_mun_tarija` | partida |  |
| Gob. aut. mun. cochabamba | `gob_aut_mun_cochabamba` | partida |  |
| Gob. aut. dept. pando | `gob_aut_dept_pando` | partida |  |
| Gob. aut. dept. oruro | `gob_aut_dept_oruro` | partida |  |
| Gob. aut. mun. potosí | `gob_aut_mun_potosi` | partida |  |
| Gob. aut. dept. tarija | `gob_aut_dept_tarija` | partida |  |
| Gob. aut. mun. sucre | `gob_aut_mun_sucre` | partida |  |
| Gob. aut. mun. oruro | `gob_aut_mun_oruro` | partida |  |
| Otros | `otros` | partida |  |
| Total mediano y largo plazo | `total_mediano_largo_plazo` | partida |  |

#### Relaciones entre partidas

Cada relación se comprobó con los valores publicados.

- Saldo adeudado al final del año = Saldo adeudado al inicio del año + Desembolsos − Amortizaciones + Variaciones cambiarias. Vale para cada partida, entre sus valores de `concepto`. No se cumple en 5 de 128 casos: 2023 (Gob. aut. dept. beni): publicado 14,3, calculado 14,8; 2024 (Gob. aut. dept. cochabamba): publicado 26,5, calculado 24,8; 2024 (Gob. aut. dept. santa cruz): publicado 18,2, calculado 17,7; 2025 (Gob. aut. dept. chuquisaca): publicado 2,4, calculado 40,6; 2025 (Otros): publicado 48,5, calculado 9,6.
  Fórmula: `saldo_final = saldo_inicial + desembolsos - amortizaciones + variaciones_cambiarias`

## De dónde viene

Es el cuadro `c01020406` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01020406.htm). La fuente lo actualizó el 2026-09-30 y se descargó el 2026-11-29.

El cuadro cita:

- Fuente: Banco Central de Bolivia (BCB).

Las partidas, relaciones y notas están declaradas en `codigo/modelos/c01020406.yaml` y se leen con `codigo/extraccion/modelo.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
