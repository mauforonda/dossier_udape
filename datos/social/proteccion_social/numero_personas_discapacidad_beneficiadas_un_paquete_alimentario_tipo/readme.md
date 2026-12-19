# Número de personas con discapacidad beneficiadas con un paquete alimentario por tipo de discapacidad, según departamento

## Qué es

Datos anuales de 2021 a 2022, en número (según el título), por departamento. Las categorías del cuadro están en `medida`.

|  |  |
| --- | --- |
| Periodo | 2021–2022, anual |
| Unidad | Número (según el título) |
| Territorio más detallado | departamento |
| Filas | 144 |
| Tema | social / protección social / indicadores de protección social |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `departamento` | string | Departamento de Bolivia. |
| `medida` | string | Encabezado de columna del cuadro: qué mide el valor. Los niveles se separan con ' > '. |
| `valor` | integer | Valor publicado (número (según el título)). Nulo si la fuente no da un número. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |

- Cada fila es un valor del cuadro, identificado por: `anio`, `departamento`, `medida`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Para sumar, filtre `es_agregado = false`.
- Las filas de total de la fuente que coinciden con la suma de los departamentos se retiraron: obtenga el total sumando.

### Definiciones y notas generales

- Nota: Datos a mayo de 2022.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Total» (Beni):

```sql
select anio, valor
from 'datos/social/proteccion_social/numero_personas_discapacidad_beneficiadas_un_paquete_alimentario_tipo/datos.parquet'
where departamento = 'Beni'
  and medida = 'Total'
  and es_agregado = true
order by anio;
```

Comparar por `departamento` en 2022:

```sql
select departamento, valor
from 'datos/social/proteccion_social/numero_personas_discapacidad_beneficiadas_un_paquete_alimentario_tipo/datos.parquet'
where medida = 'Total'
  and departamento is not null
  and anio = 2022
order by valor desc;
```

## Categorías

### `medida`

- Auditivo
- Visual
- Física Motora
- Intelectual
- Mental o Psíquica
- Múltiple
- Sensorial
- Total

## De dónde viene

Cuadro `c03070115` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03070115.htm). Actualizado en la fuente el 2024-10-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Ministerio de la Presidencia (MPR).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
