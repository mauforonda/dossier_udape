# Deflactor implícito del PIB por tipo de gasto

## Qué es

Datos anuales de 1980 a 2024, en base 1990. Las categorías del cuadro están en `concepto`.

|  |  |
| --- | --- |
| Periodo | 1980–2024, anual |
| Unidad | Base 1990 |
| Territorio más detallado | nacional |
| Filas | 315 |
| Tema | macroeconómico / real / producto interno bruto |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `concepto` | string | Categoría o concepto de la fila. |
| `valor` | number | Valor publicado (base 1990). Nulo si la fuente no da un número. |
| `preliminar` | boolean | Verdadero si la fuente marca el dato como preliminar y puede revisarlo. |

- Cada fila es un valor del cuadro, identificado por: `anio`, `concepto`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- La unidad es relativa (porcentaje, índice, tasa, precio o promedio): no sume los valores entre filas.

### Advertencias

- Se publican con signo positivo pero se restan: «Menos : IMPORTACIONES DE BIENES Y SERVICIOS». Al sumar el detalle, cambie su signo.

### Definiciones y notas generales

- I.P.S.F.L: Instituciones Privadas Sin Fines de Lucro.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «EXPORTACIONES DE BIENES Y SERVICIOS»:

```sql
select anio, valor, preliminar
from 'datos/macroeconomico/real/deflactor_implicito_pib_tipo_gasto/datos.parquet'
where concepto = 'EXPORTACIONES DE BIENES Y SERVICIOS'
order by anio;
```

Comparar por `concepto` en 2024:

```sql
select concepto, valor
from 'datos/macroeconomico/real/deflactor_implicito_pib_tipo_gasto/datos.parquet'
where concepto is not null
  and anio = 2024
order by valor desc;
```

Listar valores de `concepto`:

```sql
select distinct concepto
from 'datos/macroeconomico/real/deflactor_implicito_pib_tipo_gasto/datos.parquet'
order by 1;
```

## Categorías

### `concepto`

- GASTO DE CONSUMO FINAL DE LAS ADMINISTRACIONES PÚBLICAS
- GASTO DE CONSUMO FINAL DE LOS HOGARES E I.P.S.F.L.
- VARIACIÓN DE EXISTENCIAS
- FORMACIÓN BRUTA DE CAPITAL FIJO
- EXPORTACIONES DE BIENES Y SERVICIOS
- Menos : IMPORTACIONES DE BIENES Y SERVICIOS
- PIB a Precios de Mercado
- GASTO DE CONSUMO FINAL DE LA ADMINISTRACIÓN PÚBLICA

## De dónde viene

Cuadro `c01010110` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01010110.htm). Actualizado en la fuente el 2025-08-25; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Instituto Nacional de Estadística (INE).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
