# Población de 5 a 17 años que trabaja o tiene actividad laboral, por año y área según sexo

## Qué es

Datos anuales de 2016 a 2019, en miles de personas, por área urbana o rural y sexo. Las categorías del cuadro están en `concepto`.

|  |  |
| --- | --- |
| Periodo | 2016–2019, anual (sin datos: 2017, 2018) |
| Unidad | En miles de personas |
| Territorio más detallado | nacional |
| Filas | 144 |
| Tema | social / empleo y salarios / encuesta de niñas, niños y adolescentes |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `area_geografica` | string | Área geográfica: Urbana o Rural. |
| `sexo` | string | Sexo: Hombres o Mujeres. |
| `concepto` | string | Categoría o concepto de la fila. |
| `valor` | integer | Valor publicado (en miles de personas). Nulo si la fuente no da un número. |
| `dato_faltante` | string | Por qué no hay número (según el símbolo de la fuente). Nulo cuando hay valor. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |
| `notas` | string | Identificadores de las notas al pie que se aplican a la fila, separados por comas. |

- Cada fila es un valor del cuadro, identificado por: `anio`, `area_geografica`, `sexo`, `concepto`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Para sumar, filtre `es_agregado = false`.
- `area_geografica` nulo: la fila no se desglosa por esa dimensión; es total solo si `es_agregado = true`.
- Una fila con `sexo` nulo no distingue esa dimensión: es el total o el promedio de sus categorías.

### Notas al pie

La columna `notas` indica las filas que llevan cada nota marcada; las demás valen para todo el cuadro.

- Las categorías de actividad laboral o trabajo están descritas en la Ley N° 548, de 17 de julio de 2014, Código Niña, Niño y Adolescente (CNNA), la Sentencia Constitucional Plurinacional N° 025/2017, de 21 de julio de 2017 y la Ley N° 1139, de 19 de diciembre de 2018.
- (2) Incluye las actividades económicas: Explotación de Minas y Canteras; Suministro de agua, evac. de aguas res.; Transporte y Almacenamiento; Información y Comunicaciones; Servicios Profesionales y Técnicos; Actividades de Servicios Administrativos; Servicios de Educación; Servicios de Salud y Asistencia Social; Actividades Artísticas, entretenimiento; Otras Actividades de servicios; Actividades de Hogares Privados;

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Actividades de alojamiento y servicio de comidas»:

```sql
select anio, valor
from 'datos/social/empleo_y_salarios/poblacion_5_17_anos_que_trabaja_o_tiene_actividad_laboral_ano_area/datos.parquet'
where area_geografica is null
  and sexo is null
  and concepto = 'Actividades de alojamiento y servicio de comidas'
  and es_agregado = true
order by anio;
```

Listar valores de `concepto`:

```sql
select distinct concepto
from 'datos/social/empleo_y_salarios/poblacion_5_17_anos_que_trabaja_o_tiene_actividad_laboral_ano_area/datos.parquet'
order by 1;
```

## Categorías

### `concepto`

- Total
- Agricultura, Ganadería, Caza, Pesca y Silvicultura
- Industria Manufacturera
- Construcción
- Venta por mayor y menor, reparación de automotores
- Actividades de alojamiento y servicio de comidas
- Otros servicios
- Sin especificar

## De dónde viene

Cuadro `c03020503` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03020503.htm). Actualizado en la fuente el 2024-10-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Elaborado con datos del Instituto Nacional de Estadística (INE), Encuesta de Niñas, Niños y Adolescentes que realizan alguna actividad laboral (ENNA).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
