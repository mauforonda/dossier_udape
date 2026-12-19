# Variación a doce meses de los índices de precios al consumidor de los principales socios comerciales de Bolivia

## Qué es

Datos mensuales de 1990 a 2025, en porcentaje. Las categorías del cuadro están en `medida`.

|  |  |
| --- | --- |
| Periodo | 1990–2025, mensual |
| Unidad | En porcentaje |
| Territorio más detallado | nacional |
| Filas | 5616 |
| Tema | macroeconómico / precios / índice de precios al consumidor de los principales socios comerciales de bolivia |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `mes` | integer | Mes (1 = enero, 12 = diciembre). Nulo: la fila no es de un mes en particular. |
| `medida` | string | Encabezado de columna del cuadro: qué mide el valor. Los niveles se separan con ' > '. |
| `valor` | number | Valor publicado (en porcentaje). Nulo si la fuente no da un número. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |

- Cada fila es un valor del cuadro, identificado por: `anio`, `mes`, `medida`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- La unidad es relativa (porcentaje, índice, tasa, precio o promedio): no sume los valores entre filas.
- Una fila con `mes` nulo es el valor del año (total, promedio o cierre, según el cuadro).

### Definiciones y notas generales

- n.d.: No disponible.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «ALEMANIA»:

```sql
select anio, mes, valor
from 'datos/macroeconomico/precios/variacion_doce_meses_ipc_principales_socios_comerciales_bolivia/datos.parquet'
where medida = 'ALEMANIA'
  and es_agregado = false
  and mes is not null
order by anio, mes;
```

Comparar por `medida` en 2025, mes 12:

```sql
select medida, valor
from 'datos/macroeconomico/precios/variacion_doce_meses_ipc_principales_socios_comerciales_bolivia/datos.parquet'
where es_agregado = false
  and medida is not null
  and anio = 2025
  and mes = 12
order by valor desc;
```

## Categorías

### `medida`

- ALEMANIA
- ARGENTINA
- BÉLGICA
- BRASIL
- COLOMBIA
- CHILE
- EE.UU.
- SUIZA
- JAPÓN
- MÉXICO
- PERÚ
- REINO UNIDO

## De dónde viene

Cuadro `c01050402` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01050402.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Fondo Monetario Internacional (FMI).
- Fuente: Fondo Monetario Internacional (FMI) e Institutos de Estadística de cada país.

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
