# IDH - transferencias a universidades

## Qué es

Datos mensuales de 2005 a 2025, en millones de bolivianos. Las categorías del cuadro están en `entidad`.

|  |  |
| --- | --- |
| Periodo | 2005–2025, mensual |
| Unidad | En millones de bolivianos |
| Territorio más detallado | nacional |
| Filas | 3168 |
| Tema | macroeconómico / fiscal / coparticipación tributaria |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `mes` | integer | Mes (1 = enero, 12 = diciembre). Nulo: la fila no es de un mes en particular. |
| `entidad` | string | Entidad de la fila. |
| `valor` | number | Valor publicado (en millones de bolivianos). Nulo si la fuente no da un número. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |

- Cada fila es un valor del cuadro, identificado por: `anio`, `mes`, `entidad`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Para sumar, filtre `es_agregado = false`.
- Una fila con `mes` nulo es el valor del año (total, promedio o cierre, según el cuadro).

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «TOTAL UNIVERSIDADES BOLIVIA»:

```sql
select anio, mes, valor
from 'datos/macroeconomico/fiscal/idh_transferencias_universidades/datos.parquet'
where entidad = 'TOTAL UNIVERSIDADES BOLIVIA'
  and es_agregado = true
  and mes is not null
order by anio, mes;
```

Comparar por `entidad` en 2025, mes 12:

```sql
select entidad, valor
from 'datos/macroeconomico/fiscal/idh_transferencias_universidades/datos.parquet'
where not es_agregado
  and entidad is not null
  and anio = 2025
  and mes = 12
order by valor desc;
```

Listar valores de `entidad`:

```sql
select distinct entidad
from 'datos/macroeconomico/fiscal/idh_transferencias_universidades/datos.parquet'
order by 1;
```

## Categorías

### `entidad`

- UNIVERSIDAD MAYOR SAN FRANCISCO XAVIER
- UNIVERSIDAD MAYOR DE SAN ANDRÉS
- UNIVERSIDAD PÚBLICA DE EL ALTO
- UNIVERSIDAD MAYOR SAN SIMÓN
- UNIVERSIDAD TÉCNICA DE ORURO
- UNIVERSIDAD AUTÓNOMA TOMAS FRÍAS
- UNIVERSIDAD NACIONAL SIGLO XX
- UNIVERSIDAD JUAN MISAEL SARACHO
- UNIVERSIDAD GABRIEL RENE MORENO
- UNIVERSIDAD TÉCNICA DEL BENI
- UNIVERSIDAD DE PANDO
- TOTAL UNIVERSIDADES BOLIVIA
- UNIVERSIDAD MAYOR REAL Y PONTIFICIA DE SAN FRANCISCO XAVIER
- UNIVERSIDAD AUTÓNOMA JUAN MISAEL SARACHO
- UNIVERSIDAD AUTÓNOMA GABRIEL RENE MORENO
- UNIVERSIDAD AUTÓNOMA DEL BENI JOSÉ BALLIVIÁN
- UNIVERSIDAD AMAZÓNICA DE PANDO

## De dónde viene

Cuadro `c01030807` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01030807.htm). Actualizado en la fuente el 2025-08-26; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Ministerio de Economía y Finanzas Públicas (MEFP).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
