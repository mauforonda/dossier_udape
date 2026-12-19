# Población de 6 años o más por idioma que habla según municipio o autonomía indígena originario campesina

## Qué es

Datos anuales de 1992 a 2024, en personas, por departamento, provincia y municipio. Las categorías del cuadro están en `medida`.

|  |  |
| --- | --- |
| Periodo | 1992–2024, anual (sin datos: 1993, 1994, 1995, 1996, 1997, 1998, 1999, 2000, 2002, 2003, 2004, 2005, 2006, 2007, 2008…) |
| Unidad | En personas |
| Territorio más detallado | municipio |
| Filas | 9621 |
| Tema | social / demografía / censos y proyecciones de población |
| Detalle que declara la fuente | (En personas) (Censos 2001 - 2024) |

Todos los valores están bajo el encabezado «Población de 6 años o más por idioma que habla Censos 1992, 2001, 2012, 2024».

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `departamento` | string | Departamento de Bolivia. |
| `provincia` | string | Provincia, con el nombre que usa la fuente. |
| `municipio` | string | Municipio o autonomía indígena, con el nombre que usa la fuente. |
| `medida` | string | Encabezado de columna del cuadro: qué mide el valor. Los niveles se separan con ' > '. |
| `valor` | integer | Valor publicado (en personas). Nulo si la fuente no da un número. |
| `dato_faltante` | string | Por qué no hay número (según el símbolo de la fuente). Nulo cuando hay valor. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |
| `notas` | string | Identificadores de las notas al pie que se aplican a la fila, separados por comas. |

- Cada fila es un valor del cuadro, identificado por: `anio`, `departamento`, `provincia`, `municipio`, `medida`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Para sumar, filtre `es_agregado = false`.
- Las filas con `departamento` nulo son del ámbito nacional (total o promedio publicado por la fuente); no las sume con las de los departamentos.
- Algunos departamentos tienen fila de total (`municipio` nulo, `es_agregado = true`) porque la fuente no coincide con la suma de sus municipios; los demás se obtienen sumando.

### Advertencias

- Algunos totales nacionales no coinciden con la suma de los departamentos; esos se conservan como filas con `departamento` nulo.

### Notas al pie

La columna `notas` indica las filas que llevan cada nota marcada; las demás valen para todo el cuadro.

- (1) No incluye a la población que nació en el exterior del país.
- (2) El total no corresponde a la suma de las respuestas de los idiomas, puesto que una persona puede hablar más de 1 idioma.

### Definiciones y notas generales

- AIOC : Autonomía Indígena Originario Campesina.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Aymara»:

```sql
select anio, valor
from 'datos/social/demografia/poblacion_6_anos_o_mas_idioma_que_habla_municipio_o_autonomia_indigena/datos.parquet'
where departamento is null
  and provincia is null
  and municipio is null
  and medida = 'Aymara'
  and es_agregado = true
order by anio;
```

Comparar por `departamento` en 2024:

```sql
select departamento, valor
from 'datos/social/demografia/poblacion_6_anos_o_mas_idioma_que_habla_municipio_o_autonomia_indigena/datos.parquet'
where medida = 'Aymara'
  and provincia is null
  and municipio is null
  and departamento is not null
  and anio = 2024
order by valor desc;
```

## Categorías

### `medida`

- Quechua
- Aymara
- Guaraní
- Otro nativo
- Castellano
- Idioma Extranjero
- Total

## De dónde viene

Cuadro `c03010107` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03010107.htm). Actualizado en la fuente el 2025-09-19; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Instituto Nacional de Estadística (INE).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
