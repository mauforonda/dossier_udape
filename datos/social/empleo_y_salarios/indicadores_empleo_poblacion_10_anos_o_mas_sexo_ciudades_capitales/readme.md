# Indicadores de empleo de la población de 10 años o más, según sexo en ciudades capitales

## Qué es

Datos trimestrales de 1989 a 2025, en porcentaje, por sexo. Las categorías del cuadro están en `indicador`.

|  |  |
| --- | --- |
| Periodo | 1989–2025, trimestral (sin datos: 1998, 2004, 2010) |
| Unidad | En porcentaje |
| Territorio más detallado | ciudad |
| Filas | 1200 |
| Tema | social / empleo y salarios / encuesta de hogares |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `seccion` | string | Sección de la hoja a la que pertenece la fila. Filtre por una sección en cada consulta. |
| `anio` | integer | Año (gestión). |
| `trimestre` | integer | Trimestre (1 a 4). Nulo: la fila no es de un trimestre en particular. |
| `sexo` | string | Sexo: Hombres o Mujeres. |
| `indicador` | string | Indicador de la fila. |
| `valor` | number | Valor publicado (en porcentaje). Nulo si la fuente no da un número. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |

- Cada fila es un valor del cuadro, identificado por: `seccion`, `anio`, `trimestre`, `sexo`, `indicador`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- La unidad es relativa (porcentaje, índice, tasa, precio o promedio): no sume los valores entre filas.
- Una fila con `sexo` nulo no distingue esa dimensión: es el total o el promedio de sus categorías.
- Una fila con `trimestre` nulo es el valor del año (total, promedio o cierre, según el cuadro).

### Notas al pie

Valen para todo el cuadro o para sus columnas.

- Incluye las ciudades capitales de departamento y El Alto, en la Ciudad de Cochabamba se excluye los ejes de Sacaba y Quillacollo, de 1989 a 1995 no incluye Cobija.
- Incluye las ciudades capitales de departamento y El Alto.
- A partir del año 2016, las cifras oficiales de empleo provienen de la Encuesta Continua de Empleo. Las cifras comparables con la anterior serie corresponden al último trimestre de los años 2016, 2017 y 2018.
- A partir del año 2016, las cifras oficiales de empleo provienen de la Encuesta Continua de Empleo.
- Considera factores de expansión basados en las Estimaciones y Proyecciones de Población Revisión 2025.

### Definiciones y notas generales

- Nota: Los datos provenientes de la Encuesta de Hogares que corresponden al año 2004, no son estadísticamente significativos por lo tanto no se incluyen en la serie.
- Definición de Indicadores:
- La Tasa Bruta de Participación (TBP) se calcula como: TBP = PEA / PT * 100
- La Tasa Global de Participación (TGP) se calcula como: TGP = PEA / PET* 100
- La Tasa de Ocupación (TO) se calcula como: TO = PO / PET* 100
- La Tasa de Desempleo Abierto (TDA) se calcula como: TDA = PDA / PEA* 100
- La Tasa de Cesantía (TC) se calcula como: TC = DC/ PEA* 100
- Tasa de Ocupación Informal (TOI) TOI=POI/PO* 100
- Tasa de Ocupación en el Sector informal (TOSI) TOSI=POSI/PO* 100

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Tasa Bruta de Participación (TBP)» (INDICADORES DE EMPLEO DE LA POBLACIÓN DE 14 AÑOS O MÁS, SEGÚN…):

```sql
select anio, trimestre, valor
from 'datos/social/empleo_y_salarios/indicadores_empleo_poblacion_10_anos_o_mas_sexo_ciudades_capitales/datos.parquet'
where seccion = 'INDICADORES DE EMPLEO DE LA POBLACIÓN DE 14 AÑOS O MÁS, SEGÚN SEXO EN CIUDADES CAPITALES'
  and sexo is null
  and indicador = 'Tasa Bruta de Participación (TBP)'
  and es_agregado = true
  and trimestre is not null
order by anio, trimestre;
```

Listar valores de `indicador`:

```sql
select distinct indicador
from 'datos/social/empleo_y_salarios/indicadores_empleo_poblacion_10_anos_o_mas_sexo_ciudades_capitales/datos.parquet'
order by 1;
```

## Categorías

### `seccion`

- INDICADORES DE EMPLEO DE LA POBLACIÓN DE 10 AÑOS O MÁS, SEGÚN SEXO EN CIUDADES CAPITALES
- INDICADORES DE EMPLEO DE LA POBLACIÓN DE 14 AÑOS O MÁS, SEGÚN SEXO EN CIUDADES CAPITALES

### `indicador`

- Tasa Bruta de Participación (TBP)
- Tasa Global de Participación (TGP)
- Tasa de Ocupación (TO)
- Tasa de Desocupación (TDA)
- Tasa de Cesantía (TC)
- Tasa de Ocupación Informal (TOI)
- Tasa de Ocupación en el Sector informal (TOSI)

## De dónde viene

Cuadro `c03020109` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03020109.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Elaborado con datos del Instituto Nacional de Estadística (INE), Encuesta Integrada de Hogares, Marzo 1989, Septiembre 1990, Noviembre 1991, Noviembre 1992, Junio-Diciembre 1993, Junio-Diciembre 1994, Junio 1995; Encuesta Nacional de Empleo, Noviembre 1996, Noviembre 1997; Encuesta Contínua de Hogares, 1er Trimestre 1999; Encuesta de Hogares - Programa Medición de Condiciones de Vida Noviembre-Diciembre de 2000, 2001 y 2002 y Encuesta de Hogares 2003-2004, 2005, 2006, 2007, 2008, 2009, 2011, 2012, 2013, 2014 y 2015.
- Fuente: Elaborado con datos del Instituto Nacional de Estadística (INE), Encuesta Continua de Empleo (ECE).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
