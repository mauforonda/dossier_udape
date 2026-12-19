# Porcentaje de necesidades básicas insatisfechas por censo, según departamento, área y municipio principal

## Qué es

Datos anuales de 1976 a 2024, por departamento, municipio y área urbana o rural.

|  |  |
| --- | --- |
| Periodo | 1976–2024, anual (sin datos: 1977, 1978, 1979, 1980, 1981, 1982, 1983, 1984, 1985, 1986, 1987, 1988, 1989, 1990, 1991…) |
| Unidad | No declarada por la fuente; vea el título |
| Territorio más detallado | municipio |
| Filas | 200 |
| Tema | social / pobreza y desigualdad / necesidades básicas insatisfechas y desarrollo humano |
| Detalle que declara la fuente | (Censos 1976 - 2024) |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `departamento` | string | Departamento de Bolivia. |
| `municipio` | string | Municipio o autonomía indígena, con el nombre que usa la fuente. |
| `area_geografica` | string | Área geográfica: Urbana o Rural. |
| `valor` | number | Valor publicado. Nulo si la fuente no da un número. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |

- Cada fila es un valor del cuadro, identificado por: `anio`, `departamento`, `municipio`, `area_geografica`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Para sumar, filtre `es_agregado = false`.
- Las filas con `departamento` nulo son del ámbito nacional (total o promedio publicado por la fuente); no las sume con las de los departamentos.
- `area_geografica` nulo: la fila no se desglosa por esa dimensión; es total solo si `es_agregado = true`.

### Advertencias

- Bajo cada departamento hay dos desgloses del mismo total: por área (`area_geografica`) y por ciudad (`municipio`). No los sume juntos.

### Definiciones y notas generales

- Fechas Censos de Población y Vivienda:
- - 1976: 29 de septiembre de 1976
- - 1992: 5 de junio de 1992
- - 2001: 5 de septiembre de 2001
- - 2012: 21 de noviembre de 2012
- - 2024: 23 de marzo de 2024

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie del total nacional:

```sql
select anio, valor
from 'datos/social/pobreza_y_desigualdad/porcentaje_necesidades_basicas_insatisfechas_censo_departamento_area/datos.parquet'
where departamento is null
  and municipio is null
  and area_geografica is null
  and es_agregado = true
order by anio;
```

Comparar por `departamento` en 2024:

```sql
select departamento, valor
from 'datos/social/pobreza_y_desigualdad/porcentaje_necesidades_basicas_insatisfechas_censo_departamento_area/datos.parquet'
where area_geografica is null
  and municipio is null
  and departamento is not null
  and anio = 2024
order by valor desc;
```

## De dónde viene

Cuadro `c03060501` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03060501.htm). Actualizado en la fuente el 2025-09-19; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Instituto Nacional de Estadística (INE) - Unidad de Análisis de Políticas Sociales y Económicas (UDAPE).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
