# Beneficiarios y pagos de la Renta Dignidad, según departamento

## Qué es

Datos anuales de 2008 a 2025, por departamento. Las categorías del cuadro están en `concepto`.

|  |  |
| --- | --- |
| Periodo | 2008–2025, anual |
| Unidad | No declarada por la fuente; vea el título |
| Territorio más detallado | departamento |
| Filas | 324 |
| Tema | social / protección social / indicadores de protección social |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `departamento` | string | Departamento de Bolivia. |
| `concepto` | string | Categoría o concepto de la fila. |
| `valor` | number | Valor publicado. Nulo si la fuente no da un número. |
| `preliminar` | boolean | Verdadero si la fuente marca el dato como preliminar y puede revisarlo. |
| `notas` | string | Identificadores de las notas al pie que se aplican a la fila, separados por comas. |

- Cada fila es un valor del cuadro, identificado por: `anio`, `departamento`, `concepto`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Las filas de total de la fuente que coinciden con la suma de los departamentos se retiraron: obtenga el total sumando.

### Notas al pie

La columna `notas` indica las filas que llevan cada nota marcada; las demás valen para todo el cuadro.

- Información actualizada al 20 de mayo de 2026.
- (**) Personas que a la fecha, cobraron al menos una vez la Renta Dignidad, según el lugar en el que se encuentra registrado cada Beneficiario.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «MONTO TRANSFERIDO A BENEFICIARIOS (En millones de Bs)» (Beni):

```sql
select anio, valor, preliminar
from 'datos/social/proteccion_social/beneficiarios_pagos_renta_dignidad_departamento/datos.parquet'
where departamento = 'Beni'
  and concepto = 'MONTO TRANSFERIDO A BENEFICIARIOS (En millones de Bs)'
order by anio;
```

Comparar por `departamento` en 2025:

```sql
select departamento, valor
from 'datos/social/proteccion_social/beneficiarios_pagos_renta_dignidad_departamento/datos.parquet'
where concepto = 'MONTO TRANSFERIDO A BENEFICIARIOS (En millones de Bs)'
  and departamento is not null
  and anio = 2025
order by valor desc;
```

Listar valores de `concepto`:

```sql
select distinct concepto
from 'datos/social/proteccion_social/beneficiarios_pagos_renta_dignidad_departamento/datos.parquet'
order by 1;
```

## Categorías

### `concepto`

- NÚMERO DE BENEFICIARIOS
- MONTO TRANSFERIDO A BENEFICIARIOS (En millones de Bs)

## De dónde viene

Cuadro `c03070102` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03070102.htm). Actualizado en la fuente el 2026-10-01; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Autoridad de Fiscalización y Control de Pensiones y Seguros (APS).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
