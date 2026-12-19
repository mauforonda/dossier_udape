# Habitaciones disponibles, según categoría hotelera

## Qué es

Datos anuales de 1997 a 2025, en número de habitaciones. Las categorías del cuadro están en `concepto`.

|  |  |
| --- | --- |
| Periodo | 1997–2025, anual |
| Unidad | En número de habitaciones |
| Territorio más detallado | nacional |
| Filas | 510 |
| Tema | sectorial / turismo / actividad turismo |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `concepto` | string | Categoría o concepto de la fila. |
| `concepto_ruta` | string | Ruta completa de `concepto` con los grupos que la contienen, separados por ' > '. Identifica la categoría sin ambigüedad cuando el nombre se repite. |
| `nivel` | integer | Nivel de profundidad en la jerarquía (1 = más general). |
| `valor` | integer | Valor publicado (en número de habitaciones). Nulo si la fuente no da un número. |
| `dato_faltante` | string | Por qué no hay número (según el símbolo de la fuente). Nulo cuando hay valor. |
| `preliminar` | boolean | Verdadero si la fuente marca el dato como preliminar y puede revisarlo. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |
| `notas` | string | Identificadores de las notas al pie que se aplican a la fila, separados por comas. |

- Cada fila es un valor del cuadro, identificado por: `anio`, `concepto`, `concepto_ruta`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Use `concepto_ruta` para filtrar sin ambigüedad cuando `concepto` se repite en distintos grupos.
- Para sumar, filtre `es_agregado = false`.

### Notas al pie

La columna `notas` indica las filas que llevan cada nota marcada; las demás valen para todo el cuadro.

- Corresponde a la Capacidad Hotelera de establecimientos de hospedaje turístico en ciudades capitales y El Alto que estan registrados en las Direcciones de Turismo de las Gobiernos Autónomos Departamentales.
- (2) Por recategorización de establecimientos de hospedaje, se considera Casa de Huéspedes.
- (3.1) A partir del año 2006 no reportan información de Alojamientos Clase C.
- (3.2) Por recategorización a partir de 2020 las Residenciales se categorizan de 1 a 3 estrellas.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «ALOJAMIENTOS»:

```sql
select anio, valor, preliminar
from 'datos/sectorial/turismo/habitaciones_disponibles_categoria_hotelera/datos.parquet'
where concepto_ruta = 'ALOJAMIENTOS'
  and es_agregado = true
order by anio;
```

Comparar por `concepto_ruta` en 2025:

```sql
select concepto_ruta, valor
from 'datos/sectorial/turismo/habitaciones_disponibles_categoria_hotelera/datos.parquet'
where not es_agregado
  and concepto_ruta is not null
  and anio = 2025
order by valor desc;
```

Listar valores de `concepto_ruta`:

```sql
select distinct concepto_ruta, nivel
from 'datos/sectorial/turismo/habitaciones_disponibles_categoria_hotelera/datos.parquet'
order by 1;
```

## Categorías

### `concepto` y su jerarquía (`concepto_ruta`)

19 categorías.

- HOTELES
  - CINCO ESTRELLAS
  - CUATRO ESTRELLAS
  - TRES ESTRELLAS
  - DOS ESTRELLAS
  - UNA ESTRELLA
- APART - HOTELES
- RESIDENCIALES
  - CUATRO ESTRELLAS
  - TRES ESTRELLAS
  - DOS ESTRELLAS
  - UNA ESTRELLA
  - CINCO ESTRELLAS
- ALOJAMIENTOS
  - CLASE A
  - CLASE B
  - CLASE C
- CASA DE HUÉSPEDES
- Total

## De dónde viene

Cuadro `c02060105` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c02060105.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Ministerio de Desarrollo Productivo y Economía Plural (MDPyEP).
- Fuente: Instituto Nacional de Estadística (INE).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
