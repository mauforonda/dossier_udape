# Santa Cruz: ingresos por IDH, IEHD, regalías, coparticipación y HIPC ii

## Qué es

Datos anuales de 2001 a 2025, en millones de bolivianos, por ciudad. Las categorías del cuadro están en `concepto`.

|  |  |
| --- | --- |
| Periodo | 2001–2025, anual |
| Unidad | En millones de bolivianos |
| Territorio más detallado | ciudad |
| Filas | 6575 |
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
- (2) A partir de 2017 cambia al Gobierno Autónomo Indígena Originario Campesino (GAIOC) de Charagua

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «GAIOC DE CHARAGUA GUARANÍ KEREIMBA IYAAMBAE» (Santa Cruz):

```sql
select anio, valor, preliminar
from 'datos/macroeconomico/fiscal/santa_cruz_ingresos_idh_iehd_regalias_coparticipacion_hipc_ii/datos.parquet'
where ciudad = 'Santa Cruz'
  and concepto_ruta = 'GAIOC DE CHARAGUA GUARANÍ KEREIMBA IYAAMBAE'
  and es_agregado = true
order by anio;
```

Comparar por `concepto_ruta` en 2025:

```sql
select concepto_ruta, valor
from 'datos/macroeconomico/fiscal/santa_cruz_ingresos_idh_iehd_regalias_coparticipacion_hipc_ii/datos.parquet'
where ciudad = 'Santa Cruz'
  and not es_agregado
  and concepto_ruta is not null
  and anio = 2025
order by valor desc;
```

Listar valores de `concepto_ruta`:

```sql
select distinct concepto_ruta, nivel
from 'datos/macroeconomico/fiscal/santa_cruz_ingresos_idh_iehd_regalias_coparticipacion_hipc_ii/datos.parquet'
order by 1;
```

## Categorías

### `concepto` y su jerarquía (`concepto_ruta`)

263 categorías. Se muestran 77 de 263; consulte los datos para ver el resto.

- TOTAL PROVINCIAS
- TOTAL PROVINCIA: ANDRÉS IBAÑEZ
- MUNICIPIO: Sección Capital-Santa Cruz de la Sierra
- MUNICIPIO: Primera Sección-Cotoca
- MUNICIPIO: Segunda Sección-Porongo
- MUNICIPIO: Tercera Sección-La Guardia
- MUNICIPIO: Cuarta Sección-El Torno
- TOTAL PROVINCIA: IGNACIO WARNES
- MUNICIPIO: Primera Sección-Warnes
- MUNICIPIO: Segunda Sección-Okinawa Uno
- TOTAL PROVINCIA: JOSÉ MIGUEL DE VELASCO
- MUNICIPIO: Primera Sección-San Ignacio de Velasco
- MUNICIPIO: Segunda Sección-San Miguel de Velasco
- MUNICIPIO: Tercera Sección-San Rafael
- TOTAL PROVINCIA: ICHILO
- MUNICIPIO: Primera Sección-Buena Vista
- MUNICIPIO: Segunda Sección-San Carlos
- MUNICIPIO: Tercera Sección-Yapacaní
- MUNICIPIO: Cuarta Sección-San Juan de Yapacaní
- TOTAL PROVINCIA: CHIQUITOS
- MUNICIPIO: Primera Sección-San José de Chiquitos
- MUNICIPIO: Segunda Sección-Pailón
- MUNICIPIO: Tercera Sección-Roboré
- TOTAL PROVINCIA: SARA
- MUNICIPIO: Primera Sección-Portachuelo
- MUNICIPIO: Segunda Sección-Santa Rosa del Sara
- MUNICIPIO: Tercera Sección-Colpa Bélgica
- TOTAL PROVINCIA: CORDILLERA
- MUNICIPIO: Primera Sección-Lagunillas
- MUNICIPIO: Segunda Sección-Charagua
- MUNICIPIO: Tercera Sección-Cabezas
- MUNICIPIO: Cuarta Sección-Cuevo
- MUNICIPIO: Quinta Sección-Gutiérrez
- MUNICIPIO: Sexta Sección-Camíri
- MUNICIPIO: Séptima Sección-Boyuibe
- TOTAL PROVINCIA: VALLEGRANDE
- MUNICIPIO: Primera Sección-Vallegrande
- MUNICIPIO: Segunda Sección-Trigal
- MUNICIPIO: Tercera Sección-Moro Moro
- MUNICIPIO: Cuarta Sección-Postrer Valle
- MUNICIPIO: Quinta Sección-Pucara
- TOTAL PROVINCIA: FLORIDA
- MUNICIPIO: Primera Sección-Samaipata
- MUNICIPIO: Segunda Sección-Pampa Grande
- MUNICIPIO: Tercera Sección-Mairana
- MUNICIPIO: Cuarta Sección-Quirusillas
- TOTAL PROVINCIA: OBISPO SANTISTEVAN
- MUNICIPIO: Primera Sección-Montero
- MUNICIPIO: Segunda Sección-Saavedra
- MUNICIPIO: Tercera Sección-Mineros
- MUNICIPIO: Cuarta Sección-Fernández Alonzo
- MUNICIPIO: Quinta Sección-San Pedro
- TOTAL PROVINCIA: ÑUFLO DE CHÁVEZ
- MUNICIPIO: Primera Sección-Concepción
- MUNICIPIO: Segunda Sección-San Javier
- MUNICIPIO: Tercera Sección-San Ramón
- MUNICIPIO: Cuarta Sección-San Julián
- MUNICIPIO: Quinta Sección-San Antonio de Lomerío
- MUNICIPIO: Sexta Sección-Cuatro Cañadas
- TOTAL PROVINCIA: ANGEL SANDÓVAL
- MUNICIPIO: Primera Sección-San Matías
- TOTAL PROVINCIA: MANUEL MARÍA CABALLERO
- MUNICIPIO: Primera Sección-Comarapa
- MUNICIPIO: Segunda Sección-Saipina
- TOTAL PROVINCIA: GERMÁN BUSCH
- MUNICIPIO: Primera Sección-Puerto Suárez
- MUNICIPIO: Segunda Sección-Puerto Quijarro
- MUNICIPIO: Tercera Sección-Carmen Rivero Torrez
- TOTAL PROVINCIA: GUARAYOS
- MUNICIPIO: Primera Sección-Ascensión de Guarayos
- MUNICIPIO: Segunda Sección-Urubichá
- MUNICIPIO: Tercera Sección-El Puente
- TOTAL GOB. DEPARTAMENTAL
- UNIVERSIDADES SANTA CRUZ
- GAIOC DE CHARAGUA IYAMBAE
- GAIOC DE CHARAGUA GUARANÍ KEREIMBA IYAAMBAE
- TOTAL DEPARTAMENTO

## De dónde viene

Cuadro `c01030815` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01030815.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Ministerio de Economía y Finanzas Públicas (MEFP).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
