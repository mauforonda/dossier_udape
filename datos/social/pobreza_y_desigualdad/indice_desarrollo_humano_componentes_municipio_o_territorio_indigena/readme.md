# Índice de desarrollo humano y sus componentes, según municipio o territorio indígena originario campesino

## Qué es

Datos anuales de 2001 a 2024, por departamento, provincia y municipio. Las categorías del cuadro están en `medida`.

|  |  |
| --- | --- |
| Periodo | 2001–2024, anual (sin datos: 2002, 2003, 2004, 2005, 2006, 2007, 2008, 2009, 2010, 2011, 2013, 2014, 2015, 2016, 2017…) |
| Unidad | No declarada por la fuente; vea el título |
| Territorio más detallado | municipio |
| Filas | 4236 |
| Tema | social / pobreza y desigualdad / necesidades básicas insatisfechas y desarrollo humano |
| Detalle que declara la fuente | (Entre 0 y 1) (2001, 2012 y 2024) |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `departamento` | string | Departamento de Bolivia. |
| `provincia` | string | Provincia, con el nombre que usa la fuente. |
| `municipio` | string | Municipio o autonomía indígena, con el nombre que usa la fuente. |
| `medida` | string | Encabezado de columna del cuadro: qué mide el valor. Los niveles se separan con ' > '. |
| `valor` | number | Valor publicado. Nulo si la fuente no da un número. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |
| `notas` | string | Identificadores de las notas al pie que se aplican a la fila, separados por comas. |

- Cada fila es un valor del cuadro, identificado por: `anio`, `departamento`, `provincia`, `municipio`, `medida`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Para sumar, filtre `es_agregado = false`.
- Las filas con `departamento` nulo son del ámbito nacional (total o promedio publicado por la fuente); no las sume con las de los departamentos.

### Notas al pie

La columna `notas` indica las filas que llevan cada nota marcada; las demás valen para todo el cuadro.

- (a) Los datos a nivel Nacional y por departamento provienen de la Encuesta de Hogares que ejecuta el INE cada año. Nota: Los datos a nivel municipal provienen de cada uno de los Censos de Población y Vivienda.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Índice de Desarrollo Humano (IDH)»:

```sql
select anio, valor
from 'datos/social/pobreza_y_desigualdad/indice_desarrollo_humano_componentes_municipio_o_territorio_indigena/datos.parquet'
where departamento is null
  and provincia is null
  and municipio is null
  and medida = 'Índice de Desarrollo Humano (IDH)'
  and es_agregado = true
order by anio;
```

Comparar por `departamento` en 2024:

```sql
select departamento, valor
from 'datos/social/pobreza_y_desigualdad/indice_desarrollo_humano_componentes_municipio_o_territorio_indigena/datos.parquet'
where medida = 'Índice de Desarrollo Humano (IDH)'
  and provincia is null
  and municipio is null
  and departamento is not null
  and anio = 2024
order by valor desc;
```

## Categorías

### `medida`

- Índice de Esperanza de vida
- Índice de Educación
- Índice de Ingreso
- Índice de Desarrollo Humano (IDH)

## De dónde viene

Cuadro `c03060504` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03060504.htm). Actualizado en la fuente el 2026-10-02; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Unidad de Análisis de Políticas Sociales y Económicas (UDAPE), Instituto Nacional de Estadística (INE) y Programa de las Naciones Unidas para el Desarrollo (PNUD).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
