# Número de beneficiarios con el diploma de bachiller gratuito por dependencia y subsistema, según departamento y dependencia

## Qué es

Datos anuales de 2021 a 2025, en número (según el título), por departamento. Las categorías del cuadro están en `concepto`.

|  |  |
| --- | --- |
| Periodo | 2021–2025, anual |
| Unidad | Número (según el título) |
| Territorio más detallado | departamento |
| Filas | 180 |
| Tema | social / educación / educación regular |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `departamento` | string | Departamento de Bolivia. |
| `concepto` | string | Categoría o concepto de la fila. |
| `valor` | integer | Valor publicado (número (según el título)). Nulo si la fuente no da un número. |
| `preliminar` | boolean | Verdadero si la fuente marca el dato como preliminar y puede revisarlo. |

- Cada fila es un valor del cuadro, identificado por: `anio`, `departamento`, `concepto`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Las filas de total de la fuente que coinciden con la suma de los departamentos se retiraron: obtenga el total sumando.

### Definiciones y notas generales

- n.d.: No disponible.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Alternativa» (Beni):

```sql
select anio, valor, preliminar
from 'datos/social/educacion/numero_beneficiarios_diploma_bachiller_gratuito_dependencia_subsistema/datos.parquet'
where departamento = 'Beni'
  and concepto = 'Alternativa'
order by anio;
```

Comparar por `departamento` en 2025:

```sql
select departamento, valor
from 'datos/social/educacion/numero_beneficiarios_diploma_bachiller_gratuito_dependencia_subsistema/datos.parquet'
where concepto = 'Alternativa'
  and departamento is not null
  and anio = 2025
order by valor desc;
```

Listar valores de `concepto`:

```sql
select distinct concepto
from 'datos/social/educacion/numero_beneficiarios_diploma_bachiller_gratuito_dependencia_subsistema/datos.parquet'
order by 1;
```

## Categorías

### `concepto`

- Fiscal
- Privada
- Regular
- Alternativa

## De dónde viene

Cuadro `c03030227` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03030227.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Ministerio de Educación (ME).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
