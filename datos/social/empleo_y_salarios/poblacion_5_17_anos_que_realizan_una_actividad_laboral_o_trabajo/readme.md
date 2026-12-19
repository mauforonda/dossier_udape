# Población de 5 a 17 años que realizan una actividad laboral o trabajo peligroso, prohibido e insalubre, por año según área y sexo

## Qué es

Datos anuales de 2016 a 2019, por área urbana o rural y sexo. Las categorías del cuadro están en `medida`.

|  |  |
| --- | --- |
| Periodo | 2016–2019, anual (sin datos: 2017, 2018) |
| Unidad | No declarada por la fuente; vea el título |
| Territorio más detallado | nacional |
| Filas | 72 |
| Tema | social / empleo y salarios / encuesta de niñas, niños y adolescentes |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `area_geografica` | string | Área geográfica: Urbana o Rural. |
| `sexo` | string | Sexo: Hombres o Mujeres. |
| `medida` | string | Encabezado de columna del cuadro: qué mide el valor. Los niveles se separan con ' > '. |
| `valor` | number | Valor publicado. Nulo si la fuente no da un número. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |

- Cada fila es un valor del cuadro, identificado por: `anio`, `area_geografica`, `sexo`, `medida`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Para sumar, filtre `es_agregado = false`.
- Una fila con `area_geografica` nulo no distingue esa dimensión: es el total o el promedio de sus categorías.
- Una fila con `sexo` nulo no distingue esa dimensión: es el total o el promedio de sus categorías.

### Notas al pie

Valen para todo el cuadro o para sus columnas.

- Las categorías de actividad laboral o trabajo están descritas en la Ley N° 548, de 17 de julio de 2014, Código Niña, Niño y Adolescente (CNNA), la Sentencia Constitucional Plurinacional N° 025/2017, de 21 de julio de 2017 y la Ley N° 1139, de 19 de diciembre de 2018.
- La condición corresponde a la actividad laboral o trabajo peligroso, prohibido insalubre que afecta su desarrollo y pone en riesgo su permanencia en el sistema educativo, que está en el marco de lo establecido en la Ley N° 548, de 17 de julio de 2014, Código Niña, Niño y Adolescente (CNNA) y la Sentencia Constitucional Plurinacional N° 025/2017, de 21 de julio de 2017. Este indicador agrupa los siguientes componentes:

### Definiciones y notas generales

- A: Actividad laboral o trabajo peligroso por naturaleza o por condición
- B: Actividad laboral o trabajo por debajo de la edad
- C: Actividad laboral o trabajo con jornada mayor a 40 horas semanales
- D: Actividad laboral o trabajo en horarios nocturnos
- E: Actividad laboral o trabajo que pone en riesgo su educación

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Miles de personas»:

```sql
select anio, valor
from 'datos/social/empleo_y_salarios/poblacion_5_17_anos_que_realizan_una_actividad_laboral_o_trabajo/datos.parquet'
where area_geografica is null
  and sexo is null
  and medida = 'Actividad laboral o trabajo (1) [B] > Miles de personas'
  and es_agregado = true
order by anio;
```

Comparar por `medida` en 2019:

```sql
select medida, valor
from 'datos/social/empleo_y_salarios/poblacion_5_17_anos_que_realizan_una_actividad_laboral_o_trabajo/datos.parquet'
where area_geografica is null
  and sexo is null
  and es_agregado = true
  and medida is not null
  and anio = 2019
order by valor desc;
```

## Categorías

### `medida`

- Población Total [A] > Miles de personas
- Actividad laboral o trabajo (1) [B] > Miles de personas
- Actividad laboral o trabajo Peligroso, prohibido e insalubre (2) [C] > Miles de personas
- Porcentaje [C]/[A]

## De dónde viene

Cuadro `c03020501` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03020501.htm). Actualizado en la fuente el 2025-02-10; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Elaborado con datos del Instituto Nacional de Estadística (INE), Encuesta de Niñas, Niños y Adolescentes que realizan alguna actividad laboral (ENNA).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
