# Beneficiarios y montos pagados de la renta solidaria y bono mensual para personas con discapacidad grave y muy grave, según departamento

## Qué es

Datos anuales de 2012 a 2024, por departamento. Las categorías del cuadro están en `concepto`, `medida`.

|  |  |
| --- | --- |
| Periodo | 2012–2024, anual |
| Unidad | No declarada por la fuente; vea el título |
| Territorio más detallado | departamento |
| Filas | 234 |
| Tema | social / protección social / indicadores de protección social |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `departamento` | string | Departamento de Bolivia. |
| `concepto` | string | Categoría o concepto de la fila. |
| `medida` | string | Encabezado de columna del cuadro: qué mide el valor. Los niveles se separan con ' > '. |
| `valor` | number | Valor publicado. Nulo si la fuente no da un número. |
| `notas` | string | Identificadores de las notas al pie que se aplican a la fila, separados por comas. |

- Cada fila es un valor del cuadro, identificado por: `anio`, `departamento`, `concepto`, `medida`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Las filas de total de la fuente que coinciden con la suma de los departamentos se retiraron: obtenga el total sumando.

### Notas al pie

La columna `notas` indica las filas que llevan cada nota marcada; las demás valen para todo el cuadro.

- (*) De 2018 a 2024, los montos pagados corresponde al presupuesto asignado por el Tesoro General de la Nación y Aporte de los GAM y GAIOC.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «BENEFICIARIOS» (BONO MENSUAL PARA PERSONAS CON DISCAPACIDAD GRAVE Y MUY GRAVE):

```sql
select anio, valor
from 'datos/social/proteccion_social/beneficiarios_montos_pagados_renta_solidaria_bono_mensual_para/datos.parquet'
where departamento = 'Beni'
  and concepto = 'BENEFICIARIOS'
  and medida = 'BONO MENSUAL PARA PERSONAS CON DISCAPACIDAD GRAVE Y MUY GRAVE'
order by anio;
```

Comparar por `departamento` en 2024:

```sql
select departamento, valor
from 'datos/social/proteccion_social/beneficiarios_montos_pagados_renta_solidaria_bono_mensual_para/datos.parquet'
where concepto = 'BENEFICIARIOS'
  and medida = 'BONO MENSUAL PARA PERSONAS CON DISCAPACIDAD GRAVE Y MUY GRAVE'
  and departamento is not null
  and anio = 2024
order by valor desc;
```

Listar valores de `concepto`:

```sql
select distinct concepto
from 'datos/social/proteccion_social/beneficiarios_montos_pagados_renta_solidaria_bono_mensual_para/datos.parquet'
order by 1;
```

## Categorías

### `concepto`

- BENEFICIARIOS
- MONTOS PAGADOS Y PRESUPUESTO ASIGNADO (En millones de Bs)

### `medida`

- RENTA SOLIDARIA ANUAL
- BONO MENSUAL PARA PERSONAS CON DISCAPACIDAD GRAVE Y MUY GRAVE

## De dónde viene

Cuadro `c03070114` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03070114.htm). Actualizado en la fuente el 2025-08-28; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Ministerio de Salud y Deportes (MSD) datos de las gestiones 2012-2017; Ministerio de Trabajo Empleo y Previsión Social (MTEPS) datos de Beneficiarios, y Ministerio de Economía y Finanzas Públicas (MEFP) "Vitrina Presupuestaria Septiembre N°3 2024" datos de Montos pagados 2018-2024.

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
