# Cochabamba: ingresos por IDH, IEHD, regalías, coparticipación y HIPC ii

## Qué es

Datos anuales de 2001 a 2025, en millones de bolivianos, por ciudad. Las categorías del cuadro están en `concepto`.

|  |  |
| --- | --- |
| Periodo | 2001–2025, anual |
| Unidad | En millones de bolivianos |
| Territorio más detallado | ciudad |
| Filas | 5625 |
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
- (2) Se constituye en 2018.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «GAIOC DEL TERRITORIO DE RAQAYPAMPA» (Cochabamba):

```sql
select anio, valor, preliminar
from 'datos/macroeconomico/fiscal/cochabamba_ingresos_idh_iehd_regalias_coparticipacion_hipc_ii/datos.parquet'
where ciudad = 'Cochabamba'
  and concepto_ruta = 'GAIOC DEL TERRITORIO DE RAQAYPAMPA'
  and es_agregado = true
order by anio;
```

Comparar por `concepto_ruta` en 2025:

```sql
select concepto_ruta, valor
from 'datos/macroeconomico/fiscal/cochabamba_ingresos_idh_iehd_regalias_coparticipacion_hipc_ii/datos.parquet'
where ciudad = 'Cochabamba'
  and not es_agregado
  and concepto_ruta is not null
  and anio = 2025
order by valor desc;
```

Listar valores de `concepto_ruta`:

```sql
select distinct concepto_ruta, nivel
from 'datos/macroeconomico/fiscal/cochabamba_ingresos_idh_iehd_regalias_coparticipacion_hipc_ii/datos.parquet'
order by 1;
```

## Categorías

### `concepto` y su jerarquía (`concepto_ruta`)

225 categorías. Se muestran 68 de 225; consulte los datos para ver el resto.

- TOTAL PROVINCIAS
- TOTAL PROVINCIA: CERCADO
- MUNICIPIO: Sección Capital-Cochabamba
- TOTAL PROVINCIA: NARCISO CAMPERO
- MUNICIPIO: Primera Sección-Aiquile
- MUNICIPIO: Segunda Sección-Pasorapa
- MUNICIPIO: Tercera Sección-Omereque
- TOTAL PROVINCIA: AYOPAYA
- MUNICIPIO: Primera Sección-Ayopaya (Villa de la Independencia)
- MUNICIPIO: Segunda Sección-Morochata
- MUNICIPIO: Tercera Sección-Cocapata
- TOTAL PROVINCIA: ESTEBAN ARCE
- MUNICIPIO: Primera Sección-Tarata
- MUNICIPIO: Segunda Sección-Anzaldo
- MUNICIPIO: Tercera Sección-Arbieto
- MUNICIPIO: Cuarta Sección-Sacabamba
- TOTAL PROVINCIA: ARANI
- MUNICIPIO: Primera Sección-Arani
- MUNICIPIO: Segunda Sección-Vacas
- TOTAL PROVINCIA: ARQUE
- MUNICIPIO: Primera Sección-Arque
- MUNICIPIO: Segunda Sección-Tacopaya
- TOTAL PROVINCIA: CAPINOTA
- MUNICIPIO: Primera Sección-Capinota
- MUNICIPIO: Segunda Sección-Santivañez
- MUNICIPIO: Tercera Sección-Sicaya
- TOTAL PROVINCIA: GERMÁN JORDÁN
- MUNICIPIO: Primera Sección-Cliza
- MUNICIPIO: Segunda Sección-Toko
- MUNICIPIO: Tercera Sección-Tolata
- TOTAL PROVINCIA: QUILLACOLLO
- MUNICIPIO: Primera Sección-Quillacollo
- MUNICIPIO: Segunda Sección-Sipe Sipe
- MUNICIPIO: Tercera Sección-Tiquipaya
- MUNICIPIO: Cuarta Sección-Vinto
- MUNICIPIO: Quinta Sección-Colcapirhua
- TOTAL PROVINCIA: CHAPARE
- MUNICIPIO: Primera Sección-Sacaba
- MUNICIPIO: Segunda Sección-Colomi
- MUNICIPIO: Tercera Sección-Villa Tunari
- TOTAL PROVINCIA: TAPACARÍ
- MUNICIPIO: Primera Sección-Tapacarí
- TOTAL PROVINCIA: CARRASCO
- MUNICIPIO: Primera Sección-Totora
- MUNICIPIO: Segunda Sección-Pojo
- MUNICIPIO: Tercera Sección-Pocona
- MUNICIPIO: Cuarta Sección-Chimoré
- MUNICIPIO: Quinta Sección-Puerto Villarroel
- MUNICIPIO: Sexta Sección-Entre Ríos
- TOTAL PROVINCIA: MIZQUE
- MUNICIPIO: Primera Sección-Mizque
- MUNICIPIO: Segunda Sección-Vila Vila
- MUNICIPIO: Tercera Sección-Alalay
- TOTAL PROVINCIA: PUNATA
- MUNICIPIO: Primera Sección-Punata
- MUNICIPIO: Segunda Sección-Villa Rivero
- MUNICIPIO: Tercera Sección-San Benito
- MUNICIPIO: Cuarta Sección-Tacachi
- MUNICIPIO: Quinta Sección-Cuchumuela Villa Gualberto Villarroel
- TOTAL PROVINCIA: BOLÍVAR
- MUNICIPIO: Primera Sección-Bolívar
- TOTAL PROVINCIA: TIRAQUE
- MUNICIPIO: Primera Sección-Tiraque
- MUNICIPIO: Segunda Sección-Shinahota
- TOTAL GOB. DEPARTAMENTAL
- UNIVERSIDAD DE COCHABAMBA
- GAIOC DEL TERRITORIO DE RAQAYPAMPA
- TOTAL DEPARTAMENTO

## De dónde viene

Cuadro `c01030811` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01030811.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Ministerio de Economía y Finanzas Públicas (MEFP).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
