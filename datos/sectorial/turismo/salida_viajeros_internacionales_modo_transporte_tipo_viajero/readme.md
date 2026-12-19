# Salida de viajeros internacionales, según modo de transporte y tipo de viajero

## Qué es

Datos anuales de 2000 a 2025, en número de personas. Las categorías del cuadro están en `concepto`.

|  |  |
| --- | --- |
| Periodo | 2000–2025, anual |
| Unidad | En número de personas |
| Territorio más detallado | nacional |
| Filas | 354 |
| Tema | sectorial / turismo / actividad turismo |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `concepto` | string | Categoría o concepto de la fila. |
| `concepto_ruta` | string | Ruta completa de `concepto` con los grupos que la contienen, separados por ' > '. Identifica la categoría sin ambigüedad cuando el nombre se repite. |
| `nivel` | integer | Nivel de profundidad en la jerarquía (1 = más general). |
| `valor` | integer | Valor publicado (en número de personas). Nulo si la fuente no da un número. |
| `dato_faltante` | string | Por qué no hay número (según el símbolo de la fuente). Nulo cuando hay valor. |
| `preliminar` | boolean | Verdadero si la fuente marca el dato como preliminar y puede revisarlo. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |
| `notas` | string | Identificadores de las notas al pie que se aplican a la fila, separados por comas. |

- Cada fila es un valor del cuadro, identificado por: `anio`, `concepto`, `concepto_ruta`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Use `concepto_ruta` para filtrar sin ambigüedad cuando `concepto` se repite en distintos grupos.
- Para sumar, filtre `es_agregado = false`.

### Notas al pie

La columna `notas` indica las filas que llevan cada nota marcada; las demás valen para todo el cuadro.

- (1) A partir de la gestión 2019 se incluye el flujo de visitantes por modo ferroviario y fluvial lacustre, debido a que el control migratorio realiza la Dirección General de Migración en fronteras terrestres.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Aéreo»:

```sql
select anio, valor, preliminar
from 'datos/sectorial/turismo/salida_viajeros_internacionales_modo_transporte_tipo_viajero/datos.parquet'
where concepto_ruta = 'Aéreo'
  and es_agregado = true
order by anio;
```

Comparar por `concepto_ruta` en 2025:

```sql
select concepto_ruta, valor
from 'datos/sectorial/turismo/salida_viajeros_internacionales_modo_transporte_tipo_viajero/datos.parquet'
where not es_agregado
  and concepto_ruta is not null
  and anio = 2025
order by valor desc;
```

Listar valores de `concepto_ruta`:

```sql
select distinct concepto_ruta, nivel
from 'datos/sectorial/turismo/salida_viajeros_internacionales_modo_transporte_tipo_viajero/datos.parquet'
order by 1;
```

## Categorías

### `concepto` y su jerarquía (`concepto_ruta`)

15 categorías.

- Total
- Nacionales
- Extranjeros
- Aéreo
  - Nacionales
  - Extranjeros
- Carretero
  - Nacionales
  - Extranjeros
- Ferroviario
  - Nacionales
  - Extranjeros
- Fluvial-Lacustre
  - Nacionales
  - Extranjeros

## De dónde viene

Cuadro `c02060108` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c02060108.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Instituto Nacional de Estadística (INE), Dirección General de Migración y Dirección General de Aeronáutica Civil (DGAC).
- Fuente: Instituto Nacional de Estadística (INE).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
