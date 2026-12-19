# Nivel de instrucción alcanzado por la población de 19 años o más de edad segun sexo y área

## Qué es

Datos anuales de 2011 a 2025, en miles de personas y porcentaje, por área urbana o rural y sexo. Las categorías del cuadro están en `concepto`.

|  |  |
| --- | --- |
| Periodo | 2011–2025, anual |
| Unidad | En miles de personas y porcentaje |
| Territorio más detallado | nacional |
| Filas | 810 |
| Tema | social / educación / alfabetismo y escolaridad |
| Detalle que declara la fuente | (En miles y porcentaje) (2011 - 2025) |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `area_geografica` | string | Área geográfica: Urbana o Rural. |
| `sexo` | string | Sexo: Hombres o Mujeres. |
| `concepto` | string | Categoría o concepto de la fila. |
| `valor` | number | Valor publicado (en miles de personas y porcentaje). Nulo si la fuente no da un número. |
| `dato_faltante` | string | Por qué no hay número (según el símbolo de la fuente). Nulo cuando hay valor. |
| `preliminar` | boolean | Verdadero si la fuente marca el dato como preliminar y puede revisarlo. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |
| `notas` | string | Identificadores de las notas al pie que se aplican a la fila, separados por comas. |

- Cada fila es un valor del cuadro, identificado por: `anio`, `area_geografica`, `sexo`, `concepto`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- La unidad es relativa (porcentaje, índice, tasa, precio o promedio): no sume los valores entre filas.
- Una fila con `area_geografica` nulo no distingue esa dimensión: es el total o el promedio de sus categorías.
- Una fila con `sexo` nulo no distingue esa dimensión: es el total o el promedio de sus categorías.

### Notas al pie

La columna `notas` indica las filas que llevan cada nota marcada; las demás valen para todo el cuadro.

- (1) Superior: Comprende Universidad (Licenciatura y Postgrado), Técnico (Medio y Superior), Colegio Militar y Academia de Policias.
- (2) Otros cursos: Estudios técnicos, no se exige el sexto grado de secundaria concluido, por esa razón no se toma en cuenta como nivel superior.
- (*) Con coeficiente mayor al 20%, emplearlo solo de forma referencial.

### Definiciones y notas generales

- Nota: A partir del año 2016 se consideran factores de expansión basados en las Estimaciones y Proyecciones de Población Revisión 2025.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Ninguno»:

```sql
select anio, valor, preliminar
from 'datos/social/educacion/nivel_instruccion_alcanzado_poblacion_19_anos_o_mas_edad_sexo_area/datos.parquet'
where area_geografica is null
  and sexo is null
  and concepto = 'Ninguno'
  and es_agregado = true
order by anio;
```

Listar valores de `concepto`:

```sql
select distinct concepto
from 'datos/social/educacion/nivel_instruccion_alcanzado_poblacion_19_anos_o_mas_edad_sexo_area/datos.parquet'
order by 1;
```

## Categorías

### `concepto`

- Total
- Ninguno
- Primaria
- Secundaria
- Superior
- Otros cursos

## De dónde viene

Cuadro `c03030602` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03030602.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Instituto Nacional de Estadística, Encuesta de Hogares 2011-2025.

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
