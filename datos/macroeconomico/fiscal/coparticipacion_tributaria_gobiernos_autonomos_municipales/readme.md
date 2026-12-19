# Coparticipación tributaria de los gobiernos autónomos municipales por departamento - recursos participación popular

## Qué es

Datos anuales de 1988 a 2025, en millones de bolivianos, por departamento. Las categorías del cuadro están en `concepto`.

|  |  |
| --- | --- |
| Periodo | 1988–2025, anual |
| Unidad | En millones de bolivianos |
| Territorio más detallado | departamento |
| Filas | 380 |
| Tema | macroeconómico / fiscal / coparticipación tributaria |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `departamento` | string | Departamento de Bolivia. |
| `concepto` | string | Categoría o concepto de la fila. |
| `valor` | number | Valor publicado (en millones de bolivianos). Nulo si la fuente no da un número. |
| `preliminar` | boolean | Verdadero si la fuente marca el dato como preliminar y puede revisarlo. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |

- Cada fila es un valor del cuadro, identificado por: `anio`, `departamento`, `concepto`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Para sumar, filtre `es_agregado = false`.
- Las filas con `departamento` nulo son del ámbito nacional (total o promedio publicado por la fuente); no las sume con las de los departamentos.

### Notas al pie

Valen para todo el cuadro o para sus columnas.

- Los montos incluyen Impuesto al Valor Agregado (IVA) e Impuesto a las Transacciones (IT) de Yacimientos Petrolíferos Fiscales Bolivianos (YPFB). A partir del segundo semestre de 1994, se pone en vigencia la Ley de Participación Popular.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «TOTAL MUNICIPIOS»:

```sql
select anio, valor, preliminar
from 'datos/macroeconomico/fiscal/coparticipacion_tributaria_gobiernos_autonomos_municipales/datos.parquet'
where departamento is null
  and concepto = 'TOTAL MUNICIPIOS'
  and es_agregado = true
order by anio;
```

Listar valores de `concepto`:

```sql
select distinct concepto
from 'datos/macroeconomico/fiscal/coparticipacion_tributaria_gobiernos_autonomos_municipales/datos.parquet'
order by 1;
```

## Categorías

### `concepto`

- TOTAL MUNICIPIOS

## De dónde viene

Cuadro `c01030802` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01030802.htm). Actualizado en la fuente el 2026-10-23; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Ministerio de Economía y Finanzas Públicas (MEFP).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
