# Cédulas de identidad emitidas por año, según grupos de edad

## Qué es

Datos anuales de 2011 a 2025. Las categorías del cuadro están en `concepto`.

|  |  |
| --- | --- |
| Periodo | 2011–2025, anual |
| Unidad | No declarada por la fuente; vea el título |
| Territorio más detallado | nacional |
| Filas | 360 |
| Tema | social / ciudadanía / indicadores de ciudadanía |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `concepto` | string | Categoría o concepto de la fila. |
| `concepto_ruta` | string | Ruta completa de `concepto` con los grupos que la contienen, separados por ' > '. Identifica la categoría sin ambigüedad cuando el nombre se repite. |
| `nivel` | integer | Nivel de profundidad en la jerarquía (1 = más general). |
| `valor` | integer | Valor publicado. Nulo si la fuente no da un número. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |
| `notas` | string | Identificadores de las notas al pie que se aplican a la fila, separados por comas. |

- Cada fila es un valor del cuadro, identificado por: `anio`, `concepto`, `concepto_ruta`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Use `concepto_ruta` para filtrar sin ambigüedad cuando `concepto` se repite en distintos grupos.
- Para sumar, filtre `es_agregado = false`.

### Notas al pie

La columna `notas` indica las filas que llevan cada nota marcada; las demás valen para todo el cuadro.

- (1) Este año solamente se considera la información de emisión de cédulas del SEGIP, entidad que inició operaciones en julio de 2011 en el marco de la Ley N° 145, de 27 de junio de 2011, y no así de la Dirección Nacional de Identificación Personal de la Policía Boliviana, instancia a cargo de la emisión de cédulas antes de la emisión de la referida Ley.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Cédulas nuevas»:

```sql
select anio, valor
from 'datos/social/ciudadania/cedulas_identidad_emitidas_ano_grupos_edad/datos.parquet'
where concepto_ruta = 'Cédulas nuevas'
  and es_agregado = true
order by anio;
```

Comparar por `concepto_ruta` en 2025:

```sql
select concepto_ruta, valor
from 'datos/social/ciudadania/cedulas_identidad_emitidas_ano_grupos_edad/datos.parquet'
where not es_agregado
  and concepto_ruta is not null
  and anio = 2025
order by valor desc;
```

Listar valores de `concepto_ruta`:

```sql
select distinct concepto_ruta, nivel
from 'datos/social/ciudadania/cedulas_identidad_emitidas_ano_grupos_edad/datos.parquet'
order by 1;
```

## Categorías

### `concepto` y su jerarquía (`concepto_ruta`)

24 categorías.

- Total de cédulas
  - 0 a 19 años
  - 20 a 39 años
  - 40 a 59 años
  - 60 a 79 años
  - 80 y más años
- Cédulas nuevas
  - 0 a 19 años
  - 20 a 39 años
  - 40 a 59 años
  - 60 a 79 años
  - 80 y más años
- Cédulas renovadas
  - 0 a 19 años
  - 20 a 39 años
  - 40 a 59 años
  - 60 a 79 años
  - 80 y más años
- Cédulas repuestas
  - 0 a 19 años
  - 20 a 39 años
  - 40 a 59 años
  - 60 a 79 años
  - 80 y más años

## De dónde viene

Cuadro `c03090102` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03090102.htm). Actualizado en la fuente el 2026-10-01; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Ministerio de Gobierno (MG) - Servicio General de Identificación Personal (SEGIP).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
