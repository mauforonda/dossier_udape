# Indicadores de pobreza, según municipio o territorio indígena originario campesino

## Qué es

Datos anuales de 1992 a 2024, en personas y porcentaje, por departamento, provincia y municipio. Las categorías del cuadro están en `medida`.

|  |  |
| --- | --- |
| Periodo | 1992–2024, anual (sin datos: 1993, 1994, 1995, 1996, 1997, 1998, 1999, 2000, 2002, 2003, 2004, 2005, 2006, 2007, 2008…) |
| Unidad | En personas y porcentaje |
| Territorio más detallado | municipio |
| Filas | 6706 |
| Tema | social / pobreza y desigualdad / pobreza y pobreza extrema a nivel municipal |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `departamento` | string | Departamento de Bolivia. |
| `provincia` | string | Provincia, con el nombre que usa la fuente. |
| `municipio` | string | Municipio o autonomía indígena, con el nombre que usa la fuente. |
| `medida` | string | Encabezado de columna del cuadro: qué mide el valor. Los niveles se separan con ' > '. |
| `valor` | number | Valor publicado (en personas y porcentaje). Nulo si la fuente no da un número. |
| `dato_faltante` | string | Por qué no hay número (según el símbolo de la fuente). Nulo cuando hay valor. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |
| `notas` | string | Identificadores de las notas al pie que se aplican a la fila, separados por comas. |

- Cada fila es un valor del cuadro, identificado por: `anio`, `departamento`, `provincia`, `municipio`, `medida`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- La unidad es relativa (porcentaje, índice, tasa, precio o promedio): no sume los valores entre filas.
- Las filas con `departamento` nulo son del ámbito nacional (total o promedio publicado por la fuente); no las sume con las de los departamentos.

### Notas al pie

La columna `notas` indica las filas que llevan cada nota marcada; las demás valen para todo el cuadro.

- Ajustado. Considera las estimaciones para los 343 municipios o autonomías indígena originario campesinas.
- Las dimensiones y variables del IPM municipal difieren del IPM nacional.
- (*) Con coeficiente de variación superior a 20%, tomar en cuenta como valor de referencia.
- (**) Información actualizada en función a las definiciones de agua mejorada y saneamiento mejorado que están descritos en el documento "Metodología para la medición del Déficit Habitacional", Ministerio de Obras Públicas, Servicios y Vivienda (2025)

### Definiciones y notas generales

- Nota: Se utiliza el ordenamiento de municipios que se encuentra en las bases de datos del INE.
- n.d.: No disponible.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Indicadores de Pobreza estimados por el Método de Necesidades…»:

```sql
select anio, valor
from 'datos/social/pobreza_y_desigualdad/indicadores_pobreza_municipio_o_territorio_indigena_originario/datos.parquet'
where departamento is null
  and provincia is null
  and municipio is null
  and medida = 'Indicadores de Pobreza estimados por el Método de Necesidades Básicas Insatisfechas (NBI) Porcentaje de Población Pobre por Necesidades Básicas Insatisfechas (NBI) (Porcentaje)'
  and es_agregado = true
order by anio;
```

Comparar por `departamento` en 2024:

```sql
select departamento, valor
from 'datos/social/pobreza_y_desigualdad/indicadores_pobreza_municipio_o_territorio_indigena_originario/datos.parquet'
where medida = 'Indicadores de Pobreza estimados por el Método de Necesidades Básicas Insatisfechas (NBI) Porcentaje de Población Pobre por Necesidades Básicas Insatisfechas (NBI) (Porcentaje)'
  and provincia is null
  and municipio is null
  and departamento is not null
  and anio = 2024
order by valor desc;
```

## Categorías

### `medida`

- Población censada
- Indicadores de Pobreza estimados por el Método de Necesidades Básicas Insatisfechas (NBI) Porcentaje de Población Pobre por Necesidades Básicas Insatisfechas (NBI) (Porcentaje)
- Indicadores de pobreza estimados por el Método de Línea de pobreza (ingreso per cápita) > Pobreza (Porcentaje)
- Indicadores de pobreza estimados por el Método de Línea de pobreza (ingreso per cápita) > Pobreza extrema (Porcentaje)
- Indicadores de Pobreza Multidimensional (IPM) > M0 - Índice de Pobreza Multidimensional (entre 0 y 1)
- Indicadores de Pobreza Multidimensional (IPM) > H - Recuento (Headcount) (Porcentaje)
- Indicadores de Pobreza Multidimensional (IPM) > A - Promedio privaciones (Porcentaje)

## De dónde viene

Cuadro `c03060701` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03060701.htm). Actualizado en la fuente el 2026-10-01; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Instituto Nacional de Estadística (INE), Unidad de Análisis de Políticas Sociales y Económicas (UDAPE) y Programa de las Naciones Unidas para el Desarrollo (PNUD).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
