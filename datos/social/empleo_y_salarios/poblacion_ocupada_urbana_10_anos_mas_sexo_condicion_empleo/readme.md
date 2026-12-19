# Población ocupada urbana de 10 años y más, según sexo y condición de empleo

## Qué es

Datos trimestrales de 1996 a 2025, en porcentaje, por área urbana o rural y sexo. Las categorías del cuadro están en `indicador`.

|  |  |
| --- | --- |
| Periodo | 1996–2025, trimestral (sin datos: 1998, 2004, 2010) |
| Unidad | En porcentaje |
| Territorio más detallado | nacional |
| Filas | 1332 |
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
| `indicador` | string | Indicador de la fila. |
| `valor` | number | Valor publicado (en porcentaje). Nulo si la fuente no da un número. |
| `dato_faltante` | string | Por qué no hay número (según el símbolo de la fuente). Nulo cuando hay valor. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |
| `notas` | string | Identificadores de las notas al pie que se aplican a la fila, separados por comas. |

- Cada fila es un valor del cuadro, identificado por: `seccion`, `anio`, `trimestre`, `area_geografica`, `sexo`, `indicador`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- La unidad es relativa (porcentaje, índice, tasa, precio o promedio): no sume los valores entre filas.
- `area_geografica` nulo: la fila no se desglosa por esa dimensión; es total solo si `es_agregado = true`.
- `sexo` nulo: la fila no se desglosa por esa dimensión; es total solo si `es_agregado = true`.
- Una fila con `trimestre` nulo es el valor del año (total, promedio o cierre, según el cuadro).

### Notas al pie

La columna `notas` indica las filas que llevan cada nota marcada; las demás valen para todo el cuadro.

- Población ocupada.
- Considera factores de expansión basados en las Estimaciones y Proyecciones de Población Revisión 2025.
- (2) En el periodo de abril a diciembre 2020 no se dispone de datos de empleo del área Rural, y por tanto del Total Bolivia, debido a la declaración de cuarentena a causa del COVID-19. A partir de enero de 2021 se dio continuidad a la captura de datos en el área Rural.

### Definiciones y notas generales

- (PSV): Población con subempleo visible.
- (PSI): Población con subempleo invisible.
- Definición:
- El Subempleo, que puede ser entendido como empleo inadecuado e improductivo, se caracteriza por el trabajo en jornadas cortas y/o la percepción de ingresos bajos. Para la estimación del subempleo se analizan las jornadas laborales y los ingresos laborales, en el primer caso se denomina Subempleo Visible o por Horas y en el segundo caso, Subempleo Invisible o por Ingreso. Son subempleados visibles los ocupados que trabajaron menos de 40 horas y deseaban trabajar horas adicionales y no pudieron hacerlo por problemas de mercado (no consigue otro trabajo, falta de clientes, pedidos, financiamiento y falta de insumos, materia primaria o maquinaria) y son subempleados invisibles los ocupados que percibían un ingreso menor al costo de una canasta básica alimentaria dividida entre el número de perceptores del hogar.
- Empleo Informal, incluye trabajadores del Sector Semiempresarial (asalariados, empleadores, socios o cooperativistas que realizan alguna actividad económica en empresas o instituciones donde trabajan menos de 5 personas) y Sector Familiar (Trabajadores Cuenta propia y Trabajadores Familiares). No incluye a profesionales y técnicos de apoyo. No incluye Servicio Doméstico (Empleadas de hogar).
- Empleo Formal, incluye trabajadores del Sector Estatal (asalariados que trabajan en el sector público) y Sector Empresarial (asalariados, empleadores, socios o cooperativistas que realizan alguna actividad económica en empresas o instituciones donde trabajan 5 o más personas). No incluye Servicio Doméstico (Empleadas de hogar).
- Nota: No es posible estimar estos indicadores con la información de la Encuesta Continua de Empleo, puesto que se requiere del ingreso del hogar per cápita que sólo está disponible en la Encuesta de Hogares. El indicador de subempleo visible ahora es conocido como "Subocupación por insuficiencia de tiempo", según la CIET-OIT.
- La Tasa de Subocupación por Insuficiencia de Tiempo de Trabajo es la relación de personas que trabajan menos de un umbral de horas a la semana (40 horas), desean trabajar y están disponibles para trabajar respecto al Total de la población ocupada. A partir de abril 2020, el indicador considera solamente las horas de trabajo de la ocupación principal debido a la introducción del cuestionario versión 5.
- La Tasa de ocupación informal es la relación de las personas ocupadas con independencia del tipo de unidad económica en la que se desempeñan, que carecen de una relación laboral formalmente reconocida, no están cotizando al seguro social de largo plazo (AFP o Gestora Pública) y no tienen acceso seguro de salud (seguridad de corto plazo), respecto al total de la población ocupada.
- La tasa de ocupación en el sector informal refleja la proporción de personas que trabajan en unidades económicas dedicadas a la producción de bienes y servicios principalmente orientados al mercado, con el fin de generar ingresos y beneficios, pero que no cuentan con reconocimiento formal por parte de las autoridades gubernamentales, carecen de sistemas contables formales y operan con una escala de producción reducida. La tasa se calcula en relación con el total de la población ocupada.
- Debido a la cuarentena, el INE tuvo que realizar la ECE sólo en el área Urbana por vía telefónica. Además, tuvo que reducir el cuestionario, por lo que no es posible contar con las estimaciones de empleo informal y sector informal desde el Segundo trimestre de 2020.
- n.d.: No disponible.
- Nota.- Debido a la cuarentena, el INE tuvo que realizar la ECE sólo en el área Urbana por vía telefónica. Además, tuvo que reducir el cuestionario, por lo que no es posible contar con las estimaciones de empleo informal y sector informal desde el Segundo trimestre de 2020.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Tasa de ocupación en el sector informal» (Urbana):

```sql
select anio, trimestre, valor
from 'datos/social/empleo_y_salarios/poblacion_ocupada_urbana_10_anos_mas_sexo_condicion_empleo/datos.parquet'
where seccion = 'POBLACIÓN OCUPADA URBANA DE 14 AÑOS Y MÁS, SEGÚN SEXO Y CONDICIÓN DE EMPLEO'
  and area_geografica = 'Urbana'
  and sexo is null
  and indicador = 'Tasa de ocupación en el sector informal'
  and es_agregado = true
  and trimestre is not null
order by anio, trimestre;
```

Listar valores de `indicador`:

```sql
select distinct indicador
from 'datos/social/empleo_y_salarios/poblacion_ocupada_urbana_10_anos_mas_sexo_condicion_empleo/datos.parquet'
order by 1;
```

## Categorías

### `seccion`

- POBLACIÓN OCUPADA URBANA DE 10 AÑOS Y MÁS, SEGÚN SEXO Y CONDICIÓN DE EMPLEO
- POBLACIÓN OCUPADA URBANA DE 14 AÑOS Y MÁS, SEGÚN SEXO Y CONDICIÓN DE EMPLEO

### `indicador`

- Tasa de subempleo Total
- Tasa de subempleo visible (PSV)/(PO)
- Tasa de subempleo invisible (PSI)/(PO)
- Tasa de empleo informal
- Tasa de subocupación por insuficiencia de tiempo de trabajo
- Tasa de ocupación informal
- Tasa de ocupación en el sector informal

## De dónde viene

Cuadro `c03020108` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03020108.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Elaborado con datos del Instituto Nacional de Estadística (INE),Encuesta Nacional de Empleo, Noviembre 1996, Noviembre 1997; Encuesta de Hogares - Programa Medición de Condiciones de Vida Noviembre-Diciembre de 1999, 2000, 2001 y 2002 y Encuesta de Hogares 2003-2004, 2005, 2006, 2007, 2008, 2009, 2011, 2012, 2013, 2014, 2015, 2016, 2017, 2018 y 2019.
- Fuente: Elaborado con datos del Instituto Nacional de Estadística (INE), Encuesta Nacional de Empleo, Noviembre 1996, Noviembre 1997; Encuesta de Hogares - Programa Medición de Condiciones de Vida Noviembre-Diciembre de 1999, 2000, 2001 y 2002 y Encuesta de Hogares 2003-2004, 2005, 2006, 2007, 2008, 2009, 2011, 2012, 2013, 2014, 2015, 2016, 2017, 2018 y 2019.
- Fuente: Elaborado con datos del Instituto Nacional de Estadística (INE), Encuesta Continua de Empleo (ECE).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
