# Pando: ingresos por IDH, IEHD, regalías, coparticipación y HIPC ii

## Qué es

Datos anuales de 2001 a 2025, en millones de bolivianos. Las categorías del cuadro están en `concepto`.

|  |  |
| --- | --- |
| Periodo | 2001–2025, anual |
| Unidad | En millones de bolivianos |
| Territorio más detallado | nacional |
| Filas | 2075 |
| Tema | macroeconómico / fiscal / coparticipación tributaria |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `concepto` | string | Categoría o concepto de la fila. |
| `concepto_ruta` | string | Ruta completa de `concepto` con los grupos que la contienen, separados por ' > '. Identifica la categoría sin ambigüedad cuando el nombre se repite. |
| `nivel` | integer | Nivel de profundidad en la jerarquía (1 = más general). |
| `valor` | number | Valor publicado (en millones de bolivianos). Nulo si la fuente no da un número. |
| `preliminar` | boolean | Verdadero si la fuente marca el dato como preliminar y puede revisarlo. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |
| `notas` | string | Identificadores de las notas al pie que se aplican a la fila, separados por comas. |

- Cada fila es un valor del cuadro, identificado por: `anio`, `concepto`, `concepto_ruta`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Use `concepto_ruta` para filtrar sin ambigüedad cuando `concepto` se repite en distintos grupos.
- Para sumar, filtre `es_agregado = false`.

### Advertencias

- En 2025 la fuente publica para Bolpebra un total de 10,7, pero coparticipación e IDH suman 4,25; por eso el total de provincias (237,4) tampoco es la suma de su detalle (230,9).
- En «TOTAL PROVINCIAS» el valor publicado difiere de la suma de su detalle en: 2025.
- En «MUNICIPIO: Segunda Sección-Bolpebra» el valor publicado difiere de la suma de su detalle en: 2025.

### Notas al pie

La columna `notas` indica las filas que llevan cada nota marcada; las demás valen para todo el cuadro.

- (1) Impuesto Directo a los Hidrocarburos (IDH) se incorpora por Ley a partir de 2005.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «MUNICIPIO: Primera Sección-Nueva Esperanza»:

```sql
select anio, valor, preliminar
from 'datos/macroeconomico/fiscal/pando_ingresos_idh_iehd_regalias_coparticipacion_hipc_ii/datos.parquet'
where concepto_ruta = 'MUNICIPIO: Primera Sección-Nueva Esperanza'
  and es_agregado = true
order by anio;
```

Comparar por `concepto_ruta` en 2025:

```sql
select concepto_ruta, valor
from 'datos/macroeconomico/fiscal/pando_ingresos_idh_iehd_regalias_coparticipacion_hipc_ii/datos.parquet'
where not es_agregado
  and concepto_ruta is not null
  and anio = 2025
order by valor desc;
```

Listar valores de `concepto_ruta`:

```sql
select distinct concepto_ruta, nivel
from 'datos/macroeconomico/fiscal/pando_ingresos_idh_iehd_regalias_coparticipacion_hipc_ii/datos.parquet'
order by 1;
```

## Categorías

### `concepto` y su jerarquía (`concepto_ruta`)

83 categorías.

- TOTAL PROVINCIAS
  - Coparticipación tributaria
  - IDH
  - Ley Diálogo (HIPC)
- TOTAL PROVINCIA: NICOLÁS SUAREZ
- MUNICIPIO: Sección Capital-Cobija
  - Coparticipación tributaria
  - IDH
  - Ley Diálogo (HIPC)
- MUNICIPIO: Primera Sección-Porvenir
  - Coparticipación tributaria
  - IDH
  - Ley Diálogo (HIPC)
- MUNICIPIO: Segunda Sección-Bolpebra
  - Coparticipación tributaria
  - IDH
  - Ley Diálogo (HIPC)
- MUNICIPIO: Tercera Sección-Bella Flor
  - Coparticipación tributaria
  - IDH
  - Ley Diálogo (HIPC)
- TOTAL PROVINCIA: MANURIPI
- MUNICIPIO: Primera Sección-Puerto Rico
  - Coparticipación tributaria
  - IDH
  - Ley Diálogo (HIPC)
- MUNICIPIO: Segunda Sección-San Pedro
  - Coparticipación tributaria
  - IDH
  - Ley Diálogo (HIPC)
- MUNICIPIO: Tercera Sección-Filadelfia
  - Coparticipación tributaria
  - IDH
  - Ley Diálogo (HIPC)
- TOTAL PROVINCIA: MADRE DE DIOS
- MUNICIPIO: Primera Sección-Puerto Gonzalo Moreno
  - Coparticipación tributaria
  - IDH
  - Ley Diálogo (HIPC)
- MUNICIPIO: Segunda Sección-San Lorenzo
  - Coparticipación tributaria
  - IDH
  - Ley Diálogo (HIPC)
- MUNICIPIO: Tercera Sección-Sena
  - Coparticipación tributaria
  - IDH
  - Ley Diálogo (HIPC)
- TOTAL PROVINCIA: ABUNA
- MUNICIPIO: Primera Sección-Santa Rosa del Abuná
  - Coparticipación tributaria
  - IDH
  - Ley Diálogo (HIPC)
- MUNICIPIO: Segunda Sección-Ingavi
  - Coparticipación tributaria
  - IDH
  - Ley Diálogo (HIPC)
- TOTAL PROVINCIA: FEDERICO ROMAN
- MUNICIPIO: Primera Sección-Nueva Esperanza
  - Coparticipación tributaria
  - IDH
  - Ley Diálogo (HIPC)
- MUNICIPIO: Segunda Sección-Villa Nueva (Loma Alta)
  - Coparticipación tributaria
  - IDH
  - Ley Diálogo (HIPC)
- MUNICIPIO: Tercera Sección-Santos Mercado
  - Coparticipación tributaria
  - IDH
  - Ley Diálogo (HIPC)
- TOTAL GOB. DEPARTAMENTAL
  - Regalías por Hidrocarburos
  - IDH
  - IEHD
- UNIVERSIDADES PANDO
  - Coparticipación tributaria
  - IDH
  - IEHD
- TOTAL DEPARTAMENTO
  - Coparticipación tributaria
  - IDH
  - Ley Diálogo (HIPC)
  - IEHD
  - Regalías por Hidrocarburos

## De dónde viene

Cuadro `c01030817` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01030817.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Ministerio de Economía y Finanzas Públicas (MEFP).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
