# Afiliados y presupuesto ejecutado del seguro de salud para el adulto mayor (sspam)

## Qué es

Datos anuales de 2008 a 2013, por departamento. Las categorías del cuadro están en `concepto`, `medida`.

|  |  |
| --- | --- |
| Periodo | 2008–2013, anual |
| Unidad | No declarada por la fuente; vea el título |
| Territorio más detallado | departamento |
| Filas | 120 |
| Tema | social / salud / servicios en salud |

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
| `notas` | string | Identificadores de las notas al pie que se aplican a la fila, separados por comas. |

- Cada fila es un valor del cuadro, identificado por: `anio`, `departamento`, `concepto`, `medida`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Para sumar, filtre `es_agregado = false`.
- Las filas con `departamento` nulo son del ámbito nacional (total o promedio publicado por la fuente); no las sume con las de los departamentos.

### Notas al pie

La columna `notas` indica las filas que llevan cada nota marcada; las demás valen para todo el cuadro.

- (1) Los datos de presupuesto ejecutado fueron calculados con información del Ministerio de Economía y Finanzas Públicas (MEFP).

### Definiciones y notas generales

- Nota: Los datos de afiliación fueron extraídos de SICOFS y SEDES.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Presupuesto Ejecutado» (Total):

```sql
select anio, valor
from 'datos/social/salud/afiliados_presupuesto_ejecutado_seguro_salud_para_adulto_mayor_sspam/datos.parquet'
where departamento is null
  and concepto = 'Presupuesto Ejecutado'
  and medida = 'Total'
  and es_agregado = true
order by anio;
```

Listar valores de `concepto`:

```sql
select distinct concepto
from 'datos/social/salud/afiliados_presupuesto_ejecutado_seguro_salud_para_adulto_mayor_sspam/datos.parquet'
order by 1;
```

## Categorías

### `concepto`

- Total
- Presupuesto Ejecutado

### `medida`

- Afiliaciones
- Total

## De dónde viene

Cuadro `c03040205` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03040205.htm). Actualizado en la fuente el 2024-10-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Ministerio de Salud y Deportes (MSyD).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
