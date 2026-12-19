# Inversión pública por departamento y sector

## Qué es

Datos de 1990 a 2025, en miles de dólares. Cuadro contable en una tabla, con partidas y relaciones comprobadas con los valores publicados.

|  |  |
| --- | --- |
| Periodo | 1990–2025, anual |
| Unidad | En miles de dólares |
| Territorio más detallado | departamento |
| Tema | macroeconómico / fiscal / inversión pública |

### Tablas

- **Inversión pública por departamento y sector** ([`inversion_publica.parquet`](inversion_publica.parquet), 1990–2025). Inversión pública ejecutada en miles de dólares, por departamento y sector económico. Además de los nueve departamentos, la fuente publica la inversión bidepartamental, la multidepartamental y la nacional (no asignada a un departamento).

## Cómo usarlo

- Cuadro contable: sus partidas no forman un árbol de sumas. Hay saldos con signo, resultados en cadena y detalles parciales; use las relaciones declaradas en cada tabla.
- Cada tabla tiene su propio archivo parquet. No combine tablas distintas: usan metodologías o estructuras diferentes.
- Cada fila es un valor identificado por `anio`, `variable` y las demás columnas de `primaryKey`. Fije o agrupe todas esas columnas en cada consulta.
- Para sumar o descomponer, use las relaciones de la tabla (expresiones SQL válidas sobre la tabla pivotada por `variable`, como muestran las consultas de ejemplo).
- Tipo de cada variable: «partida» no se descompone en el cuadro; «total o saldo» se obtiene de otras partidas (el paquete guarda el valor publicado); «detalle parcial» cubre solo parte de su total; «indicador» es un cociente o porcentaje y no se suma.

### Advertencias

- En «Inversión pública por departamento y sector»: La hoja de Tarija y Beni termina en 2024. Por eso en 2025 la suma de los departamentos no alcanza el total.
- En «Inversión pública por departamento y sector»: En la inversión multidepartamental de 1990 a 1993, la fila de urbanismo y vivienda repite los valores de transportes. Por eso su detalle no suma su total en esos años.
- En «Inversión pública por departamento y sector», la relación Todos los sectores = Administración general + Agropecuario + Comercio y finanzas + Comunicaciones + Defensa nacional + Educación y cultura + Energía + Hidrocarburos + Industria y turismo + Justicia y policía + Minero + Multisectorial + Otros + Recursos hídricos + Recursos naturales y medio ambiente + Salud y seguridad social + Saneamiento básico + Transportes + Urbanismo y vivienda no se cumple en 2013 y de 1990 a 1993. Es una diferencia de la fuente; el paquete conserva los valores publicados.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Inversión pública» en la tabla «Inversión pública por departamento y sector»:

```sql
select anio, departamento, sector, valor, preliminar
from 'datos/macroeconomico/fiscal/inversion_publica_departamento_sector/inversion_publica.parquet'
where variable = 'inversion'
order by all;
```

Comprobar la relación Todos los sectores = Administración general + Agropecuario + Comercio y finanzas + Comunicaciones + Defensa nacional + Educación y cultura + Energía + Hidrocarburos + Industria y turismo + Justicia y policía + Minero + Multisectorial + Otros + Recursos hídricos + Recursos naturales y medio ambiente + Salud y seguridad social + Saneamiento básico + Transportes + Urbanismo y vivienda:

```sql
with t as (
  pivot (select anio, variable, departamento, sector, valor
         from 'datos/macroeconomico/fiscal/inversion_publica_departamento_sector/inversion_publica.parquet')
  on sector using first(valor)
)
select anio, variable, departamento, total as publicado, administracion_general + agropecuario + comercio_finanzas + comunicaciones + defensa_nacional + educacion_cultura + energia + hidrocarburos + industria_turismo + justicia_policia + mineria + multisectorial + otros + recursos_hidricos + recursos_naturales_medio_ambiente + salud_seguridad_social + saneamiento_basico + transportes + urbanismo_vivienda as calculado
from t
order by anio, variable, departamento;
```

## Contenido de las tablas

### Inversión pública por departamento y sector

Archivo [`inversion_publica.parquet`](inversion_publica.parquet), con 7769 valores de 1990 a 2025. Los años 2018, 2019, 2020, 2021, 2022, 2023, 2024 y 2025 son preliminares. Cada valor se identifica por `anio`, `variable`, `departamento`, `sector`.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año. |
| `variable` | string | Partida del cuadro. Su nombre y tipo están en la lista de partidas (`x-variables`). |
| `departamento` | string | Desglose de la partida por `departamento`. Sus valores se listan debajo. |
| `sector` | string | Desglose de la partida por `sector`. Sus valores se listan debajo. |
| `valor` | number | Valor publicado en la unidad del paquete. |
| `preliminar` | boolean | La fuente marca el año como preliminar. |

Valores de `departamento`: `chuquisaca` (Chuquisaca), `la_paz` (La Paz), `cochabamba` (Cochabamba), `potosi` (Potosí), `oruro` (Oruro), `santa_cruz` (Santa Cruz), `tarija` (Tarija), `beni` (Beni), `pando` (Pando), `bidepartamental` (Bidepartamental (más de un departamento)), `multidepartamental` (Multidepartamental), `nacional` (Nacional (sin asignar a un departamento)), `total` (Total).

Valores de `sector`: `total` (Todos los sectores), `administracion_general` (Administración general), `agropecuario` (Agropecuario), `comercio_finanzas` (Comercio y finanzas), `comunicaciones` (Comunicaciones), `defensa_nacional` (Defensa nacional), `educacion_cultura` (Educación y cultura), `energia` (Energía), `hidrocarburos` (Hidrocarburos), `industria_turismo` (Industria y turismo), `justicia_policia` (Justicia y policía), `mineria` (Minero), `multisectorial` (Multisectorial), `otros` (Otros), `recursos_hidricos` (Recursos hídricos), `recursos_naturales_medio_ambiente` (Recursos naturales y medio ambiente), `salud_seguridad_social` (Salud y seguridad social), `saneamiento_basico` (Saneamiento básico), `transportes` (Transportes), `urbanismo_vivienda` (Urbanismo y vivienda).

Notas de la fuente:

- A partir de 1992 se incluye la inversión del FIS.
- La Inversión Nacional incluye 40 millones de dólares correspondientes a los Gobiernos Autónomos Municipales.
- Incluye estimación de Gobiernos Autónomos Municipales.
- Incluye ejecución de Gobiernos Autónomos Municipales.
- A partir de 2013 se incluye la inversión de Recursos Naturales y Medio Ambiente.
- Incluye la inversión en deporte desde 2015

#### Partidas

| Nombre | Variable | Tipo | `departamento` | `sector` | Notas |
| --- | --- | --- | --- | --- | --- |
| Inversión pública | `inversion` | partida | Chuquisaca, La Paz, Cochabamba, Potosí, Oruro, Santa Cruz, Tarija, Beni, Pando, Bidepartamental (más de un departamento), Multidepartamental, Nacional (sin asignar a un departamento), Total | Total, Administración general, Agropecuario, Comercio y finanzas, Comunicaciones, Defensa nacional, Educación y cultura, Energía, Hidrocarburos, Industria y turismo, Justicia y policía, Minero, Multisectorial, Otros, Recursos hídricos, Recursos naturales y medio ambiente, Salud y seguridad social, Saneamiento básico, Transportes, Urbanismo y vivienda |  |

#### Relaciones entre partidas

Cada relación se comprobó con los valores publicados.

- Todos los sectores = Administración general + Agropecuario + Comercio y finanzas + Comunicaciones + Defensa nacional + Educación y cultura + Energía + Hidrocarburos + Industria y turismo + Justicia y policía + Minero + Multisectorial + Otros + Recursos hídricos + Recursos naturales y medio ambiente + Salud y seguridad social + Saneamiento básico + Transportes + Urbanismo y vivienda. Vale para cada partida, entre sus valores de `sector`. No se cumple en 11 de 429 casos: 1990 (Inversión pública, Multidepartamental): publicado 24.629,3, calculado 31.833,3; 1991 (Inversión pública, Multidepartamental): publicado 18.478, calculado 21.376; 1992 (Inversión pública, Multidepartamental): publicado 49.834, calculado 52.344; 1993 (Inversión pública, Multidepartamental): publicado 44.679, calculado 50.454; 2013 (Inversión pública, Beni): publicado 122.984,8, calculado 122.841,9; y 6 más.
  Fórmula: `total = administracion_general + agropecuario + comercio_finanzas + comunicaciones + defensa_nacional + educacion_cultura + energia + hidrocarburos + industria_turismo + justicia_policia + mineria + multisectorial + otros + recursos_hidricos + recursos_naturales_medio_ambiente + salud_seguridad_social + saneamiento_basico + transportes + urbanismo_vivienda`
- Total = Chuquisaca + La Paz + Cochabamba + Potosí + Oruro + Santa Cruz + Tarija + Beni + Pando + Bidepartamental (más de un departamento) + Multidepartamental + Nacional (sin asignar a un departamento). Vale para cada partida, entre sus valores de `departamento`. Se cumple en los 36 casos con datos.
  Fórmula: `total = chuquisaca + la_paz + cochabamba + potosi + oruro + santa_cruz + tarija + beni + pando + bidepartamental + multidepartamental + nacional`

## De dónde viene

Es el cuadro `c01030704` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01030704.htm). La fuente lo actualizó el 2026-10-26 y se descargó el 2026-11-29.

El cuadro cita:

- Fuente: Ministerio de Planificación del Desarrollo (MPD) - Viceministerio de Inversión Pública y Financiamiento Externo (VIPFE).

Las partidas, relaciones y notas están declaradas en `codigo/modelos/c01030704.yaml` y se leen con `codigo/extraccion/modelo.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
