# Líneas de pobreza y pobreza extrema según departamento y área y ciudad

## Qué es

Datos de 1989 a 2025. Cuadro contable en dos tablas, con partidas y relaciones comprobadas con los valores publicados.

|  |  |
| --- | --- |
| Periodo | 1989–2025, anual |
| Unidad | No declarada por la fuente |
| Territorio más detallado | nacional |
| Tema | social / pobreza y desigualdad / líneas de pobreza y pobreza extrema |

### Tablas

- **Líneas de pobreza por departamento (1989–2018)** ([`por_departamento.parquet`](por_departamento.parquet), 1989–2018). Líneas de pobreza y de pobreza extrema en bolivianos por persona al mes, por área y departamento, para cada periodo de encuesta de 1989 a 2018.
- **Líneas de pobreza por área y ciudad (desde 2016)** ([`por_ciudad.parquet`](por_ciudad.parquet), 2016–2025). Líneas de pobreza y de pobreza extrema en bolivianos por persona al mes, por área y ciudad capital, desde 2016.

### Notas de la fuente

- n.d. No disponible
- Nota: Actualizado con precios promedio e índice de no alimentos del IPC para las 9 ciudades capitales, la ciudad de El Alto, Resto Urbano para los años 2016 al 2019 (2016=100) y con base a valores unitarios de la sección de gastos alimentarios de la Encuesta de Hogares para la canasta Rural.

## Cómo usarlo

- Cuadro contable: sus partidas no forman un árbol de sumas. Hay saldos con signo, resultados en cadena y detalles parciales; use las relaciones declaradas en cada tabla.
- Cada tabla tiene su propio archivo parquet. No combine tablas distintas: usan metodologías o estructuras diferentes.
- Cada fila es un valor identificado por `anio`, `variable` y las demás columnas de `primaryKey`. Fije o agrupe todas esas columnas en cada consulta.
- Para sumar o descomponer, use las relaciones de la tabla (expresiones SQL válidas sobre la tabla pivotada por `variable`, como muestran las consultas de ejemplo).
- Tipo de cada variable: «partida» no se descompone en el cuadro; «total o saldo» se obtiene de otras partidas (el paquete guarda el valor publicado); «detalle parcial» cubre solo parte de su total; «indicador» es un cociente o porcentaje y no se suma.

### Advertencias

- En «Líneas de pobreza por área y ciudad (desde 2016)»: Las dos tablas tienen 2016, 2017 y 2018 con estructuras distintas (departamentos o ciudades). No las combine.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Línea de pobreza (Bs por persona al mes)» en la tabla «Líneas de pobreza por departamento (1989–2018)»:

```sql
select anio, lugar, periodo, valor, preliminar
from 'datos/social/pobreza_y_desigualdad/lineas_pobreza_pobreza_extrema_departamento_area_ciudad/por_departamento.parquet'
where variable = 'linea_pobreza'
order by all;
```

Serie de «Línea de pobreza (Bs por persona al mes)» en la tabla «Líneas de pobreza por área y ciudad (desde 2016)»:

```sql
select anio, lugar, periodo, valor, preliminar
from 'datos/social/pobreza_y_desigualdad/lineas_pobreza_pobreza_extrema_departamento_area_ciudad/por_ciudad.parquet'
where variable = 'linea_pobreza'
order by all;
```

## Contenido de las tablas

### Líneas de pobreza por departamento (1989–2018)

Archivo [`por_departamento.parquet`](por_departamento.parquet), con 682 valores de 1989 a 2018. Cada valor se identifica por `anio`, `variable`, `lugar`, `periodo`.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año. |
| `variable` | string | Partida del cuadro. Su nombre y tipo están en la lista de partidas (`x-variables`). |
| `lugar` | string | Desglose de la partida por `lugar`. Sus valores se listan debajo. |
| `periodo` | string | Desglose por `periodo`, que en la hoja va en las columnas. Sus valores se listan debajo. |
| `valor` | number | Valor publicado en la unidad del paquete. |
| `preliminar` | boolean | La fuente marca el año como preliminar. |

Valores de `lugar`: `rural` (Área rural), `urbana` (Área urbana), `chuquisaca` (Chuquisaca), `la_paz` (La Paz), `cochabamba` (Cochabamba), `oruro` (Oruro), `potosi` (Potosí), `tarija` (Tarija), `santa_cruz` (Santa Cruz), `beni` (Beni), `pando` (Pando), `el_alto` (El Alto).

Valores de `periodo`: `Dic. 2000`, `Ene.89`, `May-Oct.93`, `May-Oct.94`, `May. 96`, `May.95`, `Mayo-04-Oct04`, `Nov-Dic 2005`, `Nov-Dic 2006`, `Nov-Dic 2007`, `Nov-Dic 2008`, `Nov-Dic 2009`, `Nov-Dic 2011`, `Nov-Dic 2016`, `Nov-Dic 2017`, `Nov-Dic 2018`, `Nov-Dic. 2002`, `Nov03-Abr. 04`, `Oct-Nov 2012`, `Oct-Nov 2013`, `Oct-Nov 2014`, `Oct-Nov 2015`, `Oct-Nov. 2001`, `Oct. 96`, `Oct. 97`, `Oct. 99`, `Oct.90`, `Oct.91`, `Oct.92`.

Notas de la fuente:

- Serie construida en base a la Canasta Básica Alimentaria 1990 para el área Urbana y 1997 para el área Rural.
- El dato para área Urbana corresponde al promedio ponderado del valor de las líneas.
- Serie construida con la Canasta Básica Alimentaria 2015-2016 para las áreas urbana y rural. Contempla los factores de expansión basados en las Estimaciones y Proyecciones Revisión 2025.

#### Partidas

| Nombre | Variable | Tipo | `lugar` | Notas |
| --- | --- | --- | --- | --- |
| Línea de pobreza (Bs por persona al mes) | `linea_pobreza` | indicador | Área rural, Área urbana, Chuquisaca, La Paz, Cochabamba, Oruro, Potosí, Tarija, Santa Cruz, Beni, Pando, El Alto |  |
| Línea de pobreza extrema (Bs por persona al mes) | `linea_pobreza_extrema` | indicador | Área rural, Área urbana, Chuquisaca, La Paz, Cochabamba, Oruro, Potosí, Tarija, Santa Cruz, Beni, Pando, El Alto |  |

### Líneas de pobreza por área y ciudad (desde 2016)

Archivo [`por_ciudad.parquet`](por_ciudad.parquet), con 260 valores de 2016 a 2025. Cada valor se identifica por `anio`, `variable`, `lugar`, `periodo`.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año. |
| `variable` | string | Partida del cuadro. Su nombre y tipo están en la lista de partidas (`x-variables`). |
| `lugar` | string | Desglose de la partida por `lugar`. Sus valores se listan debajo. |
| `periodo` | string | Desglose por `periodo`, que en la hoja va en las columnas. Sus valores se listan debajo. |
| `valor` | number | Valor publicado en la unidad del paquete. |
| `preliminar` | boolean | La fuente marca el año como preliminar. |

Valores de `lugar`: `rural` (Área rural), `urbana` (Área urbana (promedio ponderado)), `sucre` (Sucre), `la_paz` (La Paz), `cochabamba` (Cochabamba), `oruro` (Oruro), `potosi` (Potosí), `tarija` (Tarija), `santa_cruz` (Santa Cruz de la Sierra), `trinidad` (Trinidad), `cobija` (Cobija), `el_alto` (El Alto), `resto_urbano` (Resto urbano).

Valores de `periodo`: `2016`, `2017`, `2018`, `2019`, `2020`, `2021`, `2022`, `2023`, `2024`, `2025`.

#### Partidas

| Nombre | Variable | Tipo | `lugar` | Notas |
| --- | --- | --- | --- | --- |
| Línea de pobreza (Bs por persona al mes) | `linea_pobreza` | indicador | Área rural, Área urbana (promedio ponderado), Sucre, La Paz, Cochabamba, Oruro, Potosí, Tarija, Santa Cruz de la Sierra, Trinidad, Cobija, El Alto, Resto urbano |  |
| Línea de pobreza extrema (Bs por persona al mes) | `linea_pobreza_extrema` | indicador | Área rural, Área urbana (promedio ponderado), Sucre, La Paz, Cochabamba, Oruro, Potosí, Tarija, Santa Cruz de la Sierra, Trinidad, Cobija, El Alto, Resto urbano |  |

## De dónde viene

Es el cuadro `c03060401` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03060401.htm). La fuente lo actualizó el 2026-10-01 y se descargó el 2026-11-29.

El cuadro cita:

- Fuente: Elaborado con datos del Instituto Nacional de Estadística (INE), Encuesta de Presupuestos Familiares 1990, Encuesta de EVI-FIS 1997, Encuesta de Hogares Programa Medición de Condiciones de Vida Noviembre-Diciembre de 1999, 2000, 2001 y 2002 y Encuesta de Hogares 2003-2004, 2005, 2006, 2007, 2008, 2009, 2011, 2012, 2013, 2014, 2015.
- Fuente: Elaborado con datos del Instituto Nacional de Estadística (INE), Encuesta de Presupuestos Familiares 1990, Encuesta de EVI-FIS 1997, Encuesta de Hogares Programa Medición de Condiciones de Vida Noviembre-Diciembrede 1999, 2000, 2001 y 2002 y Encuesta de Hogares 2003-2004, 2005, 2006, 2007, 2008, 2009, 2011, 2012, 2013, 2014, 2015, 2016, 2017, 2018.
- Fuente: Elaborado con datos del Instituto Nacional de Estadística (INE), Encuesta de Presupuestos Familiares 2015-2016

Las partidas, relaciones y notas están declaradas en `codigo/modelos/c03060401.yaml` y se leen con `codigo/extraccion/modelo.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
