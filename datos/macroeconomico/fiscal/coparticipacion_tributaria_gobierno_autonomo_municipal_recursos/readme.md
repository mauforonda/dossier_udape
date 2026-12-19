# Coparticipación tributaria por gobierno autónomo municipal - recursos participación popular

## Qué es

Datos anuales de 1994 a 2025, en millones de bolivianos, por departamento y municipio. Las categorías del cuadro están en `concepto`.

|  |  |
| --- | --- |
| Periodo | 1994–2025, anual |
| Unidad | En millones de bolivianos |
| Territorio más detallado | municipio |
| Filas | 67776 |
| Tema | macroeconómico / fiscal / coparticipación tributaria |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `departamento` | string | Departamento de Bolivia. |
| `municipio` | string | Municipio o autonomía indígena, con el nombre que usa la fuente. |
| `concepto` | string | Categoría o concepto de la fila. |
| `concepto_ruta` | string | Ruta completa de `concepto` con los grupos que la contienen, separados por ' > '. Identifica la categoría sin ambigüedad cuando el nombre se repite. |
| `nivel` | integer | Nivel de profundidad en la jerarquía (1 = más general). |
| `valor` | number | Valor publicado (en millones de bolivianos). Nulo si la fuente no da un número. |
| `dato_faltante` | string | Por qué no hay número (según el símbolo de la fuente). Nulo cuando hay valor. |
| `preliminar` | boolean | Verdadero si la fuente marca el dato como preliminar y puede revisarlo. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |
| `notas` | string | Identificadores de las notas al pie que se aplican a la fila, separados por comas. |

- Cada fila es un valor del cuadro, identificado por: `anio`, `departamento`, `municipio`, `concepto`, `concepto_ruta`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Use `concepto_ruta` para filtrar sin ambigüedad cuando `concepto` se repite en distintos grupos.
- Para sumar, filtre `es_agregado = false`.
- `departamento` nulo: con `es_agregado = true` es un total o promedio; con `es_agregado = false` es una partida sin departamento asignado, que forma parte de las sumas.

### Notas al pie

La columna `notas` indica las filas que llevan cada nota marcada; las demás valen para todo el cuadro.

- (1) Los datos corresponden de julio-diciembre.
- (2) Municipios creados en la gestión 2005.
- (3) A partir de 2017 este municipio se constituye en Gobierno Autónomo Indígena Originario Campesino Charagua Iyambae (GAIOC Charagua Iyambae).
- (4) A partir de 2018 se desprende de este municipio el Gobierno Autónomo Indígena Originario Campesino del Territorio de Raqaypampa(GAIOC de Raqaypampa).
- (5) A partir de 2018 este municipio se constituye en Gobierno Autónomo Indígena Originario Campesino de Uru Chipaya (GAIOC de Uru Chipaya).
- (6) A partir de 2021 este municipio se constituye en Gobierno Autónomo Indígena Originario Campesino de Salinas (GAIOC de Salinas).
- (7) A partir de mayo 2021 este municipio se constituye en Gobierno Autónomo Indígena Guaraní Kereimba Iyaambae (GAIOC Guaraní Kereimba Iyaambae).
- (8) A partir de junio 2021 se desprende del Gobierno Autónomo Municipal de Colquechaca el Gobierno Autónomo Municipal de San Pedro de Macha.
- (9) A partir de septiembre de 2022, se desprende del Municipio de Tomave el Gobierno Autónomo Indígena Originario Campesino de Jatun Ayllu Yura.
- (10) A partir de 2024 el GAM de Huacaya consolida su conversión al GAIOC Territorio Indigena Originario Campesino Guaraní Chaqueño de Huacaya.

### Definiciones y notas generales

- n.d.: No disponible.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Beni»:

```sql
select anio, valor, preliminar
from 'datos/macroeconomico/fiscal/coparticipacion_tributaria_gobierno_autonomo_municipal_recursos/datos.parquet'
where departamento = 'Beni'
  and municipio is null
  and concepto_ruta is null
  and es_agregado = true
order by anio;
```

Comparar por `departamento` en 2025:

```sql
select departamento, valor
from 'datos/macroeconomico/fiscal/coparticipacion_tributaria_gobierno_autonomo_municipal_recursos/datos.parquet'
where concepto_ruta is null
  and municipio is null
  and departamento is not null
  and anio = 2025
order by valor desc;
```

Listar valores de `concepto_ruta`:

```sql
select distinct concepto_ruta, nivel
from 'datos/macroeconomico/fiscal/coparticipacion_tributaria_gobierno_autonomo_municipal_recursos/datos.parquet'
order by 1;
```

## Categorías

### `concepto`

237 valores. Para listarlos: `select distinct concepto from 'datos.parquet' order by 1;` (desde la carpeta del paquete).

## De dónde viene

Cuadro `c01030801` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01030801.htm). Actualizado en la fuente el 2026-10-23; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Ministerio de Economía y Finanzas Públicas (MEFP) - Dirección General de Contabilidad Fiscal.

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
