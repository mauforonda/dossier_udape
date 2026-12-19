# Población ocupada de 14 años o más, según tipo de administración de la unidad económica en ciudades capitales

## Qué es

Datos trimestrales de 1989 a 2025, en porcentaje. Las categorías del cuadro están en `sector`.

|  |  |
| --- | --- |
| Periodo | 1989–2025, trimestral (sin datos: 1998, 2004, 2010) |
| Unidad | En porcentaje |
| Territorio más detallado | ciudad |
| Filas | 204 |
| Tema | social / empleo y salarios / encuesta de hogares |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `seccion` | string | Sección de la hoja a la que pertenece la fila. Filtre por una sección en cada consulta. |
| `anio` | integer | Año (gestión). |
| `trimestre` | integer | Trimestre (1 a 4). Nulo: la fila no es de un trimestre en particular. |
| `sector` | string | Sector de la fila. |
| `sector_ruta` | string | Ruta completa de `sector` con los grupos que la contienen, separados por ' > '. Identifica la categoría sin ambigüedad cuando el nombre se repite. |
| `nivel` | integer | Nivel de profundidad en la jerarquía (1 = más general). |
| `valor` | number | Valor publicado (en porcentaje). Nulo si la fuente no da un número. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |

- Cada fila es un valor del cuadro, identificado por: `seccion`, `anio`, `trimestre`, `sector`, `sector_ruta`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Use `sector_ruta` para filtrar sin ambigüedad cuando `sector` se repite en distintos grupos.
- La unidad es relativa (porcentaje, índice, tasa, precio o promedio): no sume los valores entre filas.
- Una fila con `trimestre` nulo es el valor del año (total, promedio o cierre, según el cuadro).

### Notas al pie

Valen para todo el cuadro o para sus columnas.

- Incluye las Ciudades Capitales de Departamento y El Alto. En la Ciudad de Cochabamba se excluye los ejes de Sacaba y Quillacollo. De 1989 a 1995 no incluye Cobija.
- Incluye las ciudades capitales de departamento y El Alto.
- A partir del año 2016, las cifras oficiales de empleo provienen de la Encuesta Continua de Empleo.

### Definiciones y notas generales

- Nota: Los datos provenientes de la Encuesta de Hogares que corresponden al año 2004, no son estadísticamente significativos por lo tanto no se incluyen en la serie.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Población Ocupada» (POBLACIÓN OCUPADA DE 14 AÑOS O MÁS, SEGÚN TIPO DE…):

```sql
select anio, trimestre, valor
from 'datos/social/empleo_y_salarios/poblacion_ocupada_14_anos_o_mas_tipo_administracion_unidad_economica/datos.parquet'
where seccion = 'POBLACIÓN OCUPADA DE 14 AÑOS O MÁS, SEGÚN TIPO DE ADMINISTRACIÓN DE LA UNIDAD ECONÓMICA EN CIUDADES CAPITALES'
  and sector_ruta = 'Población Ocupada'
  and es_agregado = true
  and trimestre is not null
order by anio, trimestre;
```

Comparar por `sector_ruta` en 2025, trimestre 4:

```sql
select sector_ruta, valor
from 'datos/social/empleo_y_salarios/poblacion_ocupada_14_anos_o_mas_tipo_administracion_unidad_economica/datos.parquet'
where seccion = 'POBLACIÓN OCUPADA DE 14 AÑOS O MÁS, SEGÚN TIPO DE ADMINISTRACIÓN DE LA UNIDAD ECONÓMICA EN CIUDADES CAPITALES'
  and not es_agregado
  and sector_ruta is not null
  and anio = 2025
  and trimestre = 4
order by valor desc;
```

Listar valores de `sector_ruta`:

```sql
select distinct sector_ruta, nivel
from 'datos/social/empleo_y_salarios/poblacion_ocupada_14_anos_o_mas_tipo_administracion_unidad_economica/datos.parquet'
order by 1;
```

## Categorías

### `seccion`

- POBLACIÓN OCUPADA DE 10 AÑOS O MÁS, SEGÚN TIPO DE ADMINISTRACIÓN DE LA UNIDAD ECONÓMICA EN CIUDADES CAPITALES Sector
- POBLACIÓN OCUPADA DE 14 AÑOS O MÁS, SEGÚN TIPO DE ADMINISTRACIÓN DE LA UNIDAD ECONÓMICA EN CIUDADES CAPITALES

### `sector` y su jerarquía (`sector_ruta`)

4 categorías.

- Población Ocupada
  - Privado
  - Público
  - No sabe/No responde

## De dónde viene

Cuadro `c03020113` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03020113.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Elaborado con datos del Instituto Nacional de Estadística (INE), Encuesta Integrada de Hogares, Marzo 1989, Septiembre 1990, Noviembre 1991, Noviembre 1992, Junio-Diciembre 1993, Junio-Diciembre 1994, Junio 1995; Encuesta Nacional de Empleo, Noviembre 1996, Noviembre 1997, Encuesta Continua de Hogares, 1er Trimestre 1999; Encuesta de Hogares - Programa Medición de Condiciones de Vida Noviembre-Diciembre de 2000, 2001 y 2002; Encuesta de Hogares 2003-2004, 2005, 2006, 2007, 2008, 2009, 2011, 2012, 2013, 2014, 2015.
- Fuente: Elaborado con datos del Instituto Nacional de Estadística (INE), Encuesta Continua de Empleo (ECE).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
