# La Paz: ingresos por IDH, IEHD, regalías, coparticipación y HIPC ii

## Qué es

Datos anuales de 2001 a 2025, en millones de bolivianos, por ciudad. Las categorías del cuadro están en `concepto`.

|  |  |
| --- | --- |
| Periodo | 2001–2025, anual |
| Unidad | En millones de bolivianos |
| Territorio más detallado | ciudad |
| Filas | 9650 |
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
- (2) Comprende la Universidad Mayor de San Andrés (UMSA) y la Universidad Pública de El Alto (UPEA): - Coparticipación Tributaria: A partir de 2012 incluye la UPEA. - Impuesto Especial a los Hidrocarburos y sus derivados (IEHD): A partir de 2013 incluye la UPEA. - Impuesto Directo a los Hidrocarburos (IDH): Ambos a partir de 2005.
- (3) IDH se incorpora por Ley a partir de 2005.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «MUNICIPIO: Cuarta Sección-Calamarca» (La Paz):

```sql
select anio, valor, preliminar
from 'datos/macroeconomico/fiscal/paz_ingresos_idh_iehd_regalias_coparticipacion_hipc_ii/datos.parquet'
where ciudad = 'La Paz'
  and concepto_ruta = 'MUNICIPIO: Cuarta Sección-Calamarca'
  and es_agregado = true
order by anio;
```

Comparar por `concepto_ruta` en 2025:

```sql
select concepto_ruta, valor
from 'datos/macroeconomico/fiscal/paz_ingresos_idh_iehd_regalias_coparticipacion_hipc_ii/datos.parquet'
where ciudad = 'La Paz'
  and not es_agregado
  and concepto_ruta is not null
  and anio = 2025
order by valor desc;
```

Listar valores de `concepto_ruta`:

```sql
select distinct concepto_ruta, nivel
from 'datos/macroeconomico/fiscal/paz_ingresos_idh_iehd_regalias_coparticipacion_hipc_ii/datos.parquet'
order by 1;
```

## Categorías

### `concepto` y su jerarquía (`concepto_ruta`)

386 categorías. Se muestran 111 de 386; consulte los datos para ver el resto.

- TOTAL PROVINCIAS
- TOTAL PROVINCIA: PEDRO DOMINGO MURILLO
- MUNICIPIO: Sección Capital-La Paz
- MUNICIPIO: Primera Sección-Palca
- MUNICIPIO: Segunda Sección-Mecapaca
- MUNICIPIO: Tercera Sección-Achocalla
- MUNICIPIO: Cuarta Sección-El Alto
- TOTAL PROVINCIA: OMASUYOS
- MUNICIPIO: Primera Sección-Achacachi
- MUNICIPIO: Segunda Sección-Ancoraimes
- MUNICIPIO: Tercera Sección-Huarina
- MUNICIPIO: Cuarta Sección-Santiago de Huata
- MUNICIPIO: Quinta Sección- Huatajata
- MUNICIPIO: Sexta Sección- Chua Cocani
- TOTAL PROVINCIA: PACAJES
- MUNICIPIO: Primera Sección-Coro Coro
- MUNICIPIO: Segunda Sección-Caquiaviri
- MUNICIPIO: Tercera Sección-Calacoto
- MUNICIPIO: Cuarta Sección-Comanche
- MUNICIPIO: Quinta Sección-Charaña
- MUNICIPIO: Sexta Sección-Waldo Ballivián
- MUNICIPIO: Séptima Sección-Nazacara de Pacajes
- MUNICIPIO: Octava Sección-Santiago de Callapa
- TOTAL PROVINCIA: ELIODORO CAMACHO
- MUNICIPIO: Primera Sección-Puerto Acosta
- MUNICIPIO: Segunda Sección-Mocomoco
- MUNICIPIO: Tercera Sección-Puerto Carabuco
- MUNICIPIO: Cuarta Sección-Humanata
- MUNICIPIO: Quinta Sección-Escoma
- TOTAL PROVINCIA: MUÑECAS
- MUNICIPIO: Primera Sección-Chuma
- MUNICIPIO: Segunda Sección-Ayata
- MUNICIPIO: Tercera Sección-Aucapata
- TOTAL PROVINCIA: LARECAJA
- MUNICIPIO: Primera Sección-Sorata
- MUNICIPIO: Segunda Sección-Guanay
- MUNICIPIO: Tercera Sección-Tacacoma
- MUNICIPIO: Cuarta Sección-Quiabaya
- MUNICIPIO: Quinta Sección-Combaya
- MUNICIPIO: Sexta Sección-Tipuani
- MUNICIPIO: Séptima Sección-Mapiri
- MUNICIPIO: Octava Sección-Teoponte
- TOTAL PROVINCIA: FRANZ TAMAYO
- MUNICIPIO: Primera Sección-Apolo
- MUNICIPIO: Segunda Sección-Pelechuco
- TOTAL PROVINCIA: INGAVI
- MUNICIPIO: Primera Sección-Viacha
- MUNICIPIO: Segunda Sección-Guaqui
- MUNICIPIO: Tercera Sección-Tiahuanacu
- MUNICIPIO: Cuarta Sección-Desaguadero
- MUNICIPIO: Quinta Sección-San Andrés de Machaca
- MUNICIPIO: Sexta Sección-Jesús de Machaca
- MUNICIPIO: Séptima Sección-Taraco
- TOTAL PROVINCIA: LOAYZA
- MUNICIPIO: Primera Sección-Luribay
- MUNICIPIO: Segunda Sección-Sapahaqui
- MUNICIPIO: Tercera Sección-Yaco
- MUNICIPIO: Cuarta Sección-Malla
- MUNICIPIO: Quinta Sección-Cairoma
- TOTAL PROVINCIA: INQUISIVI
- MUNICIPIO: Primera Sección-Inquisivi
- MUNICIPIO: Segunda Sección-Quime
- MUNICIPIO: Tercera Sección-Cajuata
- MUNICIPIO: Cuarta Sección-Colquiri
- MUNICIPIO: Quinta Sección-Ichoca
- MUNICIPIO: Sexta Sección-Villa Libertad Licoma
- TOTAL PROVINCIA: SUD YUNGAS
- MUNICIPIO: Primera Sección-Chulumani
- MUNICIPIO: Segunda Sección-Irupana
- MUNICIPIO: Tercera Sección-Yanacachi
- MUNICIPIO: Cuarta Sección-Palos Blancos
- MUNICIPIO: Quinta Sección-La Asunta
- TOTAL PROVINCIA: LOS ANDES
- MUNICIPIO: Primera Sección-Pucarani
- MUNICIPIO: Segunda Sección-Laja
- MUNICIPIO: Tercera Sección-Batallas
- MUNICIPIO: Cuarta Sección-Puerto Pérez
- TOTAL PROVINCIA: AROMA
- MUNICIPIO: Primera Sección-Sica Sica
- MUNICIPIO: Segunda Sección-Umala
- MUNICIPIO: Tercera Sección-Ayo Ayo
- MUNICIPIO: Cuarta Sección-Calamarca
- MUNICIPIO: Quinta Sección-Patacamaya
- MUNICIPIO: Sexta Sección-Colquencha
- MUNICIPIO: Séptima Sección-Collana
- TOTAL PROVINCIA: NOR YUNGAS
- MUNICIPIO: Primera Sección-Coroico
- MUNICIPIO: Segunda Sección-Coripata
- TOTAL PROVINCIA: ABEL ITURRALDE
- MUNICIPIO: Primera Sección-Ixiamas
- MUNICIPIO: Segunda Sección-San Buenaventura
- TOTAL PROVINCIA: BAUTISTA SAAVEDRA
- MUNICIPIO: Primera Sección-Juan José Pérez (Charazani)
- MUNICIPIO: Segunda Sección-Curva
- TOTAL PROVINCIA: MANCO KAPAC
- MUNICIPIO: Primera Sección-Copacabana
- MUNICIPIO: Segunda Sección-San Pedro de Tiquina
- MUNICIPIO: Tercera Sección-Tito Yupanqui
- TOTAL PROVINCIA: GUALBERTO VILLARROEL
- MUNICIPIO: Primera Sección-San Pedro de Curahuara
- MUNICIPIO: Segunda Sección-Papel Pampa
- MUNICIPIO: Tercera Sección-Chacarilla
- TOTAL PROVINCIA: JOSE MANUEL PANDO
- MUNICIPIO: Primera Sección-Santiago de Machaca
- MUNICIPIO: Segunda Sección-Catacora
- TOTAL PROVINCIA: CARANAVI
- MUNICIPIO: Primera Sección-Caranavi
- MUNICIPIO: Segunda Sección-Alto Beni
- TOTAL GOB. DEPARTAMENTAL
- UNIVERSIDADES LA PAZ
- TOTAL DEPARTAMENTO

## De dónde viene

Cuadro `c01030810` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01030810.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Ministerio de Economía y Finanzas Públicas (MEFP).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
