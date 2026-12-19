# Bancarización e inclusión financiera - profundización financiera de los depósitos del público

## Qué es

Datos anuales de 2005 a 2025, en millones de bolivianos y en porcentaje. Las categorías del cuadro están en `concepto`.

|  |  |
| --- | --- |
| Periodo | 2005–2025, anual |
| Unidad | En millones de bolivianos y en porcentaje |
| Territorio más detallado | nacional |
| Filas | 63 |
| Tema | macroeconómico / financiero / inclusión financiera |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `concepto` | string | Categoría o concepto de la fila. |
| `valor` | integer | Valor publicado (en millones de bolivianos y en porcentaje). Nulo si la fuente no da un número. |

- Cada fila es un valor del cuadro, identificado por: `anio`, `concepto`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- La unidad es relativa (porcentaje, índice, tasa, precio o promedio): no sume los valores entre filas.

### Notas al pie

Valen para todo el cuadro o para sus columnas.

- Considera el valor del producto interno bruto (PIB) publicado por el INE, para el periodo 2017-2025 en el marco del SCN Base de Referencia 2017.Para los datos de 2005 a 2016, son datos preliminares estimados por UDAPE aplicando retropolación.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «DEPÓSITOS/PIB (%)»:

```sql
select anio, valor
from 'datos/macroeconomico/financiero/bancarizacion_e_inclusion_financiera_profundizacion_financiera/datos.parquet'
where concepto = 'DEPÓSITOS/PIB (%)'
order by anio;
```

Comparar por `concepto` en 2025:

```sql
select concepto, valor
from 'datos/macroeconomico/financiero/bancarizacion_e_inclusion_financiera_profundizacion_financiera/datos.parquet'
where concepto is not null
  and anio = 2025
order by valor desc;
```

Listar valores de `concepto`:

```sql
select distinct concepto
from 'datos/macroeconomico/financiero/bancarizacion_e_inclusion_financiera_profundizacion_financiera/datos.parquet'
order by 1;
```

## Categorías

### `concepto`

- Depósitos
- PIB nominal
- DEPÓSITOS/PIB (%)

## De dónde viene

Cuadro `c01060704` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01060704.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Autoridad de Supervisión del Sistema Financiero (ASFI).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
