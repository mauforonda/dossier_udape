# Flujo migratorio por año, según nacionalidad

## Qué es

Datos anuales de 2018 a 2025. Las categorías del cuadro están en `concepto`, `medida`.

|  |  |
| --- | --- |
| Periodo | 2018–2025, anual |
| Unidad | No declarada por la fuente; vea el título |
| Territorio más detallado | nacional |
| Filas | 416 |
| Tema | social / ciudadanía / indicadores de ciudadanía |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `concepto` | string | Categoría o concepto de la fila. |
| `concepto_ruta` | string | Ruta completa de `concepto` con los grupos que la contienen, separados por ' > '. Identifica la categoría sin ambigüedad cuando el nombre se repite. |
| `nivel` | integer | Nivel de profundidad en la jerarquía (1 = más general). |
| `medida` | string | Encabezado de columna del cuadro: qué mide el valor. Los niveles se separan con ' > '. |
| `valor` | number | Valor publicado. Nulo si la fuente no da un número. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |

- Cada fila es un valor del cuadro, identificado por: `anio`, `concepto`, `concepto_ruta`, `medida`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Use `concepto_ruta` para filtrar sin ambigüedad cuando `concepto` se repite en distintos grupos.
- Para sumar, filtre `es_agregado = false`.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Ingresos al país» (Distribución porcentual):

```sql
select anio, valor
from 'datos/social/ciudadania/flujo_migratorio_ano_nacionalidad/datos.parquet'
where concepto_ruta = 'Ingresos al país'
  and medida = 'Distribución porcentual'
  and es_agregado = true
order by anio;
```

Comparar por `concepto_ruta` en 2025:

```sql
select concepto_ruta, valor
from 'datos/social/ciudadania/flujo_migratorio_ano_nacionalidad/datos.parquet'
where medida = 'Distribución porcentual'
  and not es_agregado
  and concepto_ruta is not null
  and anio = 2025
order by valor desc;
```

Listar valores de `concepto_ruta`:

```sql
select distinct concepto_ruta, nivel
from 'datos/social/ciudadania/flujo_migratorio_ano_nacionalidad/datos.parquet'
order by 1;
```

## Categorías

### `concepto` y su jerarquía (`concepto_ruta`)

26 categorías.

- Ingresos al país
  - Boliviana
  - Peruana
  - Argentina
  - Chilena
  - Brasilera
  - Estadounidense
  - Francesa
  - Alemana
  - Española
  - Paraguaya
  - Colombiana
  - Otras nacionalidades
- Salidas del país
  - Boliviana
  - Peruana
  - Argentina
  - Chilena
  - Brasilera
  - Estadounidense
  - Francesa
  - Alemana
  - Española
  - Paraguaya
  - Colombiana
  - Otras nacionalidades

### `medida`

- Flujo migratorio (personas)
- Distribución porcentual

## De dónde viene

Cuadro `c03090108` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03090108.htm). Actualizado en la fuente el 2026-10-01; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Ministerio de Gobierno (MG), Dirección General de Migración (DIGEMIG).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
