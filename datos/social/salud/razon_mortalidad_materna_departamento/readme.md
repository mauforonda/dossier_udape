# Razón de mortalidad materna, según departamento

## Qué es

Datos anuales de 2000 a 2011, por departamento.

|  |  |
| --- | --- |
| Periodo | 2000–2011, anual (sin datos: 2001, 2002, 2003, 2004, 2005, 2006, 2007, 2008, 2009, 2010) |
| Unidad | No declarada por la fuente; vea el título |
| Territorio más detallado | departamento |
| Filas | 20 |
| Tema | social / salud / servicios en salud |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `departamento` | string | Departamento de Bolivia. |
| `valor` | integer | Valor publicado. Nulo si la fuente no da un número. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |

- Cada fila es un valor del cuadro, identificado por: `anio`, `departamento`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Para sumar, filtre `es_agregado = false`.
- Las filas con `departamento` nulo son del ámbito nacional (total o promedio publicado por la fuente); no las sume con las de los departamentos.

### Definiciones y notas generales

- Nota: Los datos fueron obtenidos de las Encuestas postcensales de mortalidad materna de (EPCMM) 2002 y 2015, estimándose la razón de mortalidad materna registrada en 2000 y 2011, respectivamente. No incluye las muertes maternas por causas externas y muertes tardías posteriores a los 42 días.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie del total nacional:

```sql
select anio, valor
from 'datos/social/salud/razon_mortalidad_materna_departamento/datos.parquet'
where departamento is null
  and es_agregado = true
order by anio;
```

Comparar por `departamento` en 2011:

```sql
select departamento, valor
from 'datos/social/salud/razon_mortalidad_materna_departamento/datos.parquet'
where departamento is not null
  and anio = 2011
order by valor desc;
```

## De dónde viene

Cuadro `c03040212` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03040212.htm). Actualizado en la fuente el 2024-10-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Ministerio de Salud y Deportes (MSyD), Estudio Nacional de Mortalidad Materna 2011.

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
