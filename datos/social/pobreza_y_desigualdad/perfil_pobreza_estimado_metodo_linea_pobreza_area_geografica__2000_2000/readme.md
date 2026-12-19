# Perfil de pobreza estimado por el método de línea de pobreza según área geográfica

## Qué es

Datos de 2000, por área urbana o rural y sexo. Las categorías del cuadro están en `concepto`, `medida`.

|  |  |
| --- | --- |
| Periodo | 2000, anual |
| Unidad | No declarada por la fuente; vea el título |
| Territorio más detallado | nacional |
| Filas | 1008 |
| Tema | social / pobreza y desigualdad / perfil de pobreza |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `seccion` | string | Sección de la hoja a la que pertenece la fila. Filtre por una sección en cada consulta. |
| `anio` | integer | Año (gestión). |
| `area_geografica` | string | Área geográfica: Urbana o Rural. |
| `sexo` | string | Sexo: Hombres o Mujeres. |
| `concepto` | string | Categoría o concepto de la fila. |
| `concepto_ruta` | string | Ruta completa de `concepto` con los grupos que la contienen, separados por ' > '. Identifica la categoría sin ambigüedad cuando el nombre se repite. |
| `nivel` | integer | Nivel de profundidad en la jerarquía (1 = más general). |
| `medida` | string | Encabezado de columna del cuadro: qué mide el valor. Los niveles se separan con ' > '. |
| `valor` | number | Valor publicado. Nulo si la fuente no da un número. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |

- Cada fila es un valor del cuadro, identificado por: `seccion`, `anio`, `area_geografica`, `sexo`, `concepto`, `concepto_ruta`, `medida`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Use `concepto_ruta` para filtrar sin ambigüedad cuando `concepto` se repite en distintos grupos.
- Para sumar, filtre `es_agregado = false`.
- `area_geografica` nulo: la fila no se desglosa por esa dimensión; es total solo si `es_agregado = true`.
- `sexo` nulo: la fila no se desglosa por esa dimensión; es total solo si `es_agregado = true`.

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
from 'datos/social/pobreza_y_desigualdad/perfil_pobreza_estimado_metodo_linea_pobreza_area_geografica__2000_2000/datos.parquet'
where seccion = 'PERFIL DE POBREZA ESTIMADO POR EL MÉTODO DE LÍNEA DE POBREZA SEGÚN ÁREA GEOGRÁFICA: ÁREA RURAL'
  and area_geografica = 'Rural'
  and sexo is null
  and concepto_ruta is null
  and medida = '% de personas'
  and es_agregado = true
order by anio;
```

Comparar por `concepto_ruta` en 2000:

```sql
select concepto_ruta, valor
from 'datos/social/pobreza_y_desigualdad/perfil_pobreza_estimado_metodo_linea_pobreza_area_geografica__2000_2000/datos.parquet'
where seccion = 'PERFIL DE POBREZA ESTIMADO POR EL MÉTODO DE LÍNEA DE POBREZA SEGÚN ÁREA GEOGRÁFICA: ÁREA RURAL'
  and area_geografica = 'Rural'
  and sexo is null
  and medida = '% de personas'
  and not es_agregado
  and concepto_ruta is not null
  and anio = 2000
order by valor desc;
```

Listar valores de `concepto_ruta`:

```sql
select distinct concepto_ruta, nivel
from 'datos/social/pobreza_y_desigualdad/perfil_pobreza_estimado_metodo_linea_pobreza_area_geografica__2000_2000/datos.parquet'
order by 1;
```

## Categorías

### `seccion`

- PERFIL DE POBREZA ESTIMADO POR EL MÉTODO DE LÍNEA DE POBREZA SEGÚN ÁREA GEOGRÁFICA: TOTAL
- PERFIL DE POBREZA ESTIMADO POR EL MÉTODO DE LÍNEA DE POBREZA SEGÚN ÁREA GEOGRÁFICA: ÁREA URBANA
- PERFIL DE POBREZA ESTIMADO POR EL MÉTODO DE LÍNEA DE POBREZA SEGÚN ÁREA GEOGRÁFICA: ÁREA RURAL

### `concepto` y su jerarquía (`concepto_ruta`)

60 categorías.

- Total
- Piso Ecológico
  - Altiplano
  - Valles
  - Llanos
- Por Región de Residencia
  - Fuera del Eje Central
  - Dentro del Eje Central
- Por Grupo Etáreo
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
- Por Condición de migración
  - Según Lugar de Nacimiento
    - No migrante
    - Migrante
  - Según Residencia hace 5 años
    - No migrante
    - Migrante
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
  - Empleada del hogar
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

Cuadro `c03060204` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03060204.htm). Actualizado en la fuente el 2024-10-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Elaborado con información del Instituto Nacional de Estadística (INE), Encuesta de Hogares Medición de Condiciones de Vida, Noviembre 2000.
- Fuente: Elaborado con información del Instituto Nacional de Estadística (Encuesta de Hogares Medición de Condiciones de Vida, Noviembre 2000).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
