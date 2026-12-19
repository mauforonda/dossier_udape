# Beneficiarios, unidades educativas y montos del bono Juancito Pinto, según departamento

## Qué es

Datos anuales de 2006 a 2025, por departamento. Las categorías del cuadro están en `concepto`.

|  |  |
| --- | --- |
| Periodo | 2006–2025, anual |
| Unidad | No declarada por la fuente; vea el título |
| Territorio más detallado | departamento |
| Filas | 540 |
| Tema | social / protección social / indicadores de protección social |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `departamento` | string | Departamento de Bolivia. |
| `concepto` | string | Categoría o concepto de la fila. |
| `valor` | number | Valor publicado. Nulo si la fuente no da un número. |

- Cada fila es un valor del cuadro, identificado por: `anio`, `departamento`, `concepto`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Las filas de total de la fuente que coinciden con la suma de los departamentos se retiraron: obtenga el total sumando.

### Definiciones y notas generales

- 2006-2012 Reportes de estudiantes beneficiados Banco de Desarrollo Productivo - Sociedad Anónima Mixta (BDP-SAM).
- 2013-2019 Reporte de las Fuerzas Armadas al Sistema de Seguimiento y Monitoreo del Bono Juancito Pinto.
- 2020 Reporte de estudiantes beneficiados proporcionado por la Gestora Pública de Seguridad Social de Largo Plazo (GESTORA).
- 2021-2025 Reporte de estudiantes beneficiados proporcionado por del Banco Unión S.A..

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «NÚMERO DE NIÑAS, NIÑOS Y ADOLESCENTES BENEFICIARIOS» (Beni):

```sql
select anio, valor
from 'datos/social/proteccion_social/beneficiarios_unidades_educativas_montos_bono_juancito_pinto/datos.parquet'
where departamento = 'Beni'
  and concepto = 'NÚMERO DE NIÑAS, NIÑOS Y ADOLESCENTES BENEFICIARIOS'
order by anio;
```

Comparar por `departamento` en 2025:

```sql
select departamento, valor
from 'datos/social/proteccion_social/beneficiarios_unidades_educativas_montos_bono_juancito_pinto/datos.parquet'
where concepto = 'NÚMERO DE NIÑAS, NIÑOS Y ADOLESCENTES BENEFICIARIOS'
  and departamento is not null
  and anio = 2025
order by valor desc;
```

Listar valores de `concepto`:

```sql
select distinct concepto
from 'datos/social/proteccion_social/beneficiarios_unidades_educativas_montos_bono_juancito_pinto/datos.parquet'
order by 1;
```

## Categorías

### `concepto`

- NÚMERO DE NIÑAS, NIÑOS Y ADOLESCENTES BENEFICIARIOS
- NÚMERO DE UNIDADES EDUCATIVAS ATENDIDAS
- TRANSFERENCIAS (En millones de Bs)

## De dónde viene

Cuadro `c03070101` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03070101.htm). Actualizado en la fuente el 2026-10-01; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Ministerio de Educación (ME).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
