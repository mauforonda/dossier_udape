# Número de casos nuevos de cáncer por sexo y tipo de cáncer

## Qué es

Datos anuales de 2016 a 2024, en número (según el título), por sexo. Las categorías del cuadro están en `concepto`.

|  |  |
| --- | --- |
| Periodo | 2016–2024, anual |
| Unidad | Número (según el título) |
| Territorio más detallado | nacional |
| Filas | 243 |
| Tema | social / salud / enfermedades no transmisibles |

Todos los valores están bajo el encabezado «Casos nuevos de cáncer».

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `sexo` | string | Sexo: Hombres o Mujeres. |
| `concepto` | string | Categoría o concepto de la fila. |
| `concepto_ruta` | string | Ruta completa de `concepto` con los grupos que la contienen, separados por ' > '. Identifica la categoría sin ambigüedad cuando el nombre se repite. |
| `nivel` | integer | Nivel de profundidad en la jerarquía (1 = más general). |
| `valor` | integer | Valor publicado (número (según el título)). Nulo si la fuente no da un número. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |

- Cada fila es un valor del cuadro, identificado por: `anio`, `sexo`, `concepto`, `concepto_ruta`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Use `concepto_ruta` para filtrar sin ambigüedad cuando `concepto` se repite en distintos grupos.
- Para sumar, filtre `es_agregado = false`.

### Definiciones y notas generales

- Nota. La información para la gestión 2025 se encuentra en proceso de recolección de datos a nivel nacional y en etapa de análisis epidemiológico, para su posterior publicación.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Total» (Hombres):

```sql
select anio, valor
from 'datos/social/salud/numero_casos_nuevos_cancer_sexo_tipo_cancer/datos.parquet'
where sexo = 'Hombres'
  and concepto_ruta = 'Total'
  and es_agregado = true
order by anio;
```

Comparar por `concepto_ruta` en 2024:

```sql
select concepto_ruta, valor
from 'datos/social/salud/numero_casos_nuevos_cancer_sexo_tipo_cancer/datos.parquet'
where sexo = 'Hombres'
  and not es_agregado
  and concepto_ruta is not null
  and anio = 2024
order by valor desc;
```

Listar valores de `concepto_ruta`:

```sql
select distinct concepto_ruta, nivel
from 'datos/social/salud/numero_casos_nuevos_cancer_sexo_tipo_cancer/datos.parquet'
order by 1;
```

## Categorías

### `concepto` y su jerarquía (`concepto_ruta`)

27 categorías.

- Cérvix
- Colon
- Estomago
- Hígado
- Leucemia
- Linfoma
- Mama
- Ovario
- Piel
- Pulmón
- Tiroides
- Vesícula biliar
- Otras localizaciones
- Total mujeres
- Total hombres
  - Colon
  - Estomago
  - Hígado
  - Leucemia
  - Linfoma
  - Piel
  - Próstata
  - Pulmón
  - Tiroides
  - Vesícula biliar
  - Otras localizaciones
- Total

## De dónde viene

Cuadro `c03040404` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03040404.htm). Actualizado en la fuente el 2026-10-01; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Ministerio de Salud y Deportes (MSyD).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
