# Población ocupada de 10 años o más, que tiene actividad secundaria, según situación en el empleo de la actividad principal en ciudades capitales

## Qué es

Datos trimestrales de 1989 a 2025, en porcentaje. Las categorías del cuadro están en `concepto`.

|  |  |
| --- | --- |
| Periodo | 1989–2025, trimestral (sin datos: 1998, 2004, 2010) |
| Unidad | En porcentaje |
| Territorio más detallado | ciudad |
| Filas | 472 |
| Tema | social / empleo y salarios / encuesta de hogares |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `seccion` | string | Sección de la hoja a la que pertenece la fila. Filtre por una sección en cada consulta. |
| `anio` | integer | Año (gestión). |
| `trimestre` | integer | Trimestre (1 a 4). Nulo: la fila no es de un trimestre en particular. |
| `concepto` | string | Categoría o concepto de la fila. |
| `valor` | number | Valor publicado (en porcentaje). Nulo si la fuente no da un número. |
| `dato_faltante` | string | Por qué no hay número (según el símbolo de la fuente). Nulo cuando hay valor. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |

- Cada fila es un valor del cuadro, identificado por: `seccion`, `anio`, `trimestre`, `concepto`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- La unidad es relativa (porcentaje, índice, tasa, precio o promedio): no sume los valores entre filas.
- Una fila con `trimestre` nulo es el valor del año (total, promedio o cierre, según el cuadro).

### Notas al pie

Valen para todo el cuadro o para sus columnas.

- Incluye las Ciudades Capitales de Departamento y El Alto. En la Ciudad de Cochabamba se excluye los ejes de Sacaba y Quillacollo. De 1989 a 1995 no incluye Cobija.
- Incluye las ciudades capitales de departamento y El Alto. En la Ciudad de Cochabamba se excluye los ejes de Sacaba y Quillacollo.
- A partir del año 2016, las cifras oficiales de empleo provienen de la Encuesta Continua de Empleo.
- Considera factores de expansión basados en las Estimaciones y Proyecciones de Población Revisión 2025.

### Definiciones y notas generales

- Noviembre 1997, Encuesta Continua de Hogares, 1er Trimestre 1999; Encuesta de Hogares - Programa Medición de Condiciones de Vida Noviembre-Diciembre de 2000, 2001 y 2002; Encuesta de Hogares 2003-2004, 2005, 2006, 2007, 2008, 2009, 2011, 2012, 2013, 2014, 2015.
- n.d.: No disponible.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Total» (POBLACIÓN OCUPADA DE 14 AÑOS O MÁS, QUE TIENE ACTIVIDAD…):

```sql
select anio, trimestre, valor
from 'datos/social/empleo_y_salarios/poblacion_ocupada_10_anos_o_mas_que_tiene_actividad_secundaria/datos.parquet'
where seccion = 'POBLACIÓN OCUPADA DE 14 AÑOS O MÁS, QUE TIENE ACTIVIDAD SECUNDARIA, SEGÚN SITUACIÓN EN EL EMPLEO DE LA ACTIVIDAD PRINCIPAL EN CIUDADES CAPITALES'
  and concepto = 'Total'
  and es_agregado = true
  and trimestre is not null
order by anio, trimestre;
```

Comparar por `concepto` en 2025, trimestre 4:

```sql
select concepto, valor
from 'datos/social/empleo_y_salarios/poblacion_ocupada_10_anos_o_mas_que_tiene_actividad_secundaria/datos.parquet'
where seccion = 'POBLACIÓN OCUPADA DE 14 AÑOS O MÁS, QUE TIENE ACTIVIDAD SECUNDARIA, SEGÚN SITUACIÓN EN EL EMPLEO DE LA ACTIVIDAD PRINCIPAL EN CIUDADES CAPITALES'
  and not es_agregado
  and concepto is not null
  and anio = 2025
  and trimestre = 4
order by valor desc;
```

Listar valores de `concepto`:

```sql
select distinct concepto
from 'datos/social/empleo_y_salarios/poblacion_ocupada_10_anos_o_mas_que_tiene_actividad_secundaria/datos.parquet'
order by 1;
```

## Categorías

### `seccion`

- POBLACIÓN OCUPADA DE 10 AÑOS O MÁS, QUE TIENE ACTIVIDAD SECUNDARIA, SEGÚN SITUACIÓN EN EL EMPLEO DE LA ACTIVIDAD PRINCIPAL EN CIUDADES CAPITALES
- POBLACIÓN OCUPADA DE 14 AÑOS O MÁS, QUE TIENE ACTIVIDAD SECUNDARIA, SEGÚN SITUACIÓN EN EL EMPLEO DE LA ACTIVIDAD PRINCIPAL EN CIUDADES CAPITALES

### `concepto`

- Total
- Obrero
- Empleado
- Empleada del Hogar
- Patrón, empleador o socio
- Profesional Independiente
- Trabajador Familiar
- Trabajador por Cuenta Propia
- Obrero/Empleado
- Trabajador Familiar/Aprendiz

## De dónde viene

Cuadro `c03020115` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03020115.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Elaborado con datos del Instituto Nacional de Estadística (INE), Encuesta Integrada de Hogares, Marzo 1989, Septiembre 1990, Noviembre 1991, Noviembre 1992, Junio-Diciembre 1993, Junio-Diciembre 1994, Junio 1995; Encuesta Nacional de Empleo, Noviembre 1996,
- Fuente: Elaborado con datos del Instituto Nacional de Estadística (INE), Encuesta Integrada de Hogares, Marzo 1989, Septiembre 1990, Noviembre 1991, Noviembre 1992, Junio-Diciembre 1993, Junio-Diciembre 1994, Junio 1995; Encuesta Nacional de Empleo, Noviembre 1996, Noviembre 1997, Encuesta Continua de Hogares, 1er Trimestre 1999; Encuesta de Hogares - Programa Medición de Condiciones de Vida Noviembre-Diciembre de 2000, 2001 y 2002; Encuesta de Hogares 2003-2004, 2005, 2006, 2007, 2008, 2009, 2011, 2012, 2013, 2014, 2015.
- Fuente: Elaborado con datos del Instituto Nacional de Estadística (INE), Encuesta Continua de Empleo (ECE).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
