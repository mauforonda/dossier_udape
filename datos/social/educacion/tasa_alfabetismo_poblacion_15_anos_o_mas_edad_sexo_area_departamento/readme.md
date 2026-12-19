# Tasa de alfabetismo en la población de 15 años o más de edad segun sexo, área y departamento

## Qué es

Datos anuales de 2011 a 2025, en porcentaje, por departamento, área urbana o rural y sexo.

|  |  |
| --- | --- |
| Periodo | 2011–2025, anual |
| Unidad | En porcentaje |
| Territorio más detallado | departamento |
| Filas | 540 |
| Tema | social / educación / alfabetismo y escolaridad |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `departamento` | string | Departamento de Bolivia. |
| `area_geografica` | string | Área geográfica: Urbana o Rural. |
| `sexo` | string | Sexo: Hombres o Mujeres. |
| `valor` | number | Valor publicado (en porcentaje). Nulo si la fuente no da un número. |
| `preliminar` | boolean | Verdadero si la fuente marca el dato como preliminar y puede revisarlo. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |

- Cada fila es un valor del cuadro, identificado por: `anio`, `departamento`, `area_geografica`, `sexo`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- La unidad es relativa (porcentaje, índice, tasa, precio o promedio): no sume los valores entre filas.
- `departamento` nulo: con `es_agregado = true` es un total o promedio; con `es_agregado = false` es una partida sin departamento asignado, que forma parte de las sumas.
- `area_geografica` nulo: la fila no se desglosa por esa dimensión; es total solo si `es_agregado = true`.
- Una fila con `sexo` nulo no distingue esa dimensión: es el total o el promedio de sus categorías.

### Definiciones y notas generales

- Nota: A partir del año 2016 se consideran factores de expansión basados en las Estimaciones y Proyecciones de Población Revisión 2025.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie del total nacional:

```sql
select anio, valor, preliminar
from 'datos/social/educacion/tasa_alfabetismo_poblacion_15_anos_o_mas_edad_sexo_area_departamento/datos.parquet'
where departamento is null
  and area_geografica is null
  and sexo is null
  and es_agregado = true
order by anio;
```

Comparar por `departamento` en 2025:

```sql
select departamento, valor
from 'datos/social/educacion/tasa_alfabetismo_poblacion_15_anos_o_mas_edad_sexo_area_departamento/datos.parquet'
where area_geografica is null
  and sexo is null
  and departamento is not null
  and anio = 2025
order by valor desc;
```

## De dónde viene

Cuadro `c03030601` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03030601.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Instituto Nacional de Estadística, Encuesta de Hogares 2011-2022

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
