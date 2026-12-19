# Demanda laboral registrada en el ministerio de trabajo, empleo y previsión social, según sexo y departamento por trimestre

## Qué es

Datos trimestrales de 2008 a 2025, por departamento y sexo.

|  |  |
| --- | --- |
| Periodo | 2008–2025, trimestral |
| Unidad | No declarada por la fuente; vea el título |
| Territorio más detallado | departamento |
| Filas | 3216 |
| Tema | social / empleo y salarios / trabajo empleo y previsión social |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `trimestre` | integer | Trimestre (1 a 4). Nulo: la fila no es de un trimestre en particular. |
| `departamento` | string | Departamento de Bolivia. |
| `sexo` | string | Sexo: Hombres o Mujeres. |
| `valor` | integer | Valor publicado. Nulo si la fuente no da un número. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |

- Cada fila es un valor del cuadro, identificado por: `anio`, `trimestre`, `departamento`, `sexo`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Para sumar, filtre `es_agregado = false`.
- Las filas con `departamento` nulo son del ámbito nacional (total o promedio publicado por la fuente); no las sume con las de los departamentos.
- Una fila con `sexo` nulo no distingue esa dimensión: es el total o el promedio de sus categorías.
- Una fila con `trimestre` nulo es el valor del año (total, promedio o cierre, según el cuadro).

### Advertencias

- Algunos totales nacionales no coinciden con la suma de los departamentos; esos se conservan como filas con `departamento` nulo.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Beni»:

```sql
select anio, trimestre, valor
from 'datos/social/empleo_y_salarios/demanda_laboral_registrada_ministerio_trabajo_empleo_prevision_social__2008_2025/datos.parquet'
where departamento = 'Beni'
  and sexo is null
  and es_agregado = true
  and trimestre is not null
order by anio, trimestre;
```

Comparar por `departamento` en 2025, trimestre 4:

```sql
select departamento, valor
from 'datos/social/empleo_y_salarios/demanda_laboral_registrada_ministerio_trabajo_empleo_prevision_social__2008_2025/datos.parquet'
where sexo is null
  and departamento is not null
  and anio = 2025
  and trimestre = 4
order by valor desc;
```

## De dónde viene

Cuadro `c03020405` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03020405.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Ministerio de Trabajo, Empleo y Previsión Social (MTEPS). Observatorio de Trabajo y Empleo de Bolivia.
- Fuente: Ministerio de Trabajo, Empleo y Previsión Social (MTEPS).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
