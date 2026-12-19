# Licencias para conducir emitidas dentro y fuera del territorio nacional por año, según lugar de emisión

## Qué es

Datos de 2012 a 2025. Cuadro contable en una tabla, con partidas y relaciones comprobadas con los valores publicados.

|  |  |
| --- | --- |
| Periodo | 2012–2025, anual |
| Unidad | No declarada por la fuente |
| Territorio más detallado | nacional |
| Tema | social / ciudadanía / indicadores de ciudadanía |

### Tablas

- **Licencias para conducir emitidas** ([`licencias.parquet`](licencias.parquet), 2012–2025). Licencias para conducir emitidas por año: el total por lugar de emisión (Bolivia o el exterior) y por sexo, y las licencias nuevas, renovadas y repuestas por departamento.

## Cómo usarlo

- Cuadro contable: sus partidas no forman un árbol de sumas. Hay saldos con signo, resultados en cadena y detalles parciales; use las relaciones declaradas en cada tabla.
- Cada tabla tiene su propio archivo parquet. No combine tablas distintas: usan metodologías o estructuras diferentes.
- Cada fila es un valor identificado por `anio`, `variable` y las demás columnas de `primaryKey`. Fije o agrupe todas esas columnas en cada consulta.
- Para sumar o descomponer, use las relaciones de la tabla (expresiones SQL válidas sobre la tabla pivotada por `variable`, como muestran las consultas de ejemplo).
- Tipo de cada variable: «partida» no se descompone en el cuadro; «total o saldo» se obtiene de otras partidas (el paquete guarda el valor publicado); «detalle parcial» cubre solo parte de su total; «indicador» es un cociente o porcentaje y no se suma.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Licencias para conducir emitidas» en la tabla «Licencias para conducir emitidas»:

```sql
select anio, tramite, lugar, sexo, valor, preliminar
from 'datos/social/ciudadania/licencias_para_conducir_emitidas_dentro_fuera_territorio_nacional_ano/licencias.parquet'
where variable = 'licencias'
order by all;
```

Comprobar la relación Ambos sexos = Hombres + Mujeres:

```sql
with t as (
  pivot (select anio, variable, tramite, lugar, sexo, valor
         from 'datos/social/ciudadania/licencias_para_conducir_emitidas_dentro_fuera_territorio_nacional_ano/licencias.parquet')
  on sexo using first(valor)
)
select anio, variable, tramite, lugar, total as publicado, hombres + mujeres as calculado
from t
order by anio, variable, tramite, lugar;
```

## Contenido de las tablas

### Licencias para conducir emitidas

Archivo [`licencias.parquet`](licencias.parquet), con 532 valores de 2012 a 2025. Cada valor se identifica por `anio`, `variable`, `tramite`, `lugar`, `sexo`.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año. |
| `variable` | string | Partida del cuadro. Su nombre y tipo están en la lista de partidas (`x-variables`). |
| `tramite` | string | Desglose de la partida por `tramite`. Sus valores se listan debajo. |
| `lugar` | string | Desglose de la partida por `lugar`. Sus valores se listan debajo. |
| `sexo` | string | Desglose de la partida por `sexo`. Sus valores se listan debajo. |
| `valor` | number | Valor publicado en la unidad del paquete. |
| `preliminar` | boolean | La fuente marca el año como preliminar. |

Valores de `tramite`: `total` (Todas las licencias), `nueva` (Licencias nuevas), `renovada` (Licencias renovadas), `repuesta` (Licencias repuestas (duplicadas)).

Valores de `lugar`: `total` (Todos los lugares), `bolivia` (Bolivia), `chuquisaca` (Chuquisaca), `la_paz` (La Paz), `cochabamba` (Cochabamba), `oruro` (Oruro), `potosi` (Potosí), `tarija` (Tarija), `santa_cruz` (Santa Cruz), `beni` (Beni), `pando` (Pando), `exterior` (Exterior del país).

Valores de `sexo`: `total` (Ambos sexos), `hombres` (Hombres), `mujeres` (Mujeres).

#### Partidas

| Nombre | Variable | Tipo | `tramite` | `lugar` | `sexo` | Notas |
| --- | --- | --- | --- | --- | --- | --- |
| Licencias para conducir emitidas | `licencias` | partida | Todas las licencias, Licencias nuevas, Licencias renovadas, Licencias repuestas (duplicadas) | Todas las licencias, Bolivia, Exterior del país, Chuquisaca, La Paz, Cochabamba, Oruro, Potosí, Tarija, Santa Cruz, Beni, Pando | Todas las licencias, Hombres, Mujeres |  |

#### Relaciones entre partidas

Cada relación se comprobó con los valores publicados.

- Ambos sexos = Hombres + Mujeres. Vale para cada partida, entre sus valores de `sexo`. Se cumple en los 14 casos con datos.
  Fórmula: `total = hombres + mujeres`
- Todas las licencias = Licencias nuevas + Licencias renovadas + Licencias repuestas (duplicadas). Vale para cada partida, entre sus valores de `tramite`. Se cumple en los 28 casos con datos.
  Fórmula: `total = nueva + renovada + repuesta`
- Todos los lugares = Bolivia + Exterior del país. Vale para cada partida, entre sus valores de `lugar`. Solo para «Todas las licencias». Se cumple en los 14 casos con datos.
  Fórmula: `total = bolivia + exterior`
- Todos los lugares = Chuquisaca + La Paz + Cochabamba + Oruro + Potosí + Tarija + Santa Cruz + Beni + Pando + Exterior del país. Vale para cada partida, entre sus valores de `lugar`. Solo para «Licencias nuevas». Se cumple en los 14 casos con datos.
  Fórmula: `total = chuquisaca + la_paz + cochabamba + oruro + potosi + tarija + santa_cruz + beni + pando + exterior`
- Todos los lugares = Chuquisaca + La Paz + Cochabamba + Oruro + Potosí + Tarija + Santa Cruz + Beni + Pando + Exterior del país. Vale para cada partida, entre sus valores de `lugar`. Solo para «Licencias renovadas». Se cumple en los 14 casos con datos.
  Fórmula: `total = chuquisaca + la_paz + cochabamba + oruro + potosi + tarija + santa_cruz + beni + pando + exterior`
- Todos los lugares = Chuquisaca + La Paz + Cochabamba + Oruro + Potosí + Tarija + Santa Cruz + Beni + Pando + Exterior del país. Vale para cada partida, entre sus valores de `lugar`. Solo para «Licencias repuestas (duplicadas)». Se cumple en los 14 casos con datos.
  Fórmula: `total = chuquisaca + la_paz + cochabamba + oruro + potosi + tarija + santa_cruz + beni + pando + exterior`

## De dónde viene

Es el cuadro `c03090105` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03090105.htm). La fuente lo actualizó el 2026-10-01 y se descargó el 2026-11-29.

El cuadro cita:

- Fuente: Ministerio de Gobierno (MG) - Servicio General de Identificación Personal (SEGIP).

Las partidas, relaciones y notas están declaradas en `codigo/modelos/c03090105.yaml` y se leen con `codigo/extraccion/modelo.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
