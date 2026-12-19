# Perfil de pobreza estimado por el método de línea de pobreza según área geográfica

## Qué es

Datos de 2016, por departamento, área urbana o rural y sexo. Las categorías del cuadro están en `concepto`, `medida`.

|  |  |
| --- | --- |
| Periodo | 2016, anual |
| Unidad | No declarada por la fuente; vea el título |
| Territorio más detallado | departamento |
| Filas | 2226 |
| Tema | social / pobreza y desigualdad / perfil de pobreza |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `seccion` | string | Sección de la hoja a la que pertenece la fila. Filtre por una sección en cada consulta. |
| `serie` | string | Serie con cifras distintas para los mismos periodos (cambio de base o metodología). Elija una sola serie. serie 1: bloques de 2016-2016; serie 2: bloques de 2016-2016. |
| `anio` | integer | Año (gestión). |
| `departamento` | string | Departamento de Bolivia. |
| `area_geografica` | string | Área geográfica: Urbana o Rural. |
| `sexo` | string | Sexo: Hombres o Mujeres. |
| `concepto` | string | Categoría o concepto de la fila. |
| `concepto_ruta` | string | Ruta completa de `concepto` con los grupos que la contienen, separados por ' > '. Identifica la categoría sin ambigüedad cuando el nombre se repite. |
| `nivel` | integer | Nivel de profundidad en la jerarquía (1 = más general). |
| `medida` | string | Encabezado de columna del cuadro: qué mide el valor. Los niveles se separan con ' > '. |
| `valor` | number | Valor publicado. Nulo si la fuente no da un número. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |

- Cada fila es un valor del cuadro, identificado por: `seccion`, `serie`, `anio`, `departamento`, `area_geografica`, `sexo`, `concepto`, `concepto_ruta`, `medida`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Use `concepto_ruta` para filtrar sin ambigüedad cuando `concepto` se repite en distintos grupos.
- Para sumar, filtre `es_agregado = false`.
- `departamento` nulo: con `es_agregado = true` es un total o promedio; con `es_agregado = false` es una partida sin departamento asignado, que forma parte de las sumas.
- `area_geografica` nulo: la fila no se desglosa por esa dimensión; es total solo si `es_agregado = true`.
- `sexo` nulo: la fila no se desglosa por esa dimensión; es total solo si `es_agregado = true`.

### Notas al pie

Valen para todo el cuadro o para sus columnas.

- Serie construida con la Canasta Básica Alimentaria 1990 para el área urbana y 1997 para el área rural.
- Serie construida con la Canasta Básica Alimentaria 2015-2016 para las áreas urbana y rural. Considera los nuevos factores de expansión baados en las Estimacines y Proyecciones de Población Revisión 2025.

### Definiciones y notas generales

- Definición de Indicadores:
- Incidencia de Pobreza: Porcentaje de la población que se encuentra por debajo de la línea de pobreza la cual es calculada en función a un ingreso mínimo requerido para satisfacer las necesidades básicas.
- Incidencia de Pobreza Extrema: Porcentaje de la población cuyo ingreso total es tan bajo que aún destinándolo exclusivamente a la alimentación, no llegará a satisfacer los requerimientos nutricionales mínimos.
- Brecha de Pobreza: Es la distancia entre la línea de pobreza y el ingreso de los pobres ponderada por la incidencia de la pobreza.
- Severidad de Pobreza: Es la distancia entre la línea de pobreza y el ingreso de los pobres elevada al cuadrado ponderada por la incidencia de la pobreza.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «% de personas» (Rural):

```sql
select anio, valor
from 'datos/social/pobreza_y_desigualdad/perfil_pobreza_estimado_metodo_linea_pobreza_area_geografica__2016_2016/datos.parquet'
where seccion = 'PERFIL DE POBREZA ESTIMADO POR EL MÉTODO DE LÍNEA DE POBREZA SEGÚN ÁREA GEOGRÁFICA: ÁREA RURAL'
  and serie = '1'
  and departamento is null
  and area_geografica = 'Rural'
  and sexo is null
  and concepto_ruta is null
  and medida = '% de personas'
  and es_agregado = true
order by anio;
```

Listar valores de `concepto_ruta`:

```sql
select distinct concepto_ruta, nivel
from 'datos/social/pobreza_y_desigualdad/perfil_pobreza_estimado_metodo_linea_pobreza_area_geografica__2016_2016/datos.parquet'
order by 1;
```

## Categorías

### `seccion`

- PERFIL DE POBREZA ESTIMADO POR EL MÉTODO DE LÍNEA DE POBREZA SEGÚN ÁREA GEOGRÁFICA: TOTAL
- PERFIL DE POBREZA ESTIMADO POR EL MÉTODO DE LÍNEA DE POBREZA SEGÚN ÁREA GEOGRÁFICA: ÁREA URBANA
- PERFIL DE POBREZA ESTIMADO POR EL MÉTODO DE LÍNEA DE POBREZA SEGÚN ÁREA GEOGRÁFICA: ÁREA RURAL

### `serie`

- 1
- 2

### `concepto` y su jerarquía (`concepto_ruta`)

59 categorías.

- Total
- Departamento de Residencia
- Piso Ecológico
  - Altiplano
  - Valles
  - Llanos
- Por Región de Residencia
  - Fuera del Eje Central
  - Dentro del Eje Central
- Por Grupo Etáreo
  - Menor a 25 años
  - Entre 25 y 44 años
  - Entre 45 y 64 años
  - Mayor a 64 años
  - Menor a 5 años
  - Entre 6 a 11 años
  - Entre 12 y 17 años
  - Entre 18 y 28 años
  - Entre 29 y 59 años
  - Mayor a 60 años
- Por género
- Por Nivel de Escolaridad Alcanzado
  - Ninguno
  - De 1 a 5 años de escolaridad
  - De 6 a 8 años de escolaridad
  - De 9 a 12 años de escolaridad
  - Más de 12 años de escolaridad
- Por Condición de Actividad
  - Ocupado
  - Desocupado
  - Inactivo
- Por Rama de Actividad
  - Agricultura, Silvicultura, Caza y Pesca
  - Extracción de Minas y Canteras
  - Industria Manufacturera
  - Electricidad, Gas y Agua
  - Construcción
  - Comercio
  - Transporte y Almacenamiento
  - Finanzas
  - Servicios
  - No sabe/no responde
- Transabilidad del Sector
  - No transables
  - Transables
- Por Categoría Ocupacional
  - Obrero
  - Empleado
  - Cuenta Propia
  - Patrón Empleador o Socio
  - Trabajador Familiar
  - Empleado del Hogar
- Ocupación Formal o Informal
  - Informal
  - Formal
  - Empleada de Hogar
- Idioma que habla
  - Indígena
  - No Indígena

### `medida`

- Nº de personas (En miles)
- % de personas
- Ingreso Per Cápita del Hogar (Bs)
- Incidencia de Pobreza (%)
- Incidencia de Pobreza Extrema (%)
- Brecha de Pobreza (%)
- Severidad de Pobreza (%)

## De dónde viene

Cuadro `c03060218` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03060218.htm). Actualizado en la fuente el 2024-10-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Elaborado con información del Instituto Nacional de Estadística (INE), Encuesta de Hogares 2016.
- Fuente: Instituto Nacional de Estadística (INE), Encuesta de Hogares 2016.

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
