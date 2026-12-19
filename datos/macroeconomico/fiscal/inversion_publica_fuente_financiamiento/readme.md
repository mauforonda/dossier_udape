# Inversión pública por fuente de financiamiento

## Qué es

Datos anuales de 1990 a 2025, en miles de dólares. Las categorías del cuadro están en `concepto`.

|  |  |
| --- | --- |
| Periodo | 1990–2025, anual |
| Unidad | En miles de dólares |
| Territorio más detallado | nacional |
| Filas | 684 |
| Tema | macroeconómico / fiscal / inversión pública |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `concepto` | string | Categoría o concepto de la fila. |
| `concepto_ruta` | string | Ruta completa de `concepto` con los grupos que la contienen, separados por ' > '. Identifica la categoría sin ambigüedad cuando el nombre se repite. |
| `nivel` | integer | Nivel de profundidad en la jerarquía (1 = más general). |
| `valor` | number | Valor publicado (en miles de dólares). Nulo si la fuente no da un número. |
| `preliminar` | boolean | Verdadero si la fuente marca el dato como preliminar y puede revisarlo. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |
| `notas` | string | Identificadores de las notas al pie que se aplican a la fila, separados por comas. |

- Cada fila es un valor del cuadro, identificado por: `anio`, `concepto`, `concepto_ruta`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Use `concepto_ruta` para filtrar sin ambigüedad cuando `concepto` se repite en distintos grupos.
- Para sumar, filtre `es_agregado = false`.

### Notas al pie

La columna `notas` indica las filas que llevan cada nota marcada; las demás valen para todo el cuadro.

- A partir de 1992 se incluye la inversión del FIS.
- (2) Incluye estimación de Gobiernos Autónomos Municipales.
- (3) Incluye la ejecución de Gobiernos Autónomos Municipales.
- Desagregación presentada a partir de 1998.
- Incluye Otros Gobiernos, PL 480, Aportes de Beneficiarios, Donaciones Internas, Crédito interno, Patentes y Otros.
- El Impuesto Directo a los Hidrocarburos (IDH) se recauda desde el año 2005.
- Incluye donaciones HIPC II

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Recursos Externos»:

```sql
select anio, valor, preliminar
from 'datos/macroeconomico/fiscal/inversion_publica_fuente_financiamiento/datos.parquet'
where concepto_ruta = 'Recursos Externos'
  and es_agregado = true
order by anio;
```

Comparar por `concepto_ruta` en 2025:

```sql
select concepto_ruta, valor
from 'datos/macroeconomico/fiscal/inversion_publica_fuente_financiamiento/datos.parquet'
where not es_agregado
  and concepto_ruta is not null
  and anio = 2025
order by valor desc;
```

Listar valores de `concepto_ruta`:

```sql
select distinct concepto_ruta, nivel
from 'datos/macroeconomico/fiscal/inversion_publica_fuente_financiamiento/datos.parquet'
order by 1;
```

## Categorías

### `concepto` y su jerarquía (`concepto_ruta`)

19 categorías.

- Recursos Internos
- -TGN y TGN-Papeles
- - FFAL
- - DIFEM
- - DIFAD
- - Fondo de Compensación
- - Fondo Vial
- - Recursos Contravalor
- - Coparticipación IEHD
- - Impuesto Directo a los Hidrocarburos
- - Coparticipación Municipal
- - Regalías
- - Recursos Propios
- - Otros
- - Recursos Específicos de Municipios
- Recursos Externos
  - - Créditos
  - - Donaciones
- Total

## De dónde viene

Cuadro `c01030702` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01030702.htm). Actualizado en la fuente el 2026-10-23; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Ministerio de Planificación del Desarrollo (MPD) - Viceministerio de Inversión Pública y Financiamiento Externo (VIPFE).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
