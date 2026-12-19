# Flujo migratorio por año, según tipo de puesto de control migratorio

## Qué es

Datos anuales de 2018 a 2025. Las categorías del cuadro están en `concepto`.

|  |  |
| --- | --- |
| Periodo | 2018–2025, anual |
| Unidad | No declarada por la fuente; vea el título |
| Territorio más detallado | nacional |
| Filas | 96 |
| Tema | social / ciudadanía / indicadores de ciudadanía |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `concepto` | string | Categoría o concepto de la fila. |
| `concepto_ruta` | string | Ruta completa de `concepto` con los grupos que la contienen, separados por ' > '. Identifica la categoría sin ambigüedad cuando el nombre se repite. |
| `nivel` | integer | Nivel de profundidad en la jerarquía (1 = más general). |
| `valor` | number | Valor publicado. Nulo si la fuente no da un número. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |

- Cada fila es un valor del cuadro, identificado por: `anio`, `concepto`, `concepto_ruta`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Use `concepto_ruta` para filtrar sin ambigüedad cuando `concepto` se repite en distintos grupos.
- Para sumar, filtre `es_agregado = false`.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Total ingresos»:

```sql
select anio, valor
from 'datos/social/ciudadania/flujo_migratorio_ano_tipo_puesto_control_migratorio/datos.parquet'
where concepto_ruta = 'Distribución porcentual > Entradas al país > Total ingresos'
  and es_agregado = true
order by anio;
```

Comparar por `concepto_ruta` en 2025:

```sql
select concepto_ruta, valor
from 'datos/social/ciudadania/flujo_migratorio_ano_tipo_puesto_control_migratorio/datos.parquet'
where not es_agregado
  and concepto_ruta is not null
  and anio = 2025
order by valor desc;
```

Listar valores de `concepto_ruta`:

```sql
select distinct concepto_ruta, nivel
from 'datos/social/ciudadania/flujo_migratorio_ano_tipo_puesto_control_migratorio/datos.parquet'
order by 1;
```

## Categorías

### `concepto` y su jerarquía (`concepto_ruta`)

18 categorías.

- Flujo migratorio (personas)
  - Entradas al país
    - Total ingresos
      - Aeropuertos
      - Puntos terrestres
  - Salidas del país
    - Total salidas
      - Aeropuertos
      - Puntos terrestres
- Distribución porcentual
  - Entradas al país
    - Total ingresos
      - Aeropuertos
      - Puntos terrestres
  - Salidas del país
    - Total salidas
      - Aeropuertos
      - Puntos terrestres

## De dónde viene

Cuadro `c03090109` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03090109.htm). Actualizado en la fuente el 2026-10-01; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Ministerio de Gobierno (MG), Dirección General de Migración (DIGEMIG).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
