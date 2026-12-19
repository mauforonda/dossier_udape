# Índicadores de desarrollo humano relativo al género, según departamento

## Qué es

Datos anuales de 2012 a 2025, por departamento.

|  |  |
| --- | --- |
| Periodo | 2012–2025, anual |
| Unidad | No declarada por la fuente; vea el título |
| Territorio más detallado | departamento |
| Filas | 420 |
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

- Nota: El IDG es un indicador que se encuentra representado entre 0 y 1.
- El IDG está compuesto: Índice de Desarrollo Humano femenino y el Índice de Desarrollo Humano masculino.
- La metodología de cálculo del IDG a nivel nacional sigue las sugerencias metodológicas del Programa de las Naciones Unidas para el Desarrollo (PNUD).
- Nota: El Índice de Desarrollo Humano femenino es un indicador que se encuentra representado entre 0 y 1.
- El IDH femenino está compuesto por: Índice de Esperanza de Vida femenino; Índice de Educación femenino; Índice de Ingresos femenino.
- Nota: El Índice de Desarrollo Humano masculino es un indicador que se encuentra representado entre 0 y 1.
- El IDH masculino está compuesto por: Índice de Esperanza de Vida masculino; Índice de Educación masculino; Índice de Ingresos masculino.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «ÍNDICE DE DESARROLLO DE GÉNERO SEGÚN DEPARTAMENTO»:

```sql
select anio, valor
from 'datos/social/pobreza_y_desigualdad/indicadores_desarrollo_humano_relativo_genero_departamento/datos.parquet'
where seccion = 'ÍNDICE DE DESARROLLO DE GÉNERO SEGÚN DEPARTAMENTO'
  and departamento is null
  and es_agregado = true
order by anio;
```

Comparar por `departamento` en 2025:

```sql
select departamento, valor
from 'datos/social/pobreza_y_desigualdad/indicadores_desarrollo_humano_relativo_genero_departamento/datos.parquet'
where seccion = 'ÍNDICE DE DESARROLLO DE GÉNERO SEGÚN DEPARTAMENTO'
  and departamento is not null
  and anio = 2025
order by valor desc;
```

## Categorías

### `seccion`

- ÍNDICE DE DESARROLLO DE GÉNERO SEGÚN DEPARTAMENTO
- ÍNDICE DE DESARROLLO HUMANO FEMENINO SEGÚN DEPARTAMENTO
- ÍNDICE DE DESARROLLO HUMANO MASCULINO SEGÚN DEPARTAMENTO

## De dónde viene

Cuadro `c03060503` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03060503.htm). Actualizado en la fuente el 2026-10-01; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Elaborado con datos del Instituto Nacional de Estadística (INE), Encuesta de Hogares.

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
