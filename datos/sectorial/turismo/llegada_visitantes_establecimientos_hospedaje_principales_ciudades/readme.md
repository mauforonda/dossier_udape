# Llegada de visitantes a establecimientos de hospedaje en las principales ciudades

## Qué es

Datos anuales de 1996 a 2025, en número de personas, por departamento. Las categorías del cuadro están en `concepto`.

|  |  |
| --- | --- |
| Periodo | 1996–2025, anual |
| Unidad | En número de personas |
| Territorio más detallado | departamento |
| Filas | 990 |
| Tema | sectorial / turismo / actividad turismo |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `departamento` | string | Departamento de Bolivia. |
| `concepto` | string | Categoría o concepto de la fila. |
| `concepto_ruta` | string | Ruta completa de `concepto` con los grupos que la contienen, separados por ' > '. Identifica la categoría sin ambigüedad cuando el nombre se repite. |
| `nivel` | integer | Nivel de profundidad en la jerarquía (1 = más general). |
| `valor` | integer | Valor publicado (en número de personas). Nulo si la fuente no da un número. |
| `dato_faltante` | string | Por qué no hay número (según el símbolo de la fuente). Nulo cuando hay valor. |
| `preliminar` | boolean | Verdadero si la fuente marca el dato como preliminar y puede revisarlo. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |

- Cada fila es un valor del cuadro, identificado por: `anio`, `departamento`, `concepto`, `concepto_ruta`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Use `concepto_ruta` para filtrar sin ambigüedad cuando `concepto` se repite en distintos grupos.
- Para sumar, filtre `es_agregado = false`.
- `departamento` nulo: con `es_agregado = true` es un total o promedio; con `es_agregado = false` es una partida sin departamento asignado, que forma parte de las sumas.

### Notas al pie

Valen para todo el cuadro o para sus columnas.

- Corresponde a los Ingresos de viajeros registrados en establecimientos de hospedaje turístico de ciudades capitales y El Alto, en base a registros de las Direcciones de Turismo - Gobiernos Autónomos Departamentales.

### Definiciones y notas generales

- Nota.- Información actualizada con datos provenientes del formulario Nº 6 de Establecimientos de Hospedaje Turístico.
- Nota.- Información actualizada con datos provenientes del formulario Nº 6 de Establecimientos de Hospedaje Turístico

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Cochabamba»:

```sql
select anio, valor, preliminar
from 'datos/sectorial/turismo/llegada_visitantes_establecimientos_hospedaje_principales_ciudades/datos.parquet'
where departamento = 'Cochabamba'
  and concepto_ruta is null
  and es_agregado = true
order by anio;
```

Comparar por `departamento` en 2025:

```sql
select departamento, valor
from 'datos/sectorial/turismo/llegada_visitantes_establecimientos_hospedaje_principales_ciudades/datos.parquet'
where concepto_ruta is null
  and departamento is not null
  and anio = 2025
order by valor desc;
```

Listar valores de `concepto_ruta`:

```sql
select distinct concepto_ruta, nivel
from 'datos/sectorial/turismo/llegada_visitantes_establecimientos_hospedaje_principales_ciudades/datos.parquet'
order by 1;
```

## Categorías

### `concepto` y su jerarquía (`concepto_ruta`)

18 categorías.

- Total
- Nacionales
- Extranjeros
- EL ALTO
  - Nacionales
  - Extranjeros
- SANTA CRUZ DE LA SIERRA
  - Nacionales
  - Extranjeros
- SUCRE
  - Nacionales
  - Extranjeros
- TRINIDAD
  - Nacionales
  - Extranjeros
- COBIJA
  - Nacionales
  - Extranjeros

## De dónde viene

Cuadro `c02060106` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c02060106.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Ministerio de Desarrollo Productivo y Economía Plural (MDPyEP).
- Fuente: Ministerio de Desarrollo Productivo y Economía Plural (MDPyEP), Gobiernos Autónomos Departamentales (GADS), Cámaras de Hoteleria Departamental e Instituto Nacional de Estadística (INE).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
