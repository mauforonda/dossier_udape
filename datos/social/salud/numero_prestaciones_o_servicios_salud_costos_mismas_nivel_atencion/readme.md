# Número de prestaciones o servicios en salud y costos de las mismas, por nivel de atención, según departamento

## Qué es

Datos anuales de 2012 a 2025, en número (según el título), por departamento. Las categorías del cuadro están en `medida`.

|  |  |
| --- | --- |
| Periodo | 2012–2025, anual |
| Unidad | Número (según el título) |
| Territorio más detallado | departamento |
| Filas | 674 |
| Tema | social / salud / servicios en salud |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `seccion` | string | Sección de la hoja a la que pertenece la fila. Filtre por una sección en cada consulta. |
| `anio` | integer | Año (gestión). |
| `departamento` | string | Departamento de Bolivia. |
| `medida` | string | Encabezado de columna del cuadro: qué mide el valor. Los niveles se separan con ' > '. |
| `valor` | integer | Valor publicado (número (según el título)). Nulo si la fuente no da un número. |
| `dato_faltante` | string | Por qué no hay número (según el símbolo de la fuente). Nulo cuando hay valor. |
| `preliminar` | boolean | Verdadero si la fuente marca el dato como preliminar y puede revisarlo. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |
| `notas` | string | Identificadores de las notas al pie que se aplican a la fila, separados por comas. |

- Cada fila es un valor del cuadro, identificado por: `seccion`, `anio`, `departamento`, `medida`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Para sumar, filtre `es_agregado = false`.
- Las filas con `departamento` nulo son del ámbito nacional (total o promedio publicado por la fuente); no las sume con las de los departamentos.

### Advertencias

- Algunos totales nacionales no coinciden con la suma de los departamentos; esos se conservan como filas con `departamento` nulo.

### Notas al pie

La columna `notas` indica las filas que llevan cada nota marcada; las demás valen para todo el cuadro.

- Información generada en el marco de la Ley N° 475, de 30 de diciembre de 2013, de Prestaciones de Servicio de Salud Integral del Estado Plurinacional de Bolivia.
- Información generada en el marco de la Ley N° 1152 de 20 de febrero de 2019, modificatoria a la Ley N° 475, de 30/12/2013, de Prestaciones de Servicios de Salud Integral del Estado Plurinacional de Bolivia, modificada por Ley Nº 1069 de 28/05/2018, “HACIA EL SISTEMA ÚNICO DE SALUD, UNIVERSAL Y GRATUITO”.
- (2.1) La información corresponde a los meses de enero a febrero de 2019.
- La información corresponde a los meses de marzo a diciembre de 2019.

### Definiciones y notas generales

- Nota: La Ley N° 475 de 30 de diciembre de 2013, señala que las prestaciones en salud comprenden las acciones de promoción, prevención, consulta ambulatoria integral, hospitalización, servicios complementarios de diagnóstico y tratamiento médico, odontológico y quirúrgico, y la provisión de medicamentos esenciales, insumos médicos y productos naturales tradicionales.
- La información fue actualizada por el Ministerio de Salud y Deportes para el periodo 2014 - 2021.
- Nota: La Ley N° 1152 de 20 de febrero de 2019, señala que los Productos en Salud son el conjunto de servicios individuales de salud (Prestaciones de Salud) que hacen parte de la atención sanitaria y que se relacionan entre sí alrededor del diagnóstico principal que caracteriza a cada caso. Se constituyen en instrumentos para la planificación, control y financiamiento de la atención en salud.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Costo Total de las Prestaciones en Salud (En Bs)» (Beni):

```sql
select anio, valor, preliminar
from 'datos/social/salud/numero_prestaciones_o_servicios_salud_costos_mismas_nivel_atencion/datos.parquet'
where seccion = 'NÚMERO DE PRESTACIONES O SERVICIOS EN SALUD Y COSTOS DE LAS MISMAS POR NIVEL DE ATENCIÓN, SEGÚN DEPARTAMENTO'
  and departamento = 'Beni'
  and medida = 'Costo Total de las Prestaciones en Salud (En Bs)'
  and es_agregado = false
order by anio;
```

Comparar por `departamento` en 2019:

```sql
select departamento, valor
from 'datos/social/salud/numero_prestaciones_o_servicios_salud_costos_mismas_nivel_atencion/datos.parquet'
where seccion = 'NÚMERO DE PRESTACIONES O SERVICIOS EN SALUD Y COSTOS DE LAS MISMAS POR NIVEL DE ATENCIÓN, SEGÚN DEPARTAMENTO'
  and medida = 'Costo Total de las Prestaciones en Salud (En Bs)'
  and departamento is not null
  and anio = 2019
order by valor desc;
```

## Categorías

### `seccion`

- NÚMERO DE PRESTACIONES O SERVICIOS EN SALUD Y COSTOS DE LAS MISMAS POR NIVEL DE ATENCIÓN, SEGÚN DEPARTAMENTO
- NÚMERO DE PRESTACIONES O SERVICIOS EN SALUD Y COSTOS DE LAS MISMAS, SEGÚN DEPARTAMENTO Y NIVEL DE ATENCIÓN

### `medida`

- Número de prestaciones en salud en Establecimientos de Salud > Primer Nivel
- Número de prestaciones en salud en Establecimientos de Salud > Segundo Nivel
- Número de prestaciones en salud en Establecimientos de Salud > Tercer Nivel
- Número Total de Prestaciones en Salud
- Costo Total de las Prestaciones en Salud (En Bs)
- Número de Servicios en Salud en Establecimientos de Salud > Primer Nivel
- Número de Servicios en Salud en Establecimientos de Salud > Segundo Nivel
- Número de Servicios en Salud en Establecimientos de Salud > Tercer Nivel
- Número Total de Servicios en Salud
- Costo Total de los Servicios en Salud (En Bs)

## De dónde viene

Cuadro `c03040202` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03040202.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Ministerio de Salud y Deportes (MSyD).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
