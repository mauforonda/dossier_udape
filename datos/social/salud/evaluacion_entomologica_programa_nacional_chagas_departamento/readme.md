# Evaluación entomológica del programa nacional de chagas, según departamento

## Qué es

Datos anuales de 2010 a 2025, por departamento. Las categorías del cuadro están en `medida`.

|  |  |
| --- | --- |
| Periodo | 2010–2025, anual |
| Unidad | No declarada por la fuente; vea el título |
| Territorio más detallado | departamento |
| Filas | 1287 |
| Tema | social / salud / enfermedades transmisibles |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `departamento` | string | Departamento de Bolivia. |
| `medida` | string | Encabezado de columna del cuadro: qué mide el valor. Los niveles se separan con ' > '. |
| `valor` | number | Valor publicado. Nulo si la fuente no da un número. |
| `dato_faltante` | string | Por qué no hay número (según el símbolo de la fuente). Nulo cuando hay valor. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |

- Cada fila es un valor del cuadro, identificado por: `anio`, `departamento`, `medida`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Para sumar, filtre `es_agregado = false`.
- Las filas con `departamento` nulo son del ámbito nacional (total o promedio publicado por la fuente); no las sume con las de los departamentos.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Comunidades Evaluadas»:

```sql
select anio, valor
from 'datos/social/salud/evaluacion_entomologica_programa_nacional_chagas_departamento/datos.parquet'
where departamento is null
  and medida = 'Comunidades Evaluadas'
  and es_agregado = true
order by anio;
```

Comparar por `departamento` en 2025:

```sql
select departamento, valor
from 'datos/social/salud/evaluacion_entomologica_programa_nacional_chagas_departamento/datos.parquet'
where medida = 'Comunidades Evaluadas'
  and departamento is not null
  and anio = 2025
order by valor desc;
```

## Categorías

### `medida`

- Municipios Endémicos
- Municipios Evaluados
- Comunidades Evaluadas
- Prevalencia de Chagas > Diagnosticados
- Prevalencia de Chagas > Positivos
- Prevalencia de Chagas > Prevalencia
- Viviendas > Evaluadas
- Viviendas > Positivas
- Viviendas > Rociadas

## De dónde viene

Cuadro `c03040316` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03040316.htm). Actualizado en la fuente el 2026-10-01; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Ministerio de Salud y Deportes (MSyD).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
