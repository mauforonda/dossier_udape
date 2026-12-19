# Oferta laboral registrada en el ministerio de trabajo, empleo y previsión social, según sexo y grupo ocupacional por trimestre

## Qué es

Datos trimestrales de 2006 a 2025, por sexo. Las categorías del cuadro están en `concepto`.

|  |  |
| --- | --- |
| Periodo | 2006–2025, trimestral |
| Unidad | No declarada por la fuente; vea el título |
| Territorio más detallado | nacional |
| Filas | 2752 |
| Tema | social / empleo y salarios / trabajo empleo y previsión social |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `trimestre` | integer | Trimestre (1 a 4). Nulo: la fila no es de un trimestre en particular. |
| `sexo` | string | Sexo: Hombres o Mujeres. |
| `concepto` | string | Categoría o concepto de la fila. |
| `valor` | integer | Valor publicado. Nulo si la fuente no da un número. |
| `dato_faltante` | string | Por qué no hay número (según el símbolo de la fuente). Nulo cuando hay valor. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |

- Cada fila es un valor del cuadro, identificado por: `anio`, `trimestre`, `sexo`, `concepto`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Para sumar, filtre `es_agregado = false`.
- Una fila con `sexo` nulo no distingue esa dimensión: es el total o el promedio de sus categorías.
- Una fila con `trimestre` nulo es el valor del año (total, promedio o cierre, según el cuadro).

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Empleados de oficina»:

```sql
select anio, trimestre, valor
from 'datos/social/empleo_y_salarios/oferta_laboral_registrada_ministerio_trabajo_empleo_prevision_social__2006_2025_2/datos.parquet'
where sexo is null
  and concepto = 'Empleados de oficina'
  and es_agregado = true
  and trimestre is not null
order by anio, trimestre;
```

Listar valores de `concepto`:

```sql
select distinct concepto
from 'datos/social/empleo_y_salarios/oferta_laboral_registrada_ministerio_trabajo_empleo_prevision_social__2006_2025_2/datos.parquet'
order by 1;
```

## Categorías

### `concepto`

- Directivos de la administración pública y empresas
- Profesionales científicos e intelectuales
- Técnicos y profesionales de apoyo
- Empleados de oficina
- Trabajadores de los servicios y vendedores del comercio
- Productores y trabajadores en la agricultura, pecuaria, agropecuaria y pesca
- Trabajadores de la industria extractiva, construcción, industria manufacturera y otros oficios
- Operadores de instalaciones y maquinarias
- Trabajadores no calificados
- Total

## De dónde viene

Cuadro `c03020402` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03020402.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Ministerio de Trabajo, Empleo y Previsión Social (MTEPS).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
