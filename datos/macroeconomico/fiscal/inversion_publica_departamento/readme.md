# Inversión pública por departamento

## Qué es

Datos anuales de 1990 a 2025, en miles de dólares, por departamento.

|  |  |
| --- | --- |
| Periodo | 1990–2025, anual |
| Unidad | En miles de dólares |
| Territorio más detallado | departamento |
| Filas | 360 |
| Tema | macroeconómico / fiscal / inversión pública |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `departamento` | string | Departamento de Bolivia. |
| `valor` | number | Valor publicado (en miles de dólares). Nulo si la fuente no da un número. |
| `preliminar` | boolean | Verdadero si la fuente marca el dato como preliminar y puede revisarlo. |
| `notas` | string | Identificadores de las notas al pie que se aplican a la fila, separados por comas. |

- Cada fila es un valor del cuadro, identificado por: `anio`, `departamento`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Las filas de total de la fuente que coinciden con la suma de los departamentos se retiraron: obtenga el total sumando.

### Notas al pie

La columna `notas` indica las filas que llevan cada nota marcada; las demás valen para todo el cuadro.

- A partir de 1992 se incluye la inversión del FIS, y desde 1995 incluye estimación de Gobiernos Autónomos Municipales.
- (2) La Inversión Nacional incluye 40 millones de dólares correspondientes a los Gobiernos Autónomos Municipales.
- (3) Incluye la ejecución de Gobiernos Autónomos Municipales.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Beni»:

```sql
select anio, valor, preliminar
from 'datos/macroeconomico/fiscal/inversion_publica_departamento/datos.parquet'
where departamento = 'Beni'
order by anio;
```

Comparar por `departamento` en 2025:

```sql
select departamento, valor
from 'datos/macroeconomico/fiscal/inversion_publica_departamento/datos.parquet'
where departamento is not null
  and anio = 2025
order by valor desc;
```

## De dónde viene

Cuadro `c01030703` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01030703.htm). Actualizado en la fuente el 2026-10-26; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Ministerio de Planificación del Desarrollo (MPD) - Viceministerio de Inversión Pública y Financiamiento Externo (VIPFE).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
