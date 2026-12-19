# Situación de encaje legal del sistema bancario - moneda extranjera

## Qué es

Datos de 1998 a 2025, en miles de dólares. Cuadro contable en una tabla, con partidas y relaciones comprobadas con los valores publicados.

|  |  |
| --- | --- |
| Periodo | 1998–2025, por periodos de dos semanas |
| Unidad | En miles de dólares |
| Territorio más detallado | nacional |
| Tema | macroeconómico / monetario / encaje legal |

### Tablas

- **Situación del encaje legal del sistema bancario en moneda extranjera** ([`encaje_legal.parquet`](encaje_legal.parquet), 1998–2025). Encaje legal requerido y constituido por el sistema bancario para los depósitos en moneda extranjera, en miles de dólares, por periodo de constitución de dos semanas. El encaje se constituye en títulos y en efectivo; el saldo es el excedente (positivo) o la deficiencia (negativo).

## Cómo usarlo

- Cuadro contable: sus partidas no forman un árbol de sumas. Hay saldos con signo, resultados en cadena y detalles parciales; use las relaciones declaradas en cada tabla.
- Cada tabla tiene su propio archivo parquet. No combine tablas distintas: usan metodologías o estructuras diferentes.
- Cada fila es un valor identificado por `anio`, `variable` y las demás columnas de `primaryKey`. Fije o agrupe todas esas columnas en cada consulta.
- Para sumar o descomponer, use las relaciones de la tabla (expresiones SQL válidas sobre la tabla pivotada por `variable`, como muestran las consultas de ejemplo).
- Tipo de cada variable: «partida» no se descompone en el cuadro; «total o saldo» se obtiene de otras partidas (el paquete guarda el valor publicado); «detalle parcial» cubre solo parte de su total; «indicador» es un cociente o porcentaje y no se suma.

### Advertencias

- En «Situación del encaje legal del sistema bancario en moneda extranjera»: En pocas filas la fuente escribe mal el mes de la última fecha del periodo (por ejemplo, «29 Nov – 12 Nov»). En esos casos la última fecha es el primer día con ese número después del inicio. Si la fuente repite un periodo, se guarda una sola vez.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Encaje requerido» en la tabla «Situación del encaje legal del sistema bancario en moneda extranjera»:

```sql
select anio, instrumento, inicio, fin, valor, preliminar
from 'datos/macroeconomico/monetario/situacion_encaje_legal_sistema_bancario_moneda_extranjera/encaje_legal.parquet'
where variable = 'requerido'
order by all;
```

Comprobar la relación Saldo: constituido menos requerido = Encaje constituido − Encaje requerido:

```sql
with t as (
  pivot (select anio, instrumento, inicio, fin, variable, valor
         from 'datos/macroeconomico/monetario/situacion_encaje_legal_sistema_bancario_moneda_extranjera/encaje_legal.parquet')
  on variable using first(valor)
)
select anio, instrumento, inicio, fin, saldo as publicado, constituido - requerido as calculado
from t
order by anio, instrumento, inicio, fin;
```

## Contenido de las tablas

### Situación del encaje legal del sistema bancario en moneda extranjera

Archivo [`encaje_legal.parquet`](encaje_legal.parquet), con 6453 valores de 1998 a 2025. Cada valor se identifica por `anio`, `inicio`, `fin`, `variable`, `instrumento`.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año. |
| `variable` | string | Partida del cuadro. Su nombre y tipo están en la lista de partidas (`x-variables`). |
| `instrumento` | string | Desglose de la partida por `instrumento`. Sus valores se listan debajo. |
| `inicio` | date | Primer día del periodo. |
| `fin` | date | Último día del periodo. |
| `valor` | number | Valor publicado en la unidad del paquete. |
| `preliminar` | boolean | La fuente marca el año como preliminar. |

Valores de `instrumento`: `titulos` (Títulos), `efectivo` (Efectivo), `total` (Total).

#### Partidas

| Nombre | Variable | Tipo | `instrumento` | Notas |
| --- | --- | --- | --- | --- |
| Encaje requerido | `requerido` | partida | Títulos, Efectivo, Total |  |
| Encaje constituido | `constituido` | partida | Títulos, Efectivo, Total |  |
| Saldo: constituido menos requerido | `saldo` | total o saldo | Títulos, Efectivo, Total |  |

#### Relaciones entre partidas

Cada relación se comprobó con los valores publicados.

- Saldo: constituido menos requerido = Encaje constituido − Encaje requerido. Se cumple en los 2151 casos con datos.
  Fórmula: `saldo = constituido - requerido`
- Total = Títulos + Efectivo. Vale para cada partida, entre sus valores de `instrumento`. Se cumple en los 2151 casos con datos.
  Fórmula: `total = titulos + efectivo`

## De dónde viene

Es el cuadro `c01040303` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01040303.htm). La fuente lo actualizó el 2026-09-30 y se descargó el 2026-11-29.

El cuadro cita:

- Fuente: Banco Central de Bolivia (BCB).

Las partidas, relaciones y notas están declaradas en `codigo/modelos/c01040303.yaml` y se leen con `codigo/extraccion/modelo.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
