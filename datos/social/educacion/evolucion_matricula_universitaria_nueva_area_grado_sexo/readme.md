# Evolución de la matrícula universitaria nueva según área, grado y sexo

## Qué es

Datos anuales de 2001 a 2025, por sexo. Las categorías del cuadro están en `concepto`.

|  |  |
| --- | --- |
| Periodo | 2001–2025, anual |
| Unidad | No declarada por la fuente; vea el título |
| Territorio más detallado | nacional |
| Filas | 825 |
| Tema | social / educación / educación superior |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `sexo` | string | Sexo: Hombres o Mujeres. |
| `concepto` | string | Categoría o concepto de la fila. |
| `concepto_ruta` | string | Ruta completa de `concepto` con los grupos que la contienen, separados por ' > '. Identifica la categoría sin ambigüedad cuando el nombre se repite. |
| `nivel` | integer | Nivel de profundidad en la jerarquía (1 = más general). |
| `valor` | integer | Valor publicado. Nulo si la fuente no da un número. |
| `dato_faltante` | string | Por qué no hay número (según el símbolo de la fuente). Nulo cuando hay valor. |
| `preliminar` | boolean | Verdadero si la fuente marca el dato como preliminar y puede revisarlo. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |
| `notas` | string | Identificadores de las notas al pie que se aplican a la fila, separados por comas. |

- Cada fila es un valor del cuadro, identificado por: `anio`, `sexo`, `concepto`, `concepto_ruta`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Use `concepto_ruta` para filtrar sin ambigüedad cuando `concepto` se repite en distintos grupos.
- Para sumar, filtre `es_agregado = false`.
- `sexo` nulo: la fila no se desglosa por esa dimensión; es total solo si `es_agregado = true`.

### Notas al pie

La columna `notas` indica las filas que llevan cada nota marcada; las demás valen para todo el cuadro.

- La información corresponde a las universidades adscritas al Comité Ejecutivo de la Universidad Boliviana.
- (2) Contempla auxiliar, bachiler universitario en ciencias o artesc y mano de obra calificada

### Definiciones y notas generales

- n.d.: No disponible

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Hombres»:

```sql
select anio, valor, preliminar
from 'datos/social/educacion/evolucion_matricula_universitaria_nueva_area_grado_sexo/datos.parquet'
where sexo = 'Hombres'
  and concepto_ruta is null
  and es_agregado = true
order by anio;
```

Comparar por `concepto_ruta` en 2025:

```sql
select concepto_ruta, valor
from 'datos/social/educacion/evolucion_matricula_universitaria_nueva_area_grado_sexo/datos.parquet'
where sexo = 'Hombres'
  and not es_agregado
  and concepto_ruta is not null
  and anio = 2025
order by valor desc;
```

Listar valores de `concepto_ruta`:

```sql
select distinct concepto_ruta, nivel
from 'datos/social/educacion/evolucion_matricula_universitaria_nueva_area_grado_sexo/datos.parquet'
order by 1;
```

## Categorías

### `concepto` y su jerarquía (`concepto_ruta`)

12 categorías.

- Total
- Ciencias Puras y Naturales
- Ingeniería y Tecnología
- Ciencias Agrícolas
- Ciencias De la Salud
- Ciencias Sociales y Humanidades
- Ciencias Económicas
- Grado
  - Licenciatura
  - Tecnico Universitario Superior
  - Tecnico Universitario Medio
  - Otro

## De dónde viene

Cuadro `c03030504` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03030504.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Comité Ejecutivo de la Universidad Boliviana (CEUB).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
