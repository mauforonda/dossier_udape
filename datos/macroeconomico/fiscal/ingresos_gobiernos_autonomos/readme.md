# Ingresos de gobiernos autónomos

## Qué es

Datos anuales de 2017 a 2025, en millones de bolivianos. Las categorías del cuadro están en `entidad`.

|  |  |
| --- | --- |
| Periodo | 2017–2025, anual |
| Unidad | En millones de bolivianos |
| Territorio más detallado | nacional |
| Filas | 270 |
| Tema | macroeconómico / fiscal / coparticipación tributaria |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `entidad` | string | Entidad de la fila. |
| `entidad_ruta` | string | Ruta completa de `entidad` con los grupos que la contienen, separados por ' > '. Identifica la categoría sin ambigüedad cuando el nombre se repite. |
| `nivel` | integer | Nivel de profundidad en la jerarquía (1 = más general). |
| `valor` | number | Valor publicado (en millones de bolivianos). Nulo si la fuente no da un número. |
| `preliminar` | boolean | Verdadero si la fuente marca el dato como preliminar y puede revisarlo. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |

- Cada fila es un valor del cuadro, identificado por: `anio`, `entidad`, `entidad_ruta`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Use `entidad_ruta` para filtrar sin ambigüedad cuando `entidad` se repite en distintos grupos.
- Para sumar, filtre `es_agregado = false`.

### Definiciones y notas generales

- Nota. A partir de 2017, el Municipio de Charagua se constituye en Gobierno Autónomo Indígena Originario Campesino Charagua Iyambae (GAIOC Charagua Iyambae).
- A partir de abril de 2018, el Municipio de Chipaya se constituye en Gobierno Autónomo Indígena Originario Campesino de la Nación Originaria Uru Chipaya (GAIOC de Uru Chipaya).
- A partir de 2018, se desprende del Municipio de Mizque el Gobierno Autónomo Indígena Originario Campesino del Territorio de Raqaypampa(GAIOC de Raqaypampa).
- A partir de 2021, el Municipio de Salinas de G. Mendoza se constituye en Gobierno Autónomo Indígena Originario Campesino de Salinas (GAIOC de Salinas).
- A partir de mayo 2021, el Municipio de Gutiérrez se constituye en Gobierno Autónomo Indígena Guaraní Kereimba Iyaambae (GAIOC Guaraní Kereimba Iyaambae).
- A partir de septiembre de 2022, se desprende del Municipio de Tomave el Gobierno Autónomo Indígena Originario Campesino de Jatun Ayllu Yura (GAIOC de Jatun Ayllu Yura).
- A partir de 2024, el Municipio de Huacaya se constituye en Gobierno Autónomo Indígena Originario Campesino de Guaraní Chaqueño de Guacaya (GAIOC de Guaraní Chaqueño de Guacaya) .
- A partir de 2024, se consolida la creación del Gobierno Autónomo Indígena Originario Campesino Territorio Indígena Multiétnico(GAIOC de Territorio Indígena Multiétnico).

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «GAIOC Guaraní Chaqueño de Huacaya»:

```sql
select anio, valor, preliminar
from 'datos/macroeconomico/fiscal/ingresos_gobiernos_autonomos/datos.parquet'
where entidad_ruta = 'GAIOC Guaraní Chaqueño de Huacaya'
  and es_agregado = true
order by anio;
```

Comparar por `entidad_ruta` en 2025:

```sql
select entidad_ruta, valor
from 'datos/macroeconomico/fiscal/ingresos_gobiernos_autonomos/datos.parquet'
where not es_agregado
  and entidad_ruta is not null
  and anio = 2025
order by valor desc;
```

Listar valores de `entidad_ruta`:

```sql
select distinct entidad_ruta, nivel
from 'datos/macroeconomico/fiscal/ingresos_gobiernos_autonomos/datos.parquet'
order by 1;
```

## Categorías

### `entidad` y su jerarquía (`entidad_ruta`)

30 categorías.

- GOBIERNOS AUTÓNOMOS INDÍGENAS ORIGINARIOS CAMPESINOS (GAIOC)
  - Coparticipación tributaria
  - IDH
- GAIOC del Territorio de Raqaypampa
  - Coparticipación tributaria
  - IDH
- GAIOC de la Nación Originaria Uru Chipaya
  - Coparticipación tributaria
  - IDH
- GAIOC de Salinas
  - Coparticipación tributaria
  - IDH
- GAIOC de Charagua Iyambae
  - Coparticipación tributaria
  - IDH
- GAIOC Guaraní Kereimba Iyaambae
  - Coparticipación tributaria
  - IDH
- GAIOC de Jatun Ayllu Yura
  - Coparticipación tributaria
  - IDH
- GAIOC Territorio Indígena Multiétnico
  - Coparticipación tributaria
  - IDH
- GAIOC Guaraní Chaqueño de Huacaya
  - Coparticipación tributaria
  - IDH
- GOBIERNOS AUTÓNOMOS REGIONALES (GAR)
  - GAR del Gran Chaco
    - Regalías por Hidrocarburos

## De dónde viene

Cuadro `c01030818` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01030818.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Ministerio de Economía y Finanzas Públicas (MEFP).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
