# Número de prestadores de servicios de medicina tradicional ancestral matriculados según su clasificación

## Qué es

Datos anuales de 2019 a 2023, en número (según el título), por departamento y sexo. Las categorías del cuadro están en `medida`.

|  |  |
| --- | --- |
| Periodo | 2019–2023, anual |
| Unidad | Número (según el título) |
| Territorio más detallado | departamento |
| Filas | 677 |
| Tema | social / salud / servicios en salud |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `departamento` | string | Departamento de Bolivia. |
| `sexo` | string | Sexo: Hombres o Mujeres. |
| `medida` | string | Encabezado de columna del cuadro: qué mide el valor. Los niveles se separan con ' > '. |
| `valor` | integer | Valor publicado (número (según el título)). Nulo si la fuente no da un número. |
| `dato_faltante` | string | Por qué no hay número (según el símbolo de la fuente). Nulo cuando hay valor. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |

- Cada fila es un valor del cuadro, identificado por: `anio`, `departamento`, `sexo`, `medida`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Para sumar, filtre `es_agregado = false`.
- Las filas con `departamento` nulo son del ámbito nacional (total o promedio publicado por la fuente); no las sume con las de los departamentos.
- Una fila con `sexo` nulo no distingue esa dimensión: es el total o el promedio de sus categorías.

### Definiciones y notas generales

- Nota: A Partir de la Ley N° 459 de medicina tradicional se cuenta con información desde el 2019.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Médica(o) Tradicional Ancestral» (La Paz):

```sql
select anio, valor
from 'datos/social/salud/numero_prestadores_servicios_medicina_tradicional_ancestral/datos.parquet'
where departamento = 'La Paz'
  and sexo is null
  and medida = 'Médica(o) Tradicional Ancestral'
  and es_agregado = true
order by anio;
```

Comparar por `departamento` en 2023:

```sql
select departamento, valor
from 'datos/social/salud/numero_prestadores_servicios_medicina_tradicional_ancestral/datos.parquet'
where sexo is null
  and medida = 'Médica(o) Tradicional Ancestral'
  and departamento is not null
  and anio = 2023
order by valor desc;
```

## Categorías

### `medida`

- Guía Espiritual
- Naturista Tradicional
- Médica(o) Tradicional Ancestral
- Partera(o) Tradicional
- Total

## De dónde viene

Cuadro `c03040210` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03040210.htm). Actualizado en la fuente el 2024-10-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Ministerio de Salud y Deportes (MSyD).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
