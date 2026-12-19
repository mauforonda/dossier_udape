# Número de consultas externas por subsector, según departamento

## Qué es

Datos anuales de 2003 a 2025, en número (según el título), por departamento. Las categorías del cuadro están en `medida`.

|  |  |
| --- | --- |
| Periodo | 2003–2025, anual |
| Unidad | Número (según el título) |
| Territorio más detallado | departamento |
| Filas | 1663 |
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
| `preliminar` | boolean | Verdadero si la fuente marca el dato como preliminar y puede revisarlo. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |

- Cada fila es un valor del cuadro, identificado por: `anio`, `departamento`, `medida`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Para sumar, filtre `es_agregado = false`.
- Las filas con `departamento` nulo son del ámbito nacional (total o promedio publicado por la fuente); no las sume con las de los departamentos.

### Definiciones y notas generales

- (n.d.): No disponible.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Total» (Beni):

```sql
select anio, valor, preliminar
from 'datos/social/salud/numero_consultas_externas_subsector_departamento/datos.parquet'
where departamento = 'Beni'
  and medida = 'Total'
  and es_agregado = true
order by anio;
```

Comparar por `departamento` en 2025:

```sql
select departamento, valor
from 'datos/social/salud/numero_consultas_externas_subsector_departamento/datos.parquet'
where medida = 'Total'
  and departamento is not null
  and anio = 2025
order by valor desc;
```

## Categorías

### `medida`

- FF.AA. de la Nación y Policía Nacional
- Iglesia
- Organismos No Gubernamentales (ONGs)
- Organismos privados
- Policia Boliviana
- Sector Público
- Seguridad Social (Caja)
- Total

## De dónde viene

Cuadro `c03040207` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03040207.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Ministerio de Salud y Deportes (MSyD).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
