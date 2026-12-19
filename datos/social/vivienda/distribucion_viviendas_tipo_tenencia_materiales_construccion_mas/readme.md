# Distribución de viviendas según tipo, tenencia y materiales de construcción más utilizados, por año y área geográfica

## Qué es

Datos anuales de 1992 a 2025, en porcentaje, por área urbana o rural. Las categorías del cuadro están en `concepto`.

|  |  |
| --- | --- |
| Periodo | 1992–2025, anual (sin datos: 1993, 1994, 1995, 1998, 2003, 2004, 2010, 2020) |
| Unidad | En porcentaje |
| Territorio más detallado | nacional |
| Filas | 2940 |
| Tema | social / vivienda / vivienda y servicios básicos |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `seccion` | string | Sección de la hoja a la que pertenece la fila. Filtre por una sección en cada consulta. |
| `anio` | integer | Año (gestión). |
| `periodo` | string | Periodo tal como lo escribe la fuente cuando no es un año, mes o trimestre simple. |
| `area_geografica` | string | Área geográfica: Urbana o Rural. |
| `concepto` | string | Categoría o concepto de la fila. |
| `concepto_ruta` | string | Ruta completa de `concepto` con los grupos que la contienen, separados por ' > '. Identifica la categoría sin ambigüedad cuando el nombre se repite. |
| `nivel` | integer | Nivel de profundidad en la jerarquía (1 = más general). |
| `valor` | number | Valor publicado (en porcentaje). Nulo si la fuente no da un número. |
| `dato_faltante` | string | Por qué no hay número (según el símbolo de la fuente). Nulo cuando hay valor. |
| `preliminar` | boolean | Verdadero si la fuente marca el dato como preliminar y puede revisarlo. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |
| `notas` | string | Identificadores de las notas al pie que se aplican a la fila, separados por comas. |

- Cada fila es un valor del cuadro, identificado por: `seccion`, `anio`, `periodo`, `area_geografica`, `concepto`, `concepto_ruta`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Use `concepto_ruta` para filtrar sin ambigüedad cuando `concepto` se repite en distintos grupos.
- La unidad es relativa (porcentaje, índice, tasa, precio o promedio): no sume los valores entre filas.
- `area_geografica` nulo: la fila no se desglosa por esa dimensión; es total solo si `es_agregado = true`.

### Notas al pie

La columna `notas` indica las filas que llevan cada nota marcada; las demás valen para todo el cuadro.

- (1) Incluye locales no destinados para habitación.
- (2) Incluye a las viviendas que se encuentran en proceso de pago.
- (*) Información recalculada con las bases de datos que contienen factores de expansión en base al Censo de Población y Vivienda 2012.
- (3) Nueva categoría a partir del año 2022.

### Definiciones y notas generales

- n.d.: No disponible.
- Nota: A partir de la gestión 2016 hasta 2021, el cálculo de porcentajes incorpora los nuevos factores de expansión.
- Nota: La serie desde 2016 hasta 2024 se actualizó utilizando los nuevos factores de expansión.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Material en el piso» (DISTRIBUCIÓN DE VIVIENDAS SEGÚN TIPO, TENENCIA Y MATERIALES…):

```sql
select anio, periodo, valor, preliminar
from 'datos/social/vivienda/distribucion_viviendas_tipo_tenencia_materiales_construccion_mas/datos.parquet'
where seccion = 'DISTRIBUCIÓN DE VIVIENDAS SEGÚN TIPO, TENENCIA Y MATERIALES DE CONSTRUCCIÓN MÁS UTILIZADOS EN PAREDES, TECHOS Y PISOS, POR AÑO Y ÁREA GEOGRÁFICA:'
  and area_geografica is null
  and concepto_ruta = 'Material en el piso'
  and es_agregado = true
order by anio, periodo;
```

Listar valores de `concepto_ruta`:

```sql
select distinct concepto_ruta, nivel
from 'datos/social/vivienda/distribucion_viviendas_tipo_tenencia_materiales_construccion_mas/datos.parquet'
order by 1;
```

## Categorías

### `seccion`

- DISTRIBUCIÓN DE VIVIENDAS SEGÚN TIPO, TENENCIA Y MATERIALES DE CONSTRUCCIÓN MÁS UTILIZADOS, POR AÑO Y ÁREA GEOGRÁFICA
- DISTRIBUCIÓN DE VIVIENDAS SEGÚN TIPO, TENENCIA Y MATERIALES DE CONSTRUCCIÓN MÁS UTILIZADOS EN PAREDES, TECHOS Y PISOS, POR AÑO Y ÁREA GEOGRÁFICA:

### `periodo`

- CNPV-1992
- CNPV-2001
- 2003-2004

### `concepto` y su jerarquía (`concepto_ruta`)

36 categorías.

- Tipo de vivienda
  - Casa/choza/pahuichi
  - Departamento
  - Habitación(es) suelta
  - Vivienda improvisada o vivienda móvil
- Tenencia de vivienda
  - Alquilada
  - Propia
  - En contrato anticrético y mixto
  - Cedida por servicios
  - Cedida por parentesco
  - Otro
- Material en la pared
  - Ladrillo/bloques de cemento/hormigón
  - Adobe o tapial
  - Tabique / quinche
  - Piedra
  - Madera
  - Caña/palma/troncos
  - Otro
- Material en el techo
  - Calamina o plancha
  - Tejas (cemento, arcilla, fibrocemento)
  - Losa de hormigón armado
  - Paja/caña/palma/barro
  - Otro
- Material en el piso
  - Tierra
  - Parquet/machihembre
  - Tablones de madera
  - Cemento
  - Mosaico/baldosas/cerámica
  - Ladrillo
  - Alfombra/tapizón
  - Otro
  - Piso flotante

## De dónde viene

Cuadro `c03050102` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03050102.htm). Actualizado en la fuente el 2026-10-01; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Instituto Nacional de Estadística (INE), Censo Nacional de Población y Vivienda (CNPV) 1992, Encuesta Nacional de Empleo Junio-1996 y 1997, Encuesta de Hogares - Programa Medición de Condiciones de Vida, Noviembre-Diciembre de 1999, 2000 y 2001.
- Fuente: Instituto Nacional de Estadística (INE), Censo Nacional de Población y Vivienda (CNPV) 2001, Encuesta de Hogares - Programa Medición de Condiciones de Vida, Noviembre-Diciembre de 2002, Encuesta de Hogares 2003 - 2004, 2005, 2006 y 2007.
- Fuente: Instituto Nacional de Estadística (INE), Encuesta de Hogares 2008, 2009, 2011, 2012, 2013 y 2014.
- Fuente: Instituto Nacional de Estadística (INE), Encuesta de Hogares 2015, 2016, 2017, 2018, 2019, 2020 y 2021.
- Fuente: Instituto Nacional de Estadística (INE), Encuesta de Hogares 2022, 2023, 2'24 y 2025.

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
