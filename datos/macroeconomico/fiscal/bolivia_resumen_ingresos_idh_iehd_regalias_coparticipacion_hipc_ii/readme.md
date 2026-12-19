# Bolivia resumen: ingresos por IDH, IEHD, regalías, coparticipación y HIPC ii

## Qué es

Datos anuales de 2001 a 2025, en millones de bolivianos. Las categorías del cuadro están en `concepto`.

|  |  |
| --- | --- |
| Periodo | 2001–2025, anual |
| Unidad | En millones de bolivianos |
| Territorio más detallado | nacional |
| Filas | 575 |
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

- En 2024 la fuente publica para los gobiernos autónomos departamentales un total de 2.175,0, pero regalías, IDH e IEHD suman 2.135,4.
- En «TOTAL GOBIERNOS AUTÓNOMOS DEPARTAMENTALES» el valor publicado difiere de la suma de su detalle en: 2024.

### Notas al pie

La columna `notas` indica las filas que llevan cada nota marcada; las demás valen para todo el cuadro.

- (1) Regalías por Hidrocarburos.

### Definiciones y notas generales

- Nota. A partir de 2017, el Municipio de Charagua se constituye en Gobierno Autónomo Indígena Originario Campesino Charagua Iyambae (GAIOC Charagua Iyambae).
- A partir de abril de 2018, el Municipio de Chipaya se constituye en Gobierno Autónomo Indígena Originario Campesino de la Nación Originaria Uru Chipaya (GAIOC de Uru Chipaya).
- A partir de 2018, se desprende del Municipio de Mizque el Gobierno Autónomo Indígena Originario Campesino del Territorio de Raqaypampa(GAIOC de Raqaypampa).
- A partir de 2021, el Municipio de Salinas de G. Mendoza se constituye en Gobierno Autónomo Indígena Originario Campesino de Salinas (GAIOC de Salinas).
- A partir de mayo 2021, el Municipio de Gutiérrez se constituye en Gobierno Autónomo Indígena Guaraní Kereimba Iyaambae (GAIOC Guaraní Kereimba Iyaambae).
- A partir de septiembre de 2022, se desprende del Municipio de Tomave el Gobierno Autónomo Indígena Originario Campesino de Jatun Ayllu Yura (GAIOC de Jatun Ayllu Yura).
- A partir de 2024, el municipio de Huacaya se constituye en Gobierno Autónomo Indígena Originario Campesino de Guaraní Chaqueño de Guacaya (GAIOC de Guaraní Chaqueño de Guacaya) .
- A partir de 2024, se consolida la creación del Gobierno Autónomo Indígena Originario Campesino Territorio Indígena Multiétnico(GAIOC de Territorio Indígena Multiétnico).

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «INGRESOS NACIONALES»:

```sql
select anio, valor, preliminar
from 'datos/macroeconomico/fiscal/bolivia_resumen_ingresos_idh_iehd_regalias_coparticipacion_hipc_ii/datos.parquet'
where concepto_ruta = 'INGRESOS NACIONALES'
  and es_agregado = true
order by anio;
```

Comparar por `concepto_ruta` en 2025:

```sql
select concepto_ruta, valor
from 'datos/macroeconomico/fiscal/bolivia_resumen_ingresos_idh_iehd_regalias_coparticipacion_hipc_ii/datos.parquet'
where not es_agregado
  and concepto_ruta is not null
  and anio = 2025
order by valor desc;
```

Listar valores de `concepto_ruta`:

```sql
select distinct concepto_ruta, nivel
from 'datos/macroeconomico/fiscal/bolivia_resumen_ingresos_idh_iehd_regalias_coparticipacion_hipc_ii/datos.parquet'
order by 1;
```

## Categorías

### `concepto` y su jerarquía (`concepto_ruta`)

23 categorías.

- TOTAL GOBIERNOS AUTÓNOMOS MUNICIPALES
  - COPARTICIPACIÓN TRIBUTARIA
  - IDH
  - HIPC II
- TOTAL GOBIERNOS AUTÓNOMOS DEPARTAMENTALES
  - REGALÍAS DEPARTAMENTALES
  - IDH
  - IEHD
- TOTAL UNIVERSIDADES
  - COPARTICIPACIÓN TRIBUTARIA
  - IDH
  - IEHD
- TOTAL GOBIERNOS AUTÓNOMOS INDÍGENAS ORIGINARIOS CAMPESINOS (GAIOC)
  - COPARTICIPACIÓN TRIBUTARIA
  - IDH
- TOTAL GOBIERNO AUTÓNOMO REGIONAL (GAR)
  - REGALÍAS DEPARTAMENTALES
- INGRESOS NACIONALES
  - TOTAL COPARTICIPACIÓN TRIBUTARIA
  - TOTAL IDH
  - TOTAL HIPC II
  - TOTAL REGALÍAS DEPARTAMENTALES
  - TOTAL IEHD

## De dónde viene

Cuadro `c01030808` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01030808.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Ministerio de Economía y Finanzas Públicas (MEFP).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
