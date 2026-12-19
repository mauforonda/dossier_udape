# Movimiento de causas en el tribunal agroambiental

## Qué es

Datos de 2015 a 2025. Cuadro contable en una tabla, con partidas y relaciones comprobadas con los valores publicados.

|  |  |
| --- | --- |
| Periodo | 2015–2025, anual |
| Unidad | No declarada por la fuente |
| Territorio más detallado | nacional |
| Tema | social / justicia y seguridad / justicia |

### Tablas

- **Movimiento de causas en el Tribunal Agroambiental según instancia** ([`causas.parquet`](causas.parquet), 2015–2025). Causas atendidas y concluidas por instancia, y la proporción de causas concluidas. Las causas se suman entre instancias; la proporción es un indicador: 100 × concluidas / atendidas, también para el total.

### Notas de la fuente

- Consejo de la Magistratura. Rendición Pública de Cuentas Final 2024 y 2025.

## Cómo usarlo

- Cuadro contable: sus partidas no forman un árbol de sumas. Hay saldos con signo, resultados en cadena y detalles parciales; use las relaciones declaradas en cada tabla.
- Cada tabla tiene su propio archivo parquet. No combine tablas distintas: usan metodologías o estructuras diferentes.
- Cada fila es un valor identificado por `anio`, `variable` y las demás columnas de `primaryKey`. Fije o agrupe todas esas columnas en cada consulta.
- Para sumar o descomponer, use las relaciones de la tabla (expresiones SQL válidas sobre la tabla pivotada por `variable`, como muestran las consultas de ejemplo).
- Tipo de cada variable: «partida» no se descompone en el cuadro; «total o saldo» se obtiene de otras partidas (el paquete guarda el valor publicado); «detalle parcial» cubre solo parte de su total; «indicador» es un cociente o porcentaje y no se suma.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Causas atendidas en la gestión» en la tabla «Movimiento de causas en el Tribunal Agroambiental según instancia»:

```sql
select anio, instancia, valor, preliminar
from 'datos/social/justicia_y_seguridad/movimiento_causas_tribunal_agroambiental/causas.parquet'
where variable = 'causas_atendidas'
order by all;
```

Comprobar la relación Proporción de causas concluidas (%) = 100 × Causas concluidas / Causas atendidas en la gestión:

```sql
with t as (
  pivot (select anio, instancia, variable, valor
         from 'datos/social/justicia_y_seguridad/movimiento_causas_tribunal_agroambiental/causas.parquet')
  on variable using first(valor)
)
select anio, instancia, proporcion_concluidas as publicado, 100 * causas_concluidas / causas_atendidas as calculado
from t
order by anio, instancia;
```

## Contenido de las tablas

### Movimiento de causas en el Tribunal Agroambiental según instancia

Archivo [`causas.parquet`](causas.parquet), con 99 valores de 2015 a 2025. Cada valor se identifica por `anio`, `variable`, `instancia`.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año. |
| `variable` | string | Partida del cuadro. Su nombre y tipo están en la lista de partidas (`x-variables`). |
| `instancia` | string | Desglose de la partida por `instancia`. Sus valores se listan debajo. |
| `valor` | number | Valor publicado en la unidad del paquete. |
| `preliminar` | boolean | La fuente marca el año como preliminar. |

Valores de `instancia`: `tribunal_agroambiental` (Tribunal Agroambiental), `juzgados_agroambientales` (Juzgados Agroambientales), `total` (Total).

Notas de la fuente:

- Comprende las causas ingresadas en la gestión de referencia así como aquellas pendientes de la gestión anterior.
- Se consideran concluidas las causas declaradas improcedentes, infundadas, fundadas, probadas, improbadas, infundadas, o aquellas anuladas. rechazadas, desistidas o las que finalizaron mediante otras formas previstas en la normativa vigente.

#### Partidas

| Nombre | Variable | Tipo | `instancia` | Notas |
| --- | --- | --- | --- | --- |
| Causas atendidas en la gestión | `causas_atendidas` | partida | Tribunal Agroambiental, Juzgados Agroambientales, Total |  |
| Causas concluidas | `causas_concluidas` | partida | Tribunal Agroambiental, Juzgados Agroambientales, Total |  |
| Proporción de causas concluidas (%) | `proporcion_concluidas` | indicador | Tribunal Agroambiental, Juzgados Agroambientales, Total |  |

#### Relaciones entre partidas

Cada relación se comprobó con los valores publicados.

- Total = Tribunal Agroambiental + Juzgados Agroambientales. Vale para cada partida, entre sus valores de `instancia`. Solo para «Causas atendidas en la gestión». Se cumple en los 11 casos con datos.
  Fórmula: `total = tribunal_agroambiental + juzgados_agroambientales`
- Total = Tribunal Agroambiental + Juzgados Agroambientales. Vale para cada partida, entre sus valores de `instancia`. Solo para «Causas concluidas». Se cumple en los 11 casos con datos.
  Fórmula: `total = tribunal_agroambiental + juzgados_agroambientales`
- Proporción de causas concluidas (%) = 100 × Causas concluidas / Causas atendidas en la gestión. Se cumple en los 33 casos con datos.
  Fórmula: `proporcion_concluidas = 100 * causas_concluidas / causas_atendidas`

## De dónde viene

Es el cuadro `c03080104` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03080104.htm). La fuente lo actualizó el 2026-10-01 y se descargó el 2026-11-29.

El cuadro cita:

- Fuente: Consejo de la Magistratura. Anuarios estadísticos judiciales de las gestiones 2015 a la 2023.

Las partidas, relaciones y notas están declaradas en `codigo/modelos/c03080104.yaml` y se leen con `codigo/extraccion/modelo.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
