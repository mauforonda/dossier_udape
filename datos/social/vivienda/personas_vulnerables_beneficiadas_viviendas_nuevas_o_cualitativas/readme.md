# Personas vulnerables beneficiadas con viviendas nuevas o cualitativas

## Qué es

Datos anuales de 2007 a 2025, en número, por departamento. Las categorías del cuadro están en `concepto`, `medida`.

|  |  |
| --- | --- |
| Periodo | 2007–2025, anual |
| Unidad | En número |
| Territorio más detallado | departamento |
| Filas | 753 |
| Tema | social / vivienda / vivienda y servicios básicos |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `departamento` | string | Departamento de Bolivia. |
| `concepto` | string | Categoría o concepto de la fila. |
| `medida` | string | Encabezado de columna del cuadro: qué mide el valor. Los niveles se separan con ' > '. |
| `valor` | integer | Valor publicado (en número). Nulo si la fuente no da un número. |
| `dato_faltante` | string | Por qué no hay número (según el símbolo de la fuente). Nulo cuando hay valor. |
| `preliminar` | boolean | Verdadero si la fuente marca el dato como preliminar y puede revisarlo. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |

- Cada fila es un valor del cuadro, identificado por: `anio`, `departamento`, `concepto`, `medida`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Para sumar, filtre `es_agregado = false`.
- Las filas con `departamento` nulo son del ámbito nacional (total o promedio publicado por la fuente); no las sume con las de los departamentos.

### Notas al pie

Valen para todo el cuadro o para sus columnas.

- La contabilización de la población vulnerable no es mutuamente excluyente.

### Definiciones y notas generales

- Nota: Vivienda nueva incluye viviendas construidas y reposición de viviendas por emergencia provocadas por desastres y comunidades urbanas.
- Vivienda cualitativa incluye mejoramiento, ampliación y renovación de viviendas.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Personas Adultas Mayores» (Beni):

```sql
select anio, valor, preliminar
from 'datos/social/vivienda/personas_vulnerables_beneficiadas_viviendas_nuevas_o_cualitativas/datos.parquet'
where departamento = 'Beni'
  and concepto = 'Personas Adultas Mayores'
  and medida is null
  and es_agregado = false
order by anio;
```

Comparar por `departamento` en 2025:

```sql
select departamento, valor
from 'datos/social/vivienda/personas_vulnerables_beneficiadas_viviendas_nuevas_o_cualitativas/datos.parquet'
where concepto = 'Personas Adultas Mayores'
  and medida is null
  and departamento is not null
  and anio = 2025
order by valor desc;
```

Listar valores de `concepto`:

```sql
select distinct concepto
from 'datos/social/vivienda/personas_vulnerables_beneficiadas_viviendas_nuevas_o_cualitativas/datos.parquet'
order by 1;
```

## Categorías

### `concepto`

- Personas con Discapacidad
- Personas Adultas Mayores
- Jefes de Hogar Jóvenes Comprendidos entre (16-28 años)
- Total

### `medida`

- Total
- Madres
- Padres

## De dónde viene

Cuadro `c03050109` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03050109.htm). Actualizado en la fuente el 2026-10-01; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Ministerio de Obras Públicas, Servicios y Vivienda (MOPSV).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
