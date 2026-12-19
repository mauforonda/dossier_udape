# Matrimonios realizados por año, según departamento

## Qué es

Datos anuales de 2000 a 2025, por departamento.

|  |  |
| --- | --- |
| Periodo | 2000–2025, anual |
| Unidad | No declarada por la fuente; vea el título |
| Territorio más detallado | departamento |
| Filas | 234 |
| Tema | social / demografía / estadísticas vitales |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `departamento` | string | Departamento de Bolivia. |
| `valor` | integer | Valor publicado. Nulo si la fuente no da un número. |

- Cada fila es un valor del cuadro, identificado por: `anio`, `departamento`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Las filas de total de la fuente que coinciden con la suma de los departamentos se retiraron: obtenga el total sumando.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Beni»:

```sql
select anio, valor
from 'datos/social/demografia/matrimonios_realizados_ano_departamento/datos.parquet'
where departamento = 'Beni'
order by anio;
```

Comparar por `departamento` en 2025:

```sql
select departamento, valor
from 'datos/social/demografia/matrimonios_realizados_ano_departamento/datos.parquet'
where departamento is not null
  and anio = 2025
order by valor desc;
```

## De dónde viene

Cuadro `c03010205` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03010205.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Órgano Electoral Plurinacional (OEP) - Servicio de Registro Cívico (SERECI).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
