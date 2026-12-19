# Adultos mayores que residen en centros de acogida, por sexo y tipo de administración del centro, según departamento

## Qué es

Datos de 2024, por departamento y sexo. Las categorías del cuadro están en `medida`.

|  |  |
| --- | --- |
| Periodo | 2024, anual |
| Unidad | No declarada por la fuente; vea el título |
| Territorio más detallado | departamento |
| Filas | 120 |
| Tema | social / protección social / indicadores de protección social |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `departamento` | string | Departamento de Bolivia. |
| `sexo` | string | Sexo: Hombres o Mujeres. |
| `medida` | string | Encabezado de columna del cuadro: qué mide el valor. Los niveles se separan con ' > '. |
| `valor` | integer | Valor publicado. Nulo si la fuente no da un número. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |

- Cada fila es un valor del cuadro, identificado por: `anio`, `departamento`, `sexo`, `medida`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Para sumar, filtre `es_agregado = false`.
- Las filas con `departamento` nulo son del ámbito nacional (total o promedio publicado por la fuente); no las sume con las de los departamentos.
- Una fila con `sexo` nulo no distingue esa dimensión: es el total o el promedio de sus categorías.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Mixto de Convenio»:

```sql
select anio, valor
from 'datos/social/proteccion_social/adultos_mayores_que_residen_centros_acogida_sexo_tipo_administracion/datos.parquet'
where departamento is null
  and sexo is null
  and medida = 'Mixto de Convenio'
  and es_agregado = true
order by anio;
```

Comparar por `departamento` en 2024:

```sql
select departamento, valor
from 'datos/social/proteccion_social/adultos_mayores_que_residen_centros_acogida_sexo_tipo_administracion/datos.parquet'
where sexo is null
  and medida = 'Mixto de Convenio'
  and departamento is not null
  and anio = 2024
order by valor desc;
```

## Categorías

### `medida`

- Mixto de Convenio
- Público
- Privado
- Total

## De dónde viene

Cuadro `c03070119` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03070119.htm). Actualizado en la fuente el 2026-10-01; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Ministerio de la Presidencia - Viceministerio de Igualdad de Oportunidades, Descolonización y Despatriarcalización.

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
