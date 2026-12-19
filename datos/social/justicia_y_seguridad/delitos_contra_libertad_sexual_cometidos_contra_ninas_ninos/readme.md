# Delitos contra la libertad sexual cometidos contra niñas, niños y adolescentes menores de 18 años, según departamento

## Qué es

Datos anuales de 2021 a 2023, por departamento.

|  |  |
| --- | --- |
| Periodo | 2021–2023, anual |
| Unidad | No declarada por la fuente; vea el título |
| Territorio más detallado | departamento |
| Filas | 27 |
| Tema | social / justicia y seguridad / seguridad ciudadana |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `departamento` | string | Departamento de Bolivia. |
| `valor` | integer | Valor publicado. Nulo si la fuente no da un número. |
| `preliminar` | boolean | Verdadero si la fuente marca el dato como preliminar y puede revisarlo. |

- Cada fila es un valor del cuadro, identificado por: `anio`, `departamento`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Las filas de total de la fuente que coinciden con la suma de los departamentos se retiraron: obtenga el total sumando.

### Notas al pie

Valen para todo el cuadro o para sus columnas.

- Los delitos contra la libertad sexual comprende: abuso deshonesto, abuso sexual, acoso sexual, acoso sexual abusivo, estupro, violación y violación de infante niño niña o adolescente.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Beni»:

```sql
select anio, valor, preliminar
from 'datos/social/justicia_y_seguridad/delitos_contra_libertad_sexual_cometidos_contra_ninas_ninos/datos.parquet'
where departamento = 'Beni'
order by anio;
```

Comparar por `departamento` en 2023:

```sql
select departamento, valor
from 'datos/social/justicia_y_seguridad/delitos_contra_libertad_sexual_cometidos_contra_ninas_ninos/datos.parquet'
where departamento is not null
  and anio = 2023
order by valor desc;
```

## De dónde viene

Cuadro `c03080212` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03080212.htm). Actualizado en la fuente el 2024-10-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Fiscalía General del Estado (FGE).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
