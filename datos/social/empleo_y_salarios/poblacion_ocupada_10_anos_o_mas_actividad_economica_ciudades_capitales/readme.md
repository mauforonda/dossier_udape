# Población ocupada de 10 años o más por actividad económica en ciudades capitales

## Qué es

Datos trimestrales de 1989 a 2025, en porcentaje. Las categorías del cuadro están en `actividad_economica`.

|  |  |
| --- | --- |
| Periodo | 1989–2025, trimestral (sin datos: 1998, 2004, 2010) |
| Unidad | En porcentaje |
| Territorio más detallado | ciudad |
| Filas | 692 |
| Tema | social / empleo y salarios / encuesta de hogares |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `seccion` | string | Sección de la hoja a la que pertenece la fila. Filtre por una sección en cada consulta. |
| `anio` | integer | Año (gestión). |
| `trimestre` | integer | Trimestre (1 a 4). Nulo: la fila no es de un trimestre en particular. |
| `actividad_economica` | string | Actividad economica de la fila. |
| `valor` | number | Valor publicado (en porcentaje). Nulo si la fuente no da un número. |
| `dato_faltante` | string | Por qué no hay número (según el símbolo de la fuente). Nulo cuando hay valor. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |

- Cada fila es un valor del cuadro, identificado por: `seccion`, `anio`, `trimestre`, `actividad_economica`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- La unidad es relativa (porcentaje, índice, tasa, precio o promedio): no sume los valores entre filas.
- Una fila con `trimestre` nulo es el valor del año (total, promedio o cierre, según el cuadro).

### Notas al pie

Valen para todo el cuadro o para sus columnas.

- Incluye las Ciudades Capitales de Departamento y El Alto. En la Ciudad de Cochabamba se excluye los ejes de Sacaba y Quillacollo. De 1989 a 1995 no incluye Cobija.
- Incluye las ciudades capitales de departamento y El Alto.
- A partir del año 2016, las cifras oficiales de empleo provienen de la Encuesta Continua de Empleo.
- Considera factores de expansión basados en las Estimaciones y Proyecciones de Población Revisión 2025.

### Definiciones y notas generales

- Nota: Los datos provenientes de la Encuesta de Hogares que corresponden al año 2004, no son estadísticamente significativos por lo tanto no se incluyen en la serie.
- n.a.: No aplica.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Total» (POBLACIÓN OCUPADA DE 14 AÑOS O MÁS POR ACTIVIDAD ECONÓMICA EN…):

```sql
select anio, trimestre, valor
from 'datos/social/empleo_y_salarios/poblacion_ocupada_10_anos_o_mas_actividad_economica_ciudades_capitales/datos.parquet'
where seccion = 'POBLACIÓN OCUPADA DE 14 AÑOS O MÁS POR ACTIVIDAD ECONÓMICA EN CIUDADES CAPITALES'
  and actividad_economica = 'Total'
  and es_agregado = true
  and trimestre is not null
order by anio, trimestre;
```

Comparar por `actividad_economica` en 2025, trimestre 4:

```sql
select actividad_economica, valor
from 'datos/social/empleo_y_salarios/poblacion_ocupada_10_anos_o_mas_actividad_economica_ciudades_capitales/datos.parquet'
where seccion = 'POBLACIÓN OCUPADA DE 14 AÑOS O MÁS POR ACTIVIDAD ECONÓMICA EN CIUDADES CAPITALES'
  and not es_agregado
  and actividad_economica is not null
  and anio = 2025
  and trimestre = 4
order by valor desc;
```

Listar valores de `actividad_economica`:

```sql
select distinct actividad_economica
from 'datos/social/empleo_y_salarios/poblacion_ocupada_10_anos_o_mas_actividad_economica_ciudades_capitales/datos.parquet'
order by 1;
```

## Categorías

### `seccion`

- POBLACIÓN OCUPADA DE 10 AÑOS O MÁS POR ACTIVIDAD ECONÓMICA EN CIUDADES CAPITALES
- POBLACIÓN OCUPADA DE 14 AÑOS O MÁS POR ACTIVIDAD ECONÓMICA EN CIUDADES CAPITALES

### `actividad_economica`

- Total
- Agropecuaria
- Explotación de Minas y Extracción de Hidrocarburos
- Industria Manufacturera
- Electricidad, Gas y Agua
- Construcción
- Comercio, Restaurant y Hoteles
- Transporte y Comunicaciones
- Actividades Financieras y Empresariales
- Administración Pública, Servicios Sociales y Comunales
- No sabe/no responde

## De dónde viene

Cuadro `c03020110` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03020110.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Elaborado con datos del Instituto Nacional de Estadística (INE), Encuesta Integrada de Hogares, Marzo 1989, Septiembre 1990, Noviembre 1991, Noviembre 1992, Junio-Diciembre 1993, Junio-Diciembre 1994, Junio 1995; Encuesta Nacional de Empleo, Noviembre 1996, Noviembre 1997. Encuesta de Hogares - Programa Medición de Condiciones de Vida Noviembre-Diciembre de 1999, 2000, 2001 y 2002 y Encuesta de Hogares 2003-2004, 2005, 2006, 2007, 2008, 2009, 2011, 2012, 2013, 2014 y 2015.
- Fuente: Elaborado con datos del Instituto Nacional de Estadística (INE), Encuesta Continua de Empleo (ECE).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
