# Población de 15 años o más por pertenencia o autoidentificación a alguna nación o pueblo indígena originario campesino o afroboliviano según municipio o autonomía indígena originario campesina

## Qué es

Datos anuales de 2001 a 2024, en personas; porcentaje, por departamento, provincia y municipio. Las categorías del cuadro están en `medida`.

|  |  |
| --- | --- |
| Periodo | 2001–2024, anual (sin datos: 2002, 2003, 2004, 2005, 2006, 2007, 2008, 2009, 2010, 2011, 2013, 2014, 2015, 2016, 2017…) |
| Unidad | En personas; Porcentaje |
| Territorio más detallado | municipio |
| Filas | 6001 |
| Tema | social / demografía / censos y proyecciones de población |
| Detalle que declara la fuente | (En personas y porcentaje) (Censos 2001 - 2024) |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `departamento` | string | Departamento de Bolivia. |
| `provincia` | string | Provincia, con el nombre que usa la fuente. |
| `municipio` | string | Municipio o autonomía indígena, con el nombre que usa la fuente. |
| `medida` | string | Encabezado de columna del cuadro: qué mide el valor. Los niveles se separan con ' > '. |
| `unidad` | string | Unidad del valor de la fila. |
| `valor` | number | Valor publicado. Nulo si la fuente no da un número. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |
| `notas` | string | Identificadores de las notas al pie que se aplican a la fila, separados por comas. |

- Cada fila es un valor del cuadro, identificado por: `anio`, `departamento`, `provincia`, `municipio`, `medida`, `unidad`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Para sumar, filtre `es_agregado = false`.
- El cuadro mezcla unidades: filtre por `unidad` antes de comparar o sumar.
- Las filas con `departamento` nulo son del ámbito nacional (total o promedio publicado por la fuente); no las sume con las de los departamentos.

### Notas al pie

La columna `notas` indica las filas que llevan cada nota marcada; las demás valen para todo el cuadro.

- (1) Corresponde a la población que nació en el exterior.

### Definiciones y notas generales

- AIOC : Autonomía Indígena Originario Campesina.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Población de 15 años o más que pertenece a alguna nación o…»:

```sql
select anio, valor
from 'datos/social/demografia/poblacion_15_anos_o_mas_pertenencia_o_autoidentificacion_alguna_nacion/datos.parquet'
where departamento is null
  and provincia is null
  and municipio is null
  and medida = 'Población de 15 años o más que pertenece a alguna nación o pueblo indígena originario campesino o afroboliviano'
  and unidad = 'En personas'
  and es_agregado = true
order by anio;
```

Comparar por `departamento` en 2012:

```sql
select departamento, valor
from 'datos/social/demografia/poblacion_15_anos_o_mas_pertenencia_o_autoidentificacion_alguna_nacion/datos.parquet'
where medida = 'Población de 15 años o más que pertenece a alguna nación o pueblo indígena originario campesino o afroboliviano'
  and unidad = 'En personas'
  and provincia is null
  and municipio is null
  and departamento is not null
  and anio = 2012
order by valor desc;
```

## Categorías

### `medida`

- Población de 15 años o más que se considera pertenenciente a alguna nación o pueblo indígena originario campesino o afroboliviano > Sí pertenece
- Población de 15 años o más que se considera pertenenciente a alguna nación o pueblo indígena originario campesino o afroboliviano > No pertenece
- Población de 15 años o más que se considera pertenenciente a alguna nación o pueblo indígena originario campesino o afroboliviano > Extranjero
- Población de 15 años o más que se considera pertenenciente a alguna nación o pueblo indígena originario campesino o afroboliviano
- Población de 15 años o más que se considera pertenenciente a alguna nación o pueblo indígena originario campesino o afroboliviano > % Pertenencia (A/B)
- Población de 15 años o más que pertenece a alguna nación o pueblo indígena originario campesino o afroboliviano > Sí pertenece
- Población de 15 años o más que pertenece a alguna nación o pueblo indígena originario campesino o afroboliviano > No pertenece
- Población de 15 años o más que pertenece a alguna nación o pueblo indígena originario campesino o afroboliviano > Extranjero
- Población de 15 años o más que pertenece a alguna nación o pueblo indígena originario campesino o afroboliviano > Sin especificar
- Población de 15 años o más que pertenece a alguna nación o pueblo indígena originario campesino o afroboliviano
- Población de 15 años o más que pertenece a alguna nación o pueblo indígena originario campesino o afroboliviano > % Pertenencia (A/B)
- Población de 15 años o más que se autoidentifica a alguna nación o pueblo indígena originario campesino o afroboliviano > Sí pertenece
- Población de 15 años o más que se autoidentifica a alguna nación o pueblo indígena originario campesino o afroboliviano > No pertenece
- Población de 15 años o más que se autoidentifica a alguna nación o pueblo indígena originario campesino o afroboliviano > Extranjero
- Población de 15 años o más que se autoidentifica a alguna nación o pueblo indígena originario campesino o afroboliviano > Sin especificar
- Población de 15 años o más que se autoidentifica a alguna nación o pueblo indígena originario campesino o afroboliviano
- Población de 15 años o más que se autoidentifica a alguna nación o pueblo indígena originario campesino o afroboliviano > % Pertenencia (A/B)

### `unidad`

- En personas
- porcentaje

## De dónde viene

Cuadro `c03010106` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03010106.htm). Actualizado en la fuente el 2025-09-19; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Instituto Nacional de Estadística (INE).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
