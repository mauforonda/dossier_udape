# Movimiento de causas judiciales, según materia

## Qué es

Datos de 2018 a 2023. Cuadro contable en una tabla, con partidas y relaciones comprobadas con los valores publicados.

|  |  |
| --- | --- |
| Periodo | 2018–2023, anual |
| Unidad | No declarada por la fuente |
| Territorio más detallado | nacional |
| Tema | social / justicia y seguridad / justicia |

### Tablas

- **Movimiento de causas judiciales según materia** ([`causas.parquet`](causas.parquet), 2018–2023). Causas atendidas y resueltas por materia, y la proporción de causas resueltas. Las causas se suman entre materias; la proporción es un indicador: 100 × resueltas / atendidas, también para el total.

## Cómo usarlo

- Cuadro contable: sus partidas no forman un árbol de sumas. Hay saldos con signo, resultados en cadena y detalles parciales; use las relaciones declaradas en cada tabla.
- Cada tabla tiene su propio archivo parquet. No combine tablas distintas: usan metodologías o estructuras diferentes.
- Cada fila es un valor identificado por `anio`, `variable` y las demás columnas de `primaryKey`. Fije o agrupe todas esas columnas en cada consulta.
- Para sumar o descomponer, use las relaciones de la tabla (expresiones SQL válidas sobre la tabla pivotada por `variable`, como muestran las consultas de ejemplo).
- Tipo de cada variable: «partida» no se descompone en el cuadro; «total o saldo» se obtiene de otras partidas (el paquete guarda el valor publicado); «detalle parcial» cubre solo parte de su total; «indicador» es un cociente o porcentaje y no se suma.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Causas atendidas en la gestión» en la tabla «Movimiento de causas judiciales según materia»:

```sql
select anio, materia, valor, preliminar
from 'datos/social/justicia_y_seguridad/movimiento_causas_judiciales_materia/causas.parquet'
where variable = 'causas_atendidas'
order by all;
```

Comprobar la relación Proporción de causas resueltas (%) = 100 × Causas resueltas / Causas atendidas en la gestión:

```sql
with t as (
  pivot (select anio, materia, variable, valor
         from 'datos/social/justicia_y_seguridad/movimiento_causas_judiciales_materia/causas.parquet')
  on variable using first(valor)
)
select anio, materia, proporcion_resueltas as publicado, 100 * causas_resueltas / causas_atendidas as calculado
from t
order by anio, materia;
```

## Contenido de las tablas

### Movimiento de causas judiciales según materia

Archivo [`causas.parquet`](causas.parquet), con 288 valores de 2018 a 2023. Cada valor se identifica por `anio`, `variable`, `materia`.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año. |
| `variable` | string | Partida del cuadro. Su nombre y tipo están en la lista de partidas (`x-variables`). |
| `materia` | string | Desglose de la partida por `materia`. Sus valores se listan debajo. |
| `valor` | number | Valor publicado en la unidad del paquete. |
| `preliminar` | boolean | La fuente marca el año como preliminar. |

Valores de `materia`: `publico_civil_comercial` (Público Civil y Comercial), `publico_familia` (Público de Familia), `publico_ninez_adolescencia` (Público Niñez y Adolescencia), `partido_trabajo_seguridad_social` (Partido de Trabajo y Seguridad Social), `partido_administrativo_coactivo` (Partido Administrativo Coactivo y Tributario), `instruccion_penal` (Instrucción Penal), `instruccion_violencia_contra_mujer` (Instrucción Violencia Contra la Mujer), `instruccion_anticorrupcion` (Instrucción Anticorrupción), `sentencia_penal` (Sentencia Penal), `sentencia_violencia_contra_mujer` (Sentencia Violencia Contra la Mujer), `sentencia_anticorrupcion` (Sentencia Anticorrupción), `tribunal_sentencia_penal` (Tribunal de Sentencia Penal), `tribunal_sentencia_violencia_contra` (Tribunal de Sentencia Violencia Contra la Mujer), `tribunal_sentencia_anticorrupcion` (Tribunal de Sentencia Anticorrupción), `ejecucion_penal` (Ejecución Penal), `total` (Total).

Notas de la fuente:

- Comprende las causas ingresadas en la gestión de referencia así como aquellas pendientes de la gestión anterior, tanto en ciudades capitales como en provincias.
- Se consideran resueltas las causas con sentencia o auto definitivo, y las que finalizaron mediante otras formas como la conciliación, perención, desistimiento, acumulación, retiro de la demanda, y excusa o recusación, entre otras.

#### Partidas

| Nombre | Variable | Tipo | `materia` | Notas |
| --- | --- | --- | --- | --- |
| Causas atendidas en la gestión | `causas_atendidas` | partida | Público Civil y Comercial, Público de Familia, Público Niñez y Adolescencia, Partido de Trabajo y Seguridad Social, Partido Administrativo Coactivo y Tributario, Instrucción Penal, Instrucción Violencia Contra la Mujer, Instrucción Anticorrupción, Sentencia Penal, Sentencia Violencia Contra la Mujer, Sentencia Anticorrupción, Tribunal de Sentencia Penal, Tribunal de Sentencia Violencia Contra la Mujer, Tribunal de Sentencia Anticorrupción, Ejecución Penal, Total |  |
| Causas resueltas | `causas_resueltas` | partida | Público Civil y Comercial, Público de Familia, Público Niñez y Adolescencia, Partido de Trabajo y Seguridad Social, Partido Administrativo Coactivo y Tributario, Instrucción Penal, Instrucción Violencia Contra la Mujer, Instrucción Anticorrupción, Sentencia Penal, Sentencia Violencia Contra la Mujer, Sentencia Anticorrupción, Tribunal de Sentencia Penal, Tribunal de Sentencia Violencia Contra la Mujer, Tribunal de Sentencia Anticorrupción, Ejecución Penal, Total |  |
| Proporción de causas resueltas (%) | `proporcion_resueltas` | indicador | Público Civil y Comercial, Público de Familia, Público Niñez y Adolescencia, Partido de Trabajo y Seguridad Social, Partido Administrativo Coactivo y Tributario, Instrucción Penal, Instrucción Violencia Contra la Mujer, Instrucción Anticorrupción, Sentencia Penal, Sentencia Violencia Contra la Mujer, Sentencia Anticorrupción, Tribunal de Sentencia Penal, Tribunal de Sentencia Violencia Contra la Mujer, Tribunal de Sentencia Anticorrupción, Ejecución Penal, Total |  |

#### Relaciones entre partidas

Cada relación se comprobó con los valores publicados.

- Total = Público Civil y Comercial + Público de Familia + Público Niñez y Adolescencia + Partido de Trabajo y Seguridad Social + Partido Administrativo Coactivo y Tributario + Instrucción Penal + Instrucción Violencia Contra la Mujer + Instrucción Anticorrupción + Sentencia Penal + Sentencia Violencia Contra la Mujer + Sentencia Anticorrupción + Tribunal de Sentencia Penal + Tribunal de Sentencia Violencia Contra la Mujer + Tribunal de Sentencia Anticorrupción + Ejecución Penal. Vale para cada partida, entre sus valores de `materia`. Solo para «Causas atendidas en la gestión». Se cumple en los 6 casos con datos.
  Fórmula: `total = publico_civil_comercial + publico_familia + publico_ninez_adolescencia + partido_trabajo_seguridad_social + partido_administrativo_coactivo + instruccion_penal + instruccion_violencia_contra_mujer + instruccion_anticorrupcion + sentencia_penal + sentencia_violencia_contra_mujer + sentencia_anticorrupcion + tribunal_sentencia_penal + tribunal_sentencia_violencia_contra + tribunal_sentencia_anticorrupcion + ejecucion_penal`
- Total = Público Civil y Comercial + Público de Familia + Público Niñez y Adolescencia + Partido de Trabajo y Seguridad Social + Partido Administrativo Coactivo y Tributario + Instrucción Penal + Instrucción Violencia Contra la Mujer + Instrucción Anticorrupción + Sentencia Penal + Sentencia Violencia Contra la Mujer + Sentencia Anticorrupción + Tribunal de Sentencia Penal + Tribunal de Sentencia Violencia Contra la Mujer + Tribunal de Sentencia Anticorrupción + Ejecución Penal. Vale para cada partida, entre sus valores de `materia`. Solo para «Causas resueltas». Se cumple en los 6 casos con datos.
  Fórmula: `total = publico_civil_comercial + publico_familia + publico_ninez_adolescencia + partido_trabajo_seguridad_social + partido_administrativo_coactivo + instruccion_penal + instruccion_violencia_contra_mujer + instruccion_anticorrupcion + sentencia_penal + sentencia_violencia_contra_mujer + sentencia_anticorrupcion + tribunal_sentencia_penal + tribunal_sentencia_violencia_contra + tribunal_sentencia_anticorrupcion + ejecucion_penal`
- Proporción de causas resueltas (%) = 100 × Causas resueltas / Causas atendidas en la gestión. Se cumple en los 96 casos con datos.
  Fórmula: `proporcion_resueltas = 100 * causas_resueltas / causas_atendidas`

## De dónde viene

Es el cuadro `c03080102` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03080102.htm). La fuente lo actualizó el 2025-08-28 y se descargó el 2026-11-29.

El cuadro cita:

- Fuente: Consejo de la Magistratura (CM). Anuarios estadísticos judiciales de las gestiones 2018 a la 2023.

Las partidas, relaciones y notas están declaradas en `codigo/modelos/c03080102.yaml` y se leen con `codigo/extraccion/modelo.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
