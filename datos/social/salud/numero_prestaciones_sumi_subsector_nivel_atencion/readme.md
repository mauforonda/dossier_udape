# Número de prestaciones del sumi por subsector y nivel de atención

## Qué es

Datos anuales de 2008 a 2013, en número (según el título), por departamento. Las categorías del cuadro están en `medida`.

|  |  |
| --- | --- |
| Periodo | 2008–2013, anual |
| Unidad | Número (según el título) |
| Territorio más detallado | departamento |
| Filas | 486 |
| Tema | social / salud / servicios en salud |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `departamento` | string | Departamento de Bolivia. |
| `medida` | string | Encabezado de columna del cuadro: qué mide el valor. Los niveles se separan con ' > '. |
| `valor` | integer | Valor publicado (número (según el título)). Nulo si la fuente no da un número. |
| `dato_faltante` | string | Por qué no hay número (según el símbolo de la fuente). Nulo cuando hay valor. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |

- Cada fila es un valor del cuadro, identificado por: `anio`, `departamento`, `medida`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Para sumar, filtre `es_agregado = false`.
- Las filas de total de la fuente que coinciden con la suma de los departamentos se retiraron: obtenga el total sumando.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Total» (Beni):

```sql
select anio, valor
from 'datos/social/salud/numero_prestaciones_sumi_subsector_nivel_atencion/datos.parquet'
where departamento = 'Beni'
  and medida = 'Total'
  and es_agregado = true
order by anio;
```

Comparar por `departamento` en 2013:

```sql
select departamento, valor
from 'datos/social/salud/numero_prestaciones_sumi_subsector_nivel_atencion/datos.parquet'
where medida = 'Total'
  and departamento is not null
  and anio = 2013
order by valor desc;
```

## Categorías

### `medida`

- Nivel de atención > 1er. Nivel
- Nivel de atención > 2do. Nivel
- Nivel de atención > 3er. Nivel
- Subsector > Público
- Subsector > Seguridad Social
- Subsector > Organismos no Gubernamentales
- Subsector > Organismos Privados
- Subsector > Iglesia
- Total

## De dónde viene

Cuadro `c03040204` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03040204.htm). Actualizado en la fuente el 2024-10-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Ministerio de Salud y Deportes (MSyD).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
