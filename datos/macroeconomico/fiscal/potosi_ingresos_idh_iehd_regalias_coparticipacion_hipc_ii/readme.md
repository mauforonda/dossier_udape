# Potosí: ingresos por IDH, IEHD, regalías, coparticipación y HIPC ii

## Qué es

Datos anuales de 2001 a 2025, en millones de bolivianos, por ciudad. Las categorías del cuadro están en `concepto`.

|  |  |
| --- | --- |
| Periodo | 2001–2025, anual |
| Unidad | En millones de bolivianos |
| Territorio más detallado | ciudad |
| Filas | 5025 |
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
- (2) Comprende a las universidades Tomas Frías y Siglo XX.
- (3) Impuesto Directo a los Hidrocarburos (IDH) se incorpora por Ley a partir de 2005.
- (4) Se constituye a partir de junio de 2021.
- (5) Se desprende del municipio de Tomave e a partir de septiembre de 2022.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «GAIOC DE JATUN AYLLU YURA» (Potosí):

```sql
select anio, valor, preliminar
from 'datos/macroeconomico/fiscal/potosi_ingresos_idh_iehd_regalias_coparticipacion_hipc_ii/datos.parquet'
where ciudad = 'Potosí'
  and concepto_ruta = 'GAIOC DE JATUN AYLLU YURA'
  and es_agregado = true
order by anio;
```

Comparar por `concepto_ruta` en 2025:

```sql
select concepto_ruta, valor
from 'datos/macroeconomico/fiscal/potosi_ingresos_idh_iehd_regalias_coparticipacion_hipc_ii/datos.parquet'
where ciudad = 'Potosí'
  and not es_agregado
  and concepto_ruta is not null
  and anio = 2025
order by valor desc;
```

Listar valores de `concepto_ruta`:

```sql
select distinct concepto_ruta, nivel
from 'datos/macroeconomico/fiscal/potosi_ingresos_idh_iehd_regalias_coparticipacion_hipc_ii/datos.parquet'
order by 1;
```

## Categorías

### `concepto` y su jerarquía (`concepto_ruta`)

201 categorías. Se muestran 62 de 201; consulte los datos para ver el resto.

- TOTAL PROVINCIAS
- TOTAL PROVINCIA: TOMÁS FRÍAS
- MUNICIPIO: Sección Capital-Potosí
- MUNICIPIO: Primera Sección-Tinguipaya
- MUNICIPIO: Segunda Sección-Yocalla
- MUNICIPIO: Tercera Sección-Urmiri
- TOTAL PROVINCIA: RAFAEL BUSTILLO
- MUNICIPIO: Primera Sección-Uncía
- MUNICIPIO: Segunda Sección-Challanta
- MUNICIPIO: Tercera Sección-Llallagua
- MUNICIPIO: Cuarta Sección - Chuquihuta
- TOTAL PROVINCIA: CORNELIO SAAVEDRA
- MUNICIPIO: Primera Sección-Betanzos
- MUNICIPIO: Segunda Sección-Chaquí
- MUNICIPIO: Tercera Sección-Tacobamba
- TOTAL PROVINCIA: CHAYANTA
- MUNICIPIO: Primera Sección-Colquechaca
- MUNICIPIO: Segunda Sección-Ravelo
- MUNICIPIO: Tercera Sección-Pocoata
- MUNICIPIO: Cuarta Sección-Ocurí
- MUNICIPIO: Quinta Sección-San Pedro de Macha
- TOTAL PROVINCIA: CHARCAS
- MUNICIPIO: Primera Sección-S.P. De Buena Vista
- MUNICIPIO: Segunda Sección-Toro Toro
- TOTAL PROVINCIA: NOR CHICHAS
- MUNICIPIO: Primera Sección-Cotagaita
- MUNICIPIO: Segunda Sección-Vitichi
- TOTAL PROVINCIA: ALONZO DE IBÁÑEZ
- MUNICIPIO: Primera Sección-Villa de Sacaca
- MUNICIPIO: Segunda Sección-Caripuyo
- TOTAL PROVINCIA: SUD CHICHAS
- MUNICIPIO: Primera Sección-Tupiza
- MUNICIPIO: Segunda Sección-Atocha
- TOTAL PROVINCIA: NOR LÍPEZ
- MUNICIPIO: Primera Sección-Colcha "K"
- MUNICIPIO: Segunda Sección-San Pedro de Quemes
- TOTAL PROVINCIA: SUD LÍPEZ
- MUNICIPIO: Primera Sección-San Pablo de Lipez
- MUNICIPIO: Segunda Sección-Mojinete
- MUNICIPIO: Tercera Sección-San Antonio de Esmoruco
- TOTAL PROVINCIA: JOSÉ MARÍA LINARES
- MUNICIPIO: Primera Sección-Puna
- MUNICIPIO: Segunda Sección-Caiza "D"
- MUNICIPIO: Tercera Sección-Ckochas
- TOTAL PROVINCIA: ANTONIO QUIJARRO
- MUNICIPIO: Primera Sección-Uyuni
- MUNICIPIO: Segunda Sección-Tomave
- MUNICIPIO: Tercera Sección-Porco
- TOTAL PROVINCIA: BERNARDINO BILBAO
- MUNICIPIO: Primera Sección-Arampampa
- MUNICIPIO: Segunda Sección-Acasio
- TOTAL PROVINCIA: DANIEL CAMPOS
- MUNICIPIO: Primera Sección-Llica
- MUNICIPIO: Segunda Sección-Tahua
- TOTAL PROVINCIA: MODESTO OMISTE
- MUNICIPIO: Primera Sección-Villazón
- TOTAL PROVINCIA: ENRIQUE BALDIVIESO
- MUNICIPIO: Primera Sección-San Agustín
- TOTAL GOB. DEPARTAMENTAL
- UNIVERSIDADES POTOSÍ
- GAIOC DE JATUN AYLLU YURA
- TOTAL DEPARTAMENTO

## De dónde viene

Cuadro `c01030813` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01030813.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Ministerio de Economía y Finanzas Públicas (MEFP).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
