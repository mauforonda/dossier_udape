# Número de atenciones y consultas externas realizadas por telesalud, según departamento

## Qué es

Datos anuales de 2014 a 2025, en número (según el título), por departamento. Las categorías del cuadro están en `concepto`.

|  |  |
| --- | --- |
| Periodo | 2014–2025, anual |
| Unidad | Número (según el título) |
| Territorio más detallado | departamento |
| Filas | 326 |
| Tema | social / salud / servicios en salud |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `departamento` | string | Departamento de Bolivia. |
| `concepto` | string | Categoría o concepto de la fila. |
| `valor` | integer | Valor publicado (número (según el título)). Nulo si la fuente no da un número. |
| `dato_faltante` | string | Por qué no hay número (según el símbolo de la fuente). Nulo cuando hay valor. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |

- Cada fila es un valor del cuadro, identificado por: `anio`, `departamento`, `concepto`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Para sumar, filtre `es_agregado = false`.
- Las filas con `departamento` nulo son del ámbito nacional (total o promedio publicado por la fuente); no las sume con las de los departamentos.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Número de atenciones realizadas en el servicio de…» (Cochabamba):

```sql
select anio, valor
from 'datos/social/salud/numero_atenciones_consultas_externas_realizadas_telesalud_departamento/datos.parquet'
where departamento = 'Cochabamba'
  and concepto = 'Número de atenciones realizadas en el servicio de TELEMEDICINA (Teleinterconsultas, Teleconsultas, Telematrías)'
  and es_agregado = false
order by anio;
```

Comparar por `departamento` en 2025:

```sql
select departamento, valor
from 'datos/social/salud/numero_atenciones_consultas_externas_realizadas_telesalud_departamento/datos.parquet'
where concepto = 'Número de atenciones realizadas en el servicio de TELEMEDICINA (Teleinterconsultas, Teleconsultas, Telematrías)'
  and departamento is not null
  and anio = 2025
order by valor desc;
```

Listar valores de `concepto`:

```sql
select distinct concepto
from 'datos/social/salud/numero_atenciones_consultas_externas_realizadas_telesalud_departamento/datos.parquet'
order by 1;
```

## Categorías

### `concepto`

- Número de consultas externas realizadas por TELESALUD
- Número de atenciones realizadas en el servicio de TELEMEDICINA (Teleinterconsultas, Teleconsultas, Telematrías)
- Número de atenciones realizadas en el servicio de TELEEDUCACIÓN (Telecapacitaciones y Telepromoción)

## De dónde viene

Cuadro `c03040209` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03040209.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Ministerio de Salud y Deportes (MSyD).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
