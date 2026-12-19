# Población por área, según departamento y municipio o territorio indígena originario campesino

## Qué es

Datos anuales de 2001 a 2024, por departamento, provincia, municipio y área urbana o rural.

|  |  |
| --- | --- |
| Periodo | 2001–2024, anual (sin datos: 2002, 2003, 2004, 2005, 2006, 2007, 2008, 2009, 2010, 2011, 2013, 2014, 2015, 2016, 2017…) |
| Unidad | No declarada por la fuente; vea el título |
| Territorio más detallado | municipio |
| Filas | 3096 |
| Tema | social / demografía / censos y proyecciones de población |
| Detalle que declara la fuente | (Censos 2001 y 2024) |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `periodo` | string | Periodo tal como lo escribe la fuente cuando no es un año, mes o trimestre simple. |
| `departamento` | string | Departamento de Bolivia. |
| `provincia` | string | Provincia, con el nombre que usa la fuente. |
| `municipio` | string | Municipio o autonomía indígena, con el nombre que usa la fuente. |
| `area_geografica` | string | Área geográfica: Urbana o Rural. |
| `valor` | integer | Valor publicado. Nulo si la fuente no da un número. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |

- Cada fila es un valor del cuadro, identificado por: `anio`, `periodo`, `departamento`, `provincia`, `municipio`, `area_geografica`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Para sumar, filtre `es_agregado = false`.
- Las filas con `departamento` nulo son del ámbito nacional (total o promedio publicado por la fuente); no las sume con las de los departamentos.
- No hay filas de total departamental: se obtienen sumando los municipios.
- Una fila con `area_geografica` nulo no distingue esa dimensión: es el total o el promedio de sus categorías.

### Advertencias

- Algunos totales nacionales no coinciden con la suma de los departamentos; esos se conservan como filas con `departamento` nulo.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie del total nacional:

```sql
select anio, periodo, valor
from 'datos/social/demografia/poblacion_area_departamento_municipio_o_territorio_indigena_originario/datos.parquet'
where departamento is null
  and provincia is null
  and municipio is null
  and area_geografica is null
  and es_agregado = true
order by anio, periodo;
```

Total por departamento en 2024, periodo Censo 2024 (suma de municipios):

```sql
select departamento, sum(valor) as valor
from 'datos/social/demografia/poblacion_area_departamento_municipio_o_territorio_indigena_originario/datos.parquet'
where area_geografica is null
  and municipio is not null
  and anio = 2024
  and periodo = 'Censo 2024'
group by departamento
order by valor desc;
```

## Categorías

### `periodo`

- Censo 2001
- Censo 2012
- Censo 2024

## De dónde viene

Cuadro `c03010104` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03010104.htm). Actualizado en la fuente el 2025-09-19; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Instituto Nacional de Estadística (INE).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
