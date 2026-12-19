# Índicadores de desarrollo humano por componente, según departamento

## Qué es

Datos anuales de 2012 a 2025, por departamento.

|  |  |
| --- | --- |
| Periodo | 2012–2025, anual |
| Unidad | No declarada por la fuente; vea el título |
| Territorio más detallado | departamento |
| Filas | 560 |
| Tema | social / pobreza y desigualdad / necesidades básicas insatisfechas y desarrollo humano |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `seccion` | string | Sección de la hoja a la que pertenece la fila. Filtre por una sección en cada consulta. |
| `anio` | integer | Año (gestión). |
| `departamento` | string | Departamento de Bolivia. |
| `valor` | number | Valor publicado. Nulo si la fuente no da un número. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |

- Cada fila es un valor del cuadro, identificado por: `seccion`, `anio`, `departamento`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Para sumar, filtre `es_agregado = false`.
- Las filas con `departamento` nulo son del ámbito nacional (total o promedio publicado por la fuente); no las sume con las de los departamentos.

### Notas al pie

Valen para todo el cuadro o para sus columnas.

- Información actualizada con los nuevos factores de expansión de la Encuesta de Hogares, Revisión 2025.

### Definiciones y notas generales

- Nota: El IDH es un indicador que se encuentra representado entre 0 y 1.
- El IDH está compuesto por: Índice de Esperanza de Vida; Índice de Educación; Índice de Ingresos.
- La metodología de cálculo del IDH a nivel nacional sigue las sugerencias metodológicas del Programa de las Naciones Unidas para el Desarrollo (PNUD).
- Nota: El Índice de Esperanza de Vida es un indicador que se encuentra representado entre 0 y 1.
- El Índice de Esperanza de Vida contempla al indicador de esperanza de vida al nacer.
- Nota: El Índice de Educación es un indicador que se encuentra representado entre 0 y 1.
- El Índice de Educación contempla a los indicadores: Años promedio de escolaridad y Años esperados de escolaridad.
- Nota: El Índice de Ingresos es un indicador que se encuentra representado entre 0 y 1.
- El Índice de Ingresos contempla al indicador: Ingreso del hogar per cápita.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «ÍNDICE DE DESARROLLO HUMANO SEGÚN DEPARTAMENTO»:

```sql
select anio, valor
from 'datos/social/pobreza_y_desigualdad/indicadores_desarrollo_humano_componente_departamento/datos.parquet'
where seccion = 'ÍNDICE DE DESARROLLO HUMANO SEGÚN DEPARTAMENTO'
  and departamento is null
  and es_agregado = true
order by anio;
```

Comparar por `departamento` en 2025:

```sql
select departamento, valor
from 'datos/social/pobreza_y_desigualdad/indicadores_desarrollo_humano_componente_departamento/datos.parquet'
where seccion = 'ÍNDICE DE DESARROLLO HUMANO SEGÚN DEPARTAMENTO'
  and departamento is not null
  and anio = 2025
order by valor desc;
```

## Categorías

### `seccion`

- ÍNDICE DE DESARROLLO HUMANO SEGÚN DEPARTAMENTO
- ÍNDICE DE ESPERANZA DE VIDA SEGÚN DEPARTAMENTO
- ÍNDICE DE EDUCACIÓN SEGÚN DEPARTAMENTO
- ÍNDICE DE INGRESOS SEGÚN DEPARTAMENTO

## De dónde viene

Cuadro `c03060502` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03060502.htm). Actualizado en la fuente el 2026-10-01; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Elaborado con datos del Instituto Nacional de Estadística (INE), Encuesta de Hogares.

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
