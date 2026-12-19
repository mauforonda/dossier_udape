# Indicadores de empleo de la población de 10 años o más, por área geográfica según condición étnico lingüística

## Qué es

Datos trimestrales de 1999 a 2025, en porcentaje, por área urbana o rural. Las categorías del cuadro están en `concepto`.

|  |  |
| --- | --- |
| Periodo | 1999–2025, trimestral (sin datos: 2004, 2010) |
| Unidad | En porcentaje |
| Territorio más detallado | nacional |
| Filas | 3465 |
| Tema | social / empleo y salarios / encuesta de hogares |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `seccion` | string | Sección de la hoja a la que pertenece la fila. Filtre por una sección en cada consulta. |
| `anio` | integer | Año (gestión). |
| `trimestre` | integer | Trimestre (1 a 4). Nulo: la fila no es de un trimestre en particular. |
| `area_geografica` | string | Área geográfica: Urbana o Rural. |
| `concepto` | string | Categoría o concepto de la fila. |
| `concepto_ruta` | string | Ruta completa de `concepto` con los grupos que la contienen, separados por ' > '. Identifica la categoría sin ambigüedad cuando el nombre se repite. |
| `nivel` | integer | Nivel de profundidad en la jerarquía (1 = más general). |
| `valor` | number | Valor publicado (en porcentaje). Nulo si la fuente no da un número. |
| `dato_faltante` | string | Por qué no hay número (según el símbolo de la fuente). Nulo cuando hay valor. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |
| `notas` | string | Identificadores de las notas al pie que se aplican a la fila, separados por comas. |

- Cada fila es un valor del cuadro, identificado por: `seccion`, `anio`, `trimestre`, `area_geografica`, `concepto`, `concepto_ruta`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Use `concepto_ruta` para filtrar sin ambigüedad cuando `concepto` se repite en distintos grupos.
- La unidad es relativa (porcentaje, índice, tasa, precio o promedio): no sume los valores entre filas.
- Una fila con `area_geografica` nulo no distingue esa dimensión: es el total o el promedio de sus categorías.
- Una fila con `trimestre` nulo es el valor del año (total, promedio o cierre, según el cuadro).

### Notas al pie

La columna `notas` indica las filas que llevan cada nota marcada; las demás valen para todo el cuadro.

- (2) Incluye las categorías: originario, intercultural, campesino, indígena.
- (*) Coeficiente de variación superior a 20%, emplearlo sólo de forma referencial.
- A partir del año 2016, las cifras oficiales de empleo provienen de la Encuesta Continua de Empleo (ECE).
- Considera factores de expansión basados en las Estimaciones y Proyecciones de Población Revisión 2025.
- (3.2) En el periodo de abril a diciembre 2020 no se dispone de datos de empleo del área Rural, y por tanto del total Bolivia, debido a la declaración de cuarentena a causa del COVID-19. A partir de enero de 2021 se dio continuidad a la captura de datos en el área Rural.
- Considera factores de expansión basados en las Estimaciones y Proyecciones de Población Revisión 2025.

### Definiciones y notas generales

- n.d.: No disponible.
- Nota: El criterio de clasificación para la condición étnico lingüística (Indígena y No Indígena) toma en cuenta tanto la pertenencia como la lengua, de manera conjunta o disyuntiva, pero entendiendo la lengua sólo en su sentido pleno: la habla y además aprendió a hablar en ella desde la niñez. Por tanto incluye a los que declararon pertenecer a algún pueblo originario y a quienes sin reconocer su pertenencia a un pueblo Indígena cumplen plenamente la condición lingüística (Pag 191; "Gama étnica y lingüística de la población boliviana"; Sistema de las Naciones Unidas en Bolivia - Ramiro Molina B. y Xavier Albó C.; Enero 2006). En la encuesta de hogares 2011 se modificó la pregunta de auto pertenencia que se incluía en las encuestas de hogares. En este caso, se indaga específicamente sobre la pertenencia (adscripción) a alguna nación o pueblo indígena originario campesino, a diferencia de "se considera perteneciente a alguno de los pueblos indígena originarios listados en la encuesta". Por lo tanto, la clasificación de indígena y no indígena NO PUEDE SER COMPARADA CON LA SERIE ANTERIOR. En la Encuesta Continua de Empleo (ECE), de las tres preguntas que contempla CEL, sólo incluye la pregunta de Pertenencia a una Nación o Pueblo Indígena, Originario Campesino.
- Definición de Indicadores: Donde:
- Índice de carga económica se calcula como: ICE=PEI/PEA*100 PT: Población Total
- Tasa de Oferta Potencial se calcula como: TOP=PET/PT*100 PET: Población en Edad de Trabajar
- Tasa Bruta de Participación se calcula como: TBP=PEA/PT*100 PEA: Población Económicamente Activa
- Tasa de Cesantía se calcula como: TC=DC/PEA*100 PEI: Población Económicamente Inactiva
- Tasa de Dependencia se calcula como: TD=((PT-PO)/PO) PO: Población Ocupada
- Tasa de Desempleo Abierto se calcula como: TDA=PDA/PEA*100 PDA: Población Desempleada Abierta
- Tasa Global de Participación se calcula como: TGP=PEA/PET*100 DC: Desempleada Cesante

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Tasa Bruta de Participación (TBP)» (Urbana):

```sql
select anio, trimestre, valor
from 'datos/social/empleo_y_salarios/indicadores_empleo_poblacion_10_anos_o_mas_area_geografica_condicion/datos.parquet'
where seccion = 'INDICADORES DE EMPLEO DE LA POBLACIÓN DE 14 AÑOS O MÁS, POR ÁREA GEOGRÁFICA SEGÚN CONDICIÓN ÉTNICO LINGÜÍSTICA'
  and area_geografica = 'Urbana'
  and concepto_ruta = 'Tasa Bruta de Participación (TBP)'
  and es_agregado = true
  and trimestre is not null
order by anio, trimestre;
```

Comparar por `concepto_ruta` en 2025, trimestre 4:

```sql
select concepto_ruta, valor
from 'datos/social/empleo_y_salarios/indicadores_empleo_poblacion_10_anos_o_mas_area_geografica_condicion/datos.parquet'
where seccion = 'INDICADORES DE EMPLEO DE LA POBLACIÓN DE 14 AÑOS O MÁS, POR ÁREA GEOGRÁFICA SEGÚN CONDICIÓN ÉTNICO LINGÜÍSTICA'
  and area_geografica = 'Urbana'
  and not es_agregado
  and concepto_ruta is not null
  and anio = 2025
  and trimestre = 4
order by valor desc;
```

Listar valores de `concepto_ruta`:

```sql
select distinct concepto_ruta, nivel
from 'datos/social/empleo_y_salarios/indicadores_empleo_poblacion_10_anos_o_mas_area_geografica_condicion/datos.parquet'
order by 1;
```

## Categorías

### `seccion`

- INDICADORES DE EMPLEO DE LA POBLACIÓN DE 10 AÑOS O MÁS, POR ÁREA GEOGRÁFICA SEGÚN CONDICIÓN ÉTNICO LINGÜÍSTICA
- INDICADORES DE EMPLEO DE LA POBLACIÓN DE 14 AÑOS O MÁS, POR ÁREA GEOGRÁFICA SEGÚN CONDICIÓN ÉTNICO LINGÜÍSTICA

### `concepto` y su jerarquía (`concepto_ruta`)

24 categorías.

- Índice de Carga Económica (ICE)
  - Indígenas
  - No indígenas
- Tasa de Oferta Potencial (TOP)
  - Indígenas
  - No indígenas
- Tasa Bruta de Participación (TBP)
  - Indígenas
  - No indígenas
- Tasa de Cesantía (TC)
  - Indígenas
  - No indígenas
- Tasa de Dependencia (TD)
  - Indígenas
  - No indígenas
- Tasa de Desempleo Abierto (TDA)
  - Indígenas
  - No indígenas
- Tasa Global de Participación (TGP)
  - Indígenas
  - No indígenas
- Tasa de Desocupación (TD)
  - Indígenas
  - No indígenas

## De dónde viene

Cuadro `c03020103` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03020103.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Elaborado con datos del Instituto Nacional de Estadística (INE), Encuesta de Hogares - Programa Medición de Condiciones de Vida, Noviembre-Diciembre de 1999,2000,2001 y 2002 y Encuesta de Hogares 2003-2004, 2005, 2006, 2007, 2008, 2009, 2011, 2012 , 2013, 2014, 2015.
- Fuente: Elaborado con datos del Instituto Nacional de Estadística (INE), Encuesta Continua de Empleo (ECE).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
