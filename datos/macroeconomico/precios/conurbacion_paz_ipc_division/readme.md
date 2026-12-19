# Conurbación La Paz: índice de precios al consumidor por división

## Qué es

Datos mensuales de 2018 a 2025, en base 2016, por ciudad. Las categorías del cuadro están en `concepto`, `medida`.

|  |  |
| --- | --- |
| Periodo | 2018–2025, mensual |
| Unidad | Base 2016 |
| Territorio más detallado | ciudad |
| Filas | 1261 |
| Tema | macroeconómico / precios / índice de precios al consumidor base 2016 |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `mes` | integer | Mes (1 = enero, 12 = diciembre). Nulo: la fila no es de un mes en particular. |
| `ciudad` | string | Ciudad a la que se refieren los datos (figura en el título del cuadro). |
| `concepto` | string | Categoría o concepto de la fila. |
| `medida` | string | Encabezado de columna del cuadro: qué mide el valor. Los niveles se separan con ' > '. |
| `valor` | number | Valor publicado (base 2016). Nulo si la fuente no da un número. |
| `notas` | string | Identificadores de las notas al pie que se aplican a la fila, separados por comas. |

- Cada fila es un valor del cuadro, identificado por: `anio`, `mes`, `ciudad`, `concepto`, `medida`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- La unidad es relativa (porcentaje, índice, tasa, precio o promedio): no sume los valores entre filas.
- Una fila con `mes` nulo es el valor del año (total, promedio o cierre, según el cuadro).

### Notas al pie

La columna `notas` indica las filas que llevan cada nota marcada; las demás valen para todo el cuadro.

- Conurbación La Paz considera los municipios de La Paz, El Alto, Viacha y Achocalla.
- (2) Ponderación fija correspondiente a la elaboración del Índice Laspeyres.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «ALIMENTOS Y BEBIDAS CONS.FUERA DEL HOGAR» (Conurbación La Paz(1)):

```sql
select anio, mes, valor
from 'datos/macroeconomico/precios/conurbacion_paz_ipc_division/datos.parquet'
where ciudad = 'Conurbación La Paz(1)'
  and concepto is null
  and medida = 'ALIMENTOS Y BEBIDAS CONS.FUERA DEL HOGAR'
  and mes is not null
order by anio, mes;
```

Comparar por `concepto` en el periodo disponible:

```sql
select concepto, valor
from 'datos/macroeconomico/precios/conurbacion_paz_ipc_division/datos.parquet'
where ciudad = 'Conurbación La Paz(1)'
  and medida = 'ALIMENTOS Y BEBIDAS CONS.FUERA DEL HOGAR'
  and concepto is not null
  and anio is null
  and mes is null
order by valor desc;
```

Listar valores de `concepto`:

```sql
select distinct concepto
from 'datos/macroeconomico/precios/conurbacion_paz_ipc_division/datos.parquet'
order by 1;
```

## Categorías

### `concepto`

- PONDERACIÓN 2016

### `medida`

- GENERAL
- ALIMENTOS Y BEBIDAS NO ALCOHÓLICAS
- BEBIDAS ALCOHÓLICAS Y TABACO
- PRENDAS DE VESTIR Y CALZADO
- VIVIENDA Y SERV. BÁSICOS
- MUEBLES, ART. Y SERV. DOMÉSTICOS
- SALUD
- TRANSPORTE
- COMUNICACIONES
- RECREACIÓN Y CULTURA
- EDUCACIÓN
- ALIMENTOS Y BEBIDAS CONS.FUERA DEL HOGAR
- BIENES Y SERV. DIVERSOS

## De dónde viene

Cuadro `c01050309` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01050309.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Instituto Nacional de Estadística (INE).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
