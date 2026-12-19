# Indicadores de empleo de la población de 10 años o más, por área geográfica según sexo

## Qué es

Datos trimestrales de 1996 a 2025, en porcentaje, por área urbana o rural y sexo. Las categorías del cuadro están en `concepto`, `medida`.

|  |  |
| --- | --- |
| Periodo | 1996–2025, trimestral (sin datos: 1998, 2004, 2010) |
| Unidad | En porcentaje |
| Territorio más detallado | nacional |
| Filas | 3591 |
| Tema | social / empleo y salarios / encuesta de hogares |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `seccion` | string | Sección de la hoja a la que pertenece la fila. Filtre por una sección en cada consulta. |
| `anio` | integer | Año (gestión). |
| `trimestre` | integer | Trimestre (1 a 4). Nulo: la fila no es de un trimestre en particular. |
| `area_geografica` | string | Área geográfica: Urbana o Rural. |
| `sexo` | string | Sexo: Hombres o Mujeres. |
| `concepto` | string | Categoría o concepto de la fila. |
| `medida` | string | Encabezado de columna del cuadro: qué mide el valor. Los niveles se separan con ' > '. |
| `valor` | number | Valor publicado (en porcentaje). Nulo si la fuente no da un número. |
| `dato_faltante` | string | Por qué no hay número (según el símbolo de la fuente). Nulo cuando hay valor. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |
| `notas` | string | Identificadores de las notas al pie que se aplican a la fila, separados por comas. |

- Cada fila es un valor del cuadro, identificado por: `seccion`, `anio`, `trimestre`, `area_geografica`, `sexo`, `concepto`, `medida`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- La unidad es relativa (porcentaje, índice, tasa, precio o promedio): no sume los valores entre filas.
- Una fila con `area_geografica` nulo no distingue esa dimensión: es el total o el promedio de sus categorías.
- `sexo` nulo: la fila no se desglosa por esa dimensión; es total solo si `es_agregado = true`.
- Una fila con `trimestre` nulo es el valor del año (total, promedio o cierre, según el cuadro).

### Notas al pie

La columna `notas` indica las filas que llevan cada nota marcada; las demás valen para todo el cuadro.

- (*) Coeficiente de variación superior a 20%, emplearlo sólo de forma referencial.
- A partir del año 2016, las cifras oficiales de empleo provienen de la Encuesta Continua de Empleo (ECE). Las cifras comparables con la anterior serie corresponden al último trimestre de los años 2016, 2017 y 2018.
- A partir del año 2016, las cifras oficiales de empleo provienen de la Encuesta Continua de Empleo (ECE).
- Considera factores de expansión basados en las Estimaciones y Proyecciones de Población Revisión 2025.
- (3.2) En el periodo de abril a diciembre 2020 no se dispone de datos de empleo del área Rural, y por tanto del total Bolivia, debido a la declaración de cuarentena a causa del COVID-19. A partir de enero de 2021 se dio continuidad a la captura de datos en el área Rural.
- Considera factores de expansión basados en las Estimaciones y Proyecciones de Población Revisión 2025.

### Definiciones y notas generales

- n.d.: No disponible.
- Definición de Indicadores: Donde:
- Índice de Carga Económica se calcula como: ICE=PEI/PEA*100 PT: Población Total
- Tasa de Oferta Potencial se calcula como: TOP=PET/PT*100 PET: Población en Edad de Trabajar
- Tasa Bruta de Participación se calcula como: TBP=PEA/PT*100 PEA: Población Económicamente Activa
- Tasa de Cesantía se calcula como: TC=DC/PEA*100 PEI: Población Económicamente Inactiva
- Tasa de Dependencia se calcula como: TD=((PT-PO)/PO) PO: Población Ocupada
- Tasa de Desocupación se calcula como: TDA=PDA/PEA*100 PDA: Población Desempleada Abierta
- Tasa Global de Participación se calcula como: TGP=PEA/PET*100 DC: Desempleada Cesante

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Tasa Bruta de Participación (TBP)» (Urbana):

```sql
select anio, trimestre, valor
from 'datos/social/empleo_y_salarios/indicadores_empleo_poblacion_10_anos_o_mas_area_geografica_sexo/datos.parquet'
where seccion = 'INDICADORES DE EMPLEO DE LA POBLACIÓN DE 14 AÑOS O MÁS POR ÁREA GEOGRÁFICA SEGÚN SEXO'
  and area_geografica = 'Urbana'
  and sexo is null
  and concepto = 'Tasa Bruta de Participación (TBP)'
  and medida is null
  and es_agregado = true
  and trimestre is not null
order by anio, trimestre;
```

Listar valores de `concepto`:

```sql
select distinct concepto
from 'datos/social/empleo_y_salarios/indicadores_empleo_poblacion_10_anos_o_mas_area_geografica_sexo/datos.parquet'
order by 1;
```

## Categorías

### `seccion`

- INDICADORES DE EMPLEO DE LA POBLACIÓN DE 10 AÑOS O MÁS, POR ÁREA GEOGRÁFICA SEGÚN SEXO
- INDICADORES DE EMPLEO DE LA POBLACIÓN DE 14 AÑOS O MÁS POR ÁREA GEOGRÁFICA SEGÚN SEXO

### `concepto`

- Índice de Carga Económica (ICE)
- Tasa de Oferta Potencial (TOP)
- Tasa Bruta de Participación (TBP)
- Tasa de Cesantía (TC)
- Tasa de Dependencia (TD)
- Tasa de Desempleo Abierto (TDA)
- Tasa Global de Participación (TGP)
- Tasa de Desocupación (TD)

### `medida`

- Grupo de columnas 1
- Grupo de columnas 2

## De dónde viene

Cuadro `c03020102` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03020102.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Elaborado con datos del Instituto Nacional de Estadística (INE), Encuesta Nacional de Empleo, Nov 1996 y 1997; Encuesta de Hogares - Programa Medición de Condiciones de Vida, Noviembre-Diciembre de 1999,2000,2001 y 2002 y Encuesta de Hogares 2003-2004, 2005, 2006, 2007, 2008, 2009, 2011, 2012 , 2013, 2014, 2015.
- Fuente: Elaborado con datos del Instituto Nacional de Estadística (INE), Encuesta Continua de Empleo (ECE).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
