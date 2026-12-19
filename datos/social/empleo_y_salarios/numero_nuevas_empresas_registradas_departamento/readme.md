# Número de nuevas empresas registradas según departamento

## Qué es

Datos anuales de 2005 a 2025, en número (según el título), por departamento.

|  |  |
| --- | --- |
| Periodo | 2005–2025, anual |
| Unidad | Número (según el título) |
| Territorio más detallado | departamento |
| Filas | 189 |
| Tema | social / empleo y salarios / registro de empresas |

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

- Nota.-Corresponde a las empresas inscritas en el Registro de Comercio de Bolivia.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Beni»:

```sql
select anio, valor
from 'datos/social/empleo_y_salarios/numero_nuevas_empresas_registradas_departamento/datos.parquet'
where departamento = 'Beni'
order by anio;
```

Comparar por `departamento` en 2025:

```sql
select departamento, valor
from 'datos/social/empleo_y_salarios/numero_nuevas_empresas_registradas_departamento/datos.parquet'
where departamento is not null
  and anio = 2025
order by valor desc;
```

## De dónde viene

Cuadro `c03020301` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03020301.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: FUNDEMPRESA (2005-2020)
- Fuente: Unidad de Registro de Comercio (2021-2025).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
