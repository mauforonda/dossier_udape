# Población estimada de 10 años o más por área geográfica según condición de actividad y sexo

## Qué es

Datos de 1996 a 2025, en miles de personas. Cuadro contable en dos tablas, con partidas y relaciones comprobadas con los valores publicados.

|  |  |
| --- | --- |
| Periodo | 1996–2025, anual y trimestral |
| Unidad | En miles de personas |
| Territorio más detallado | nacional |
| Tema | social / empleo y salarios / encuesta de hogares |

### Tablas

- **Población por condición de actividad, área y sexo (1996–2015)** ([`anual.parquet`](anual.parquet), 1996–2015). Población estimada por condición de actividad en miles de personas, por área geográfica y sexo, según las encuestas de hogares. La población en edad de trabajar tiene 10 años o más.
- **Población por condición de actividad, área y sexo, por trimestre (desde 2016)** ([`trimestral.parquet`](trimestral.parquet), 2016–2025). Población estimada por condición de actividad en miles de personas, por área geográfica y sexo, según las encuestas de hogares. La población en edad de trabajar tiene 10 años o más. Desde 2016 la fuente es la Encuesta Continua de Empleo, trimestral.

### Notas de la fuente

- Nota: Los datos provenientes de la Encuesta de Hogares que corresponden al año 2004, no son estadísticamente significativos por lo tanto no se incluyen en la serie.
- n.d.: No disponible.

## Cómo usarlo

- Cuadro contable: sus partidas no forman un árbol de sumas. Hay saldos con signo, resultados en cadena y detalles parciales; use las relaciones declaradas en cada tabla.
- Cada tabla tiene su propio archivo parquet. No combine tablas distintas: usan metodologías o estructuras diferentes.
- Cada fila es un valor identificado por `anio`, `variable` y las demás columnas de `primaryKey`. Fije o agrupe todas esas columnas en cada consulta.
- Para sumar o descomponer, use las relaciones de la tabla (expresiones SQL válidas sobre la tabla pivotada por `variable`, como muestran las consultas de ejemplo).
- Tipo de cada variable: «partida» no se descompone en el cuadro; «total o saldo» se obtiene de otras partidas (el paquete guarda el valor publicado); «detalle parcial» cubre solo parte de su total; «indicador» es un cociente o porcentaje y no se suma.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Población total» en la tabla «Población por condición de actividad, área y sexo (1996–2015)»:

```sql
select anio, sexo, area, valor, preliminar
from 'datos/social/empleo_y_salarios/poblacion_estimada_10_anos_o_mas_area_geografica_condicion_actividad/anual.parquet'
where variable = 'pt'
order by all;
```

Comprobar la relación Población total = Población en edad de trabajar + Población en edad de no trabajar:

```sql
with t as (
  pivot (select anio, sexo, area, variable, valor
         from 'datos/social/empleo_y_salarios/poblacion_estimada_10_anos_o_mas_area_geografica_condicion_actividad/anual.parquet')
  on variable using first(valor)
)
select anio, sexo, area, pt as publicado, pet + pent as calculado
from t
order by anio, sexo, area;
```

Serie de «Población total» en la tabla «Población por condición de actividad, área y sexo, por trimestre (desde 2016)»:

```sql
select anio, sexo, trimestre, area, valor, preliminar
from 'datos/social/empleo_y_salarios/poblacion_estimada_10_anos_o_mas_area_geografica_condicion_actividad/trimestral.parquet'
where variable = 'pt'
order by all;
```

Comprobar la relación Población total = Población en edad de trabajar + Población en edad de no trabajar:

```sql
with t as (
  pivot (select anio, sexo, trimestre, area, variable, valor
         from 'datos/social/empleo_y_salarios/poblacion_estimada_10_anos_o_mas_area_geografica_condicion_actividad/trimestral.parquet')
  on variable using first(valor)
)
select anio, sexo, trimestre, area, pt as publicado, pet + pent as calculado
from t
order by anio, sexo, trimestre, area;
```

## Contenido de las tablas

### Población por condición de actividad, área y sexo (1996–2015)

Archivo [`anual.parquet`](anual.parquet), con 1683 valores de 1996 a 2015. Cada valor se identifica por `anio`, `variable`, `sexo`, `area`.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año. |
| `variable` | string | Partida del cuadro. Su nombre y tipo están en la lista de partidas (`x-variables`). |
| `sexo` | string | Desglose de la partida por `sexo`. Sus valores se listan debajo. |
| `area` | string | Desglose por `area`, que en la hoja va en las columnas. Sus valores se listan debajo. |
| `valor` | number | Valor publicado en la unidad del paquete. |
| `preliminar` | boolean | La fuente marca el año como preliminar. |

Valores de `sexo`: `total` (Total), `hombres` (Hombres), `mujeres` (Mujeres).

Valores de `area`: `nacional` (Nacional), `rural` (Rural), `urbana` (Urbana).

Notas de la fuente:

- Los datos de la Encuesta de Hogares de 2004 no son estadísticamente significativos y no se incluyen en la serie.
- Las series no son estrictamente comparables en términos absolutos de un año a otro, porque usan marcos muestrales distintos.

#### Partidas

| Nombre | Variable | Tipo | `sexo` | Notas |
| --- | --- | --- | --- | --- |
| Población total | `pt` | total o saldo | Total, Hombres, Mujeres |  |
| Población en edad de trabajar | `pet` | total o saldo | Total, Hombres, Mujeres |  |
| Población económicamente activa | `pea` | total o saldo | Total, Hombres, Mujeres |  |
| Población ocupada | `po` | partida | Total, Hombres, Mujeres |  |
| Población desocupada | `pd` | total o saldo | Total, Hombres, Mujeres | La fuente marca con * algunos valores de esta partida porque su coeficiente de variación supera el 20%; úselos solo como referencia. El paquete no conserva esa marca: compruebe en el HTML si un valor la tiene. |
| Población desocupada cesante | `dc` | partida | Total, Hombres, Mujeres | La fuente marca con * algunos valores de esta partida porque su coeficiente de variación supera el 20%; úselos solo como referencia. El paquete no conserva esa marca: compruebe en el HTML si un valor la tiene. |
| Población desocupada aspirante | `da` | partida | Total, Hombres, Mujeres | La fuente marca con * algunos valores de esta partida porque su coeficiente de variación supera el 20%; úselos solo como referencia. El paquete no conserva esa marca: compruebe en el HTML si un valor la tiene. |
| Población económicamente inactiva | `pei` | total o saldo | Total, Hombres, Mujeres |  |
| Población inactiva temporal | `it` | partida | Total, Hombres, Mujeres |  |
| Población inactiva permanente | `ip` | partida | Total, Hombres, Mujeres |  |
| Población en edad de no trabajar | `pent` | partida | Total, Hombres, Mujeres |  |

#### Relaciones entre partidas

Cada relación se comprobó con los valores publicados.

- Población total = Población en edad de trabajar + Población en edad de no trabajar. Se cumple en los 153 casos con datos.
  Fórmula: `pt = pet + pent`
- Población en edad de trabajar = Población económicamente activa + Población económicamente inactiva. Se cumple en los 153 casos con datos.
  Fórmula: `pet = pea + pei`
- Población económicamente activa = Población ocupada + Población desocupada. Se cumple en los 153 casos con datos.
  Fórmula: `pea = po + pd`
- Población desocupada = Población desocupada cesante + Población desocupada aspirante. Se cumple en los 153 casos con datos.
  Fórmula: `pd = dc + da`
- Población económicamente inactiva = Población inactiva temporal + Población inactiva permanente. Se cumple en los 153 casos con datos.
  Fórmula: `pei = it + ip`
- Total = Hombres + Mujeres. Vale para cada partida, entre sus valores de `sexo`. Se cumple en los 561 casos con datos.
  Fórmula: `total = hombres + mujeres`
- Nacional = Urbana + Rural. Vale para cada partida, entre sus valores de `area`. Se cumple en los 561 casos con datos.
  Fórmula: `nacional = urbana + rural`

### Población por condición de actividad, área y sexo, por trimestre (desde 2016)

Archivo [`trimestral.parquet`](trimestral.parquet), con 3762 valores de 2016 a 2025. Cada valor se identifica por `anio`, `trimestre`, `variable`, `sexo`, `area`.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año. |
| `variable` | string | Partida del cuadro. Su nombre y tipo están en la lista de partidas (`x-variables`). |
| `sexo` | string | Desglose de la partida por `sexo`. Sus valores se listan debajo. |
| `trimestre` | integer | Trimestre del año (1 a 4). |
| `area` | string | Desglose por `area`, que en la hoja va en las columnas. Sus valores se listan debajo. |
| `valor` | number | Valor publicado en la unidad del paquete. |
| `preliminar` | boolean | La fuente marca el año como preliminar. |

Valores de `sexo`: `total` (Total), `hombres` (Hombres), `mujeres` (Mujeres).

Valores de `area`: `nacional` (Nacional), `rural` (Rural), `urbana` (Urbana).

Notas de la fuente:

- De abril a diciembre de 2020 no hay datos de empleo del área rural, ni por tanto del total nacional, por la cuarentena del COVID-19. La captura en el área rural continuó desde enero de 2021.
- Considera factores de expansión basados en las Estimaciones y Proyecciones de Población, revisión 2025.

#### Partidas

| Nombre | Variable | Tipo | `sexo` | Notas |
| --- | --- | --- | --- | --- |
| Población total | `pt` | total o saldo | Total, Hombres, Mujeres |  |
| Población en edad de trabajar | `pet` | total o saldo | Total, Hombres, Mujeres |  |
| Población económicamente activa | `pea` | total o saldo | Total, Hombres, Mujeres |  |
| Población ocupada | `po` | partida | Total, Hombres, Mujeres |  |
| Población desocupada | `pd` | total o saldo | Total, Hombres, Mujeres | La fuente marca con * algunos valores de esta partida porque su coeficiente de variación supera el 20%; úselos solo como referencia. El paquete no conserva esa marca: compruebe en el HTML si un valor la tiene. |
| Población desocupada cesante | `dc` | partida | Total, Hombres, Mujeres | La fuente marca con * algunos valores de esta partida porque su coeficiente de variación supera el 20%; úselos solo como referencia. El paquete no conserva esa marca: compruebe en el HTML si un valor la tiene. |
| Población desocupada aspirante | `da` | partida | Total, Hombres, Mujeres | La fuente marca con * algunos valores de esta partida porque su coeficiente de variación supera el 20%; úselos solo como referencia. El paquete no conserva esa marca: compruebe en el HTML si un valor la tiene. |
| Población económicamente inactiva | `pei` | total o saldo | Total, Hombres, Mujeres |  |
| Población inactiva temporal | `it` | partida | Total, Hombres, Mujeres |  |
| Población inactiva permanente | `ip` | partida | Total, Hombres, Mujeres |  |
| Población en edad de no trabajar | `pent` | partida | Total, Hombres, Mujeres |  |

#### Relaciones entre partidas

Cada relación se comprobó con los valores publicados.

- Población total = Población en edad de trabajar + Población en edad de no trabajar. Se cumple en los 342 casos con datos.
  Fórmula: `pt = pet + pent`
- Población en edad de trabajar = Población económicamente activa + Población económicamente inactiva. Se cumple en los 342 casos con datos.
  Fórmula: `pet = pea + pei`
- Población económicamente activa = Población ocupada + Población desocupada. Se cumple en los 342 casos con datos.
  Fórmula: `pea = po + pd`
- Población desocupada = Población desocupada cesante + Población desocupada aspirante. Se cumple en los 342 casos con datos.
  Fórmula: `pd = dc + da`
- Población económicamente inactiva = Población inactiva temporal + Población inactiva permanente. Se cumple en los 342 casos con datos.
  Fórmula: `pei = it + ip`
- Total = Hombres + Mujeres. Vale para cada partida, entre sus valores de `sexo`. Se cumple en los 1254 casos con datos.
  Fórmula: `total = hombres + mujeres`
- Nacional = Urbana + Rural. Vale para cada partida, entre sus valores de `area`. Se cumple en los 1221 casos con datos.
  Fórmula: `nacional = urbana + rural`

## De dónde viene

Es el cuadro `c03020101` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03020101.htm). La fuente lo actualizó el 2026-09-30 y se descargó el 2026-11-29.

El cuadro cita:

- Fuente: Elaborado con datos del Instituto Nacional de Estadística (INE), Encuesta Nacional de Empleo, Junio-1996 y Noviembre-1997; Encuesta de Hogares - Programa Medición de Condiciones de Vida, Noviembre-Diciembre de 1999,2000,2001 y 2002, Encuesta de Hogares 2003-2004, 2005, 2006, 2007, 2008, 2009, 2011, 2012, 2013, 2014 y 2015.
- Fuente: Elaborado con datos del Instituto Nacional de Estadística (INE), Encuesta Continua de Empleo (ECE).

Las partidas, relaciones y notas están declaradas en `codigo/modelos/c03020101.yaml` y se leen con `codigo/extraccion/modelo.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
