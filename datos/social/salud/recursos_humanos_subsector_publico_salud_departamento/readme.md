# Recursos humanos del subsector público de salud, según departamento

## Qué es

Datos anuales de 2011 a 2022, por departamento. Las categorías del cuadro están en `medida`.

|  |  |
| --- | --- |
| Periodo | 2011–2022, anual (sin datos: 2012, 2013, 2014, 2018) |
| Unidad | No declarada por la fuente; vea el título |
| Territorio más detallado | departamento |
| Filas | 872 |
| Tema | social / salud / infraestructura y recursos humanos |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `departamento` | string | Departamento de Bolivia. |
| `medida` | string | Encabezado de columna del cuadro: qué mide el valor. Los niveles se separan con ' > '. |
| `valor` | integer | Valor publicado. Nulo si la fuente no da un número. |
| `dato_faltante` | string | Por qué no hay número (según el símbolo de la fuente). Nulo cuando hay valor. |
| `preliminar` | boolean | Verdadero si la fuente marca el dato como preliminar y puede revisarlo. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |
| `notas` | string | Identificadores de las notas al pie que se aplican a la fila, separados por comas. |

- Cada fila es un valor del cuadro, identificado por: `anio`, `departamento`, `medida`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Para sumar, filtre `es_agregado = false`.
- Las filas con `departamento` nulo son del ámbito nacional (total o promedio publicado por la fuente); no las sume con las de los departamentos.

### Advertencias

- Algunos totales nacionales no coinciden con la suma de los departamentos; esos se conservan como filas con `departamento` nulo.

### Notas al pie

La columna `notas` indica las filas que llevan cada nota marcada; las demás valen para todo el cuadro.

- (1) ; En el año 2015 la información presentada a nivel nacional contempla 162 personas sin información que no fueron asignados a las categorías correspondientes, por lo que no se toma en cuenta este monto en los Totales.

### Definiciones y notas generales

- En los años 2011 y 2015 la información distinguía entre médico especialista y médico general, a partir del año 2016 no se realiza esta distinción.
- No se cuenta con información para el año 2018, toda vez que los establecimientos de salud del subsector público no reportaron información al nuevo sistema de Registro Único de Establecimientos de Salud.
- La gestión 2023 presenta un rezago mayor a 6 meses en la recolección y consolidación de la información.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Total» (Beni):

```sql
select anio, valor, preliminar
from 'datos/social/salud/recursos_humanos_subsector_publico_salud_departamento/datos.parquet'
where departamento = 'Beni'
  and medida = 'Total'
  and es_agregado = true
order by anio;
```

Comparar por `departamento` en 2022:

```sql
select departamento, valor
from 'datos/social/salud/recursos_humanos_subsector_publico_salud_departamento/datos.parquet'
where medida = 'Total'
  and departamento is not null
  and anio = 2022
order by valor desc;
```

## Categorías

### `medida`

- Auxiliar en Enfermería
- Lic. en Enfermería
- Medico
- Odontólogo
- Otro Auxiliar En Salud
- Otro Profesional en Salud
- Personal Administrativo
- Personal De Servicio
- Otro Auxiliar de Servicio
- Técnico en Salud
- Prestadores de Servicios de Medicina Tradicional
- Total

## De dónde viene

Cuadro `c03040103` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03040103.htm). Actualizado en la fuente el 2024-10-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Ministerio de Salud y Deportes (MSyD).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
