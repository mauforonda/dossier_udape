# Indicadores de lucha contra el narcotráfico, según departamento

## Qué es

Datos anuales de 2009 a 2025, por departamento. Las categorías del cuadro están en `concepto`.

|  |  |
| --- | --- |
| Periodo | 2009–2025, anual |
| Unidad | No declarada por la fuente; vea el título |
| Territorio más detallado | departamento |
| Filas | 468 |
| Tema | social / justicia y seguridad / seguridad ciudadana |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `departamento` | string | Departamento de Bolivia. |
| `concepto` | string | Categoría o concepto de la fila. |
| `valor` | number | Valor publicado. Nulo si la fuente no da un número. |
| `dato_faltante` | string | Por qué no hay número (según el símbolo de la fuente). Nulo cuando hay valor. |
| `preliminar` | boolean | Verdadero si la fuente marca el dato como preliminar y puede revisarlo. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |

- Cada fila es un valor del cuadro, identificado por: `anio`, `departamento`, `concepto`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Para sumar, filtre `es_agregado = false`.
- Las filas con `departamento` nulo son del ámbito nacional (total o promedio publicado por la fuente); no las sume con las de los departamentos.

### Definiciones y notas generales

- n.d. No disponible.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Marihuana secuestrada (en toneladas)» (Beni):

```sql
select anio, valor, preliminar
from 'datos/social/justicia_y_seguridad/indicadores_lucha_contra_narcotrafico_departamento/datos.parquet'
where departamento = 'Beni'
  and concepto = 'Marihuana secuestrada (en toneladas)'
  and es_agregado = false
order by anio;
```

Comparar por `departamento` en 2025:

```sql
select departamento, valor
from 'datos/social/justicia_y_seguridad/indicadores_lucha_contra_narcotrafico_departamento/datos.parquet'
where concepto = 'Marihuana secuestrada (en toneladas)'
  and departamento is not null
  and anio = 2025
order by valor desc;
```

Listar valores de `concepto`:

```sql
select distinct concepto
from 'datos/social/justicia_y_seguridad/indicadores_lucha_contra_narcotrafico_departamento/datos.parquet'
order by 1;
```

## Categorías

### `concepto`

- Operativos de interdicción
- Marihuana secuestrada (en toneladas)
- Cocaína secuestrada (en toneladas)

## De dónde viene

Cuadro `c03080222` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03080222.htm). Actualizado en la fuente el 2026-10-01; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Ministerio de Gobierno (MG), Observatorio Boliviano de Seguridad Ciudadana y Lucha Contra las Drogas (OBSCD).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
