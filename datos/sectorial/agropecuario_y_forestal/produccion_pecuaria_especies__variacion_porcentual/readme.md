# Producción pecuaria por especies

## Qué es

Datos anuales de 1981 a 2025, en variación porcentual. Las categorías del cuadro están en `concepto`.

|  |  |
| --- | --- |
| Periodo | 1981–2025, anual |
| Unidad | Variación porcentual |
| Territorio más detallado | nacional |
| Filas | 1015 |
| Tema | sectorial / agropecuario y forestal / actividad agropecuario y forestal |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `concepto` | string | Categoría o concepto de la fila. |
| `concepto_ruta` | string | Ruta completa de `concepto` con los grupos que la contienen, separados por ' > '. Identifica la categoría sin ambigüedad cuando el nombre se repite. |
| `nivel` | integer | Nivel de profundidad en la jerarquía (1 = más general). |
| `valor` | number | Valor publicado (variación porcentual). Nulo si la fuente no da un número. |
| `dato_faltante` | string | Por qué no hay número (según el símbolo de la fuente). Nulo cuando hay valor. |
| `preliminar` | boolean | Verdadero si la fuente marca el dato como preliminar y puede revisarlo. |

- Cada fila es un valor del cuadro, identificado por: `anio`, `concepto`, `concepto_ruta`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Use `concepto_ruta` para filtrar sin ambigüedad cuando `concepto` se repite en distintos grupos.
- La unidad es relativa (porcentaje, índice, tasa, precio o promedio): no sume los valores entre filas.

### Definiciones y notas generales

- T.M.: Toneladas Métricas.
- Kg.: Kilogramos.
- Lt.: Litros.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Número de cabezas»:

```sql
select anio, valor, preliminar
from 'datos/sectorial/agropecuario_y_forestal/produccion_pecuaria_especies__variacion_porcentual/datos.parquet'
where concepto_ruta = 'ALPACAS > Número de cabezas'
order by anio;
```

Comparar por `concepto_ruta` en 2025:

```sql
select concepto_ruta, valor
from 'datos/sectorial/agropecuario_y_forestal/produccion_pecuaria_especies__variacion_porcentual/datos.parquet'
where concepto_ruta is not null
  and anio = 2025
order by valor desc;
```

Listar valores de `concepto_ruta`:

```sql
select distinct concepto_ruta, nivel
from 'datos/sectorial/agropecuario_y_forestal/produccion_pecuaria_especies__variacion_porcentual/datos.parquet'
order by 1;
```

## Categorías

### `concepto` y su jerarquía (`concepto_ruta`)

34 categorías.

- GANADO BOVINO
  - Número de cabezas
  - Producción de carne (T.M.)
  - Producción de cuero (Nº de piezas)
  - Producción de leche (Lt..)
- GANADO OVINO
  - Número de cabezas
  - Producción de carne (T.M.)
  - Producción de lana (Kg.)
- GANADO PORCINO
  - Número de cabezas
  - Producción carne (T.M.)
- GANADO CAMÉLIDO
  - Número de cabezas
  - Producción de carne (T.M.)
  - Producción de fibra (Kg.)
  - Producción de fibra (T.M.)
- LLAMAS
  - Número de cabezas
  - Producción de carne (T.M.)
  - Producción de fibra (Kg.)
- ALPACAS
  - Número de cabezas
  - Producción de carne (T.M.)
  - Producción de fibra (T.M.)
  - Producción de fibra (Kg.)
- PRODUCCIÓN AVÍCOLA
  - Número pollos parrilleros (En millones)
  - Producción huevos (En millones)
  - Producción de carne (En miles de T.M.)
- GANADO CAPRINO
  - Número de cabezas
  - Producción de carne (T.M.)
  - Producción de leche (Lt..)

## De dónde viene

Cuadro `c02040110` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c02040110.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Instituto Nacional de Estadística (INE) - Ministerio de Desarrollo Rural y Tierras (MDRyT).
- Fuente: Instituto Nacional de Estadística (INE) - Ministerio de Desarrollo Productivo, Rural y Agua.

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
