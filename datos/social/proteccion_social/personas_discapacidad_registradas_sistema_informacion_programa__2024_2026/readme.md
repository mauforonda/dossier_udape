# Personas con discapacidad registradas en el sistema de información del programa de registro único nacional de personas con discapacidad (siprunpcd) y afiliados al instituto boliviano de ceguera (ibc) por grado de discapacidad, según departamento

## Qué es

Datos anuales de 2025 a 2026, por departamento. Las categorías del cuadro están en `medida`.

|  |  |
| --- | --- |
| Periodo | 2025–2026, anual |
| Unidad | No declarada por la fuente; vea el título |
| Territorio más detallado | departamento |
| Filas | 45 |
| Tema | social / protección social / indicadores de protección social |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `departamento` | string | Departamento de Bolivia. |
| `medida` | string | Encabezado de columna del cuadro: qué mide el valor. Los niveles se separan con ' > '. |
| `valor` | integer | Valor publicado. Nulo si la fuente no da un número. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |
| `notas` | string | Identificadores de las notas al pie que se aplican a la fila, separados por comas. |

- Cada fila es un valor del cuadro, identificado por: `anio`, `departamento`, `medida`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Para sumar, filtre `es_agregado = false`.
- Las filas de total de la fuente que coinciden con la suma de los departamentos se retiraron: obtenga el total sumando.

### Notas al pie

La columna `notas` indica las filas que llevan cada nota marcada; las demás valen para todo el cuadro.

- (*) Datos obtenidos de la página web http://www.ibc.gob.bo/estadisticas.php, de fecha 19/05/2026

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Personas con discapacidad registradas en el SIPRUNPCD por…» (Beni):

```sql
select anio, valor
from 'datos/social/proteccion_social/personas_discapacidad_registradas_sistema_informacion_programa__2024_2026/datos.parquet'
where departamento = 'Beni'
  and medida = 'Personas con discapacidad registradas en el SIPRUNPCD por grado de discapacidad'
  and es_agregado = true
order by anio;
```

Comparar por `departamento` en 2025:

```sql
select departamento, valor
from 'datos/social/proteccion_social/personas_discapacidad_registradas_sistema_informacion_programa__2024_2026/datos.parquet'
where medida = 'Personas con discapacidad registradas en el SIPRUNPCD por grado de discapacidad'
  and departamento is not null
  and anio = 2025
order by valor desc;
```

## Categorías

### `medida`

- Personas con discapacidad registradas en el SIPRUNPCD por grado de discapacidad > Moderado
- Personas con discapacidad registradas en el SIPRUNPCD por grado de discapacidad > Grave
- Personas con discapacidad registradas en el SIPRUNPCD por grado de discapacidad > Muy Grave
- Personas con discapacidad registradas en el SIPRUNPCD por grado de discapacidad
- Afiliados al Instituto Boliviano de Ceguera

## De dónde viene

Cuadro `c03070113` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03070113.htm). Actualizado en la fuente el 2026-10-01; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Ministerio de Salud y Deportes (MSD) e Instituto Boliviano de Ceguera (IBC)

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
