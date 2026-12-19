# Tipo de cambio para ajuste de cuentas bancarias

## Qué es

Datos mensuales de 1980 a 2025, en bolivianos por Dólar.

|  |  |
| --- | --- |
| Periodo | 1980–2025, mensual |
| Unidad | Bolivianos por Dólar |
| Territorio más detallado | nacional |
| Filas | 552 |
| Tema | macroeconómico / monetario / tipo de cambio para ajuste de las cuentas bancarias |
| Detalle que declara la fuente | (En bolivianos por dólar) (1980 - 2025) |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `mes` | integer | Mes (1 = enero, 12 = diciembre). Nulo: la fila no es de un mes en particular. |
| `valor` | number | Valor publicado (bolivianos por Dólar). Nulo si la fuente no da un número. |

- Cada fila es un valor del cuadro, identificado por: `anio`, `mes`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- La unidad es relativa (porcentaje, índice, tasa, precio o promedio): no sume los valores entre filas.

### Definiciones y notas generales

- Nota: La Autoridad de Supervisión del Sistema Financiero (ASFI) utiliza el tipo de cambio de compra del último día hábil de cada mes publicado por el BCB para realizar los ajustes de cuentas bancarias.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie temporal:

```sql
select anio, mes, valor
from 'datos/macroeconomico/monetario/tipo_cambio_para_ajuste_cuentas_bancarias/datos.parquet'
order by anio, mes;
```

## De dónde viene

Cuadro `c01040401` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01040401.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Banco Central de Bolivia (BCB).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
