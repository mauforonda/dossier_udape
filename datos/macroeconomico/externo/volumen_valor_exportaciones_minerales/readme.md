# Volumen y valor de exportaciones de minerales

## Qué es

Datos anuales de 1987 a 2025, en Toneladas Métricas Finas y Miles de Dólares. Las categorías del cuadro están en `concepto`, `medida`.

|  |  |
| --- | --- |
| Periodo | 1987–2025, anual |
| Unidad | En Toneladas Métricas Finas y Miles de Dólares |
| Territorio más detallado | nacional |
| Filas | 2753 |
| Tema | macroeconómico / externo / balanza comercial |
| Detalle que declara la fuente | (En toneladas métricas finas y valor en miles de dólares) (1987 - 2025) |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `concepto` | string | Categoría o concepto de la fila. |
| `concepto_ruta` | string | Ruta completa de `concepto` con los grupos que la contienen, separados por ' > '. Identifica la categoría sin ambigüedad cuando el nombre se repite. |
| `nivel` | integer | Nivel de profundidad en la jerarquía (1 = más general). |
| `medida` | string | Encabezado de columna del cuadro: qué mide el valor. Los niveles se separan con ' > '. |
| `valor` | number | Valor publicado (en Toneladas Métricas Finas y Miles de Dólares). Nulo si la fuente no da un número. |
| `dato_faltante` | string | Por qué no hay número (según el símbolo de la fuente). Nulo cuando hay valor. |
| `preliminar` | boolean | Verdadero si la fuente marca el dato como preliminar y puede revisarlo. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |

- Cada fila es un valor del cuadro, identificado por: `anio`, `concepto`, `concepto_ruta`, `medida`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Use `concepto_ruta` para filtrar sin ambigüedad cuando `concepto` se repite en distintos grupos.
- Para sumar, filtre `es_agregado = false`.

### Advertencias

- En 1991 la fuente publica para «Plomo» un valor de 10.909,0, pero su detalle (concentrado 8.611,8 y metálico 74,0) suma 8.685,8. El volumen sí cuadra.
- En «Plomo» el valor publicado difiere de la suma de su detalle en: 1991.

### Notas al pie

Valen para todo el cuadro o para sus columnas.

- Datos actualizados desde la gestión 2010 por el Ministerio de Minería y Metalurgia.

### Definiciones y notas generales

- n.d: no disponible.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Antimonio» (Valor):

```sql
select anio, valor, preliminar
from 'datos/macroeconomico/externo/volumen_valor_exportaciones_minerales/datos.parquet'
where concepto_ruta = 'Antimonio'
  and medida = 'Valor'
  and es_agregado = true
order by anio;
```

Comparar por `concepto_ruta` en 2025:

```sql
select concepto_ruta, valor
from 'datos/macroeconomico/externo/volumen_valor_exportaciones_minerales/datos.parquet'
where medida = 'Valor'
  and not es_agregado
  and concepto_ruta is not null
  and anio = 2025
order by valor desc;
```

Listar valores de `concepto_ruta`:

```sql
select distinct concepto_ruta, nivel
from 'datos/macroeconomico/externo/volumen_valor_exportaciones_minerales/datos.parquet'
order by 1;
```

## Categorías

### `concepto` y su jerarquía (`concepto_ruta`)

47 categorías.

- Estaño
  - Concentrado
  - Metálico
- Plomo
  - Concentrado
  - Metálico
- Zinc
  - Concentrado
  - Metálico
- Plata
  - Concentrada
  - Metálica
- Wólfram
- Cobre
  - Concentrado
  - Metálico
- Antimonio
  - Concentrado
  - Aleación
  - Metálico
- Oro
  - Concentrado
  - Metálico
- Hierro
- Azufre
- Baritina
- Trióxido Arsénico
- Ulexita
- Mármol
- Piedra Pizarra
- Tantalita
- Ácido Bórico
- Bórax
- Piedra Caliza
- Sal Natural
- Otros
- Total
- Carbonato de Litio
- Manganeso
- Bismuto
- Aleaciones
- Trióxido de Arsénico
- Sal
- Amatista
- Ametrino
- Yeso
- Cloruro de Potasio

### `medida`

- Volumen
- Valor

## De dónde viene

Cuadro `c01020213` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01020213.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Ministerio de Minería y Metalurgia (MMM).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
