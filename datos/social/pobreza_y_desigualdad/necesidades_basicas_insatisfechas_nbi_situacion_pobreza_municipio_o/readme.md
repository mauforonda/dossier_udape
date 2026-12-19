# Necesidades básicas insatisfechas (NBI) por situación de pobreza, según municipio o territorio indígena originario campesino

## Qué es

Datos anuales de 2001 a 2024, en personas; porcentaje, por departamento, provincia y municipio. Las categorías del cuadro están en `medida`.

|  |  |
| --- | --- |
| Periodo | 2001–2024, anual (sin datos: 2002, 2003, 2004, 2005, 2006, 2007, 2008, 2009, 2010, 2011, 2013, 2014, 2015, 2016, 2017…) |
| Unidad | En personas; Porcentaje |
| Territorio más detallado | municipio |
| Filas | 9531 |
| Tema | social / pobreza y desigualdad / necesidades básicas insatisfechas a nivel municipal |
| Detalle que declara la fuente | (En personas y porcentaje) (Censos 2001, 2012, 2024) |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `periodo` | string | Periodo tal como lo escribe la fuente cuando no es un año, mes o trimestre simple. |
| `departamento` | string | Departamento de Bolivia. |
| `provincia` | string | Provincia, con el nombre que usa la fuente. |
| `municipio` | string | Municipio o autonomía indígena, con el nombre que usa la fuente. |
| `medida` | string | Encabezado de columna del cuadro: qué mide el valor. Los niveles se separan con ' > '. |
| `unidad` | string | Unidad del valor de la fila. |
| `valor` | number | Valor publicado. Nulo si la fuente no da un número. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |
| `notas` | string | Identificadores de las notas al pie que se aplican a la fila, separados por comas. |

- Cada fila es un valor del cuadro, identificado por: `anio`, `periodo`, `departamento`, `provincia`, `municipio`, `medida`, `unidad`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Para sumar, filtre `es_agregado = false`.
- El cuadro mezcla unidades: filtre por `unidad` antes de comparar o sumar.
- Las filas con `departamento` nulo son del ámbito nacional (total o promedio publicado por la fuente); no las sume con las de los departamentos.

### Notas al pie

La columna `notas` indica las filas que llevan cada nota marcada; las demás valen para todo el cuadro.

- No incluye a las personas que residen en viviendas colectivas (cuarteles, hospitales y otros), las que residen habitualmente en el exterior, personas que el día del Censo fueron empadronadas en la calle y aquellas que no proporcionaron información en alguna de las preguntas utilizadas en la metodología de medición.
- (2) Información actualizada a 343 municipios o autonomías indígena orginario campesinas.
- No corresponde a la definición de "Población en situación de pobreza moderada" ni "Población en situación de pobreza extrema", que son categorías de la metodología de Línea de Pobreza.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Población en viviendas particulares (estudiada)»:

```sql
select anio, periodo, valor
from 'datos/social/pobreza_y_desigualdad/necesidades_basicas_insatisfechas_nbi_situacion_pobreza_municipio_o/datos.parquet'
where departamento is null
  and provincia is null
  and municipio is null
  and medida = 'Población en viviendas particulares (estudiada)'
  and unidad = 'En personas'
  and es_agregado = true
order by anio, periodo;
```

Comparar por `departamento` en 2024:

```sql
select departamento, valor
from 'datos/social/pobreza_y_desigualdad/necesidades_basicas_insatisfechas_nbi_situacion_pobreza_municipio_o/datos.parquet'
where medida = 'Población en viviendas particulares (estudiada)'
  and unidad = 'En personas'
  and provincia is null
  and municipio is null
  and departamento is not null
  and anio = 2024
  and periodo is null
order by valor desc;
```

## Categorías

### `periodo`

- CENSO NACIONAL DE POBLACIÓN Y VIVIENDA 2001
- CENSO NACIONAL DE POBLACIÓN Y VIVIENDA 2012

### `medida`

- Población en viviendas particulares (estudiada)
- Porcentaje de Población en situación de NBI (%)
- Población por situación de pobreza > No Pobre > Total No Pobre
- Población por situación de pobreza > No Pobre > Necesidades Básicas Satisfechas
- Población por situación de pobreza > No Pobre > Umbral
- Población por situación de pobreza > Pobre > Total Pobre
- Población por situación de pobreza > Pobre > Moderada
- Población por situación de pobreza > Pobre > Indigente
- Población por situación de pobreza > Pobre > Marginal

### `unidad`

- En personas
- porcentaje

## De dónde viene

Cuadro `c03060801` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03060801.htm). Actualizado en la fuente el 2026-10-01; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Instituto Nacional de Estadística (INE) - Unidad de Análisis de Políticas Sociales y Económicas (UDAPE).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
