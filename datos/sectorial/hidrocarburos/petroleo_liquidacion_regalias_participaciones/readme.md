# Petróleo: liquidación de regalías y participaciones

## Qué es

Datos anuales de 1997 a 2025, en miles de dólares, por departamento. Las categorías del cuadro están en `concepto`.

|  |  |
| --- | --- |
| Periodo | 1997–2025, anual |
| Unidad | En miles de dólares |
| Territorio más detallado | departamento |
| Filas | 384 |
| Tema | sectorial / hidrocarburos / actividad hidrocarburos |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `departamento` | string | Departamento de Bolivia. |
| `concepto` | string | Categoría o concepto de la fila. |
| `concepto_ruta` | string | Ruta completa de `concepto` con los grupos que la contienen, separados por ' > '. Identifica la categoría sin ambigüedad cuando el nombre se repite. |
| `nivel` | integer | Nivel de profundidad en la jerarquía (1 = más general). |
| `valor` | number | Valor publicado (en miles de dólares). Nulo si la fuente no da un número. |
| `dato_faltante` | string | Por qué no hay número (según el símbolo de la fuente). Nulo cuando hay valor. |
| `preliminar` | boolean | Verdadero si la fuente marca el dato como preliminar y puede revisarlo. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |
| `notas` | string | Identificadores de las notas al pie que se aplican a la fila, separados por comas. |

- Cada fila es un valor del cuadro, identificado por: `anio`, `departamento`, `concepto`, `concepto_ruta`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Use `concepto_ruta` para filtrar sin ambigüedad cuando `concepto` se repite en distintos grupos.
- Para sumar, filtre `es_agregado = false`.
- `departamento` nulo: con `es_agregado = true` es un total o promedio; con `es_agregado = false` es una partida sin departamento asignado, que forma parte de las sumas.

### Notas al pie

La columna `notas` indica las filas que llevan cada nota marcada; las demás valen para todo el cuadro.

- De conformidad con el D. S. N° 24577 (abril 1997) , D.S. Nº 28222 (junio 2005), D.S. Nº 28223 (junio 2005) y D.S. Nº 29528 (abril 2008).
- (2.1) Durante la vigencia de la Ley N° 1689 la participación del T.G.N. provino del 13% más un porcentaje variable (aproximadamente 32%) del valor en punto de fiscalización de la producción de los campos denominados existentes. Desde la promulgación de la Ley N° 3058 el 6% correspondiente a Y.P.F.B. hasta entonces pasa al T.G.N.
- (2.2) Durante la vigencia de la Ley N° 1689 la participación del T.G.N. provino del 13% más un porcentaje variable (aproximadamente 32%) del valor en punto de fiscalización de la producción de los campos denominados existentes. Desde la promulgación de la Ley N° 3058 el 6% correspondiente a Y.P.F.B. desde entonces pasa al T.G.N.
- (3.1) La participación de Y.P.F.B. fue de 6% (1/3 del 18% recaudado por regalías) hasta mayo 2005. Entre mayo 2006 y mayo 2007 la participación de Y.P.F.B. provino del 32% de los ingresos de Sabalo y San Alberto. A partir de mayo 2007 la participación de Y.P.F.B. proviene de la distribución de utilidades emergentes de los contratos de operación.
- (3.2) Para la Participación de YPFB, se aplicó un cálculo prorrateado por cada producto con base en el monto total de la participación de YPFB.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «TOTAL ESTADO (C+D)»:

```sql
select anio, valor, preliminar
from 'datos/sectorial/hidrocarburos/petroleo_liquidacion_regalias_participaciones/datos.parquet'
where departamento is null
  and concepto_ruta = 'TOTAL ESTADO (C+D)'
  and es_agregado = true
order by anio;
```

Listar valores de `concepto_ruta`:

```sql
select distinct concepto_ruta, nivel
from 'datos/sectorial/hidrocarburos/petroleo_liquidacion_regalias_participaciones/datos.parquet'
order by 1;
```

## Categorías

### `concepto` y su jerarquía (`concepto_ruta`)

10 categorías.

- TOTAL ESTADO (C+D)
  - C. TOTAL REGALÍAS (11% + 1%) (A+B)
    - A. TOTAL REGALÍA 11%
    - B. TOTAL REGALÍA NAL.COMPENSATORIA 1%
  - D. TOTAL PARTICIPACIONES T.G.N. - Y.P.F.B.
    - PARTICIPACIÓN T.G.N.
    - PARTICIPACIÓN Y.P.F.B.
  - D. TOTAL PARTICIPACIONES T.G.N.
    - PARTICIPACIÓN T.G.N.
    - PARTICIPACIÓN Y.P.F.B.

## De dónde viene

Cuadro `c02020105` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c02020105.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Ministerio de Hidrocarburos y Energías (MHE).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
