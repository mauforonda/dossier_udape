# Salario y remuneración media real del sector público según grupo institucional

## Qué es

Datos mensuales de 1996 a 2025, en bolivianos; Base 1995; en bolivianos de 2016. Las categorías del cuadro están en `concepto`.

|  |  |
| --- | --- |
| Periodo | 1996–2025, mensual |
| Unidad | En bolivianos; Base 1995; En bolivianos de 2016 |
| Territorio más detallado | nacional |
| Filas | 2700 |
| Tema | social / empleo y salarios / salarios y remuneraciones |
| Detalle que declara la fuente | (En bolivianos) (base 1995) (1996 - 2025) |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `mes` | integer | Mes (1 = enero, 12 = diciembre). Nulo: la fila no es de un mes en particular. |
| `concepto` | string | Categoría o concepto de la fila. |
| `concepto_ruta` | string | Ruta completa de `concepto` con los grupos que la contienen, separados por ' > '. Identifica la categoría sin ambigüedad cuando el nombre se repite. |
| `nivel` | integer | Nivel de profundidad en la jerarquía (1 = más general). |
| `unidad` | string | Unidad del valor de la fila. |
| `valor` | integer | Valor publicado. Nulo si la fuente no da un número. |
| `preliminar` | boolean | Verdadero si la fuente marca el dato como preliminar y puede revisarlo. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |

- Cada fila es un valor del cuadro, identificado por: `anio`, `mes`, `concepto`, `concepto_ruta`, `unidad`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Use `concepto_ruta` para filtrar sin ambigüedad cuando `concepto` se repite en distintos grupos.
- Para sumar, filtre `es_agregado = false`.
- El cuadro mezcla unidades: filtre por `unidad` antes de comparar o sumar.
- Una fila con `mes` nulo es el valor del año (total, promedio o cierre, según el cuadro).

### Definiciones y notas generales

- Nota: Resultado de deflactar el Salario Medio Nominal con el Índice de Precios al Consumidor (en bolivianos de 1995)
- Nota: Resultado de deflactar el Salario Medio Nominal con el Índice de Precios al Consumidor (base 2016)

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Sector Público»:

```sql
select anio, mes, valor, preliminar
from 'datos/social/empleo_y_salarios/salario_remuneracion_media_real_sector_publico_grupo_institucional/datos.parquet'
where concepto_ruta = 'Remuneración Media Real > Sector Público'
  and unidad = 'En bolivianos; Base 1995'
  and es_agregado = false
  and mes is not null
order by anio, mes;
```

Comparar por `concepto_ruta` en 2016, mes 12:

```sql
select concepto_ruta, valor
from 'datos/social/empleo_y_salarios/salario_remuneracion_media_real_sector_publico_grupo_institucional/datos.parquet'
where unidad = 'En bolivianos; Base 1995'
  and not es_agregado
  and concepto_ruta is not null
  and anio = 2016
  and mes = 12
order by valor desc;
```

Listar valores de `concepto_ruta`:

```sql
select distinct concepto_ruta, nivel
from 'datos/social/empleo_y_salarios/salario_remuneracion_media_real_sector_publico_grupo_institucional/datos.parquet'
order by 1;
```

## Categorías

### `concepto` y su jerarquía (`concepto_ruta`)

63 categorías.

- Salario Medio Real
  - Sector Público
    - Gobierno General
      - Administración Central
      - Administración Descentralizada
    - Gobiernos Territoriales
      - Gobiernos Autónomos Departamentales
      - Gobiernos Autónomos Municipales
      - Instituciones de Seguridad Social y Universidades
        - Instituciones de Seguridad Social
        - Universidades
      - Empresas Públicas No Financieras
        - Empresas Públicas
      - Sector Público Financiero
        - Instituciones Financieras Bancarias
  - Gobierno General
    - Administración Central
    - Administración Descentralizada
  - Gobiernos Territoriales
    - Gobiernos Autónomos Departamentales
    - Gobiernos Autónomos Municipales
    - Instituciones de Seguridad Social y Universidades
      - Instituciones de Seguridad Social
      - Universidades
  - Empresas Públicas No Financieras
    - Empresas Públicas
  - Sector Público Financiero
    - Instituciones Financieras Bancarias
  - Instituciones de Seguridad Social y Universidades
    - Instituciones de Seguridad Social
    - Universidades
    - Empresas Públicas No Financieras
      - Empresas Públicas
    - Sector Público Financiero
      - Instituciones Financieras Bancarias
- Remuneración Media Real
  - Sector Público
    - Gobierno General
      - Administración Central
      - Administración Descentralizada
    - Gobiernos Territoriales
      - Gobiernos Autónomos Departamentales
      - Gobiernos Autónomos Municipales
      - Instituciones de Seguridad Social y Universidades
        - Instituciones de Seguridad Social
        - Universidades
      - Empresas Públicas No Financieras
        - Empresas Públicas
      - Sector Público Financiero
        - Instituciones Financieras Bancarias
  - Gobierno General
    - Administración Central
    - Administración Descentralizada
  - Gobiernos Territoriales
    - Gobiernos Autónomos Departamentales
    - Gobiernos Autónomos Municipales
    - Instituciones de Seguridad Social y Universidades
      - Instituciones de Seguridad Social
      - Universidades
  - Empresas Públicas No Financieras
    - Empresas Públicas
  - Sector Público Financiero
    - Instituciones Financieras Bancarias

### `unidad`

- En bolivianos; Base 1995
- En bolivianos de 2016

## De dónde viene

Cuadro `c03020205` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03020205.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Elaborado con datos del Instituto Nacional de Estadística (INE), Encuesta de Empleo, Salarios y Remuneraciones del Sector Público y Registros Administrativos del Sector Público y Privado.

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
