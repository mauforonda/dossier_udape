# Inversión pública por sectores

## Qué es

Datos anuales de 1990 a 2025, en miles de dólares. Las categorías del cuadro están en `sector`, `medida`.

|  |  |
| --- | --- |
| Periodo | 1990–2025, anual |
| Unidad | En miles de dólares |
| Territorio más detallado | nacional |
| Filas | 1612 |
| Tema | macroeconómico / fiscal / inversión pública |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `sector` | string | Sector de la fila. |
| `sector_ruta` | string | Ruta completa de `sector` con los grupos que la contienen, separados por ' > '. Identifica la categoría sin ambigüedad cuando el nombre se repite. |
| `nivel` | integer | Nivel de profundidad en la jerarquía (1 = más general). |
| `medida` | string | Encabezado de columna del cuadro: qué mide el valor. Los niveles se separan con ' > '. |
| `valor` | number | Valor publicado (en miles de dólares). Nulo si la fuente no da un número. |
| `preliminar` | boolean | Verdadero si la fuente marca el dato como preliminar y puede revisarlo. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |
| `notas` | string | Identificadores de las notas al pie que se aplican a la fila, separados por comas. |

- Cada fila es un valor del cuadro, identificado por: `anio`, `sector`, `sector_ruta`, `medida`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Use `sector_ruta` para filtrar sin ambigüedad cuando `sector` se repite en distintos grupos.
- Para sumar, filtre `es_agregado = false`.

### Notas al pie

La columna `notas` indica las filas que llevan cada nota marcada; las demás valen para todo el cuadro.

- A partir de 1992 se incluye la inversión del FIS.
- (2) Incluye estimación de Gobiernos Autónomos Municipales.
- (3) Incluye la ejecución de Gobiernos Autónomos Municipales.

### Definiciones y notas generales

- INVERSIÓN PÚBLICA POR SECTORES (1)
- (En miles de dólares) (1996-2001)
- Nota: 1. A partir de 2015 el sector productivo está compuesto por Agropecuario, Minero, Industria, Hidrocarburos, Turismo y Energía. 2. A partir de 2015, Seguridad Social se separa de Salud.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «INFRAESTRUCTURA» (Ejec.):

```sql
select anio, valor, preliminar
from 'datos/macroeconomico/fiscal/inversion_publica_sectores/datos.parquet'
where sector_ruta = 'INFRAESTRUCTURA'
  and medida = 'Ejec.'
  and es_agregado = true
order by anio;
```

Comparar por `sector_ruta` en 2025:

```sql
select sector_ruta, valor
from 'datos/macroeconomico/fiscal/inversion_publica_sectores/datos.parquet'
where medida = 'Ejec.'
  and not es_agregado
  and sector_ruta is not null
  and anio = 2025
order by valor desc;
```

Listar valores de `sector_ruta`:

```sql
select distinct sector_ruta, nivel
from 'datos/macroeconomico/fiscal/inversion_publica_sectores/datos.parquet'
order by 1;
```

## Categorías

### `sector` y su jerarquía (`sector_ruta`)

45 categorías.

- EXTRACTIVOS
  - Minería
  - Hidrocarburos
- APOYO A LA PRODUCCIÓN
  - Agropecuario
  - Industria
  - Multisectorial
  - OTROS
  - Industria y Turismo
- INFRAESTRUCTURA
  - Transportes
  - Energía
  - Comunicaciones
  - Recursos Hídricos
- SOCIALES
  - Salud
  - Educación y Cultura
  - Saneamiento Básico
  - Urbanismo y Vivienda
  - Educación
  - Seguro Social
  - Cultura
  - Deportes
- Total
- OTROS
  - Comercio y Finanzas
  - Justicia y Policía
  - Defensa Nacional
  - Administración General
  - Recursos Naturales y Medio Ambiente
- PRODUCTIVOS
  - Agropecuario
  - Minero
  - Industria
  - Hidrocarburos
  - Turismo
  - Energía
- MULTISECTORIALES
  - Comercio y Finanzas
  - Administración General
  - Orden Público y Seguridad Ciudadana
  - Defensa Nacional
  - Multisectorial
  - Medio Ambiente
  - Justicia

### `medida`

- Progr.
- Ejec.

## De dónde viene

Cuadro `c01030701` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01030701.htm). Actualizado en la fuente el 2026-10-23; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Ministerio de Planificación del Desarrollo (MPD) - Viceministerio de Inversión Pública y Financiamiento Externo (VIPFE).
- Fuente: Ministerio de Planificación del Desarrollo (MPD) - Viceministerio de Inversión Pública y Financiamiento Externo (VIPFE). Continúa…..

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
