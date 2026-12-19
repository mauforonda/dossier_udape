# Chuquisaca: ingresos por IDH, IEHD, regalías, coparticipación y HIPC ii

## Qué es

Datos anuales de 2001 a 2025, en millones de bolivianos. Las categorías del cuadro están en `concepto`.

|  |  |
| --- | --- |
| Periodo | 2001–2025, anual |
| Unidad | En millones de bolivianos |
| Territorio más detallado | nacional |
| Filas | 3675 |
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

### Notas al pie

La columna `notas` indica las filas que llevan cada nota marcada; las demás valen para todo el cuadro.

- (1) Impuesto Directo a los Hidrocarburos (IDH) se incorpora por Ley a partir de 2005.
- (2) El GAM de Huacaya consolida su conversión al GAIOC Territorio Indigena Originario Campesino Guaraní Chaqueño de Huacaya en 2024.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «GAIOC GUARANÍ CHAQUEÑO DE HUACAYA»:

```sql
select anio, valor, preliminar
from 'datos/macroeconomico/fiscal/chuquisaca_ingresos_idh_iehd_regalias_coparticipacion_hipc_ii/datos.parquet'
where concepto_ruta = 'GAIOC GUARANÍ CHAQUEÑO DE HUACAYA'
  and es_agregado = true
order by anio;
```

Comparar por `concepto_ruta` en 2025:

```sql
select concepto_ruta, valor
from 'datos/macroeconomico/fiscal/chuquisaca_ingresos_idh_iehd_regalias_coparticipacion_hipc_ii/datos.parquet'
where not es_agregado
  and concepto_ruta is not null
  and anio = 2025
order by valor desc;
```

Listar valores de `concepto_ruta`:

```sql
select distinct concepto_ruta, nivel
from 'datos/macroeconomico/fiscal/chuquisaca_ingresos_idh_iehd_regalias_coparticipacion_hipc_ii/datos.parquet'
order by 1;
```

## Categorías

### `concepto` y su jerarquía (`concepto_ruta`)

147 categorías. Se muestran 60 de 147; consulte los datos para ver el resto.

- TOTAL PROVINCIAS
  - Coparticipación tributaria
  - IDH
  - Ley Diálogo (HIPC II)
- TOTAL PROVINCIA: OROPEZA
  - MUNICIPIO: Sección Capital-Sucre
  - MUNICIPIO: Primera Sección-Yotala
  - MUNICIPIO: Segunda Sección-Poroma
- TOTAL PROVINCIA: J.A. DE PADILLA
  - MUNICIPIO: Primera Sección-Azurduy
  - MUNICIPIO: Segunda Sección-Tarvita
- TOTAL PROVINCIA: J. ZUDAÑEZ
  - MUNICIPIO: Primera Sección-Zudañez
  - MUNICIPIO: Segunda Sección-Presto
  - MUNICIPIO: Tercera Sección-Mojocoya
  - MUNICIPIO: Cuarta Sección-Icla
- TOTAL PROVINCIA: TOMINA
  - MUNICIPIO: Primera Sección-Padilla
  - MUNICIPIO: Segunda Sección-Tomina
  - MUNICIPIO: Tercera Sección-Sopachuy
  - MUNICIPIO: Cuarta Sección-Villa Alcalá
  - MUNICIPIO: Quinta Sección-El Villar
- TOTAL PROVINCIA: H. SILES
  - MUNICIPIO: Primera Sección-Monteagudo
  - MUNICIPIO: Segunda Sección-Huacareta
- TOTAL PROVINCIA: YAMPARÁEZ
  - MUNICIPIO: Primera Sección-Tarabuco
  - MUNICIPIO: Segunda Sección-Yamparáez
- TOTAL PROVINCIA: NOR CINTI
  - MUNICIPIO: Primera Sección-Camargo
  - MUNICIPIO: Segunda Sección-San Lucas
  - MUNICIPIO: Tercera Sección-Incahuasi
  - MUNICIPIO: Cuarta Sección-Villa Charcas
- TOTAL PROVINCIA: B. BOETO
  - MUNICIPIO: Primera Sección-Villa Serrano
- TOTAL PROVINCIA: S. CINTI
  - MUNICIPIO: Primera Sección-Villa Abecia
  - MUNICIPIO: Segunda Sección-Culpina
  - MUNICIPIO: Tercera Sección-Las Carreras
- TOTAL PROVINCIA: L. CALVO
  - MUNICIPIO: Primera Sección-Villa Vaca Guzmán (Muyupampa)
  - MUNICIPIO: Segunda Sección-Huacaya
  - MUNICIPIO: Tercera Sección-Macharetí
- TOTAL GOB. DEPARTAMENTAL
  - Regalías por Hidrocarburos
  - IDH
  - IEHD
- TOTAL UNIVERSIDADES CHUQUISACA
  - Coparticipación tributaria
  - IDH
  - IEHD
- GAIOC GUARANÍ CHAQUEÑO DE HUACAYA
  - Coparticipación tributaria
  - IDH
- TOTAL DEPARTAMENTO
  - Coparticipación tributaria
  - IDH
  - Ley Diálogo (HIPC II)
  - IEHD
  - Regalías por Hidrocarburos

## De dónde viene

Cuadro `c01030809` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01030809.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Ministerio de Economía y Finanzas Públicas (MEFP).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
