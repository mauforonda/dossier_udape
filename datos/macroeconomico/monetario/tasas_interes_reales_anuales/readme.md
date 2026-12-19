# Tasas de interés reales anuales

## Qué es

Datos mensuales de 1985 a 2025, en porcentaje. Las categorías del cuadro están en `medida`.

|  |  |
| --- | --- |
| Periodo | 1985–2025, mensual |
| Unidad | En porcentaje |
| Territorio más detallado | nacional |
| Filas | 4404 |
| Tema | macroeconómico / monetario / tasas de interés |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `mes` | integer | Mes (1 = enero, 12 = diciembre). Nulo: la fila no es de un mes en particular. |
| `medida` | string | Encabezado de columna del cuadro: qué mide el valor. Los niveles se separan con ' > '. |
| `valor` | number | Valor publicado (en porcentaje). Nulo si la fuente no da un número. |
| `dato_faltante` | string | Por qué no hay número (según el símbolo de la fuente). Nulo cuando hay valor. |
| `notas` | string | Identificadores de las notas al pie que se aplican a la fila, separados por comas. |

- Cada fila es un valor del cuadro, identificado por: `anio`, `mes`, `medida`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- La unidad es relativa (porcentaje, índice, tasa, precio o promedio): no sume los valores entre filas.

### Notas al pie

La columna `notas` indica las filas que llevan cada nota marcada; las demás valen para todo el cuadro.

- (1.1) No incluye operaciones del Banco Solidario, ni Banco Los Andes de cambio de mercado.
- No incluye operaciones del Banco Solidario, ni Banco Los Andes

### Definiciones y notas generales

- NOTA : Las tasas de interés real se calcularon con las siguientes fórmulas:
- Donde:
- r : Tasa de interés real i : Tasa de interés nominal promedio simple de doce meses t : Tasa de inflación promedio simple de doce meses d : Tasa de depreciación promedio simple de doce meses. Desde 1986, se usó el tipo de cambio promedio oficial para la venta, en años anteriores se tomó el tipo de cambio del mercado paralelo para reflejar mejor el tipo
- i : Tasa de interés nominal promedio simple de doce meses

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «M.N.»:

```sql
select anio, mes, valor
from 'datos/macroeconomico/monetario/tasas_interes_reales_anuales/datos.parquet'
where medida = 'ACTIVAS > M.N.'
  and mes is not null
order by anio, mes;
```

Comparar por `medida` en 2025, mes 12:

```sql
select medida, valor
from 'datos/macroeconomico/monetario/tasas_interes_reales_anuales/datos.parquet'
where medida is not null
  and anio = 2025
  and mes = 12
order by valor desc;
```

## Categorías

### `medida`

- ACTIVAS > M.N.
- PASIVAS > Caja de Ahorro > M.N.
- PASIVAS > Depósitos a Plazo Fijo > M.N.
- PASIVAS > Depósitos a Plazo Fijo > CMV
- ACTIVAS > CMV
- ACTIVAS > M.E.
- PASIVAS > Depósitos a Plazo Fijo > M.E.
- PASIVAS > Caja de Ahorro > M.E.
- ACTIVAS > M.N. [nota 1]
- PASIVAS > Depósitos a Plazo Fijo > UFV
- ACTIVAS > UFV
- PASIVAS > Caja de Ahorro > UFV

## De dónde viene

Cuadro `c01040203` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01040203.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Banco Central de Bolivia (BCB).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
