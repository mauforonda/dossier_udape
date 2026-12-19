# Personas con discapacidad y tutores de personas con discapacidad que trabajan en entidades públicas

## Qué es

Datos anuales de 2018 a 2025, por departamento. Las categorías del cuadro están en `concepto`, `medida`.

|  |  |
| --- | --- |
| Periodo | 2018–2025, anual |
| Unidad | No declarada por la fuente; vea el título |
| Territorio más detallado | departamento |
| Filas | 160 |
| Tema | social / protección social / indicadores de protección social |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `departamento` | string | Departamento de Bolivia. |
| `concepto` | string | Categoría o concepto de la fila. |
| `medida` | string | Encabezado de columna del cuadro: qué mide el valor. Los niveles se separan con ' > '. |
| `valor` | integer | Valor publicado. Nulo si la fuente no da un número. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |

- Cada fila es un valor del cuadro, identificado por: `anio`, `departamento`, `concepto`, `medida`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Para sumar, filtre `es_agregado = false`.
- `departamento` nulo: con `es_agregado = true` es un total o promedio; con `es_agregado = false` es una partida sin departamento asignado, que forma parte de las sumas.

### Definiciones y notas generales

- Nota: Dato actualizado a diciembre de cada gestión, según declaraciones de Planilla.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Total» (Personas con Discapacidad):

```sql
select anio, valor
from 'datos/social/proteccion_social/personas_discapacidad_tutores_personas_discapacidad_que_trabajan/datos.parquet'
where departamento is null
  and concepto = 'Total'
  and medida = 'Personas con Discapacidad'
  and es_agregado = true
order by anio;
```

Listar valores de `concepto`:

```sql
select distinct concepto
from 'datos/social/proteccion_social/personas_discapacidad_tutores_personas_discapacidad_que_trabajan/datos.parquet'
order by 1;
```

## Categorías

### `concepto`

- Total
- Cochabamaba

### `medida`

- Personas con Discapacidad
- Tutores de Personas con Discapacidad

## De dónde viene

Cuadro `c03070118` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03070118.htm). Actualizado en la fuente el 2026-10-01; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Ministerio de Trabajo, Empleo y Previsión Social (MTEPS).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
