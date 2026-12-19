# Indicadores demográficos, según departamento

## Qué es

Datos anuales de 2001 a 2024, por departamento. Las categorías del cuadro están en `medida`.

|  |  |
| --- | --- |
| Periodo | 2001–2024, anual (sin datos: 2002, 2003, 2004, 2005, 2006, 2007, 2008, 2009, 2010, 2011, 2013, 2014, 2015, 2016, 2017…) |
| Unidad | No declarada por la fuente; vea el título |
| Territorio más detallado | departamento |
| Filas | 150 |
| Tema | social / demografía / censos y proyecciones de población |
| Detalle que declara la fuente | (Censos 1992 - 2024) |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `departamento` | string | Departamento de Bolivia. |
| `medida` | string | Encabezado de columna del cuadro: qué mide el valor. Los niveles se separan con ' > '. |
| `valor` | number | Valor publicado. Nulo si la fuente no da un número. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |

- Cada fila es un valor del cuadro, identificado por: `anio`, `departamento`, `medida`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Para sumar, filtre `es_agregado = false`.
- Las filas con `departamento` nulo son del ámbito nacional (total o promedio publicado por la fuente); no las sume con las de los departamentos.

### Definiciones y notas generales

- Definiciones:
- Porcentaje de mujeres en edad fertil. Expresa la relación entre la población femenina de 15 a 49 años respecto a la población femenina total.
- Edad mediana. Es una medida de tendencia central y se interpreta como el valor que divide a la población en dos partes iguales.
- Índice de envejecimiento. Expresa la relación entre la cantidad de personas adultas mayores y la cantidad de niños y jóvenes. (Relación viejos/ jóvenes = (población de 65 y más / población de 0-14) * 100)
- Relación de dependencia. Es la razón de personas en edades en las que “dependen” (generalmente personas menores de 15 y mayores de 64 años de edad) de personas en edades “económicamente productivas” (entre 15 y 64 años de edad) en una población.
- Índice de masculinidad. Es la relación entre el número de hombres y el de mujeres en una población dada, expresada normalmente como el número de hombres por cada 100 mujeres.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Edad mediana (En años)»:

```sql
select anio, valor
from 'datos/social/demografia/indicadores_demograficos_departamento/datos.parquet'
where departamento is null
  and medida = 'Edad mediana (En años)'
  and es_agregado = true
order by anio;
```

Comparar por `departamento` en 2024:

```sql
select departamento, valor
from 'datos/social/demografia/indicadores_demograficos_departamento/datos.parquet'
where medida = 'Edad mediana (En años)'
  and departamento is not null
  and anio = 2024
order by valor desc;
```

## Categorías

### `medida`

- Porcentaje de mujeres en edad fertil
- Edad mediana (En años)
- Índice de envejecimiento (Por 100)
- Relación de dependencia (Por 100)
- Índice de masculinidad (Por 100)

## De dónde viene

Cuadro `c03010109` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03010109.htm). Actualizado en la fuente el 2025-09-19; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Elaborado en base a los Censos de Población y Vivienda del Instituto Nacional de Estadística (INE).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
