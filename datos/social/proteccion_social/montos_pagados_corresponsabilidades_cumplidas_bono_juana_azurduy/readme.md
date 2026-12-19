# Montos pagados por corresponsabilidades cumplidas del bono Juana Azurduy (*) y transferencias de recursos provenientes de los rendimientos de las reservas internacionales netas del banco central de Bolivia para el bono Juana Azurduy, según departamento

## Qué es

Datos anuales de 2009 a 2025, por departamento. Las categorías del cuadro están en `concepto`.

|  |  |
| --- | --- |
| Periodo | 2009–2025, anual |
| Unidad | No declarada por la fuente; vea el título |
| Territorio más detallado | departamento |
| Filas | 493 |
| Tema | social / protección social / indicadores de protección social |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `departamento` | string | Departamento de Bolivia. |
| `concepto` | string | Categoría o concepto de la fila. |
| `concepto_ruta` | string | Ruta completa de `concepto` con los grupos que la contienen, separados por ' > '. Identifica la categoría sin ambigüedad cuando el nombre se repite. |
| `nivel` | integer | Nivel de profundidad en la jerarquía (1 = más general). |
| `valor` | number | Valor publicado. Nulo si la fuente no da un número. |
| `dato_faltante` | string | Por qué no hay número (según el símbolo de la fuente). Nulo cuando hay valor. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |

- Cada fila es un valor del cuadro, identificado por: `anio`, `departamento`, `concepto`, `concepto_ruta`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Use `concepto_ruta` para filtrar sin ambigüedad cuando `concepto` se repite en distintos grupos.
- Para sumar, filtre `es_agregado = false`.
- `departamento` nulo: con `es_agregado = true` es un total o promedio; con `es_agregado = false` es una partida sin departamento asignado, que forma parte de las sumas.

### Notas al pie

Valen para todo el cuadro o para sus columnas.

- Se refiere a las transferencias monetarias efectivamente cobradas.

### Definiciones y notas generales

- n.d.: No Disponible.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Total»:

```sql
select anio, valor
from 'datos/social/proteccion_social/montos_pagados_corresponsabilidades_cumplidas_bono_juana_azurduy/datos.parquet'
where departamento is null
  and concepto_ruta = 'Total'
  and es_agregado = true
order by anio;
```

Listar valores de `concepto_ruta`:

```sql
select distinct concepto_ruta, nivel
from 'datos/social/proteccion_social/montos_pagados_corresponsabilidades_cumplidas_bono_juana_azurduy/datos.parquet'
order by 1;
```

## Categorías

### `concepto` y su jerarquía (`concepto_ruta`)

6 categorías.

- Total
- MONTOS PAGADOS POR CONTROLES PRENATALES (En millones de Bs)
- MONTOS PAGADOS POR PARTOS INSTITUCIONALES CON CONTROL POSPARTO (En millones de Bs)
- MONTOS PAGADOS POR CONTROLES INTEGRALES DE SALUD DE LOS NIÑOS Y NIÑAS (En millones de Bs)
- TRANSFERENCIAS DE RECURSOS PROVENIENTES DE LOS RENDIMIENTOS DE LAS RESERVAS INTERNACIONALES NETAS DEL BCB PARA EL BONO JUANA AZURDUY (En millones de Bs)
  - Transferencias del BCB para el Bono Juana Azurduy

## De dónde viene

Cuadro `c03070105` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03070105.htm). Actualizado en la fuente el 2026-10-01; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Ministerio de Salud y Deportes (MSD) y Banco Central de Bolivia (BCB).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
