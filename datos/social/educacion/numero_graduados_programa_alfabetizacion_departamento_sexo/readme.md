# Número de graduados del programa de alfabetización, según departamento y sexo

## Qué es

Datos anuales de 2006 a 2025, en número (según el título), por departamento y sexo.

|  |  |
| --- | --- |
| Periodo | 2006–2025, anual (sin datos: 2009, 2010) |
| Unidad | Número (según el título) |
| Territorio más detallado | departamento |
| Filas | 492 |
| Tema | social / educación / educación alternativa |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `departamento` | string | Departamento de Bolivia. |
| `sexo` | string | Sexo: Hombres o Mujeres. |
| `valor` | integer | Valor publicado (número (según el título)). Nulo si la fuente no da un número. |
| `dato_faltante` | string | Por qué no hay número (según el símbolo de la fuente). Nulo cuando hay valor. |
| `preliminar` | boolean | Verdadero si la fuente marca el dato como preliminar y puede revisarlo. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |
| `notas` | string | Identificadores de las notas al pie que se aplican a la fila, separados por comas. |

- Cada fila es un valor del cuadro, identificado por: `anio`, `departamento`, `sexo`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Para sumar, filtre `es_agregado = false`.
- Las filas con `departamento` nulo son del ámbito nacional (total o promedio publicado por la fuente); no las sume con las de los departamentos.
- `sexo` nulo: la fila no se desglosa por esa dimensión; es total solo si `es_agregado = true`.

### Notas al pie

La columna `notas` indica las filas que llevan cada nota marcada; las demás valen para todo el cuadro.

- (1) El programa de alfabetización concluye el año 2008, no obstante a partir del año 2011 a través del programa de Post-Alfabetización se desarrollan procesos de alfabetización. El Decreto Supremo N° 1318 de 9 de agosto de 2012 que modifica el Decreto Supremo N° 004 de 11 de febrero de 2009 establece procesos de alfabetización dirigidos a personas mayores de 15 años que son parte de la población analfabeta residual.

### Definiciones y notas generales

- n.d.: No disponible.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Beni»:

```sql
select anio, valor, preliminar
from 'datos/social/educacion/numero_graduados_programa_alfabetizacion_departamento_sexo/datos.parquet'
where departamento = 'Beni'
  and sexo is null
  and es_agregado = true
order by anio;
```

Comparar por `departamento` en 2025:

```sql
select departamento, valor
from 'datos/social/educacion/numero_graduados_programa_alfabetizacion_departamento_sexo/datos.parquet'
where sexo is null
  and departamento is not null
  and anio = 2025
order by valor desc;
```

## De dónde viene

Cuadro `c03030307` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03030307.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Ministerio de Educación (ME).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
