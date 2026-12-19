# Número de establecimientos educativos por municipio o territorio indígena originario campesino

## Qué es

Datos anuales de 2000 a 2025, en número (según el título), por departamento, provincia y municipio.

|  |  |
| --- | --- |
| Periodo | 2000–2025, anual |
| Unidad | Número (según el título) |
| Territorio más detallado | municipio |
| Filas | 8944 |
| Tema | social / educación / educación regular |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `departamento` | string | Departamento de Bolivia. |
| `provincia` | string | Provincia, con el nombre que usa la fuente. |
| `municipio` | string | Municipio o autonomía indígena, con el nombre que usa la fuente. |
| `valor` | integer | Valor publicado (número (según el título)). Nulo si la fuente no da un número. |
| `dato_faltante` | string | Por qué no hay número (según el símbolo de la fuente). Nulo cuando hay valor. |
| `preliminar` | boolean | Verdadero si la fuente marca el dato como preliminar y puede revisarlo. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |
| `notas` | string | Identificadores de las notas al pie que se aplican a la fila, separados por comas. |

- Cada fila es un valor del cuadro, identificado por: `anio`, `departamento`, `provincia`, `municipio`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Para sumar, filtre `es_agregado = false`.
- Las filas con `departamento` nulo son del ámbito nacional (total o promedio publicado por la fuente); no las sume con las de los departamentos.
- No hay filas de total departamental: se obtienen sumando los municipios.

### Advertencias

- Algunos totales nacionales no coinciden con la suma de los departamentos; esos se conservan como filas con `departamento` nulo.

### Notas al pie

La columna `notas` indica las filas que llevan cada nota marcada; las demás valen para todo el cuadro.

- (1) Territorio Indígena Originario Campesino - TIOC.
- (2) El año 2012 se realizó un operativo de depuración de unidades educativas, razón por la cual el número de unidades educativas y locales educativos cae en relación a la gestión 2011.

### Definiciones y notas generales

- Nota: Establecimiento educativo o edificio escolar es la infraestructura o espacio físico (aulas, ambientes, patios, baños y otros) que alberga una o más unidades educativas con su respectiva población escolar, personal docente y administrativo.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie del total nacional:

```sql
select anio, valor, preliminar
from 'datos/social/educacion/numero_establecimientos_educativos_municipio_o_territorio_indigena/datos.parquet'
where departamento is null
  and provincia is null
  and municipio is null
  and es_agregado = true
order by anio;
```

Total por departamento en 2025 (suma de municipios):

```sql
select departamento, sum(valor) as valor
from 'datos/social/educacion/numero_establecimientos_educativos_municipio_o_territorio_indigena/datos.parquet'
where municipio is not null
  and anio = 2025
group by departamento
order by valor desc;
```

## De dónde viene

Cuadro `c03030253` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03030253.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Ministerio de Educación (ME).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
