# Tasa de término bruta de sexto de primaria, según departamento y sexo

## Qué es

Datos anuales de 2012 a 2025, en porcentaje, por departamento y sexo.

|  |  |
| --- | --- |
| Periodo | 2012–2025, anual (sin datos: 2020) |
| Unidad | En porcentaje |
| Territorio más detallado | departamento |
| Filas | 390 |
| Tema | social / educación / educación regular |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `departamento` | string | Departamento de Bolivia. |
| `sexo` | string | Sexo: Hombres o Mujeres. |
| `valor` | number | Valor publicado (en porcentaje). Nulo si la fuente no da un número. |
| `preliminar` | boolean | Verdadero si la fuente marca el dato como preliminar y puede revisarlo. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |

- Cada fila es un valor del cuadro, identificado por: `anio`, `departamento`, `sexo`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- La unidad es relativa (porcentaje, índice, tasa, precio o promedio): no sume los valores entre filas.
- Las filas con `departamento` nulo son del ámbito nacional (total o promedio publicado por la fuente); no las sume con las de los departamentos.
- Una fila con `sexo` nulo no distingue esa dimensión: es el total o el promedio de sus categorías.

### Advertencias

- La fuente rotula «2022» las columnas de 2023 y 2024. El paquete las asigna a 2023 y 2024 por su posición, entre 2022 y 2025.

### Definiciones y notas generales

- Nota 1: Debido a la clausura del año escolar la gestión 2020, no se cuenta con información de este indicador.
- Nota 2: La serie fue actualizada con las Estimaciones y Proyecciones de Población Revisión 2025.
- Tasa de término bruta de sexto de primaria: Número de alumnos promovidos de 6to de primaria / Población de 11 años de edad.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie del total nacional:

```sql
select anio, valor, preliminar
from 'datos/social/educacion/tasa_termino_bruta_sexto_primaria_departamento_sexo/datos.parquet'
where departamento is null
  and sexo is null
  and es_agregado = true
order by anio;
```

Comparar por `departamento` en 2025:

```sql
select departamento, valor
from 'datos/social/educacion/tasa_termino_bruta_sexto_primaria_departamento_sexo/datos.parquet'
where sexo is null
  and departamento is not null
  and anio = 2025
order by valor desc;
```

## De dónde viene

Cuadro `c03030216` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03030216.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Ministerio de Educación (ME).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
