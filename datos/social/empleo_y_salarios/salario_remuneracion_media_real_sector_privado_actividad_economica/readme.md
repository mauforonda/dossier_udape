# Salario y remuneración media real del sector privado según actividad económica

## Qué es

Datos mensuales de 1996 a 2025, en bolivianos; Base 1995; en bolivianos de 2016. Las categorías del cuadro están en `actividad_economica`.

|  |  |
| --- | --- |
| Periodo | 1996–2025, mensual |
| Unidad | En bolivianos; Base 1995; En bolivianos de 2016 |
| Territorio más detallado | nacional |
| Filas | 8580 |
| Tema | social / empleo y salarios / salarios y remuneraciones |
| Detalle que declara la fuente | (En bolivianos) (Base 1995) (1996 - 2025) |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `mes` | integer | Mes (1 = enero, 12 = diciembre). Nulo: la fila no es de un mes en particular. |
| `actividad_economica` | string | Actividad economica de la fila. |
| `actividad_economica_ruta` | string | Ruta completa de `actividad_economica` con los grupos que la contienen, separados por ' > '. Identifica la categoría sin ambigüedad cuando el nombre se repite. |
| `nivel` | integer | Nivel de profundidad en la jerarquía (1 = más general). |
| `unidad` | string | Unidad del valor de la fila. |
| `valor` | integer | Valor publicado. Nulo si la fuente no da un número. |
| `dato_faltante` | string | Por qué no hay número (según el símbolo de la fuente). Nulo cuando hay valor. |
| `preliminar` | boolean | Verdadero si la fuente marca el dato como preliminar y puede revisarlo. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |

- Cada fila es un valor del cuadro, identificado por: `anio`, `mes`, `actividad_economica`, `actividad_economica_ruta`, `unidad`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Use `actividad_economica_ruta` para filtrar sin ambigüedad cuando `actividad_economica` se repite en distintos grupos.
- La unidad es relativa (porcentaje, índice, tasa, precio o promedio): no sume los valores entre filas.
- El cuadro mezcla unidades: filtre por `unidad` antes de comparar o sumar.
- Una fila con `mes` nulo es el valor del año (total, promedio o cierre, según el cuadro).

### Advertencias

- Los valores son salarios y remuneraciones medias (reales). «General» es el promedio de todas las actividades, no su suma: no sume actividades.

### Definiciones y notas generales

- n.d.: No disponible.
- Nota: Resultado de deflactar el Salario Medio Nominal con el Índice de Precios al Consumidor (base 2016)

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «General»:

```sql
select anio, mes, valor, preliminar
from 'datos/social/empleo_y_salarios/salario_remuneracion_media_real_sector_privado_actividad_economica/datos.parquet'
where actividad_economica_ruta = 'Remuneración Media Real > General'
  and unidad = 'En bolivianos; Base 1995'
  and es_agregado = true
  and mes is not null
order by anio, mes;
```

Comparar por `actividad_economica_ruta` en 2016, mes 12:

```sql
select actividad_economica_ruta, valor
from 'datos/social/empleo_y_salarios/salario_remuneracion_media_real_sector_privado_actividad_economica/datos.parquet'
where unidad = 'En bolivianos; Base 1995'
  and not es_agregado
  and actividad_economica_ruta is not null
  and anio = 2016
  and mes = 12
order by valor desc;
```

Listar valores de `actividad_economica_ruta`:

```sql
select distinct actividad_economica_ruta, nivel
from 'datos/social/empleo_y_salarios/salario_remuneracion_media_real_sector_privado_actividad_economica/datos.parquet'
order by 1;
```

## Categorías

### `actividad_economica` y su jerarquía (`actividad_economica_ruta`)

68 categorías.

- Salario Medio Real
  - General
    - Extracción de Petróleo y Gas Natural
    - Extracción de Minerales
    - Producción, Procesamiento y Conservación de Carne y Productos Cárnicos
    - Preparación, Elaboración y Conservación de Frutas, Legumbres, Hortalizas y Elaboración de Aceites y Grasas de Origen Vegetal (Productos Alimenticios diversos)
    - Elaboración de Productos Lácteos
    - Elaboración de Productos de Molinería, Almidones y Productos de Panadería
    - Elaboración de Azucar y Productos de Confitería, Elaboración de Fideos y Pastas
    - Elaboración de Bebidas y Productos del Tabaco
    - Fabricación de Productos Textiles, Prendas de Vestir, Productos de Cuero y Zapatos
    - Producción de Madera y Fabricación de Productos de Madera y Corcho, Excepto Muebles
    - Fabricación de Productos de Papel y Actividades de Edición e Impresión y de Reproducción de Grabaciones
    - Fabricación de Sustancias y Productos Químicos,
    - Fabricación de Productos Minerales no Metálicos
    - Fabricación de Productos Elaborados de Metal, Maquinaria, Equipo y Fabricación de Metales Comunes
    - Producción y Distribución de Electricidad, Gas y Agua
    - Construcción
    - Comercio
    - Hoteles
    - Restaurantes, Bares y Cantinas
    - Transporte y Almacenamiento
    - Comunicaciones
    - Intermediación Financiera
    - Servicios inmobiliarios, Empresariales y de Alquiler
    - Educación Primaria, Secundaria y Superior
    - Educación para Adultos y Otro Tipo de Educación
    - Servicios Sociales y de Salud
    - Servicios de Cinematografía, Radio, Televisión y Otros Servicios de Entretenimiento
    - Agricultura
    - Ganadería
    - Productos de Refineria
    - Comercio al por Menor
    - Educación Primaria y Secundaria
- Remuneración Media Real
  - General
    - Extracción de Petróleo y Gas Natural
    - Extracción de Minerales
    - Producción, Procesamiento y Conservación de Carne y Productos Cárnicos
    - Preparación, Elaboración y Conservación de Frutas, Legumbres, Hortalizas y Elaboración de Aceites y Grasas de Origen Vegetal (Productos Alimenticios diversos)
    - Elaboración de Productos Lácteos
    - Elaboración de Productos de Molinería, Almidones y Productos de Panadería
    - Elaboración de Azucar y Productos de Confitería, Elaboración de Fideos y Pastas
    - Elaboración de Bebidas y Productos del Tabaco
    - Fabricación de Productos Textiles, Prendas de Vestir, Productos de Cuero y Zapatos
    - Producción de Madera y Fabricación de Productos de Madera y Corcho, Excepto Muebles
    - Fabricación de Productos de Papel y Actividades de Edición e Impresión y de Reproducción de Grabaciones
    - Fabricación de Sustancias y Productos Químicos,
    - Fabricación de Productos Minerales no Metálicos
    - Fabricación de Productos Elaborados de Metal, Maquinaria, Equipo y Fabricación de Metales Comunes
    - Producción y Distribución de Electricidad, Gas y Agua
    - Construcción
    - Comercio
    - Hoteles
    - Restaurantes, Bares y Cantinas
    - Transporte y Almacenamiento
    - Comunicaciones
    - Intermediación Financiera
    - Servicios inmobiliarios, Empresariales y de Alquiler
    - Educación Primaria, Secundaria y Superior
    - Educación para Adultos y Otro Tipo de Educación
    - Servicios Sociales y de Salud
    - Servicios de Cinematografía, Radio, Televisión y Otros Servicios de Entretenimiento
    - Agricultura
    - Ganadería
    - Productos de Refineria
    - Comercio al por Menor
    - Educación Primaria y Secundaria

### `unidad`

- En bolivianos; Base 1995
- En bolivianos de 2016

## De dónde viene

Cuadro `c03020206` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03020206.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Elaborado con datos del Instituto Nacional de Estadística (INE), Encuesta de Empleo, Salarios y Remuneraciones del Sector Público y Registros Administrativos del Sector Público y Privado.

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
