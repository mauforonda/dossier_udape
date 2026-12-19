# Tasa de cobertura neta, según departamento, nivel y sexo

## Qué es

Datos anuales de 2012 a 2025, en porcentaje, por departamento y sexo. Las categorías del cuadro están en `concepto`.

|  |  |
| --- | --- |
| Periodo | 2012–2025, anual |
| Unidad | En porcentaje |
| Territorio más detallado | departamento |
| Filas | 1680 |
| Tema | social / educación / educación regular |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `departamento` | string | Departamento de Bolivia. |
| `sexo` | string | Sexo: Hombres o Mujeres. |
| `concepto` | string | Categoría o concepto de la fila. |
| `valor` | number | Valor publicado (en porcentaje). Nulo si la fuente no da un número. |
| `preliminar` | boolean | Verdadero si la fuente marca el dato como preliminar y puede revisarlo. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |

- Cada fila es un valor del cuadro, identificado por: `anio`, `departamento`, `sexo`, `concepto`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- La unidad es relativa (porcentaje, índice, tasa, precio o promedio): no sume los valores entre filas.
- Las filas con `departamento` nulo son del ámbito nacional (total o promedio publicado por la fuente); no las sume con las de los departamentos.
- Una fila con `sexo` nulo no distingue esa dimensión: es el total o el promedio de sus categorías.

### Definiciones y notas generales

- Nota: La serie fue actualizada con las Estimaciones y Proyecciones de Población Revisión 2025.
- Cobertura Neta: Número de alumnos matriculados en un determinado nivel de educativo y que tiene la edad correspondiente a ese nivel / Población en el mismo grupo de edad.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Inicial»:

```sql
select anio, valor, preliminar
from 'datos/social/educacion/tasa_cobertura_neta_departamento_nivel_sexo/datos.parquet'
where departamento is null
  and sexo is null
  and concepto = 'Inicial'
  and es_agregado = true
order by anio;
```

Comparar por `departamento` en 2025:

```sql
select departamento, valor
from 'datos/social/educacion/tasa_cobertura_neta_departamento_nivel_sexo/datos.parquet'
where sexo is null
  and concepto = 'Inicial'
  and departamento is not null
  and anio = 2025
order by valor desc;
```

Listar valores de `concepto`:

```sql
select distinct concepto
from 'datos/social/educacion/tasa_cobertura_neta_departamento_nivel_sexo/datos.parquet'
order by 1;
```

## Categorías

### `concepto`

- Inicial
- Primaria
- Secundaria
- Total

## De dónde viene

Cuadro `c03030213` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03030213.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Ministerio de Educación (ME).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
