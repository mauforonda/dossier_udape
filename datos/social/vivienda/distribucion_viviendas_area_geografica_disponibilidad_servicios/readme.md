# Distribución de viviendas por área geográfica, según disponibilidad de servicios básicos

## Qué es

Datos anuales de 1992 a 2025, en porcentaje, por área urbana o rural. Las categorías del cuadro están en `concepto`.

|  |  |
| --- | --- |
| Periodo | 1992–2025, anual (sin datos: 1993, 1994, 1995, 1998, 2003, 2004, 2010) |
| Unidad | En porcentaje |
| Territorio más detallado | nacional |
| Filas | 3489 |
| Tema | social / vivienda / vivienda y servicios básicos |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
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

- Cada fila es un valor del cuadro, identificado por: `anio`, `periodo`, `area_geografica`, `concepto`, `concepto_ruta`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Use `concepto_ruta` para filtrar sin ambigüedad cuando `concepto` se repite en distintos grupos.
- La unidad es relativa (porcentaje, índice, tasa, precio o promedio): no sume los valores entre filas.
- `area_geografica` nulo: la fila no se desglosa por esa dimensión; es total solo si `es_agregado = true`.

### Notas al pie

La columna `notas` indica las filas que llevan cada nota marcada; las demás valen para todo el cuadro.

- (1) Los datos correspondientes a la gestión 1996 y 1997, incluyen abastecimiento de agua por pileta pública.
- (2) Los datos correspondientes a la gestión 1996 y 1997, incluyen abastecimiento de agua por pozo o noria sin bomba.
- (3) Los datos correspondientes a la gestión 1996 y 1997, incluyen abastecimiento de agua por lago, laguna y curiche.
- (4) Si el abastecimiento se realiza por fuentes distintas a las anteriormente mencionadas. Ej: agua de lluvia.
- (5.1) Para las gestiones 2000-2004 se utiliza una sola pregunta "tiene el hogar servicio de teléfono fijo o celular". Para las gestiones 2005-2011 se pregunta por separado " tiene servicio telefónico fijo" y "tiene servicio telefónico celular". Para las gestiones 2012-2016, la pregunta sobre telefonía fija está relacionada al hogar y la pregunta sobre telefonía celular a cada uno de los miembros del hogar.
- (5.2) Para las gestiones 2000-2004 se utiliza una sola pregunta "tiene el hogar servicio de teléfono fijo o celular". Para las gestiones 2005-2011 se pregunta por separado " tiene servicio telefónico fijo" y "tiene servicio telefónico celular". Desde la getión 2012, la pregunta sobre telefonía fija está relacionada al hogar y la pregunta sobre telefonía celular a cada uno de los miembros del hogar.
- (6.1) Para las gestiones 2012, 2013, 2014 se cambiaron las preguntas de agua y saneamiento básico, razón por la cual las categorías difieren de los años anteriores.
- (6.2) Desde la gestón 2012 se cambiaron las preguntas de agua y saneamiento básico, razón por la cual las categorías difieren de los años anteriores.
- (*) Información recalculada con las bases de datos que contienen factores de expansión en base al Censo de Población y Vivienda 2012.
- (7) Se incorporó "cosecha de agua" como nueva categoría dentro de la procedencia de agua a partir de la Encueta de Hogares del año 2018.
- (8) A partir de la gestión 2022 la categoría "Pozo protegido" incorpora las opciones de respuesta "pozo perforado o entubado, con bomba" y "pozo protegido, con bomba".

### Definiciones y notas generales

- n.d.: No disponible.
- Nota: A partir del año 2016 se consideran factores de expansión basados en las Estimaciones y Proyecciones de Población Revisión 2025.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Desagüe del servicio sanitario»:

```sql
select anio, periodo, valor, preliminar
from 'datos/social/vivienda/distribucion_viviendas_area_geografica_disponibilidad_servicios/datos.parquet'
where area_geografica is null
  and concepto_ruta = 'Desagüe del servicio sanitario'
  and es_agregado = true
order by anio, periodo;
```

Listar valores de `concepto_ruta`:

```sql
select distinct concepto_ruta, nivel
from 'datos/social/vivienda/distribucion_viviendas_area_geografica_disponibilidad_servicios/datos.parquet'
order by 1;
```

## Categorías

### `periodo`

- CNPV 1992
- CNPV-2001
- 2003-2004

### `concepto` y su jerarquía (`concepto_ruta`)

46 categorías.

- Procedencia de agua
  - Red por cañería hasta la edificación
  - Pileta pública
  - Pozo o noria con bomba
  - Pozo o noria sin bomba
  - Río, vertiente, acequia
  - Lago, laguna, curiche
  - Carro repartidor (aguatero)
  - Otro
  - Pozo protegido
  - Pozo no protegido
  - Cosecha de agua
- Distribución de agua por cañería
  - Dentro de la vivienda
  - Fuera de la vivienda
  - No tiene distribución de agua por cañería
- Disponibilidad de servicio sanitario
  - Si tiene (c/s descarga instantánea)
  - No tiene
- Uso del servicio sanitario
  - Privado
  - Compartido
  - No tiene servicio sanitario
- Desagüe del servicio sanitario
  - Alcantarillado
  - Cámara Séptica
  - Pozo ciego
  - Superficie (calle, río)
  - No tiene baño
  - Pozo de absorción
  - Otro
  - Baño sin descarga de agua
- Energía eléctrica
  - Tiene
  - No tiene
- Combustible utilizado para cocinar
  - Leña
  - Guano, bosta o taquia
  - Kerosene
  - Gas (garrafa o por cañería)
  - Otro
  - Electricidad
  - No cocina
- Servicio telefónico (fijo o móvil)
  - Si tiene
  - No tiene

## De dónde viene

Cuadro `c03050101` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03050101.htm). Actualizado en la fuente el 2026-10-01; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Instituto Nacional de Estadística (INE), Censo Nacional de Población y Vivienda (CNPV) 1992, Encuesta Nacional de Empleo Junio-1996 y 1997, Encuesta de Hogares - Programa Medición de Condiciones de Vida, Noviembre-Diciembre de 1999, 2000 y 2001.
- Fuente: Instituto Nacional de Estadística (INE), Censo Nacional de Población y Vivienda (CNPV) 2001, Encuesta de Hogares - Programa Medición de Condiciones de Vida, Noviembre-Diciembre de 2002, Encuesta de Hogares 2003 - 2004, 2005, 2006 y 2007.
- Fuente: Instituto Nacional de Estadística (INE), Encuesta de Hogares 2008, 2009, 2011, 2012, 2013 y 2014.
- Fuente: Instituto Nacional de Estadística (INE), Encuesta de Hogares 2015, 2016, 2017, 2018, 2019 y 2020.
- Fuente: Instituto Nacional de Estadística (INE), Encuesta de Hogares 2021, 2022, 2023, 2024 y 2025.

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
