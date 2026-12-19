# Oruro: ingresos por IDH, IEHD, regalías, coparticipación y HIPC ii

## Qué es

Datos anuales de 2001 a 2025, en millones de bolivianos, por ciudad. Las categorías del cuadro están en `concepto`.

|  |  |
| --- | --- |
| Periodo | 2001–2025, anual |
| Unidad | En millones de bolivianos |
| Territorio más detallado | ciudad |
| Filas | 4500 |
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

- (1) No percibe regalías por hidrocarburos.
- (2) Impuesto Directo a los Hidrocarburos (IDH) se incorpora por Ley a partir de 2005.
- (3) Se constituye en 2018.
- (4) Se constituye en 2021.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «GAIOC DE SALINAS» (Oruro):

```sql
select anio, valor, preliminar
from 'datos/macroeconomico/fiscal/oruro_ingresos_idh_iehd_regalias_coparticipacion_hipc_ii/datos.parquet'
where ciudad = 'Oruro'
  and concepto_ruta = 'GAIOC DE SALINAS'
  and es_agregado = true
order by anio;
```

Comparar por `concepto_ruta` en 2025:

```sql
select concepto_ruta, valor
from 'datos/macroeconomico/fiscal/oruro_ingresos_idh_iehd_regalias_coparticipacion_hipc_ii/datos.parquet'
where ciudad = 'Oruro'
  and not es_agregado
  and concepto_ruta is not null
  and anio = 2025
order by valor desc;
```

Listar valores de `concepto_ruta`:

```sql
select distinct concepto_ruta, nivel
from 'datos/macroeconomico/fiscal/oruro_ingresos_idh_iehd_regalias_coparticipacion_hipc_ii/datos.parquet'
order by 1;
```

## Categorías

### `concepto` y su jerarquía (`concepto_ruta`)

180 categorías. Se muestran 57 de 180; consulte los datos para ver el resto.

- TOTAL PROVINCIAS
- TOTAL PROVINCIA: CERCADO
- MUNICIPIO: Sección Capital-Oruro
- MUNICIPIO: Primera Sección-Caracollo
- MUNICIPIO: Segunda Sección-El Choro
- MUNICIPIO: Tercera Sección-Soracachi
- TOTAL PROVINCIA: EDUARDO AVAROA
- MUNICIPIO: Primera Sección-Challapata
- MUNICIPIO: Segunda Sección-Quillacas
- TOTAL PROVINCIA: CARANGAS
- MUNICIPIO: Primera Sección-Corque
- MUNICIPIO: Segunda Sección-Choque Cota
- TOTAL PROVINCIA: SAJAMA
- MUNICIPIO: Primera Sección-Curahuara de Carangas
- MUNICIPIO: Segunda Sección-Turco
- TOTAL PROVINCIA: LITORAL
- MUNICIPIO: Primera Sección-Huachacalla
- MUNICIPIO: Segunda Sección-Escara
- MUNICIPIO: Tercera Sección-Cruz de Machacamarca
- MUNICIPIO: Cuarta Sección-Yunguyo de Litoral
- MUNICIPIO: Quinta Sección-Esmeralda
- TOTAL PROVINCIA: POOPÓ
- MUNICIPIO: Primera Sección-Poopó
- MUNICIPIO: Segunda Sección-Pazña
- MUNICIPIO: Tercera Sección-Antequera
- TOTAL PROVINCIA: PANTALEON DALENCE
- MUNICIPIO: Primera Sección-Huanuni
- MUNICIPIO: Segunda Sección-Machacamarca
- TOTAL PROVINCIA: LADISLAO CABRERA
- MUNICIPIO: Primera Sección-Salinas de García Mendoza
- MUNICIPIO: Segunda Sección-Pampa Aullagas
- TOTAL PROVINCIA: ATAHUALLPA
- MUNICIPIO: Primera Sección-Sabaya
- MUNICIPIO: Segunda Sección-Coipasa
- MUNICIPIO: Tercera Sección-Chipaya
- TOTAL PROVINCIA: SAUCARÍ
- MUNICIPIO: Primera Sección-Toledo
- TOTAL PROVINCIA: TOMÁS BARRÓN
- MUNICIPIO: Primera Sección-Eucaliptus
- TOTAL PROVINCIA: SUD CARANGAS
- MUNICIPIO: Primera Sección-Santiago de Andamarca
- MUNICIPIO: Segunda Sección-Belén de Andamarca
- TOTAL PROVINCIA: SAN PEDRO DE TOTORA
- MUNICIPIO: Primera Sección-San Pedro de Totora
- TOTAL PROVINCIA: SEBASTIÁN PAGADOR
- MUNICIPIO: Primera Sección-Huari
- TOTAL PROVINCIA: NOR CARANGAS
- MUNICIPIO: Primera Sección-Huayllamarca
- TOTAL PROVINCIA: PUERTO DE MEJILLONES
- MUNICIPIO: Primera Sección-La Rivera
- MUNICIPIO: Segunda Sección-Todos Santos
- MUNICIPIO: Tercera Sección-Carangas
- TOTAL GOB. DEPARTAMENTAL
- UNIVERSIDADES ORURO
- GAIOC DEL TERRITORIO DE LA NACIÓN ORIGINARIA URU CHIPAYA
- GAIOC DE SALINAS
- TOTAL DEPARTAMENTO

## De dónde viene

Cuadro `c01030812` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01030812.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Ministerio de Economía y Finanzas Públicas (MEFP).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
