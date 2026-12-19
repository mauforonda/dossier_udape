# Producto interno bruto por tipo de gasto a precios constantes

## Qué es

Datos anuales de 1981 a 2024, en variación porcentual periodo anterior. Las categorías del cuadro están en `rama_actividad`.

|  |  |
| --- | --- |
| Periodo | 1981–2024, anual |
| Unidad | Variación porcentual periodo anterior |
| Territorio más detallado | nacional |
| Filas | 308 |
| Tema | macroeconómico / real / producto interno bruto |
| Detalle que declara la fuente | (Variación porcentual con relación al período anterior) (1981 - 2024) |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `rama_actividad` | string | Rama actividad de la fila. |
| `valor` | number | Valor publicado (variación porcentual periodo anterior). Nulo si la fuente no da un número. |
| `preliminar` | boolean | Verdadero si la fuente marca el dato como preliminar y puede revisarlo. |

- Cada fila es un valor del cuadro, identificado por: `anio`, `rama_actividad`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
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
from 'datos/macroeconomico/real/pib_tipo_gasto_precios_constantes__variacion_pct/datos.parquet'
where rama_actividad = 'EXPORTACIONES DE BIENES Y SERVICIOS'
order by anio;
```

Comparar por `rama_actividad` en 2024:

```sql
select rama_actividad, valor
from 'datos/macroeconomico/real/pib_tipo_gasto_precios_constantes__variacion_pct/datos.parquet'
where rama_actividad is not null
  and anio = 2024
order by valor desc;
```

Listar valores de `rama_actividad`:

```sql
select distinct rama_actividad
from 'datos/macroeconomico/real/pib_tipo_gasto_precios_constantes__variacion_pct/datos.parquet'
order by 1;
```

## Categorías

### `rama_actividad`

- GASTO DE CONSUMO FINAL DE LA ADMINISTRACIÓN PÚBLICA
- GASTO DE CONSUMO FINAL DE LOS HOGARES E I.P.S.F.L.
- VARIACIÓN DE EXISTENCIAS
- FORMACIÓN BRUTA DE CAPITAL FIJO
- EXPORTACIONES DE BIENES Y SERVICIOS
- Menos : IMPORTACIONES DE BIENES Y SERVICIOS
- PIB a Precios de Mercado

## De dónde viene

Cuadro `c01010107` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01010107.htm). Actualizado en la fuente el 2026-10-18; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Instituto Nacional de Estadística (INE).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
