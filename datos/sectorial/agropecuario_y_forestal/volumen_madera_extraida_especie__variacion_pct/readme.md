# Volumen de madera extraída, según especie

## Qué es

Datos anuales de 1999 a 2025, en variación porcentual con relación al período anterior. Las categorías del cuadro están en `concepto`.

|  |  |
| --- | --- |
| Periodo | 1999–2025, anual |
| Unidad | Variación porcentual con relación al período anterior |
| Territorio más detallado | nacional |
| Filas | 1242 |
| Tema | sectorial / agropecuario y forestal / actividad agropecuario y forestal |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `concepto` | string | Categoría o concepto de la fila. |
| `valor` | number | Valor publicado (variación porcentual con relación al período anterior). Nulo si la fuente no da un número. |
| `dato_faltante` | string | Por qué no hay número (según el símbolo de la fuente). Nulo cuando hay valor. |
| `preliminar` | boolean | Verdadero si la fuente marca el dato como preliminar y puede revisarlo. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |

- Cada fila es un valor del cuadro, identificado por: `anio`, `concepto`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- La unidad es relativa (porcentaje, índice, tasa, precio o promedio): no sume los valores entre filas.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Total»:

```sql
select anio, valor, preliminar
from 'datos/sectorial/agropecuario_y_forestal/volumen_madera_extraida_especie__variacion_pct/datos.parquet'
where concepto = 'Total'
  and es_agregado = true
order by anio;
```

Comparar por `concepto` en 2025:

```sql
select concepto, valor
from 'datos/sectorial/agropecuario_y_forestal/volumen_madera_extraida_especie__variacion_pct/datos.parquet'
where not es_agregado
  and concepto is not null
  and anio = 2025
order by valor desc;
```

Listar valores de `concepto`:

```sql
select distinct concepto
from 'datos/sectorial/agropecuario_y_forestal/volumen_madera_extraida_especie__variacion_pct/datos.parquet'
order by 1;
```

## Categorías

### `concepto`

46 valores. Para listarlos: `select distinct concepto from 'datos.parquet' order by 1;` (desde la carpeta del paquete).

## De dónde viene

Cuadro `c02040116` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c02040116.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Autoridad de Fiscalización y Control Social de Bosques y Tierras (ABT).
- Fuente: Instituto Nacional de Estadística (INE) - Autoridad de Fiscalización y Control Social de Bosques y Tierras (ABT).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
