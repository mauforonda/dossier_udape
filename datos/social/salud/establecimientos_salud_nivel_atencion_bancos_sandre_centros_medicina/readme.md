# Establecimientos de salud por nivel de atención, bancos de sandre y centros de medicina nuclear del sistema nacional de salud, según departamento

## Qué es

Datos anuales de 2010 a 2025, por departamento. Las categorías del cuadro están en `concepto`.

|  |  |
| --- | --- |
| Periodo | 2010–2025, anual |
| Unidad | No declarada por la fuente; vea el título |
| Territorio más detallado | departamento |
| Filas | 800 |
| Tema | social / salud / infraestructura y recursos humanos |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `departamento` | string | Departamento de Bolivia. |
| `concepto` | string | Categoría o concepto de la fila. |
| `valor` | integer | Valor publicado. Nulo si la fuente no da un número. |
| `dato_faltante` | string | Por qué no hay número (según el símbolo de la fuente). Nulo cuando hay valor. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |
| `notas` | string | Identificadores de las notas al pie que se aplican a la fila, separados por comas. |

- Cada fila es un valor del cuadro, identificado por: `anio`, `departamento`, `concepto`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Para sumar, filtre `es_agregado = false`.
- Las filas con `departamento` nulo son del ámbito nacional (total o promedio publicado por la fuente); no las sume con las de los departamentos.

### Notas al pie

La columna `notas` indica las filas que llevan cada nota marcada; las demás valen para todo el cuadro.

- (1) Establecimiento de 1er. Nivel: Incluyen los Centros de Salud y Puestos de Salud. A partir del 2016 incluye además Centro con Características Particulares, Centro de Salud Ambulatorio, Centro de Salud con Internación, Centro de Salud Integral, Clínica, Consultorio Vecinal, Policlínico y Policonsultorio.
- (2) Establecimientos de 2do. Nivel: Hasta el 2014 fue denominado Hospital Básico.
- (3) Establecimientos de Salud de 3er. Nivel comprende el Hospital General.
- (4) Según las normas de caracterización, a partir del 2017, los Bancos de Sangre que pertenecían a los establecimientos de salud de 1er. Nivel y denominados Institutos Especializados, se registran por separado.
- (5) A partir de la gestión 2022 se implementan los Centros de Medicina Nuclear en los Departamento de La Paz y Santa Cruz.
- (6) A partir de la gestión 2024 se implementa el Instituto de Cuarto Nivel de atención en salud en la ciudad de La Paz.

### Definiciones y notas generales

- Nota.- Del total de Establecimientos de Salud, se excluyen los Centros de Aislamientos, CCESD, IDE, Laboratorios y Vacunatorios.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Total de Establecimientos de Salud, Bancos de Sangre y…» (Beni):

```sql
select anio, valor
from 'datos/social/salud/establecimientos_salud_nivel_atencion_bancos_sandre_centros_medicina/datos.parquet'
where departamento = 'Beni'
  and concepto = 'Total de Establecimientos de Salud, Bancos de Sangre y Centros de Medicina Nuclear del Sistema Nacional de Salud'
  and es_agregado = true
order by anio;
```

Comparar por `departamento` en 2025:

```sql
select departamento, valor
from 'datos/social/salud/establecimientos_salud_nivel_atencion_bancos_sandre_centros_medicina/datos.parquet'
where concepto = 'Total de Establecimientos de Salud, Bancos de Sangre y Centros de Medicina Nuclear del Sistema Nacional de Salud'
  and departamento is not null
  and anio = 2025
order by valor desc;
```

Listar valores de `concepto`:

```sql
select distinct concepto
from 'datos/social/salud/establecimientos_salud_nivel_atencion_bancos_sandre_centros_medicina/datos.parquet'
order by 1;
```

## Categorías

### `concepto`

- Total de Establecimientos de Salud, Bancos de Sangre y Centros de Medicina Nuclear del Sistema Nacional de Salud
- Establecimientos de Salud de 1er. Nivel
- Establecimientos de Salud de 2do. Nivel
- Establecimientos de Salud de 3er. Nivel
- Institutos de 4to. Nivel
- Bancos de Sangre
- Centros de Medicina Nuclear

## De dónde viene

Cuadro `c03040102` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03040102.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Ministerio de Salud y Deportes (MSyD).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
