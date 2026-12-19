# Comercio de Bolivia por regiones económicas

## Qué es

Datos anuales de 1995 a 2025, en millones de dólares. Las categorías del cuadro están en `pais`, `medida`.

|  |  |
| --- | --- |
| Periodo | 1995–2025, anual |
| Unidad | En millones de dólares |
| Territorio más detallado | nacional |
| Filas | 2597 |
| Tema | macroeconómico / externo / balanza comercial |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `pais` | string | Pais de la fila. |
| `pais_ruta` | string | Ruta completa de `pais` con los grupos que la contienen, separados por ' > '. Identifica la categoría sin ambigüedad cuando el nombre se repite. |
| `nivel` | integer | Nivel de profundidad en la jerarquía (1 = más general). |
| `medida` | string | Encabezado de columna del cuadro: qué mide el valor. Los niveles se separan con ' > '. |
| `valor` | number | Valor publicado (en millones de dólares). Nulo si la fuente no da un número. |
| `preliminar` | boolean | Verdadero si la fuente marca el dato como preliminar y puede revisarlo. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |
| `notas` | string | Identificadores de las notas al pie que se aplican a la fila, separados por comas. |

- Cada fila es un valor del cuadro, identificado por: `anio`, `pais`, `pais_ruta`, `medida`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Use `pais_ruta` para filtrar sin ambigüedad cuando `pais` se repite en distintos grupos.
- Para sumar, filtre `es_agregado = false`.

### Notas al pie

La columna `notas` indica las filas que llevan cada nota marcada; las demás valen para todo el cuadro.

- Incluye reexportaciones.
- (2) En mayo de 2004, se adhieren a la Unión Europea: República Checa, Estonia, Chipre, Letonia, Lituania, Hungría, Malta, Polonia, Eslovenia y Eslovaquia. En enero de 2007 se integran Bulgaria y Rumania, en total 27 países miembros.
- (3.1) La República Bolivariana de Venezuela se retira de la CAN en junio de 2006.
- (3.2) La República Bolivariana de Venezuela se retira de la CAN en junio de 2006 e ingresa a Mercosur en agosto de 2012.
- (4) Reino Unido, a partir del 2021, deja de ser parte de la Unión Europea (BREXIT).

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «COMUNIDAD ANDINA» (BALANZA COMERCIAL):

```sql
select anio, valor, preliminar
from 'datos/macroeconomico/externo/comercio_bolivia_regiones_economicas/datos.parquet'
where pais_ruta = 'COMUNIDAD ANDINA'
  and medida = 'BALANZA COMERCIAL'
  and es_agregado = true
order by anio;
```

Comparar por `pais_ruta` en 2025:

```sql
select pais_ruta, valor
from 'datos/macroeconomico/externo/comercio_bolivia_regiones_economicas/datos.parquet'
where medida = 'BALANZA COMERCIAL'
  and not es_agregado
  and pais_ruta is not null
  and anio = 2025
order by valor desc;
```

Listar valores de `pais_ruta`:

```sql
select distinct pais_ruta, nivel
from 'datos/macroeconomico/externo/comercio_bolivia_regiones_economicas/datos.parquet'
order by 1;
```

## Categorías

### `pais` y su jerarquía (`pais_ruta`)

34 categorías.

- COMUNIDAD ANDINA
  - Colombia
  - Perú
  - Ecuador
  - Venezuela
  - Bolivia (Reimportaciones)
- MERCOSUR
  - Argentina
  - Brasil
  - Paraguay
  - Uruguay
  - Venezuela
- Chile
- NAFTA
  - Canadá
  - Estados Unidos
  - México
- UNIÓN EUROPEA
  - Alemania
  - Bélgica
  - España
  - Francia
  - Holanda
  - Inglaterra
  - Italia
  - Resto
  - Paíaes Bajos (Holanda)
  - Reino Unido
  - Países Bajos
- Japón
- RESTO DEL MUNDO
- EFECTOS PERSONALES
- Total
- Venezuela

### `medida`

- EXPORTACIONES
- IMPORTACIONES
- BALANZA COMERCIAL

## De dónde viene

Cuadro `c01020205` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01020205.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Instituto Nacional de Estadística (INE).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
