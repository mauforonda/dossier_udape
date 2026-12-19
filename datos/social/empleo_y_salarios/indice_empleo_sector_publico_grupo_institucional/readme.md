# Índice de empleo del sector público según grupo institucional

## Qué es

Datos mensuales de 1996 a 2025, en base 1995. Las categorías del cuadro están en `concepto`.

|  |  |
| --- | --- |
| Periodo | 1996–2025, mensual |
| Unidad | Base 1995 |
| Territorio más detallado | nacional |
| Filas | 1350 |
| Tema | social / empleo y salarios / salarios y remuneraciones |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `mes` | integer | Mes (1 = enero, 12 = diciembre). Nulo: la fila no es de un mes en particular. |
| `concepto` | string | Categoría o concepto de la fila. |
| `concepto_ruta` | string | Ruta completa de `concepto` con los grupos que la contienen, separados por ' > '. Identifica la categoría sin ambigüedad cuando el nombre se repite. |
| `nivel` | integer | Nivel de profundidad en la jerarquía (1 = más general). |
| `valor` | integer | Valor publicado (base 1995). Nulo si la fuente no da un número. |
| `preliminar` | boolean | Verdadero si la fuente marca el dato como preliminar y puede revisarlo. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |

- Cada fila es un valor del cuadro, identificado por: `anio`, `mes`, `concepto`, `concepto_ruta`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Use `concepto_ruta` para filtrar sin ambigüedad cuando `concepto` se repite en distintos grupos.
- La unidad es relativa (porcentaje, índice, tasa, precio o promedio): no sume los valores entre filas.
- Una fila con `mes` nulo es el valor del año (total, promedio o cierre, según el cuadro).

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Sector Público»:

```sql
select anio, mes, valor, preliminar
from 'datos/social/empleo_y_salarios/indice_empleo_sector_publico_grupo_institucional/datos.parquet'
where concepto_ruta = 'Sector Público'
  and es_agregado = true
  and mes is not null
order by anio, mes;
```

Comparar por `concepto_ruta` en 2025, mes 12:

```sql
select concepto_ruta, valor
from 'datos/social/empleo_y_salarios/indice_empleo_sector_publico_grupo_institucional/datos.parquet'
where not es_agregado
  and concepto_ruta is not null
  and anio = 2025
  and mes = 12
order by valor desc;
```

Listar valores de `concepto_ruta`:

```sql
select distinct concepto_ruta, nivel
from 'datos/social/empleo_y_salarios/indice_empleo_sector_publico_grupo_institucional/datos.parquet'
order by 1;
```

## Categorías

### `concepto` y su jerarquía (`concepto_ruta`)

14 categorías.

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

## De dónde viene

Cuadro `c03020207` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03020207.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Elaborado con datos del Instituto Nacional de Estadística (INE), Encuesta de Empleo, Salarios y Remuneraciones del Sector Público y Registros Administrativos del Sector Público y Privado.

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
