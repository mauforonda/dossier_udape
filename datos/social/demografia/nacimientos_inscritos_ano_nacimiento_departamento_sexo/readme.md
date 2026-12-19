# Nacimientos inscritos por año de nacimiento, según departamento y sexo

## Qué es

Datos anuales de 2000 a 2025, por departamento y sexo.

|  |  |
| --- | --- |
| Periodo | 2000–2025, anual |
| Unidad | No declarada por la fuente; vea el título |
| Territorio más detallado | departamento |
| Filas | 935 |
| Tema | social / demografía / estadísticas vitales |

Todos los valores están bajo el encabezado «Año de nacimiento».

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `departamento` | string | Departamento de Bolivia. |
| `sexo` | string | Sexo: Hombres o Mujeres. |
| `valor` | integer | Valor publicado. Nulo si la fuente no da un número. |
| `preliminar` | boolean | Verdadero si la fuente marca el dato como preliminar y puede revisarlo. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |

- Cada fila es un valor del cuadro, identificado por: `anio`, `departamento`, `sexo`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Para sumar, filtre `es_agregado = false`.
- Las filas con `departamento` nulo son del ámbito nacional (total o promedio publicado por la fuente); no las sume con las de los departamentos.
- Una fila con `sexo` nulo no distingue esa dimensión: es el total o el promedio de sus categorías.

### Advertencias

- Algunos totales nacionales no coinciden con la suma de los departamentos; esos se conservan como filas con `departamento` nulo.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Beni»:

```sql
select anio, valor, preliminar
from 'datos/social/demografia/nacimientos_inscritos_ano_nacimiento_departamento_sexo/datos.parquet'
where departamento = 'Beni'
  and sexo is null
  and es_agregado = true
order by anio;
```

Comparar por `departamento` en 2025:

```sql
select departamento, valor
from 'datos/social/demografia/nacimientos_inscritos_ano_nacimiento_departamento_sexo/datos.parquet'
where sexo is null
  and departamento is not null
  and anio = 2025
order by valor desc;
```

## De dónde viene

Cuadro `c03010203` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03010203.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Órgano Electoral Plurinacional (OEP) - Servicio de Registro Cívico (SERECI).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
