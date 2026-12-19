# Tasa de promoción del subsistema de educación regular, según municipio o autonomía indígena originario campesina

## Qué es

Datos anuales de 2000 a 2025, en porcentaje, por departamento, provincia y municipio.

|  |  |
| --- | --- |
| Periodo | 2000–2025, anual (sin datos: 2020) |
| Unidad | En porcentaje |
| Territorio más detallado | municipio |
| Filas | 8825 |
| Tema | social / educación / educación regular |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `departamento` | string | Departamento de Bolivia. |
| `provincia` | string | Provincia, con el nombre que usa la fuente. |
| `municipio` | string | Municipio o autonomía indígena, con el nombre que usa la fuente. |
| `valor` | number | Valor publicado (en porcentaje). Nulo si la fuente no da un número. |
| `dato_faltante` | string | Por qué no hay número (según el símbolo de la fuente). Nulo cuando hay valor. |
| `preliminar` | boolean | Verdadero si la fuente marca el dato como preliminar y puede revisarlo. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |
| `notas` | string | Identificadores de las notas al pie que se aplican a la fila, separados por comas. |

- Cada fila es un valor del cuadro, identificado por: `anio`, `departamento`, `provincia`, `municipio`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- La unidad es relativa (porcentaje, índice, tasa, precio o promedio): no sume los valores entre filas.
- Las filas con `departamento` nulo son del ámbito nacional (total o promedio publicado por la fuente); no las sume con las de los departamentos.

### Notas al pie

La columna `notas` indica las filas que llevan cada nota marcada; las demás valen para todo el cuadro.

- (1) Territorio Indígena Originario Campesino - TIOC.
- (2) A partir de la gestión 2011, se adopta la estructura definida en la Ley N° 070 de la Educación "Avelino Siñani-Elizardo Pérez", de 20 de diciembre de 2010, es decir: Inicial 2 años, Primaria 6 años y Secundaria 6 años. Para fines comparativos, los datos para el periodo 2000 - 2010 fueron ajustados según la nueva estructura del Subsistema de Educación Regular.

### Definiciones y notas generales

- Nota: debido a la clausura del año escolar la gestión 2020, no se cuenta con información de este indicador.
- Tasa de promoción: Número de alumnos matriculados que fueron promovidos al grado inmediato superior / Número de alumnos matriculados.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie del total nacional:

```sql
select anio, valor, preliminar
from 'datos/social/educacion/tasa_promocion_subsistema_educacion_regular_municipio_o_autonomia/datos.parquet'
where departamento is null
  and provincia is null
  and municipio is null
  and es_agregado = true
order by anio;
```

Comparar por `departamento` en 2025:

```sql
select departamento, valor
from 'datos/social/educacion/tasa_promocion_subsistema_educacion_regular_municipio_o_autonomia/datos.parquet'
where provincia is null
  and municipio is null
  and departamento is not null
  and anio = 2025
order by valor desc;
```

## De dónde viene

Cuadro `c03030209` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03030209.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Ministerio de Educación (ME).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
