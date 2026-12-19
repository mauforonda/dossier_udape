# Personal docente con formación postgradual, según departamento, nivel y sexo

## Qué es

Datos anuales de 2016 a 2025, en número; en porcentaje, por departamento y sexo. Las categorías del cuadro están en `concepto`, `medida`.

|  |  |
| --- | --- |
| Periodo | 2016–2025, anual |
| Unidad | En número; En porcentaje |
| Territorio más detallado | departamento |
| Filas | 2400 |
| Tema | social / educación / educación regular |
| Detalle que declara la fuente | (En número y porcentaje) (2016 - 2025) |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `departamento` | string | Departamento de Bolivia. |
| `sexo` | string | Sexo: Hombres o Mujeres. |
| `concepto` | string | Categoría o concepto de la fila. |
| `medida` | string | Encabezado de columna del cuadro: qué mide el valor. Los niveles se separan con ' > '. |
| `unidad` | string | Unidad del valor de la fila. |
| `valor` | number | Valor publicado. Nulo si la fuente no da un número. |
| `dato_faltante` | string | Por qué no hay número (según el símbolo de la fuente). Nulo cuando hay valor. |
| `preliminar` | boolean | Verdadero si la fuente marca el dato como preliminar y puede revisarlo. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |

- Cada fila es un valor del cuadro, identificado por: `anio`, `departamento`, `sexo`, `concepto`, `medida`, `unidad`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Para sumar, filtre `es_agregado = false`.
- El cuadro mezcla unidades: filtre por `unidad` antes de comparar o sumar.
- Las filas con `departamento` nulo son del ámbito nacional (total o promedio publicado por la fuente); no las sume con las de los departamentos.
- Una fila con `sexo` nulo no distingue esa dimensión: es el total o el promedio de sus categorías.

### Notas al pie

Valen para todo el cuadro o para sus columnas.

- El personal docente corresponde sólo al Sector Público.

### Definiciones y notas generales

- Nota 1: La información de maestros con formación post-gradual proviene de los registros de la Universidad Pedagógica y la Unidad de Gestión de Personal del Sistema Educativa Plurinacional (SEP).
- Nota 2: Para el cálculo de la serie de docentes, se contabiliza a estos de manera independiente de acuerdo a los niveles en los que imparten clases.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Inicial» (Grupo de columnas 1):

```sql
select anio, valor, preliminar
from 'datos/social/educacion/personal_docente_formacion_postgradual_departamento_nivel_sexo/datos.parquet'
where departamento is null
  and sexo is null
  and concepto = 'Inicial'
  and medida = 'Grupo de columnas 1'
  and unidad = 'En número'
  and es_agregado = true
order by anio;
```

Comparar por `departamento` en 2025:

```sql
select departamento, valor
from 'datos/social/educacion/personal_docente_formacion_postgradual_departamento_nivel_sexo/datos.parquet'
where sexo is null
  and concepto = 'Inicial'
  and medida = 'Grupo de columnas 1'
  and unidad = 'En número'
  and departamento is not null
  and anio = 2025
order by valor desc;
```

Listar valores de `concepto`:

```sql
select distinct concepto
from 'datos/social/educacion/personal_docente_formacion_postgradual_departamento_nivel_sexo/datos.parquet'
order by 1;
```

## Categorías

### `concepto`

- Inicial
- Primaria
- Secundaria
- Total

### `medida`

- Grupo de columnas 1
- Grupo de columnas 2

### `unidad`

- En número
- En porcentaje

## De dónde viene

Cuadro `c03030237` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03030237.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Ministerio de Educación (ME).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
