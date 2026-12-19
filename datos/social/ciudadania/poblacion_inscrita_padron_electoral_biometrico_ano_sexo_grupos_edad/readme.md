# Población inscrita en el padrón electoral biométrico por año, según sexo y grupos de edad

## Qué es

Datos anuales de 2009 a 2025, por sexo. Las categorías del cuadro están en `concepto`.

|  |  |
| --- | --- |
| Periodo | 2009–2025, anual (sin datos: 2012, 2013, 2018, 2022, 2023) |
| Unidad | No declarada por la fuente; vea el título |
| Territorio más detallado | nacional |
| Filas | 432 |
| Tema | social / ciudadanía / indicadores de ciudadanía |

Todos los valores están bajo el encabezado «AÑO CORRESPONDIENTE AL PROCESO ELECTORAL».

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `sexo` | string | Sexo: Hombres o Mujeres. |
| `concepto` | string | Categoría o concepto de la fila. |
| `valor` | integer | Valor publicado. Nulo si la fuente no da un número. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |
| `notas` | string | Identificadores de las notas al pie que se aplican a la fila, separados por comas. |

- Cada fila es un valor del cuadro, identificado por: `anio`, `sexo`, `concepto`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Para sumar, filtre `es_agregado = false`.
- Una fila con `sexo` nulo no distingue esa dimensión: es el total o el promedio de sus categorías.

### Notas al pie

La columna `notas` indica las filas que llevan cada nota marcada; las demás valen para todo el cuadro.

- (1) El padrón corresponde a los siguientes procesos electorales:

### Definiciones y notas generales

- 2009, Elecciones generales.
- 2010, Elecciones de autoridades departamentales y municipales.
- 2011, Elección de autoridades del Órgano Judicial y del Tribunal Constitucional Plurinacional.
- 2014, Elecciones generales.
- 2015: Elección de autoridades políticas departamentales, regionales y municipales.
- 2016, Referendo constitucional.
- 2017, Elección de altas autoridades del Órgano Judicial y del Tribunal Constitucional Plurinacional.
- 2019, Elecciones generales.
- 2020, Elecciones generales.
- 2021, Elección de autoridades políticas departamentales, regionales y municipales.
- 2024, Elección de altas autoridades del Órgano Judicial y del Tribunal Constitucional Plurinacional.
- 2025, Elecciones generales.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «18-20»:

```sql
select anio, valor
from 'datos/social/ciudadania/poblacion_inscrita_padron_electoral_biometrico_ano_sexo_grupos_edad/datos.parquet'
where sexo is null
  and concepto = '18-20'
  and es_agregado = true
order by anio;
```

Listar valores de `concepto`:

```sql
select distinct concepto
from 'datos/social/ciudadania/poblacion_inscrita_padron_electoral_biometrico_ano_sexo_grupos_edad/datos.parquet'
order by 1;
```

## Categorías

### `concepto`

- Total
- 18-20
- 21-25
- 26-30
- 31-35
- 36-40
- 41-45
- 46-50
- 51-55
- 56-60
- 61-65
- 66 y +

## De dónde viene

Cuadro `c03090112` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03090112.htm). Actualizado en la fuente el 2026-10-01; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Tribunal Supremo Electoral (TSE).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
