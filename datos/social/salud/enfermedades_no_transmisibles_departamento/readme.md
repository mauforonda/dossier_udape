# Enfermedades no transmisibles, según departamento

## Qué es

Datos anuales de 2010 a 2025, por departamento. Las categorías del cuadro están en `concepto`, `medida`.

|  |  |
| --- | --- |
| Periodo | 2010–2025, anual |
| Unidad | No declarada por la fuente; vea el título |
| Territorio más detallado | departamento |
| Filas | 1050 |
| Tema | social / salud / enfermedades no transmisibles |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `departamento` | string | Departamento de Bolivia. |
| `concepto` | string | Categoría o concepto de la fila. |
| `medida` | string | Encabezado de columna del cuadro: qué mide el valor. Los niveles se separan con ' > '. |
| `valor` | integer | Valor publicado. Nulo si la fuente no da un número. |
| `dato_faltante` | string | Por qué no hay número (según el símbolo de la fuente). Nulo cuando hay valor. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |
| `notas` | string | Identificadores de las notas al pie que se aplican a la fila, separados por comas. |

- Cada fila es un valor del cuadro, identificado por: `anio`, `departamento`, `concepto`, `medida`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Para sumar, filtre `es_agregado = false`.
- `departamento` nulo: con `es_agregado = true` es un total o promedio; con `es_agregado = false` es una partida sin departamento asignado, que forma parte de las sumas.

### Notas al pie

La columna `notas` indica las filas que llevan cada nota marcada; las demás valen para todo el cuadro.

- (1.1) Corresponde a la Prevalencia de la Diabetes Mellitus 1 y 2 en todas sus formas.
- En la gestión 2019 no se presenta información completa para las Enfermedades No transmisibles, toda vez que, el Ministerio de Salud y Deportes dio de baja el formulario que generaba dicha información, sin embargo, a partir del año 2020 nuevamente se retoma el uso del formulario.

### Definiciones y notas generales

- n.d.: No disponible.
- Nota: La prevalencia mide cuántas personas (nuevos y antiguos) tienen una enfermedad no transmisible en un periodo o momento específico, en relación con la población total.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie del total nacional:

```sql
select anio, valor
from 'datos/social/salud/enfermedades_no_transmisibles_departamento/datos.parquet'
where departamento is null
  and concepto is null
  and medida is null
  and es_agregado = true
order by anio;
```

Comparar por `departamento` en 2025:

```sql
select departamento, valor
from 'datos/social/salud/enfermedades_no_transmisibles_departamento/datos.parquet'
where concepto is null
  and medida is null
  and departamento is not null
  and anio = 2025
order by valor desc;
```

Listar valores de `concepto`:

```sql
select distinct concepto
from 'datos/social/salud/enfermedades_no_transmisibles_departamento/datos.parquet'
order by 1;
```

## Categorías

### `concepto`

- Total
- Hipertensión
- Diabetes
- Cardiovascular
- Reumática

### `medida`

- Abuso de Alcohol
- Hábito de Fumar
- Episodios Depresivos / Ansiedad
- Trastornos de Comportamiento y Consumo de Sustancias Psicoactivas
- Epilepsias o Convulsiones
- Número de casos > Sobrepeso
- Número de casos > Hipertensión
- Número de casos > Diabetes
- Número de casos > Cardiovascular
- Número de casos > Reumática
- Sobrepeso

## De dónde viene

Cuadro `c03040402` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03040402.htm). Actualizado en la fuente el 2026-10-01; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Ministerio de Salud y Deportes (MSyD).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
