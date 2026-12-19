# Tasas de encaje legal

## Qué es

En porcentaje. Las categorías del cuadro están en `medida`.

|  |  |
| --- | --- |
| Periodo | Ver columnas |
| Unidad | En porcentaje |
| Territorio más detallado | nacional |
| Filas | 591 |
| Tema | macroeconómico / monetario / encaje legal |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `periodo` | string | Periodo tal como lo escribe la fuente cuando no es un año, mes o trimestre simple. |
| `medida` | string | Encabezado de columna del cuadro: qué mide el valor. Los niveles se separan con ' > '. |
| `valor` | number | Valor publicado (en porcentaje). Nulo si la fuente no da un número. |
| `notas` | string | Identificadores de las notas al pie que se aplican a la fila, separados por comas. |

- Cada fila es un valor del cuadro, identificado por: `periodo`, `medida`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- La unidad es relativa (porcentaje, índice, tasa, precio o promedio): no sume los valores entre filas.

### Notas al pie

La columna `notas` indica las filas que llevan cada nota marcada; las demás valen para todo el cuadro.

- (*) Plazos menores a 360 días.

### Definiciones y notas generales

- Nota: Hasta agosto de 1985 algunas tasas de encaje legal eran más altas para los bancos extranjeros (ver Dossier volumen 9). Los datos aquí presentados corresponden a los bancos nacionales.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «M.N.»:

```sql
select periodo, valor
from 'datos/macroeconomico/monetario/tasas_encaje_legal/datos.parquet'
where medida = 'A LA VISTA > M.N.'
order by periodo;
```

Comparar por `medida` en periodo Del 26/08/1986 al 09/07/1987:

```sql
select medida, valor
from 'datos/macroeconomico/monetario/tasas_encaje_legal/datos.parquet'
where medida is not null
  and periodo = 'Del 26/08/1986 al 09/07/1987'
order by valor desc;
```

## Categorías

### `periodo`

50 valores. Para listarlos: `select distinct periodo from 'datos.parquet' order by 1;` (desde la carpeta del paquete).

### `medida`

- A LA VISTA > M.N.
- A LA VISTA > M.E.
- CAJA DE AHORRO > M.N.
- PLAZO FIJO > M.N.
- PLAZO FIJO > M.E.
- OTROS > M.N.
- OTROS > M.E.
- PREV. IMPORT.
- PLAZO FIJO > CMV
- A LA VISTA > CMV
- CAJA DE AHORRO > CMV
- CAJA DE AHORRO > M.E.
- OTROS > CMV
- TRIBUTOS FISCALES
- ENTIDADES SEG. SOC.

## De dónde viene

Cuadro `c01040301` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01040301.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Banco Central de Bolivia (BCB).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
