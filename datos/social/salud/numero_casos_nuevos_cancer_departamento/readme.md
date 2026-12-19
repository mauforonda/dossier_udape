# Número de casos nuevos de cáncer, según departamento

## Qué es

Datos anuales de 2016 a 2024, en número (según el título), por departamento.

|  |  |
| --- | --- |
| Periodo | 2016–2024, anual |
| Unidad | Número (según el título) |
| Territorio más detallado | departamento |
| Filas | 81 |
| Tema | social / salud / enfermedades no transmisibles |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `departamento` | string | Departamento de Bolivia. |
| `valor` | integer | Valor publicado (número (según el título)). Nulo si la fuente no da un número. |

- Cada fila es un valor del cuadro, identificado por: `anio`, `departamento`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Las filas de total de la fuente que coinciden con la suma de los departamentos se retiraron: obtenga el total sumando.

### Definiciones y notas generales

- Nota. La información para la gestión 2025 se encuentra en proceso de recolección de datos a nivel nacional y en etapa de análisis epidemiológico, para su posterior publicación.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Beni»:

```sql
select anio, valor
from 'datos/social/salud/numero_casos_nuevos_cancer_departamento/datos.parquet'
where departamento = 'Beni'
order by anio;
```

Comparar por `departamento` en 2024:

```sql
select departamento, valor
from 'datos/social/salud/numero_casos_nuevos_cancer_departamento/datos.parquet'
where departamento is not null
  and anio = 2024
order by valor desc;
```

## De dónde viene

Cuadro `c03040403` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03040403.htm). Actualizado en la fuente el 2025-08-28; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Ministerio de Salud y Deportes (MSyD).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
