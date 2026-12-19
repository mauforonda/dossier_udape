# Indicadores de demografía, salud y nutrición

## Qué es

Datos de 1989 a 2023. Cuadro contable en una tabla, con partidas y relaciones comprobadas con los valores publicados.

|  |  |
| --- | --- |
| Periodo | 1989–2023, anual |
| Unidad | No declarada por la fuente |
| Territorio más detallado | nacional |
| Tema | social / salud / servicios en salud |

### Tablas

- **Indicadores de demografía, salud y nutrición** ([`indicadores.parquet`](indicadores.parquet), 1989–2023). Indicadores de fecundidad, mortalidad, morbilidad, vacunación y desnutrición de las encuestas de demografía y salud (ENDSA 1989 a 2008, EDSA 2016 y 2023), algunos por área urbana y rural o por condición indígena.

## Cómo usarlo

- Cuadro contable: sus partidas no forman un árbol de sumas. Hay saldos con signo, resultados en cadena y detalles parciales; use las relaciones declaradas en cada tabla.
- Cada tabla tiene su propio archivo parquet. No combine tablas distintas: usan metodologías o estructuras diferentes.
- Cada fila es un valor identificado por `anio`, `variable` y las demás columnas de `primaryKey`. Fije o agrupe todas esas columnas en cada consulta.
- Para sumar o descomponer, use las relaciones de la tabla (expresiones SQL válidas sobre la tabla pivotada por `variable`, como muestran las consultas de ejemplo).
- Tipo de cada variable: «partida» no se descompone en el cuadro; «total o saldo» se obtiene de otras partidas (el paquete guarda el valor publicado); «detalle parcial» cubre solo parte de su total; «indicador» es un cociente o porcentaje y no se suma.

### Advertencias

- En «Indicadores de demografía, salud y nutrición»: Cada año es una encuesta: ENDSA en 1989, 1994, 1998, 2003 y 2008; EDSA en 2016 y 2023.
- En «Indicadores de demografía, salud y nutrición»: La vacunación se mide en niños de 12 a 23 meses hasta 2016 y de 18 a 29 meses en 2023. La desnutrición se mide en menores de 3 años hasta 2016 y en menores de 5 años en 2023.
- En «Indicadores de demografía, salud y nutrición»: En 1994 la fuente escribe dos cifras con punto decimal (29.9 y 18.0); el paquete las lee como 29,9 y 18,0.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Tasa global de fecundidad (hijos por mujer)» en la tabla «Indicadores de demografía, salud y nutrición»:

```sql
select anio, area, valor, preliminar
from 'datos/social/salud/indicadores_demografia_salud_nutricion/indicadores.parquet'
where variable = 'tasa_global_fecundidad'
order by all;
```

## Contenido de las tablas

### Indicadores de demografía, salud y nutrición

Archivo [`indicadores.parquet`](indicadores.parquet), con 158 valores de 1989 a 2023. Cada valor se identifica por `anio`, `variable`, `area`.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año. |
| `variable` | string | Partida del cuadro. Su nombre y tipo están en la lista de partidas (`x-variables`). |
| `area` | string | Desglose de la partida por `area`. Sus valores se listan debajo. |
| `valor` | number | Valor publicado en la unidad del paquete. |
| `preliminar` | boolean | La fuente marca el año como preliminar. |

Valores de `area`: `total` (Total), `urbana` (Urbana), `rural` (Rural), `indigena` (Indígena), `no_indigena` (No indígena).

Notas de la fuente:

- El indicador fue calculado sobre los últimos 5 años anteriores a la ENDSA 1989, para fines comparativos con el resto de la serie.
- El indicador fue calculado sobre la población menor a 3 años.
- El dato corresponde a la estimación para el año 2011 de la Razón de Mortalidad Materna con la Encuesta Postcensal de Mortalidad Materna.

#### Partidas

| Nombre | Variable | Tipo | `area` | Notas |
| --- | --- | --- | --- | --- |
| Tasa global de fecundidad (hijos por mujer) | `tasa_global_fecundidad` | indicador | Total, Urbana, Rural |  |
| Tasa global de fecundidad deseada (hijos por mujer) | `tasa_global_fecundidad_deseada` | indicador | Total |  |
| Porcentaje de mujeres unidas que usan un método anticonceptivo moderno | `uso_anticonceptivo_moderno` | indicador | Total |  |
| Tasa de mortalidad infantil (defunciones de menores de 1 año por mil nacimientos) | `mortalidad_infantil` | indicador | Total, Urbana, Rural, Indígena, No indígena |  |
| Tasa de mortalidad en la niñez (defunciones de menores de 5 años por mil nacimientos) | `mortalidad_ninez` | indicador | Total, Urbana, Rural, Indígena, No indígena |  |
| Razón de mortalidad materna (por cien mil nacidos vivos) | `mortalidad_materna` | indicador | Total |  |
| Porcentaje de niños menores de 5 años con diarrea | `diarrea` | indicador | Total |  |
| Porcentaje de niños menores de 5 años con síntomas de infección respiratoria aguda (IRA) | `ira` | indicador | Total |  |
| Porcentaje de niños vacunados con BCG | `vacuna_bcg` | indicador | Total |  |
| Porcentaje de niños con la 3.ª dosis de la vacuna pentavalente o DPT | `vacuna_pentavalente` | indicador | Total |  |
| Porcentaje de niños con la 3.ª dosis de la vacuna antipolio | `vacuna_antipolio` | indicador | Total |  |
| Porcentaje de niños con la vacuna antisarampionosa | `vacuna_antisarampionosa` | indicador | Total |  |
| Porcentaje de niños con todas las vacunas | `todas_las_vacunas` | indicador | Total |  |
| Prevalencia de desnutrición crónica (talla para la edad, −2 DE) | `desnutricion_cronica` | indicador | Total, Urbana, Rural |  |
| Prevalencia de desnutrición global (peso para la edad) | `desnutricion_global` | indicador | Total |  |

## De dónde viene

Es el cuadro `c03040206` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03040206.htm). La fuente lo actualizó el 2026-09-30 y se descargó el 2026-11-29.

El cuadro cita:

- Fuente: Instituto Nacional de Estadística (INE) - Encuesta Nacional de Demografía y Salud 1989, 1994, 1998, 2003, 2008 y Encuesta de Demografía y Salud 2016, 2023 y Encuesta Postcensal de Mortalidad Materna 2015.

Las partidas, relaciones y notas están declaradas en `codigo/modelos/c03040206.yaml` y se leen con `codigo/extraccion/modelo.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
