# Emisión y recuperación de valores fiscales

## Qué es

Datos anuales de 1988 a 2010, en miles de bolivianos. Las categorías del cuadro están en `concepto`, `medida`.

|  |  |
| --- | --- |
| Periodo | 1988–2010, anual |
| Unidad | En miles de bolivianos |
| Territorio más detallado | nacional |
| Filas | 747 |
| Tema | macroeconómico / fiscal / emisión y recuperación de valores fiscales |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `concepto` | string | Categoría o concepto de la fila. |
| `concepto_ruta` | string | Ruta completa de `concepto` con los grupos que la contienen, separados por ' > '. Identifica la categoría sin ambigüedad cuando el nombre se repite. |
| `nivel` | integer | Nivel de profundidad en la jerarquía (1 = más general). |
| `medida` | string | Encabezado de columna del cuadro: qué mide el valor. Los niveles se separan con ' > '. |
| `valor` | number | Valor publicado (en miles de bolivianos). Nulo si la fuente no da un número. |
| `preliminar` | boolean | Verdadero si la fuente marca el dato como preliminar y puede revisarlo. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |
| `notas` | string | Identificadores de las notas al pie que se aplican a la fila, separados por comas. |

- Cada fila es un valor del cuadro, identificado por: `anio`, `concepto`, `concepto_ruta`, `medida`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Use `concepto_ruta` para filtrar sin ambigüedad cuando `concepto` se repite en distintos grupos.
- Para sumar, filtre `es_agregado = false`.

### Notas al pie

La columna `notas` indica las filas que llevan cada nota marcada; las demás valen para todo el cuadro.

- (1) Incluye CENOCREN-YPFB.
- (2) Incluye NOCREMINFIN PUB Y PRIV.
- (3) Incluye CEDEIM y CENOCREF.

### Definiciones y notas generales

- NOTA: CRA = CERTIFICADO DE REINTEGRO ARANCELARIO
- EMISIÓN Y RECUPERACIÓN DE VALORES FISCALES
- (En miles de bolivianos) (1988-2010)

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Emisión» (Total):

```sql
select anio, valor, preliminar
from 'datos/macroeconomico/fiscal/emision_recuperacion_valores_fiscales/datos.parquet'
where concepto_ruta = 'Emisión'
  and medida = 'Total'
  and es_agregado = true
order by anio;
```

Listar valores de `concepto_ruta`:

```sql
select distinct concepto_ruta, nivel
from 'datos/macroeconomico/fiscal/emision_recuperacion_valores_fiscales/datos.parquet'
order by 1;
```

## Categorías

### `concepto` y su jerarquía (`concepto_ruta`)

7 categorías.

- Emisión
  - Renta Interna
  - Renta Aduanera
- Recuperación
  - Renta Interna
  - Renta Aduanera
- Emisión Neta

### `medida`

- CRA
- CENOCREN
- CERTEX Y NOCRE'S
- BTR
- OTROS
- Total

## De dónde viene

Cuadro `c01030601` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01030601.htm). Actualizado en la fuente el 2025-02-04; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Ministerio de Economía y Finanzas Públicas (MEFP).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
