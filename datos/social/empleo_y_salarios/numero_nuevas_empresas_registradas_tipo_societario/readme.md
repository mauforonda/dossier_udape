# Número de nuevas empresas registradas según tipo societario

## Qué es

Datos anuales de 2005 a 2025, en número (según el título). Las categorías del cuadro están en `concepto`.

|  |  |
| --- | --- |
| Periodo | 2005–2025, anual |
| Unidad | Número (según el título) |
| Territorio más detallado | nacional |
| Filas | 215 |
| Tema | social / empleo y salarios / registro de empresas |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `concepto` | string | Categoría o concepto de la fila. |
| `valor` | integer | Valor publicado (número (según el título)). Nulo si la fuente no da un número. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |

- Cada fila es un valor del cuadro, identificado por: `anio`, `concepto`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Para sumar, filtre `es_agregado = false`.

### Definiciones y notas generales

- Nota. Corresponde a las empresas inscritas en el Registro de Comercio de Bolivia.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Total»:

```sql
select anio, valor
from 'datos/social/empleo_y_salarios/numero_nuevas_empresas_registradas_tipo_societario/datos.parquet'
where concepto = 'Total'
  and es_agregado = true
order by anio;
```

Comparar por `concepto` en 2025:

```sql
select concepto, valor
from 'datos/social/empleo_y_salarios/numero_nuevas_empresas_registradas_tipo_societario/datos.parquet'
where not es_agregado
  and concepto is not null
  and anio = 2025
order by valor desc;
```

Listar valores de `concepto`:

```sql
select distinct concepto
from 'datos/social/empleo_y_salarios/numero_nuevas_empresas_registradas_tipo_societario/datos.parquet'
order by 1;
```

## Categorías

### `concepto`

- Empresa Unipersonal
- Sociedad de Responsabilidad Limitada
- Sociedad Anónima
- Sucursal de Sociedad Constituida en el Extranjero
- Entidad financiera de la vivienda
- Sociedad en Comandita Simple
- Sociedad en Comandita por Acciones
- Sociedad Colectiva
- Sociedad Anónima Mixta
- Total
- Empresa Pública Departamental Mixta

## De dónde viene

Cuadro `c03020302` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03020302.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: FUNDEMPRESA (2005-2020).
- Fuente: Unidad de Registro de Comercio (2021-2025).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
