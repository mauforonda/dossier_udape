# Recaudación ordinaria del gravamen arancelario según administración aduanera

## Qué es

Datos mensuales de 2002 a 2025, en miles de bolivianos, por departamento. Las categorías del cuadro están en `concepto`.

|  |  |
| --- | --- |
| Periodo | 2002–2025, mensual |
| Unidad | En miles de bolivianos |
| Territorio más detallado | departamento |
| Filas | 17550 |
| Tema | macroeconómico / fiscal / recaudaciones del gravamen arancelario |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `mes` | integer | Mes (1 = enero, 12 = diciembre). Nulo: la fila no es de un mes en particular. |
| `departamento` | string | Departamento de Bolivia. |
| `concepto` | string | Categoría o concepto de la fila. |
| `concepto_ruta` | string | Ruta completa de `concepto` con los grupos que la contienen, separados por ' > '. Identifica la categoría sin ambigüedad cuando el nombre se repite. |
| `nivel` | integer | Nivel de profundidad en la jerarquía (1 = más general). |
| `valor` | number | Valor publicado (en miles de bolivianos). Nulo si la fuente no da un número. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |
| `oculta_en_fuente` | boolean | Verdadero si la fila existe en el archivo pero la web no la muestra; compruébela antes de sumarla. |

- Cada fila es un valor del cuadro, identificado por: `anio`, `mes`, `departamento`, `concepto`, `concepto_ruta`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Use `concepto_ruta` para filtrar sin ambigüedad cuando `concepto` se repite en distintos grupos.
- Para sumar, filtre `es_agregado = false`.
- Las filas con `departamento` nulo son del ámbito nacional (total o promedio publicado por la fuente); no las sume con las de los departamentos.
- Una fila con `mes` nulo es el valor del año (total, promedio o cierre, según el cuadro).

### Advertencias

- Cada «Sub-total» de una regional de la Aduana es la suma de las administraciones listadas antes de él, que pueden ser de otro departamento (por ejemplo, la Regional Oruro incluye Uyuni y Apacheta, en Potosí). Por eso la columna del departamento no sirve para obtener el subtotal de una regional.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Total»:

```sql
select anio, mes, valor
from 'datos/macroeconomico/fiscal/recaudacion_ordinaria_gravamen_arancelario_administracion_aduanera/datos.parquet'
where departamento is null
  and concepto_ruta = 'Total'
  and es_agregado = true
  and oculta_en_fuente = false
  and mes is not null
order by anio, mes;
```

Listar valores de `concepto_ruta`:

```sql
select distinct concepto_ruta, nivel
from 'datos/macroeconomico/fiscal/recaudacion_ordinaria_gravamen_arancelario_administracion_aduanera/datos.parquet'
order by 1;
```

## Categorías

### `concepto` y su jerarquía (`concepto_ruta`)

126 categorías. Se muestran 8 de 126; consulte los datos para ver el resto.

- Sub-total
  - Regional Santa Cruz
  - Regional La Paz
  - Regional Cochabamba
  - Regional Oruro
  - Regional Tarija
  - Regional Potosí
- Total

## De dónde viene

Cuadro `c01030502` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01030502.htm). Actualizado en la fuente el 2026-10-23; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Aduana Nacional de Bolivia (ANB).
- Fuente: Aduana Nacional (AN).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
