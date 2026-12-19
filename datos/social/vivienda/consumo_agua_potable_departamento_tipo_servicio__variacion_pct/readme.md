# Consumo de agua potable, según departamento y tipo de servicio

## Qué es

Datos anuales de 1991 a 2024, en variación porcentual con relación al período anterior, por departamento. Las categorías del cuadro están en `concepto`.

|  |  |
| --- | --- |
| Periodo | 1991–2024, anual |
| Unidad | Variación porcentual con relación al período anterior |
| Territorio más detallado | departamento |
| Filas | 1394 |
| Tema | social / vivienda / vivienda y servicios básicos |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `departamento` | string | Departamento de Bolivia. |
| `concepto` | string | Categoría o concepto de la fila. |
| `concepto_ruta` | string | Ruta completa de `concepto` con los grupos que la contienen, separados por ' > '. Identifica la categoría sin ambigüedad cuando el nombre se repite. |
| `nivel` | integer | Nivel de profundidad en la jerarquía (1 = más general). |
| `valor` | number | Valor publicado (variación porcentual con relación al período anterior). Nulo si la fuente no da un número. |
| `dato_faltante` | string | Por qué no hay número (según el símbolo de la fuente). Nulo cuando hay valor. |
| `preliminar` | boolean | Verdadero si la fuente marca el dato como preliminar y puede revisarlo. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |
| `notas` | string | Identificadores de las notas al pie que se aplican a la fila, separados por comas. |

- Cada fila es un valor del cuadro, identificado por: `anio`, `departamento`, `concepto`, `concepto_ruta`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Use `concepto_ruta` para filtrar sin ambigüedad cuando `concepto` se repite en distintos grupos.
- La unidad es relativa (porcentaje, índice, tasa, precio o promedio): no sume los valores entre filas.
- `departamento` nulo: con `es_agregado = true` es un total o promedio; con `es_agregado = false` es una partida sin departamento asignado, que forma parte de las sumas.

### Notas al pie

La columna `notas` indica las filas que llevan cada nota marcada; las demás valen para todo el cuadro.

- (*) Añade la categoria pileta pública.

### Definiciones y notas generales

- n.d.: No disponible.
- Nota: A partir del 2014 se consideran a 21 Entidades Prestadoras de Servicios de Agua Potable y Alcantarillado Sanitario (EPSA) de seguimiento regulatorio, de las cuales 18 EPSA reportan para los años 2020 y 2021.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Cochabamba»:

```sql
select anio, valor, preliminar
from 'datos/social/vivienda/consumo_agua_potable_departamento_tipo_servicio__variacion_pct/datos.parquet'
where departamento = 'Cochabamba'
  and concepto_ruta is null
  and es_agregado = true
order by anio;
```

Comparar por `departamento` en 2024:

```sql
select departamento, valor
from 'datos/social/vivienda/consumo_agua_potable_departamento_tipo_servicio__variacion_pct/datos.parquet'
where concepto_ruta is null
  and departamento is not null
  and anio = 2024
order by valor desc;
```

Listar valores de `concepto_ruta`:

```sql
select distinct concepto_ruta, nivel
from 'datos/social/vivienda/consumo_agua_potable_departamento_tipo_servicio__variacion_pct/datos.parquet'
order by 1;
```

## Categorías

### `concepto` y su jerarquía (`concepto_ruta`)

25 categorías.

- Total
- SUCRE
  - Doméstico
  - Comercial
  - Industrial
  - Estatal
- Doméstico
- Comercial
- Industrial
- Estatal
- SANTA CRUZ DE LA SIERRA
  - Doméstico
  - Comercial
  - Industrial
  - Estatal
- TRINIDAD
  - Doméstico
  - Comercial
  - Industrial
  - Estatal
- COBIJA
  - Doméstico
  - Comercial
  - Industrial
  - Estatal

## De dónde viene

Cuadro `c03050105` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03050105.htm). Actualizado en la fuente el 2026-10-19; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Instituto Nacional de Estadística (INE).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
