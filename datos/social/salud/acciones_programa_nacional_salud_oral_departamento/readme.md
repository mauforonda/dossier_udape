# Acciones del programa nacional de salud oral, según departamento

## Qué es

Datos anuales de 2010 a 2025, por departamento. Las categorías del cuadro están en `concepto`.

|  |  |
| --- | --- |
| Periodo | 2010–2025, anual |
| Unidad | No declarada por la fuente; vea el título |
| Territorio más detallado | departamento |
| Filas | 435 |
| Tema | social / salud / servicios en salud |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `departamento` | string | Departamento de Bolivia. |
| `concepto` | string | Categoría o concepto de la fila. |
| `valor` | integer | Valor publicado. Nulo si la fuente no da un número. |
| `dato_faltante` | string | Por qué no hay número (según el símbolo de la fuente). Nulo cuando hay valor. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |
| `notas` | string | Identificadores de las notas al pie que se aplican a la fila, separados por comas. |

- Cada fila es un valor del cuadro, identificado por: `anio`, `departamento`, `concepto`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Para sumar, filtre `es_agregado = false`.
- Las filas con `departamento` nulo son del ámbito nacional (total o promedio publicado por la fuente); no las sume con las de los departamentos.

### Advertencias

- Algunos totales nacionales no coinciden con la suma de los departamentos; esos se conservan como filas con `departamento` nulo.

### Notas al pie

La columna `notas` indica las filas que llevan cada nota marcada; las demás valen para todo el cuadro.

- (1) Debido a la pandemia en el 2020 no se realizaron acciones de atención primaria, ni la entrega solidaria de prótesis dental.

### Definiciones y notas generales

- Nota: Para la gestión 2020 no se reportaron acciones de atención primaria y entrega solidaria de prótesis dentales.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Acciones de Promoción» (Beni):

```sql
select anio, valor
from 'datos/social/salud/acciones_programa_nacional_salud_oral_departamento/datos.parquet'
where departamento = 'Beni'
  and concepto = 'Acciones de Promoción'
  and es_agregado = false
order by anio;
```

Comparar por `departamento` en 2025:

```sql
select departamento, valor
from 'datos/social/salud/acciones_programa_nacional_salud_oral_departamento/datos.parquet'
where concepto = 'Acciones de Promoción'
  and departamento is not null
  and anio = 2025
order by valor desc;
```

Listar valores de `concepto`:

```sql
select distinct concepto
from 'datos/social/salud/acciones_programa_nacional_salud_oral_departamento/datos.parquet'
order by 1;
```

## Categorías

### `concepto`

- Acciones de Promoción
- Acciones de Atención Primaria
- Acciones de Entrega Solidaria de Prótesis Dental

## De dónde viene

Cuadro `c03040208` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03040208.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Ministerio de Salud y Deportes (MSyD).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
