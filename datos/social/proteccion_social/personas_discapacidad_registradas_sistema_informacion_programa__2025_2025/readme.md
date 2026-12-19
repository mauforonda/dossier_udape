# Personas con discapacidad registradas en el sistema de información del programa de registro único nacional de personas con discapacidad (siprunpcd) por tipo de discapacidad, según departamento

## Qué es

Datos de 2025, por departamento. Las categorías del cuadro están en `medida`.

|  |  |
| --- | --- |
| Periodo | 2025, anual |
| Unidad | No declarada por la fuente; vea el título |
| Territorio más detallado | departamento |
| Filas | 63 |
| Tema | social / protección social / indicadores de protección social |

Todos los valores están bajo el encabezado «Tipo de discapacidad».

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `departamento` | string | Departamento de Bolivia. |
| `medida` | string | Encabezado de columna del cuadro: qué mide el valor. Los niveles se separan con ' > '. |
| `valor` | integer | Valor publicado. Nulo si la fuente no da un número. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |

- Cada fila es un valor del cuadro, identificado por: `anio`, `departamento`, `medida`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Para sumar, filtre `es_agregado = false`.
- Las filas de total de la fuente que coinciden con la suma de los departamentos se retiraron: obtenga el total sumando.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Total» (Beni):

```sql
select anio, valor
from 'datos/social/proteccion_social/personas_discapacidad_registradas_sistema_informacion_programa__2025_2025/datos.parquet'
where departamento = 'Beni'
  and medida = 'Total'
  and es_agregado = true
order by anio;
```

Comparar por `departamento` en 2025:

```sql
select departamento, valor
from 'datos/social/proteccion_social/personas_discapacidad_registradas_sistema_informacion_programa__2025_2025/datos.parquet'
where medida = 'Total'
  and departamento is not null
  and anio = 2025
order by valor desc;
```

## Categorías

### `medida`

- Física Motora
- Intelectual
- Sensorial
- Múltiple
- Auditivo
- Mental o Psíquica
- Total

## De dónde viene

Cuadro `c03070112` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03070112.htm). Actualizado en la fuente el 2026-10-01; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Ministerio de Salud y Deportes (MSD).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
