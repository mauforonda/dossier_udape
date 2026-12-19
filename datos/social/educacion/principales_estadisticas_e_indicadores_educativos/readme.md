# Principales estadísticas e indicadores educativos

## Qué es

Datos anuales de 2010 a 2025. Las categorías del cuadro están en `indicador`.

|  |  |
| --- | --- |
| Periodo | 2010–2025, anual |
| Unidad | No declarada por la fuente; vea el título |
| Territorio más detallado | nacional |
| Filas | 1244 |
| Tema | social / educación / resumen de indicadores de educación |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `indicador` | string | Indicador de la fila. |
| `indicador_ruta` | string | Ruta completa de `indicador` con los grupos que la contienen, separados por ' > '. Identifica la categoría sin ambigüedad cuando el nombre se repite. |
| `nivel` | integer | Nivel de profundidad en la jerarquía (1 = más general). |
| `valor` | number | Valor publicado. Nulo si la fuente no da un número. |
| `dato_faltante` | string | Por qué no hay número (según el símbolo de la fuente). Nulo cuando hay valor. |
| `preliminar` | boolean | Verdadero si la fuente marca el dato como preliminar y puede revisarlo. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |
| `notas` | string | Identificadores de las notas al pie que se aplican a la fila, separados por comas. |

- Cada fila es un valor del cuadro, identificado por: `anio`, `indicador`, `indicador_ruta`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Use `indicador_ruta` para filtrar sin ambigüedad cuando `indicador` se repite en distintos grupos.
- Para sumar, filtre `es_agregado = false`.

### Advertencias

- La fila «Nivel de instrucción alcanzado» es la población de 19 años o más, en miles; su detalle (ninguno, primaria, secundaria, superior, otros) son porcentajes de esa población que suman 100. No sume el detalle con el total.
- «Docentes pertinentes» y su detalle por nivel son porcentajes: el total no es la suma de los niveles.

### Notas al pie

La columna `notas` indica las filas que llevan cada nota marcada; las demás valen para todo el cuadro.

- (1) A partir del año 2016 se consideran factores de expansión basados en las Estimaciones y Proyecciones de Población Revisión 2025.
- Superior, comprende Universidad (Licenciatura y Postgrado), Técnico (Medio y Superior), Colegio Militar y Academia de Policías.
- Otros cursos: Estudios técnicos, no se exige el sexto grado de secundaria concluido, por esa razón no se toma en cuenta como nivel superior.
- (4) A partir de la gestión 2011, se adopta la estructura definida en la Ley N° 070 de la Educación "Avelino Siñani-Elizardo Pérez", de 20 de diciembre de 2010, es decir: Inicial 2 años, Primaria 6 años y Secundaria 6 años. Para fines comparativos, los datos para el periodo 2000 - 2010 fueron ajustados según la nueva estructura del Subsistema de Educación Regular.
- (5) El personal docente corresponde sólo al Sector Público.
- (6) Para el cálculo de la serie de docentes, se contabiliza a estos de manera independiente de acuerdo a los niveles en los que imparten clases.
- (7) Se incorpora información de las Universidades Públicas: Universidad Mayor, Real y Pontificia de San Francisco Xavier (UMRPSFXCH), Universidad Mayor de San Andrés (UMSA), Universidad Mayor de San Simón (UMSS), Universidad Autónoma Gabriel René Moreno (UAGRM), Universidad Autónoma Tomas Frías (UATF), Universidad Técnica de Oruro (UTO), Universidad Autónoma Juan Misael Saracho (UAJMS), Universidad Autónoma del Beni Mcal. José Ballivián (UABJB), Universidad Nacional de Siglo XX (UNSXX), Universidad Amazónica de Pando (UAP), Universidad Pública de El Alto (UPEA) y univeridades adscritas al CEUB: Universidad Católica de Bolivia (UCB), Escuela Militar de Ingeniería (EMI), Universidad Policial Mcal. Antonio José de Sucre (UNIPOL).
- (8) La Educación Alternativa incorpora el área humanística con niveles primaria y secundaria y el área técnica con niveles técnico básico, auxiliar y medio
- (9) La Educación Especial incorpora en el área de discapacidad a la auditiva, visual, sordo ceguera, intelectual, mental-psíquica, autista (trastorno de espectro) y y múltiple, así como dificultades permanentes y talento extraordinario.

### Definiciones y notas generales

- n.d.: No disponible.
- ESFM: Escuela Superior de Formación de Maestros.
- UA: Unidad Académica.
- Definición de Indicadores:
- Tasa de abandono: Número de alumnos matriculados en un determinado nivel de educación que dejaron de asistir/Número de alumnos matriculados en un determinado nivel de educación.
- Tasa de promoción: Número de alumnos matriculados en un determinado nivel de educación que fueron promovidos al grado inmediato superior/Número de alumnos matriculados en un determinado nivel de educación.
- Tasa de reprobación: Número de alumnos matriculados de un determinado nivel de educación que reprobaron/Número de alumnos matriculados en un determinado nivel de educación.
- Cobertura Neta: Número de alumnos matriculados en un determinado nivel de educativo y que tiene la edad correspondiente a ese nivel / Población en el mismo grupo de edad.
- Cobertura Bruta: Número de alumnos matriculados en un determinado nivel de educativo / Población que tiene la edad correspondiente a ese nivel.
- Tasa de término neta de sexto de primaria: Número de alumnos promovidos de 6to de primaria de 11 años / Población de 11 años de edad.
- Tasa de término bruta de sexto de primaria: Número de alumnos promovidos de 6to de primaria / Población de 11 años de edad.
- Tasa de término neta de sexto de secundaria: Número de alumnos promovidos de 6to de secundaria de 17 años / Población de 17 años de edad.
- Tasa de término bruta de sexto de secundaria: Número de alumnos promovidos de 6to de secundaria / Población de 17 años de edad.
- Docente pertinente: Aquel que ejerce en el nivel de acuerdo a su formación.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Población matriculada»:

```sql
select anio, valor, preliminar
from 'datos/social/educacion/principales_estadisticas_e_indicadores_educativos/datos.parquet'
where indicador_ruta = 'Educación Regular > Población matriculada'
  and es_agregado = true
order by anio;
```

Comparar por `indicador_ruta` en 2025:

```sql
select indicador_ruta, valor
from 'datos/social/educacion/principales_estadisticas_e_indicadores_educativos/datos.parquet'
where not es_agregado
  and indicador_ruta is not null
  and anio = 2025
order by valor desc;
```

Listar valores de `indicador_ruta`:

```sql
select distinct indicador_ruta, nivel
from 'datos/social/educacion/principales_estadisticas_e_indicadores_educativos/datos.parquet'
order by 1;
```

## Categorías

### `indicador` y su jerarquía (`indicador_ruta`)

90 categorías.

- Indicadores educativos poblacionales
  - Tasa de alfabetismo de la población de 15 años y más (%)
  - Nivel de instrucción alcanzado de la población de 19 años o más de edad (población en miles)
    - Ninguno (%)
    - Primaria
    - Secundaria
    - Superior (2) (%)
    - Otros cursos (3) (%)
  - Años promedio de estudio de la población de 19 años y más
- Educación Regular
  - Población matriculada
    - Inicial
    - Primaria
    - Secundaria
  - Tasa de Abandono (%)
  - Tasa de Promoción (%)
  - Tasa de Reprobación (%)
  - Tasa de Cobertura Neta (%)
  - Tasa de Cobertura Bruta (%)
  - Tasa de Término Neta Sexto Primaria (%)
  - Tasa de Término Bruta Sexto Primaria (%)
  - Tasa de Término Neta Sexto Secundaria (%)
  - Tasa de Término Bruta Sexto Secundaria (%)
  - Tasa de asistencia de la población de 6 a 19 años (%)
- Recursos humanos
  - Docentes
    - Inicial
    - Primaria
    - Secundaria
  - Docentes y personal administrativo
  - Docentes pertinentes (%)
    - Inicial
    - Primaria
    - Secundaria
  - Docentes con formación post-gradual (%)
  - Docentes y personal administrativo formado en el manejo y uso de una lengua originaria (%)
  - Docentes con formación en Bachillerato Técnico Humanístico (%)
  - Número de Estudiantes por Docente - Sector Público
- Recursos físicos
  - Unidades Educativas
    - Inicial
    - Primaria
    - Inicial y Primaria
    - Secundaria
    - Inicial y Secundaria
    - Primaria y Secundaria
    - Inicial, Primaria y Secundaria
  - Unidades Educativas que ofertan el Bachillerato Técnico Humanístico (%)
  - Número de Estudiantes por Unidad Educativa - Sector Público
  - Establecimientos Educativos
- Universidades Públicas
  - Matrícula Total
  - Matrícula nueva
  - Titulados
  - Docentes
- Universidades Privadas
  - Matrícula Total
  - Matrícula nueva
  - Titulados
  - Docentes
  - Número de universidades
- Universidades Indígenas Bolivianas Comunitarias Interculturales Productivas - UNIBOL
  - Matrícula Total
  - Matrícula nueva
  - Titulados
  - Docentes
- Institutos Técnico y Tecnológicos
  - Matrícula Total
  - Titulados
  - Número de institutos técnicos y tecnológicos
  - Docentes
- Escuelas Superiores de Formación de Maestros
  - Matrícula Total
  - Matrícula nueva
  - Egresados
  - Número de ESFM y UA
  - Docentes
- Institutos de Formación Artística
  - Matrícula Total
  - Titulados
  - Número de institutos de formación artística
  - Docentes
- Educación Alternativa
  - Matrícula Total
  - Número de Centros
  - Docentes
- Educación Especial
  - Matrícula Total
  - Número de Centros
  - Docentes

## De dónde viene

Cuadro `c03030101` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03030101.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Ministerio de Educación (ME), Instituto Nacional de Estadística (INE).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
