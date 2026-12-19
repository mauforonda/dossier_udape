# Tarija: ingresos por IDH, IEHD, regalías, coparticipación y HIPC ii

## Qué es

Datos anuales de 2001 a 2025, en millones de bolivianos, por ciudad. Las categorías del cuadro están en `concepto`.

|  |  |
| --- | --- |
| Periodo | 2001–2025, anual |
| Unidad | En millones de bolivianos |
| Territorio más detallado | ciudad |
| Filas | 1750 |
| Tema | macroeconómico / fiscal / coparticipación tributaria |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `ciudad` | string | Ciudad a la que se refieren los datos (figura en el título del cuadro). |
| `concepto` | string | Categoría o concepto de la fila. |
| `concepto_ruta` | string | Ruta completa de `concepto` con los grupos que la contienen, separados por ' > '. Identifica la categoría sin ambigüedad cuando el nombre se repite. |
| `nivel` | integer | Nivel de profundidad en la jerarquía (1 = más general). |
| `valor` | number | Valor publicado (en millones de bolivianos). Nulo si la fuente no da un número. |
| `preliminar` | boolean | Verdadero si la fuente marca el dato como preliminar y puede revisarlo. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |
| `notas` | string | Identificadores de las notas al pie que se aplican a la fila, separados por comas. |

- Cada fila es un valor del cuadro, identificado por: `anio`, `ciudad`, `concepto`, `concepto_ruta`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Use `concepto_ruta` para filtrar sin ambigüedad cuando `concepto` se repite en distintos grupos.
- Para sumar, filtre `es_agregado = false`.

### Notas al pie

La columna `notas` indica las filas que llevan cada nota marcada; las demás valen para todo el cuadro.

- (1) Impuesto Directo a los Hidrocarburos (IDH) se incorpora por Ley a partir de 2005.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «GOBIERNO AUTÓNOMO REGIONAL DEL GRAN CHACO» (Tarija):

```sql
select anio, valor, preliminar
from 'datos/macroeconomico/fiscal/tarija_ingresos_idh_iehd_regalias_coparticipacion_hipc_ii/datos.parquet'
where ciudad = 'Tarija'
  and concepto_ruta = 'GOBIERNO AUTÓNOMO REGIONAL DEL GRAN CHACO'
  and es_agregado = true
order by anio;
```

Comparar por `concepto_ruta` en 2025:

```sql
select concepto_ruta, valor
from 'datos/macroeconomico/fiscal/tarija_ingresos_idh_iehd_regalias_coparticipacion_hipc_ii/datos.parquet'
where ciudad = 'Tarija'
  and not es_agregado
  and concepto_ruta is not null
  and anio = 2025
order by valor desc;
```

Listar valores de `concepto_ruta`:

```sql
select distinct concepto_ruta, nivel
from 'datos/macroeconomico/fiscal/tarija_ingresos_idh_iehd_regalias_coparticipacion_hipc_ii/datos.parquet'
order by 1;
```

## Categorías

### `concepto` y su jerarquía (`concepto_ruta`)

70 categorías.

- TOTAL PROVINCIAS
  - Coparticipación tributaria
  - IDH
  - Ley Diálogo (HIPC II)
- TOTAL PROVINCIA: CERCADO
- MUNICIPIO: Sección Capital-Tarija
  - Coparticipación tributaria
  - IDH
  - Ley Diálogo (HIPC II)
- TOTAL PROVINCIA: ANICETO ARCE
- MUNICIPIO: Primera Sección-Padcaya
  - Coparticipación tributaria
  - IDH
  - Ley Diálogo (HIPC II)
- MUNICIPIO: Segunda Sección-Bermejo
  - Coparticipación tributaria
  - IDH
  - Ley Diálogo (HIPC II)
- TOTAL PROVINCIA: GRAN CHACO
- MUNICIPIO: Primera Sección-Yacuiba
  - Coparticipación tributaria
  - IDH
  - Ley Diálogo (HIPC II)
- MUNICIPIO: Segunda Sección-Caraparí
  - Coparticipación tributaria
  - IDH
  - Ley Diálogo (HIPC II)
- MUNICIPIO: Tercera Sección-Villamontes
  - Coparticipación tributaria
  - IDH
  - Ley Diálogo (HIPC II)
- TOTAL PROVINCIA: JOSÉ MARÍA AVILÉS
- MUNICIPIO: Primera Sección-Uriondo
  - Coparticipación tributaria
  - IDH
  - Ley Diálogo (HIPC II)
- MUNICIPIO: Segunda Sección-Yunchará
  - Coparticipación tributaria
  - IDH
  - Ley Diálogo (HIPC II)
- TOTAL PROVINCIA: EUSTAQUIO MÉNDEZ
- MUNICIPIO: Primera Sección-Villa San Lorenzo
  - Coparticipación tributaria
  - IDH
  - Ley Diálogo (HIPC II)
- MUNICIPIO: Segunda Sección-El Puente
  - Coparticipación tributaria
  - IDH
  - Ley Diálogo (HIPC II)
- TOTAL PROVINCIA: BURNET O'CONNOR
- MUNICIPIO: Primera Sección-Entre Ríos
  - Coparticipación tributaria
  - IDH
  - Ley Diálogo (HIPC II)
- TOTAL GOB. DEPARTAMENTAL
  - Regalías por Hidrocarburos
  - IDH
  - IEHD
- UNIVERSIDADES TARIJA
  - Coparticipación tributaria
  - IDH
  - IEHD
- GOBIERNO AUTÓNOMO REGIONAL DEL GRAN CHACO
  - Regalías por Hidrocarburos
- TOTAL DEPARTAMENTO
  - Coparticipación tributaria
  - IDH
  - Ley Diálogo (HIPC II)
  - IEHD
  - Regalías por Hidrocarburos

## De dónde viene

Cuadro `c01030814` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01030814.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Ministerio de Economía y Finanzas Públicas (MEFP).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
