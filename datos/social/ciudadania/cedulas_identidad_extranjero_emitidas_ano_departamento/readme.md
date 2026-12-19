# Cédulas de identidad de extranjero emitidas por año, según departamento

## Qué es

Datos anuales de 2012 a 2025, por departamento. Las categorías del cuadro están en `concepto`.

|  |  |
| --- | --- |
| Periodo | 2012–2025, anual |
| Unidad | No declarada por la fuente; vea el título |
| Territorio más detallado | departamento |
| Filas | 504 |
| Tema | social / ciudadanía / indicadores de ciudadanía |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `departamento` | string | Departamento de Bolivia. |
| `concepto` | string | Categoría o concepto de la fila. |
| `valor` | integer | Valor publicado. Nulo si la fuente no da un número. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |

- Cada fila es un valor del cuadro, identificado por: `anio`, `departamento`, `concepto`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Para sumar, filtre `es_agregado = false`.
- Las filas con `departamento` nulo son del ámbito nacional (total o promedio publicado por la fuente); no las sume con las de los departamentos.

### Advertencias

- Algunos totales nacionales no coinciden con la suma de los departamentos; esos se conservan como filas con `departamento` nulo.

### Definiciones y notas generales

- Nota.- La Cédula de Identidad de Extranjero – CIE, se otorga a personas extranjeras con residencia legal en Bolivia.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Total cédulas» (Beni):

```sql
select anio, valor
from 'datos/social/ciudadania/cedulas_identidad_extranjero_emitidas_ano_departamento/datos.parquet'
where departamento = 'Beni'
  and concepto = 'Total cédulas'
  and es_agregado = true
order by anio;
```

Comparar por `departamento` en 2025:

```sql
select departamento, valor
from 'datos/social/ciudadania/cedulas_identidad_extranjero_emitidas_ano_departamento/datos.parquet'
where concepto = 'Total cédulas'
  and departamento is not null
  and anio = 2025
order by valor desc;
```

Listar valores de `concepto`:

```sql
select distinct concepto
from 'datos/social/ciudadania/cedulas_identidad_extranjero_emitidas_ano_departamento/datos.parquet'
order by 1;
```

## Categorías

### `concepto`

- Total cédulas
- Cédulas nuevas
- Cédulas renovadas
- Cédulas repuestas

## De dónde viene

Cuadro `c03090104` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03090104.htm). Actualizado en la fuente el 2026-10-01; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Ministerio de Gobierno (MG) - Servicio General de Identificación Personal (SEGIP).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
