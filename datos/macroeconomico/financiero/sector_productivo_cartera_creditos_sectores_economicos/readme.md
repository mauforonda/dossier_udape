# Sector productivo - cartera de créditos por sectores económicos

## Qué es

Datos anuales de 2005 a 2025, en millones de bolivianos. Las categorías del cuadro están en `sector`.

|  |  |
| --- | --- |
| Periodo | 2005–2025, anual |
| Unidad | En millones de bolivianos |
| Territorio más detallado | nacional |
| Filas | 231 |
| Tema | macroeconómico / financiero / créditos productivos |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `sector` | string | Sector de la fila. |
| `valor` | number | Valor publicado (en millones de bolivianos). Nulo si la fuente no da un número. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |
| `notas` | string | Identificadores de las notas al pie que se aplican a la fila, separados por comas. |

- Cada fila es un valor del cuadro, identificado por: `anio`, `sector`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Para sumar, filtre `es_agregado = false`.

### Notas al pie

La columna `notas` indica las filas que llevan cada nota marcada; las demás valen para todo el cuadro.

- (*) A partir de 07.2015, se consideran como crédito productivo, los créditos al sector turismo y a la producción intelectual.

### Definiciones y notas generales

- Nota: A partir de 04.2023, no se considera al ex Banco Fassil S.A. considerando que fue intervenido según lo dispuesto en la Resolución ASFI/539/2023 de 25.04.2023.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Total»:

```sql
select anio, valor
from 'datos/macroeconomico/financiero/sector_productivo_cartera_creditos_sectores_economicos/datos.parquet'
where sector = 'Total'
  and es_agregado = true
order by anio;
```

Comparar por `sector` en 2025:

```sql
select sector, valor
from 'datos/macroeconomico/financiero/sector_productivo_cartera_creditos_sectores_economicos/datos.parquet'
where not es_agregado
  and sector is not null
  and anio = 2025
order by valor desc;
```

Listar valores de `sector`:

```sql
select distinct sector
from 'datos/macroeconomico/financiero/sector_productivo_cartera_creditos_sectores_economicos/datos.parquet'
order by 1;
```

## Categorías

### `sector`

- Agricultura y Ganadería
- Caza, Silvicultura y Pesca
- Extracción de Petróleo Crudo y Gas Natural
- Minerales Metálicos y No Metálicos
- Industria Manufacturera
- Producción y Distribución de Energía Eléctrica y Gas
- Construcción
- Turismo
- Producción Intelectual
- Maquinaria agrícola y vehículos automotores eléctricos e híbridos
- Total

## De dónde viene

Cuadro `c01060601` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01060601.htm). Actualizado en la fuente el 2026-11-18; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Autoridad de Supervisión del Sistema Financiero (ASFI).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
