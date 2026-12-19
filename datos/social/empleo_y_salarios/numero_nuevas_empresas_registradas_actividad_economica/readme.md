# Número de nuevas empresas registradas según actividad económica

## Qué es

Datos anuales de 2006 a 2025, en número (según el título). Las categorías del cuadro están en `rama_actividad`.

|  |  |
| --- | --- |
| Periodo | 2006–2025, anual |
| Unidad | Número (según el título) |
| Territorio más detallado | nacional |
| Filas | 380 |
| Tema | social / empleo y salarios / registro de empresas |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `rama_actividad` | string | Rama actividad de la fila. |
| `valor` | integer | Valor publicado (número (según el título)). Nulo si la fuente no da un número. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |

- Cada fila es un valor del cuadro, identificado por: `anio`, `rama_actividad`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Para sumar, filtre `es_agregado = false`.

### Definiciones y notas generales

- Nota: Corresponde a las empresas inscritas en el Registro de Comercio de Bolivia.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Total»:

```sql
select anio, valor
from 'datos/social/empleo_y_salarios/numero_nuevas_empresas_registradas_actividad_economica/datos.parquet'
where rama_actividad = 'Total'
  and es_agregado = true
order by anio;
```

Comparar por `rama_actividad` en 2025:

```sql
select rama_actividad, valor
from 'datos/social/empleo_y_salarios/numero_nuevas_empresas_registradas_actividad_economica/datos.parquet'
where not es_agregado
  and rama_actividad is not null
  and anio = 2025
order by valor desc;
```

Listar valores de `rama_actividad`:

```sql
select distinct rama_actividad
from 'datos/social/empleo_y_salarios/numero_nuevas_empresas_registradas_actividad_economica/datos.parquet'
order by 1;
```

## Categorías

### `rama_actividad`

- Agricultura, ganadería, caza, pesca y silvicultura
- Explotación de minas y canteras
- Industria manufacturera
- Suministro de electricidad, gas, vapor y aire acondicionado
- Suministro de agua: evacuación de aguas residuales, gestión de desechos y descontaminación
- Construcción
- Venta al por mayor y por menor; reparación de vehículos automotores y motocicletas
- Transporte y almacenamiento
- Actividades de alojamiento y servicios de comidas
- Información y comunicaciones
- Intermediación financiera y seguros
- Actividades inmobiliarias
- Servicios profesionales y técnicos
- Actividades de servicios administrativos y de apoyo
- Servicios de educación
- Servicios de salud y de asistencia social
- Actividades artísticas de entretenimiento y recreativas
- Otras actividades de servicios
- Total

## De dónde viene

Cuadro `c03020303` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03020303.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: FUNDEMPRESA (2006-2020).
- Fuente:Unidad de Registro de Comercio (2021-2025).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
