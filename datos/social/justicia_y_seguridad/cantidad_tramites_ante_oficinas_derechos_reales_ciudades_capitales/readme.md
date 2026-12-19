# Cantidad de trámites ante las oficinas de derechos reales en ciudades capitales y provincias

## Qué es

Datos anuales de 2020 a 2023, por departamento.

|  |  |
| --- | --- |
| Periodo | 2020–2023, anual |
| Unidad | No declarada por la fuente; vea el título |
| Territorio más detallado | departamento |
| Filas | 36 |
| Tema | social / justicia y seguridad / justicia |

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
from 'datos/social/justicia_y_seguridad/cantidad_tramites_ante_oficinas_derechos_reales_ciudades_capitales/datos.parquet'
where departamento = 'Beni'
order by anio;
```

Comparar por `departamento` en 2023:

```sql
select departamento, valor
from 'datos/social/justicia_y_seguridad/cantidad_tramites_ante_oficinas_derechos_reales_ciudades_capitales/datos.parquet'
where departamento is not null
  and anio = 2023
order by valor desc;
```

## De dónde viene

Cuadro `c03080105` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03080105.htm). Actualizado en la fuente el 2025-08-28; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Consejo de la Magistratura (CM). Anuario Estadístico Judicial 2023.

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
