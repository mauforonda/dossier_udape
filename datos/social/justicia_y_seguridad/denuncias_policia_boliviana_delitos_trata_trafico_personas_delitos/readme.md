# Denuncias a la policía boliviana de delitos de trata y tráfico de personas y delitos conexos, según departamento

## Qué es

Datos anuales de 2015 a 2025, por departamento. Las categorías del cuadro están en `concepto`.

|  |  |
| --- | --- |
| Periodo | 2015–2025, anual |
| Unidad | No declarada por la fuente; vea el título |
| Territorio más detallado | departamento |
| Filas | 220 |
| Tema | social / justicia y seguridad / seguridad ciudadana |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `departamento` | string | Departamento de Bolivia. |
| `concepto` | string | Categoría o concepto de la fila. |
| `valor` | number | Valor publicado. Nulo si la fuente no da un número. |
| `preliminar` | boolean | Verdadero si la fuente marca el dato como preliminar y puede revisarlo. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |
| `notas` | string | Identificadores de las notas al pie que se aplican a la fila, separados por comas. |

- Cada fila es un valor del cuadro, identificado por: `anio`, `departamento`, `concepto`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Para sumar, filtre `es_agregado = false`.
- Las filas con `departamento` nulo son del ámbito nacional (total o promedio publicado por la fuente); no las sume con las de los departamentos.

### Notas al pie

La columna `notas` indica las filas que llevan cada nota marcada; las demás valen para todo el cuadro.

- (1) Tráfico de personas, trata de personas, pornografía, proxenetismo y violencia sexual comercial.
- (2) El denominador para el cálculo de la tasa hasta 2023 corresponde a la población proyectada por el INE, revisión 2020; para la gestión 2024, a los resultados del Censo de Población y Vivienda y; para la gestión 2025, a proyecciones poblacionales del INE.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Número de denuncias de delitos de trata y tráfico de personas…»:

```sql
select anio, valor, preliminar
from 'datos/social/justicia_y_seguridad/denuncias_policia_boliviana_delitos_trata_trafico_personas_delitos/datos.parquet'
where departamento is null
  and concepto = 'Número de denuncias de delitos de trata y tráfico de personas y delitos conexos'
  and es_agregado = true
order by anio;
```

Comparar por `departamento` en 2025:

```sql
select departamento, valor
from 'datos/social/justicia_y_seguridad/denuncias_policia_boliviana_delitos_trata_trafico_personas_delitos/datos.parquet'
where concepto = 'Número de denuncias de delitos de trata y tráfico de personas y delitos conexos'
  and departamento is not null
  and anio = 2025
order by valor desc;
```

Listar valores de `concepto`:

```sql
select distinct concepto
from 'datos/social/justicia_y_seguridad/denuncias_policia_boliviana_delitos_trata_trafico_personas_delitos/datos.parquet'
order by 1;
```

## Categorías

### `concepto`

- Número de denuncias de delitos de trata y tráfico de personas y delitos conexos
- Tasa de denuncias de delitos de trata y tráfico de personas y delitos conexos (por cien mil habitantes)

## De dónde viene

Cuadro `c03080206` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03080206.htm). Actualizado en la fuente el 2026-10-01; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Ministerio de Gobierno (MG), Observatorio Boliviano de Seguridad Ciudadana y Lucha Contra las Drogas (OBSCD).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
