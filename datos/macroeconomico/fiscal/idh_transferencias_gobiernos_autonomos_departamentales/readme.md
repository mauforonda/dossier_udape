# IDH - transferencias a gobiernos autónomos departamentales

## Qué es

Datos mensuales de 2005 a 2025, en millones de bolivianos. Las categorías del cuadro están en `entidad`, `medida`.

|  |  |
| --- | --- |
| Periodo | 2005–2025, mensual |
| Unidad | En millones de bolivianos |
| Territorio más detallado | nacional |
| Filas | 2680 |
| Tema | macroeconómico / fiscal / coparticipación tributaria |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `seccion` | string | Sección de la hoja a la que pertenece la fila. Filtre por una sección en cada consulta. |
| `anio` | integer | Año (gestión). |
| `mes` | integer | Mes (1 = enero, 12 = diciembre). Nulo: la fila no es de un mes en particular. |
| `entidad` | string | Entidad de la fila. |
| `medida` | string | Encabezado de columna del cuadro: qué mide el valor. Los niveles se separan con ' > '. |
| `valor` | number | Valor publicado (en millones de bolivianos). Nulo si la fuente no da un número. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |

- Cada fila es un valor del cuadro, identificado por: `seccion`, `anio`, `mes`, `entidad`, `medida`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Para sumar, filtre `es_agregado = false`.
- Una fila con `mes` nulo es el valor del año (total, promedio o cierre, según el cuadro).

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Total» (IDH - TRANSFERENCIAS A GOBIERNOS AUTÓNOMOS DEPARTAMENTALES):

```sql
select anio, mes, valor
from 'datos/macroeconomico/fiscal/idh_transferencias_gobiernos_autonomos_departamentales/datos.parquet'
where seccion = 'IDH - TRANSFERENCIAS A GOBIERNOS AUTÓNOMOS DEPARTAMENTALES'
  and entidad = 'Total'
  and medida = 'Total'
  and es_agregado = true
  and mes is not null
order by anio, mes;
```

Listar valores de `entidad`:

```sql
select distinct entidad
from 'datos/macroeconomico/fiscal/idh_transferencias_gobiernos_autonomos_departamentales/datos.parquet'
order by 1;
```

## Categorías

### `seccion`

- IDH - TRANSFERENCIAS A PREFECTURAS
- IDH - TRANSFERENCIAS A GOBIERNOS AUTÓNOMOS DEPARTAMENTALES

### `entidad`

- PREFECTURA CHUQUISACA
- PREFECTURA LA PAZ
- PREFECTURA COCHABAMBA
- PREFECTURA ORURO
- PREFECTURA POTOSÍ
- PREFECTURA TARIJA
- PREFECTURA SANTA CRUZ
- PREFECTURA BENI
- PREFECTURA PANDO
- TOTAL PREFECTURAS BOLIVIA
- GOB. AUTÓNOMO DPTAL. DE CHUQUISACA
- GOB. AUTÓNOMO DPTAL. DE LA PAZ
- GOB. AUTÓNOMO DPTAL. DE COCHABAMBA
- GOB. AUTÓNOMO DPTAL. DE ORURO
- GOB. AUTÓNOMO DPTAL. DE POTOSÍ
- GOB. AUTÓNOMO DPTAL. DE TARIJA
- GOB. AUTÓNOMO DPTAL. DE SANTA CRUZ
- GOB. AUTÓNOMO DPTAL. DE BENI
- GOB. AUTÓNOMO DPTAL. DE PANDO
- Total

### `medida`

- ######
- Total

## De dónde viene

Cuadro `c01030806` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01030806.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Ministerio de Economía y Finanzas Públicas (MEFP).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
