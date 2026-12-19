# Tasas de rendimiento de fondos de inversión cerrados promedio ponderadas por días

## Qué es

Datos mensuales de 2006 a 2025, en porcentaje. Las categorías del cuadro están en `medida`.

|  |  |
| --- | --- |
| Periodo | 2006–2025, mensual |
| Unidad | En porcentaje |
| Territorio más detallado | nacional |
| Filas | 1778 |
| Tema | macroeconómico / financiero / valores |

Todos los valores están bajo el encabezado «RENDIMIENTO DE FONDOS DE INVERSIÓN CERRADOS».

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `mes` | integer | Mes (1 = enero, 12 = diciembre). Nulo: la fila no es de un mes en particular. |
| `medida` | string | Encabezado de columna del cuadro: qué mide el valor. Los niveles se separan con ' > '. |
| `valor` | number | Valor publicado (en porcentaje). Nulo si la fuente no da un número. |
| `oculta_en_fuente` | boolean | Verdadero si la fila existe en el archivo pero la web no la muestra; compruébela antes de sumarla. |

- Cada fila es un valor del cuadro, identificado por: `anio`, `mes`, `medida`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- La unidad es relativa (porcentaje, índice, tasa, precio o promedio): no sume los valores entre filas.

### Notas al pie

Valen para todo el cuadro o para sus columnas.

- El primer fondo de inversión cerrado empezó a operar en 10.2006, a cargo de Fortaleza Safi S.A.
- La tasa de rendimiento es anualizada, pero corresponde a observaciones realizadas en los últimos 30, 90, 180 o 360 días según cada caso.
- La tasa de rendimiento es anualizada, pero corresponde a observaciones realizadas en los últimos 30, 90, 180 o 360 días según cada caso.

### Definiciones y notas generales

- SAFI: Sociedades Administradoras de Fondos de Inversión
- SAFI: Sociedades Administradoras de Fondos de Inversión.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «a 30 días»:

```sql
select anio, mes, valor
from 'datos/macroeconomico/financiero/tasas_rendimiento_fondos_inversion_cerrados_promedio_ponderadas_dias/datos.parquet'
where medida = 'En bolivianos > a 30 días'
  and oculta_en_fuente = false
  and mes is not null
order by anio, mes;
```

Comparar por `medida` en 2025, mes 12:

```sql
select medida, valor
from 'datos/macroeconomico/financiero/tasas_rendimiento_fondos_inversion_cerrados_promedio_ponderadas_dias/datos.parquet'
where oculta_en_fuente = false
  and medida is not null
  and anio = 2025
  and mes = 12
order by valor desc;
```

## Categorías

### `medida`

- En bolivianos > a 30 días
- En bolivianos > a 90 días
- En bolivianos > a 180 días
- En bolivianos > a 360 días
- En dólares > a 30 días
- En dólares > a 90 días
- En dólares > a 180 días
- En dólares > a 360 días
- En UFV > a 30 días
- En UFV > a 90 días
- En UFV > a 180 días
- En UFV > a 360 días

## De dónde viene

Cuadro `c01060807` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01060807.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Bolsa Boliviana de Valores (BBV).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
