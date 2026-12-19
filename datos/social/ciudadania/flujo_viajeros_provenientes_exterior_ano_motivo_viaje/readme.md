# Flujo de viajeros provenientes del exterior por año, según motivo de viaje

## Qué es

Datos anuales de 2024 a 2025. Las categorías del cuadro están en `concepto`, `medida`.

|  |  |
| --- | --- |
| Periodo | 2024–2025, anual |
| Unidad | No declarada por la fuente; vea el título |
| Territorio más detallado | nacional |
| Filas | 60 |
| Tema | social / ciudadanía / indicadores de ciudadanía |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `concepto` | string | Categoría o concepto de la fila. |
| `medida` | string | Encabezado de columna del cuadro: qué mide el valor. Los niveles se separan con ' > '. |
| `valor` | number | Valor publicado. Nulo si la fuente no da un número. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |

- Cada fila es un valor del cuadro, identificado por: `anio`, `concepto`, `medida`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Para sumar, filtre `es_agregado = false`.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Total» (Distribución porcentual):

```sql
select anio, valor
from 'datos/social/ciudadania/flujo_viajeros_provenientes_exterior_ano_motivo_viaje/datos.parquet'
where concepto = 'Total'
  and medida = 'Distribución porcentual'
  and es_agregado = true
order by anio;
```

Comparar por `concepto` en 2025:

```sql
select concepto, valor
from 'datos/social/ciudadania/flujo_viajeros_provenientes_exterior_ano_motivo_viaje/datos.parquet'
where medida = 'Distribución porcentual'
  and not es_agregado
  and concepto is not null
  and anio = 2025
order by valor desc;
```

Listar valores de `concepto`:

```sql
select distinct concepto
from 'datos/social/ciudadania/flujo_viajeros_provenientes_exterior_ano_motivo_viaje/datos.parquet'
order by 1;
```

## Categorías

### `concepto`

- Total
- Diplomático o Cancillería
- Estudio, curso o capacitación
- Familia
- Razón humanitaria
- Negocios
- Refugio
- Repatriado
- Retorno
- Salud
- Trabajo
- Tránsito
- Turismo o visita
- Voluntariado
- Otros

### `medida`

- Viajeros provenientes del exterior
- Distribución porcentual

## De dónde viene

Cuadro `c03090110` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03090110.htm). Actualizado en la fuente el 2026-10-01; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Ministerio de Gobierno (MG), Dirección General de Migración (DIGEMIG).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
