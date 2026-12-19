# Número de institutos técnicos tecnológicos fiscales y de convenio y número de docentes, según departamento

## Qué es

Datos anuales de 2000 a 2025, en número (según el título), por departamento. Las categorías del cuadro están en `concepto`.

|  |  |
| --- | --- |
| Periodo | 2000–2025, anual |
| Unidad | Número (según el título) |
| Territorio más detallado | departamento |
| Filas | 473 |
| Tema | social / educación / educación superior |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `departamento` | string | Departamento de Bolivia. |
| `concepto` | string | Categoría o concepto de la fila. |
| `valor` | integer | Valor publicado (número (según el título)). Nulo si la fuente no da un número. |
| `dato_faltante` | string | Por qué no hay número (según el símbolo de la fuente). Nulo cuando hay valor. |
| `preliminar` | boolean | Verdadero si la fuente marca el dato como preliminar y puede revisarlo. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |
| `notas` | string | Identificadores de las notas al pie que se aplican a la fila, separados por comas. |

- Cada fila es un valor del cuadro, identificado por: `anio`, `departamento`, `concepto`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Para sumar, filtre `es_agregado = false`.
- Las filas con `departamento` nulo son del ámbito nacional (total o promedio publicado por la fuente); no las sume con las de los departamentos.

### Notas al pie

La columna `notas` indica las filas que llevan cada nota marcada; las demás valen para todo el cuadro.

- (1) A partir de la gestión 2006 la información fue ajustada con información de la Dirección General de Educación Superior Técnica, Tecnológica, Lingüística y Artística (DGESTTLA).

### Definiciones y notas generales

- n.d.: No disponible.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Número de institutos técnicos tecnológicos fiscales y de convenio» (Beni):

```sql
select anio, valor, preliminar
from 'datos/social/educacion/numero_institutos_tecnicos_tecnologicos_fiscales_convenio_numero/datos.parquet'
where departamento = 'Beni'
  and concepto = 'Número de institutos técnicos tecnológicos fiscales y de convenio'
  and es_agregado = false
order by anio;
```

Comparar por `departamento` en 2025:

```sql
select departamento, valor
from 'datos/social/educacion/numero_institutos_tecnicos_tecnologicos_fiscales_convenio_numero/datos.parquet'
where concepto = 'Número de institutos técnicos tecnológicos fiscales y de convenio'
  and departamento is not null
  and anio = 2025
order by valor desc;
```

Listar valores de `concepto`:

```sql
select distinct concepto
from 'datos/social/educacion/numero_institutos_tecnicos_tecnologicos_fiscales_convenio_numero/datos.parquet'
order by 1;
```

## Categorías

### `concepto`

- Número de institutos técnicos tecnológicos fiscales y de convenio
- Número de docentes

## De dónde viene

Cuadro `c03030519` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03030519.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Ministerio de Educación (ME).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
