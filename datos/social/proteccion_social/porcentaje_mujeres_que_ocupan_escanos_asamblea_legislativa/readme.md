# Porcentaje de mujeres que ocupan escaños en la asamblea legislativa plurinacional según cámara y porcentaje de mujeres concejalas, según departamento

## Qué es

Datos anuales de 2009 a 2025, por departamento. Las categorías del cuadro están en `concepto`, `medida`.

|  |  |
| --- | --- |
| Periodo | 2009–2025, anual (sin datos: 2012, 2013, 2016, 2018, 2019, 2022, 2023) |
| Unidad | No declarada por la fuente; vea el título |
| Territorio más detallado | departamento |
| Filas | 57 |
| Tema | social / protección social / indicadores de protección social |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `departamento` | string | Departamento de Bolivia. |
| `concepto` | string | Categoría o concepto de la fila. |
| `medida` | string | Encabezado de columna del cuadro: qué mide el valor. Los niveles se separan con ' > '. |
| `valor` | number | Valor publicado. Nulo si la fuente no da un número. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |

- Cada fila es un valor del cuadro, identificado por: `anio`, `departamento`, `concepto`, `medida`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Para sumar, filtre `es_agregado = false`.
- `departamento` nulo: con `es_agregado = true` es un total o promedio; con `es_agregado = false` es una partida sin departamento asignado, que forma parte de las sumas.

### Notas al pie

Valen para todo el cuadro o para sus columnas.

- La información corresponde a los siguientes procesos electorales:

### Definiciones y notas generales

- 2009, 2014, 2020, 2025 (Elecciones generales)
- 2010, 2015, 2021 (Elección de autoridades políticas departamentales, regionales y municipales)
- 2011, 2017, 2024 (Elección de altas autoridades del Órgano Judicial y del Tribunal Constitucional Plurinacional)

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Total»:

```sql
select anio, valor
from 'datos/social/proteccion_social/porcentaje_mujeres_que_ocupan_escanos_asamblea_legislativa/datos.parquet'
where departamento is null
  and concepto = 'Total'
  and medida = 'Total'
  and es_agregado = true
order by anio;
```

Listar valores de `concepto`:

```sql
select distinct concepto
from 'datos/social/proteccion_social/porcentaje_mujeres_que_ocupan_escanos_asamblea_legislativa/datos.parquet'
order by 1;
```

## Categorías

### `concepto`

- Total
- Senadores
- Diputados
- Tribunal Supremo de Justicia
- Tribunal Agroambiental
- Tribunal Constitucional Plurinacional
- Consejo de la Magistratura

### `medida`

- PORCENTAJE DE MUJERES QUE OCUPAN ESCAÑOS EN LA ASAMBLEA LEGISLATIVA PLURINACIONAL
- Total

## De dónde viene

Cuadro `c03070110` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03070110.htm). Actualizado en la fuente el 2026-10-01; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Órgano Electoral Plurinacional (OEP).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
