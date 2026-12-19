# Número de empresas registradas en el ministerio de trabajo, empleo y previsión social, por actividad económica según año y departamento

## Qué es

Datos anuales de 2009 a 2025, en número (según el título), por departamento. Las categorías del cuadro están en `concepto`.

|  |  |
| --- | --- |
| Periodo | 2009–2025, anual |
| Unidad | Número (según el título) |
| Territorio más detallado | departamento |
| Filas | 2910 |
| Tema | social / empleo y salarios / trabajo empleo y previsión social |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `departamento` | string | Departamento de Bolivia. |
| `concepto` | string | Categoría o concepto de la fila. |
| `valor` | integer | Valor publicado (número (según el título)). Nulo si la fuente no da un número. |
| `preliminar` | boolean | Verdadero si la fuente marca el dato como preliminar y puede revisarlo. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |

- Cada fila es un valor del cuadro, identificado por: `anio`, `departamento`, `concepto`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Para sumar, filtre `es_agregado = false`.
- Las filas de total de la fuente que coinciden con la suma de los departamentos se retiraron: obtenga el total sumando.

### Notas al pie

Valen para todo el cuadro o para sus columnas.

- Corresponde a la información a diciembre de cada gestión.

### Definiciones y notas generales

- Nota.- El Ministerio de Trabajo, Empleo y Previsión Social (MTEPS) en la gestión 2017 inicia la implementación de un nuevo sistema de información que suplanta la versión anterior de la Oficina Virtual de Trámites OVT, el cambio se realiza con el objetivo de desburocratizar los trámites de esta Cartera de Estado implementando mecanismos de interoperabilidad y automatización del proceso de registro de empleadores, en ese sentido la estadística presentada corresponde a la información contenida en la Oficina Virtual de Trámites vigente. Las estadísticas de gestiones anteriores quedan como dato histórico.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Total» (Beni):

```sql
select anio, valor, preliminar
from 'datos/social/empleo_y_salarios/numero_empresas_registradas_ministerio_trabajo_empleo_prevision_social/datos.parquet'
where departamento = 'Beni'
  and concepto = 'Total'
  and es_agregado = true
order by anio;
```

Comparar por `departamento` en 2025:

```sql
select departamento, valor
from 'datos/social/empleo_y_salarios/numero_empresas_registradas_ministerio_trabajo_empleo_prevision_social/datos.parquet'
where concepto = 'Total'
  and departamento is not null
  and anio = 2025
order by valor desc;
```

Listar valores de `concepto`:

```sql
select distinct concepto
from 'datos/social/empleo_y_salarios/numero_empresas_registradas_ministerio_trabajo_empleo_prevision_social/datos.parquet'
order by 1;
```

## Categorías

### `concepto`

- Agricultura, ganadería, caza, silvicultura y pesca
- Explotación de minas y canteras
- Industria manufacturera
- Suministro de electricidad, gas y agua
- Construcción
- Comercio por mayor y por menor; reparación de vehículos automotores, motocicletas, efectos personales y enseres domésticos
- Hoteles y restaurantes
- Transporte, almacenamiento y comunicaciones
- Intermediación financiera
- Actividades inmobiliarias, empresariales y de alquiler
- Administración pública, defensa y seguridad social obligatoria
- Educación
- Servicios sociales y de salud
- Servicios comunitarios, sociales y personales
- Actividades de hogares privados como empleadores y actividades no diferenciadas de hogares privados como productores
- Servicio de organizaciones y órganos extraterritoriales
- Total
- Agricultura, ganadería, caza, pesca y silvicultura
- Suministro de electricidad, gas, vapor y aire acondicionado
- Suministro de agua; evacuación de aguas residuales, gestión de desechos y descontaminación
- Venta por mayor y por menor; reparación de vehículos automotores y motocicletas
- Transporte y almacenamiento
- Actividades de alojamiento y servicio de comidas
- Información y comunicaciones
- Intermediación financiera y seguros
- Actividades inmobiliarias
- Servicios profesionales y técnicos
- Actividades de servicios administrativos y de apoyo
- Servicios de educación
- Servicios de salud y de asistencia social
- Actividades artísticas, de entretenimiento y recreativas
- Otras actividades de servicios
- Sin información
- Organizaciones y órganos extraterritoriales

## De dónde viene

Cuadro `c03020408` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03020408.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Ministerio de Trabajo, Empleo y Previsión Social (MTEPS).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
