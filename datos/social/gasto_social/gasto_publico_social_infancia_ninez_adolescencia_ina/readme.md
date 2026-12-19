# Gasto público social en la infancia, niñez y adolescencia - ina

## Qué es

Datos anuales de 2000 a 2024. Las categorías del cuadro están en `concepto`.

|  |  |
| --- | --- |
| Periodo | 2000–2024, anual (sin datos: 2009) |
| Unidad | No declarada por la fuente; vea el título |
| Territorio más detallado | nacional |
| Filas | 768 |
| Tema | social / gasto social / gasto social |
| Detalle que declara la fuente | (Por función social) (2000 - 2024) |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `concepto` | string | Categoría o concepto de la fila. |
| `concepto_ruta` | string | Ruta completa de `concepto` con los grupos que la contienen, separados por ' > '. Identifica la categoría sin ambigüedad cuando el nombre se repite. |
| `nivel` | integer | Nivel de profundidad en la jerarquía (1 = más general). |
| `valor` | number | Valor publicado. Nulo si la fuente no da un número. |
| `preliminar` | boolean | Verdadero si la fuente marca el dato como preliminar y puede revisarlo. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |

- Cada fila es un valor del cuadro, identificado por: `anio`, `concepto`, `concepto_ruta`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Use `concepto_ruta` para filtrar sin ambigüedad cuando `concepto` se repite en distintos grupos.
- Para sumar, filtre `es_agregado = false`.

### Definiciones y notas generales

- El Gasto Público Total y el Gasto Público Social corresponde al gasto consolidado del Gobierno General (GG) y de Empresas Municipales relacionadas con alguna de las funciones sociales.
- El Gasto Público Social fue estimado y armonizado en base a la nueva metodología de compilación y clasificación desarrollada por UDAPE.
- La información de la gestión 2009 no está disponible.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Gasto Público Social INA»:

```sql
select anio, valor, preliminar
from 'datos/social/gasto_social/gasto_publico_social_infancia_ninez_adolescencia_ina/datos.parquet'
where concepto_ruta = 'Como porcentaje del Gasto Público Social INA > Gasto Público Social INA'
  and es_agregado = true
order by anio;
```

Comparar por `concepto_ruta` en 2024:

```sql
select concepto_ruta, valor
from 'datos/social/gasto_social/gasto_publico_social_infancia_ninez_adolescencia_ina/datos.parquet'
where not es_agregado
  and concepto_ruta is not null
  and anio = 2024
order by valor desc;
```

Listar valores de `concepto_ruta`:

```sql
select distinct concepto_ruta, nivel
from 'datos/social/gasto_social/gasto_publico_social_infancia_ninez_adolescencia_ina/datos.parquet'
order by 1;
```

## Categorías

### `concepto` y su jerarquía (`concepto_ruta`)

36 categorías.

- En millones de Bs
  - Gasto Público Social INA
    - Medio Ambiente
    - Vivienda y Servicios Comunitarios
    - Salud
    - Actividades Recreativas, Culturales y de Religión
    - Educación
    - Protección Social
    - Otros Gastos Sociales
- Como porcentaje del PIB
  - Gasto Público Social INA
    - Medio Ambiente
    - Vivienda y Servicios Comunitarios
    - Salud
    - Actividades Recreativas, Culturales y de Religión
    - Educación
    - Protección Social
    - Otros Gastos Sociales
- Como porcentaje del Gasto Público Total
  - Gasto Público Social INA
    - Medio Ambiente
    - Vivienda y Servicios Comunitarios
    - Salud
    - Actividades Recreativas, Culturales y de Religión
    - Educación
    - Protección Social
    - Otros Gastos Sociales
- Como porcentaje del Gasto Público Social INA
  - Gasto Público Social INA
    - Medio Ambiente
    - Vivienda y Servicios Comunitarios
    - Salud
    - Actividades Recreativas, Culturales y de Religión
    - Educación
    - Protección Social
    - Otros Gastos Sociales

## De dónde viene

Cuadro `c03100102` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03100102.htm). Actualizado en la fuente el 2026-10-19; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Elaborado con información del Ministerio de Economía y Finanzas Públicas (MEFP) - Viceministerio de Presupuesto y Contabilidad Fiscal (VPCF).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
