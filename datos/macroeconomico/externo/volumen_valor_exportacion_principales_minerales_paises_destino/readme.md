# Volumen y valor de la exportación de los principales minerales por países de destino

## Qué es

Datos anuales de 1989 a 2025, en volumen Kilos Finos y Valor en Miles de Dólares. Las categorías del cuadro están en `concepto`, `medida`.

|  |  |
| --- | --- |
| Periodo | 1989–2025, anual |
| Unidad | Volumen en Kilos Finos y Valor en Miles de Dólares |
| Territorio más detallado | país |
| Filas | 14161 |
| Tema | macroeconómico / externo / balanza comercial |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `seccion` | string | Sección de la hoja a la que pertenece la fila. Filtre por una sección en cada consulta. |
| `anio` | integer | Año (gestión). |
| `concepto` | string | Categoría o concepto de la fila. |
| `medida` | string | Encabezado de columna del cuadro: qué mide el valor. Los niveles se separan con ' > '. |
| `valor` | number | Valor publicado (volumen en Kilos Finos y Valor en Miles de Dólares). Nulo si la fuente no da un número. |
| `dato_faltante` | string | Por qué no hay número (según el símbolo de la fuente). Nulo cuando hay valor. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |

- Cada fila es un valor del cuadro, identificado por: `seccion`, `anio`, `concepto`, `medida`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Para sumar, filtre `es_agregado = false`.

### Notas al pie

Valen para todo el cuadro o para sus columnas.

- Datos actualizados desde la gestión 2010 por el Ministerio de Minería y Metalurgia.

### Definiciones y notas generales

- n.d. No Disponible
- n.d.: No disponible.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Total» (VALOR):

```sql
select anio, valor
from 'datos/macroeconomico/externo/volumen_valor_exportacion_principales_minerales_paises_destino/datos.parquet'
where seccion = 'VOLUMEN Y VALOR DE LA EXPORTACIÓN DE LOS PRINCIPALES MINERALES POR PAÍSES DE DESTINO'
  and concepto = 'Total'
  and medida = 'BÉLGICA > VALOR'
  and es_agregado = true
order by anio;
```

Comparar por `concepto` en 2025:

```sql
select concepto, valor
from 'datos/macroeconomico/externo/volumen_valor_exportacion_principales_minerales_paises_destino/datos.parquet'
where seccion = 'VOLUMEN Y VALOR DE LA EXPORTACIÓN DE LOS PRINCIPALES MINERALES POR PAÍSES DE DESTINO'
  and medida = 'BÉLGICA > VALOR'
  and not es_agregado
  and concepto is not null
  and anio = 2025
order by valor desc;
```

Listar valores de `concepto`:

```sql
select distinct concepto
from 'datos/macroeconomico/externo/volumen_valor_exportacion_principales_minerales_paises_destino/datos.parquet'
order by 1;
```

## Categorías

### `seccion`

- VOLUMEN Y VALOR DE LA EXPORTACIÓN DE LOS PRINCIPALES MINERALES POR PAÍSES DE DESTINO
- CAPÍTULO II Sector Externo VOLUMEN Y VALOR DE LA EXPORTACIÓN DE LOS PRINCIPALES MINERALES POR PAÍSES DE DESTINO

### `concepto`

53 valores. Para listarlos: `select distinct concepto from 'datos.parquet' order by 1;` (desde la carpeta del paquete).

### `medida`

64 valores. Para listarlos: `select distinct medida from 'datos.parquet' order by 1;` (desde la carpeta del paquete).

## De dónde viene

Cuadro `c01020214` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01020214.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Ministerio de Minería y Metalurgia (MMM).
- Fuente: Ministerio de Minería y Metalurgia (MMM). Continúa….

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
