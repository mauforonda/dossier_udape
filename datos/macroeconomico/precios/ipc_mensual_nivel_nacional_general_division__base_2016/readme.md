# Índice de precios al consumidor mensual a nivel nacional, general y por división

## Qué es

Datos mensuales de 2018 a 2025, en base 2016. Las categorías del cuadro están en `concepto`, `medida`.

|  |  |
| --- | --- |
| Periodo | 2018–2025, mensual |
| Unidad | Base 2016 |
| Territorio más detallado | nacional |
| Filas | 1456 |
| Tema | macroeconómico / precios / índice de precios al consumidor base 2016 |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `mes` | integer | Mes (1 = enero, 12 = diciembre). Nulo: la fila no es de un mes en particular. |
| `concepto` | string | Categoría o concepto de la fila. |
| `concepto_ruta` | string | Ruta completa de `concepto` con los grupos que la contienen, separados por ' > '. Identifica la categoría sin ambigüedad cuando el nombre se repite. |
| `nivel` | integer | Nivel de profundidad en la jerarquía (1 = más general). |
| `medida` | string | Encabezado de columna del cuadro: qué mide el valor. Los niveles se separan con ' > '. |
| `valor` | number | Valor publicado (base 2016). Nulo si la fuente no da un número. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |

- Cada fila es un valor del cuadro, identificado por: `anio`, `mes`, `concepto`, `concepto_ruta`, `medida`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Use `concepto_ruta` para filtrar sin ambigüedad cuando `concepto` se repite en distintos grupos.
- La unidad es relativa (porcentaje, índice, tasa, precio o promedio): no sume los valores entre filas.
- Una fila con `mes` nulo es el valor del año (total, promedio o cierre, según el cuadro).

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «ÍNDICE GENERAL NACIONAL»:

```sql
select anio, mes, valor
from 'datos/macroeconomico/precios/ipc_mensual_nivel_nacional_general_division__base_2016/datos.parquet'
where concepto_ruta = 'ÍNDICE GENERAL NACIONAL'
  and medida is null
  and es_agregado = true
  and mes is not null
order by anio, mes;
```

Comparar por `concepto_ruta` en 2025, mes 12:

```sql
select concepto_ruta, valor
from 'datos/macroeconomico/precios/ipc_mensual_nivel_nacional_general_division__base_2016/datos.parquet'
where medida is null
  and not es_agregado
  and concepto_ruta is not null
  and anio = 2025
  and mes = 12
order by valor desc;
```

Listar valores de `concepto_ruta`:

```sql
select distinct concepto_ruta, nivel
from 'datos/macroeconomico/precios/ipc_mensual_nivel_nacional_general_division__base_2016/datos.parquet'
order by 1;
```

## Categorías

### `concepto` y su jerarquía (`concepto_ruta`)

13 categorías.

- ÍNDICE GENERAL NACIONAL
  - ALIMENTOS Y BEBIDAS NO ALCOHÓLICAS
  - BEBIDAS ALCOHÓLICAS Y TABACO
  - PRENDAS DE VESTIR Y CALZADO
  - VIVIENDA Y SERVICIOS BÁSICOS
  - MUEBLES, ARTÍCULOS Y SERVICIOS DOMÉSTICOS
  - SALUD
  - TRANSPORTE
  - COMUNICACIONES
  - RECREACIÓN Y CULTURA
  - EDUCACIÓN
  - ALIMENTOS Y BEBIDAS CONSUMIDOS FUERA DEL HOGAR
  - BIENES Y SERVICIOS DIVERSOS

### `medida`

- POND.
- PROMEDIO

## De dónde viene

Cuadro `c01050305` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01050305.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Instituto Nacional de Estadística (INE).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
