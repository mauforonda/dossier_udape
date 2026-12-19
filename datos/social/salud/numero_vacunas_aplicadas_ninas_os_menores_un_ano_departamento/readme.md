# Número de vacunas aplicadas a niñas(os) menores de un año, según departamento

## Qué es

Datos anuales de 1996 a 2025, en número (según el título), por departamento. Las categorías del cuadro están en `concepto`.

|  |  |
| --- | --- |
| Periodo | 1996–2025, anual |
| Unidad | Número (según el título) |
| Territorio más detallado | departamento |
| Filas | 1378 |
| Tema | social / salud / servicios en salud |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `departamento` | string | Departamento de Bolivia. |
| `concepto` | string | Categoría o concepto de la fila. |
| `valor` | integer | Valor publicado (número (según el título)). Nulo si la fuente no da un número. |
| `dato_faltante` | string | Por qué no hay número (según el símbolo de la fuente). Nulo cuando hay valor. |
| `preliminar` | boolean | Verdadero si la fuente marca el dato como preliminar y puede revisarlo. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |
| `notas` | string | Identificadores de las notas al pie que se aplican a la fila, separados por comas. |

- Cada fila es un valor del cuadro, identificado por: `anio`, `departamento`, `concepto`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Para sumar, filtre `es_agregado = false`.
- Las filas con `departamento` nulo son del ámbito nacional (total o promedio publicado por la fuente); no las sume con las de los departamentos.

### Notas al pie

La columna `notas` indica las filas que llevan cada nota marcada; las demás valen para todo el cuadro.

- (1) A partir del 2001 la vacuna DPT es reemplazada por la vacuna Pentavalente.
- (2) La vacuna Antineumocócica fue administrada a partir del 2014.

### Definiciones y notas generales

- n.d.: No disponible
- Nota: La 3ra. dosis de la vacuna Antipoliomielitis correspondiente al año 2008 hace referencia a la dosis de la vacuna O.P.V. (Poliovirus Oral). La implementación de la vacuna antirotavirus comenzó en la gestión 2008.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Número de vacunas Antipoliomielitis 3ra. Dosis» (Beni):

```sql
select anio, valor, preliminar
from 'datos/social/salud/numero_vacunas_aplicadas_ninas_os_menores_un_ano_departamento/datos.parquet'
where departamento = 'Beni'
  and concepto = 'Número de vacunas Antipoliomielitis 3ra. Dosis'
  and es_agregado = false
order by anio;
```

Comparar por `departamento` en 2025:

```sql
select departamento, valor
from 'datos/social/salud/numero_vacunas_aplicadas_ninas_os_menores_un_ano_departamento/datos.parquet'
where concepto = 'Número de vacunas Antipoliomielitis 3ra. Dosis'
  and departamento is not null
  and anio = 2025
order by valor desc;
```

Listar valores de `concepto`:

```sql
select distinct concepto
from 'datos/social/salud/numero_vacunas_aplicadas_ninas_os_menores_un_ano_departamento/datos.parquet'
order by 1;
```

## Categorías

### `concepto`

- Número de vacunas BCG
- Número de vacunas Antipoliomielitis 3ra. Dosis
- Número de vacunas DPT 3ra. Dosis (1996-2000) - Pentavalente 3ra. Dosis (A partir del año 2001)
- Número de vacunas Antirotavirus 2da. Dosis
- Número de vacunas Antineumocócica 3ra. Dosis

## De dónde viene

Cuadro `c03040215` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03040215.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Ministerio de Salud y Deportes (MSyD).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
