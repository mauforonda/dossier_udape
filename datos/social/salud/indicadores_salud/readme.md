# Indicadores de salud

## Qué es

Datos anuales de 2000 a 2025. Las categorías del cuadro están en `indicador`.

|  |  |
| --- | --- |
| Periodo | 2000–2025, anual |
| Unidad | No declarada por la fuente; vea el título |
| Territorio más detallado | nacional |
| Filas | 494 |
| Tema | social / salud / infraestructura y recursos humanos |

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
| `notas` | string | Identificadores de las notas al pie que se aplican a la fila, separados por comas. |

- Cada fila es un valor del cuadro, identificado por: `anio`, `indicador`, `indicador_ruta`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Use `indicador_ruta` para filtrar sin ambigüedad cuando `indicador` se repite en distintos grupos.

### Notas al pie

La columna `notas` indica las filas que llevan cada nota marcada; las demás valen para todo el cuadro.

- (1) La información 1996-2005 fue obtenida del Proyecto Reforma de Salud - Ministerio de Salud y Deportes. A partir de la gestión 2006 la fuente de información es el Sistema Nacional de Información de Salud - Vigilancia Epidemiológica (SNIS-VE) y a partir del 2024 la información corresponde al Sistema Único de Información en Salud (SUIS); Las coberturas consideran las proyecciones de población de grupos especiales (Mujeres en edad fértil, embarazos, abortos, partos y nacimientos) y de grupos de edad en salud, fueron actualizadas para el periodo 2012 al 2023, de acuerdo a Revisión 2020 del INE (Circular MSyD/DGP/SNIS-VE/CR/30/2021 de fecha 29 de julio de 2021 del Ministerio de Salud y Deportes).
- Los datos provienen del Programa Nacional de Vigilancia de Enfermedades Endémicas y Epidémicas
- (3) Establecimiento de 1er. Nivel: Incluyen los Centros de Salud y Puestos de Salud. A partir del 2016 incluye además Centro con Características Particulares, Centro de Salud Ambulatorio, Centro de Salud con Internación, Centro de Salud Integral, Clínica, Consultorio Vecinal, Policlínico y Policonsultorio.
- (4) Establecimientos de 2do. Nivel (Hospital Básico). En 2006, establecimientos de salud de 2do nivel, incluye además Centro de Salud Hospital;
- (5) A partir del 2005 las camas hospitalarias corresponden a Puestos de Salud, Centros de Salud, Hospital Básico, Hospital General e Instituto Especializado.
- (6) Información del Ministerio de Salud y Deportes.
- (7) El Gasto Público Total y el Gasto Público Social corresponde al gasto consolidado del Gobierno General (GG) y de Empresas Municipales relacionadas con alguna de las funciones sociales, dicha información tiene una rezago de un año aproximadamente.
- (8) Información en base a datos del Viceministerio de Inversión Pública y Financiamiento Externo (VIPFE).
- (9) Establecimientos de 3er Nivel (Hospital General e Instituto Especializado) y 4to. NIvel (Instituo Gastroenterológico). En 2006, establecimientos de salud de 3er nivel incluye además Hospital de Especialidad, H. Ref. Departamental y H.Ref. Seguros de Salud.

### Definiciones y notas generales

- n.d.: No disponible.
- Nota: La población utilizada para el cálculo de los indicadores de recursos físicos, humanos y financieros proviene de las proyecciones de población realizadas por el INE.
- Definición de Indicadores:
- Cobertura de Partos Institucionales = Número de Partos atendidos por medico o enfermera/Número de Partos Esperados
- Cobertura de Atención Prenatal Adecuada = Número de Embarazos con 4 controles prenatales/Número de Embarazos Esperados.
- Cobertura de Vacunación con DPT3 = Niños Vacunados con DPT 3ra dosis/Población menor de 1 año.
- Cobertura de Atención Neumonías = Niños menores de 1 año atendidos por neumonías/Población menor de 1 año.
- Índice Parasitario Anual (IPA) = Casos de malaria atendidos/Población expuesta.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Cobertura de 4to. Control prenatal (%)»:

```sql
select anio, valor, preliminar
from 'datos/social/salud/indicadores_salud/datos.parquet'
where indicador_ruta = 'Cobertura y calidad en la provisión de servicios > Cobertura de 4to. Control prenatal (%)'
order by anio;
```

Comparar por `indicador_ruta` en 2025:

```sql
select indicador_ruta, valor
from 'datos/social/salud/indicadores_salud/datos.parquet'
where indicador_ruta is not null
  and anio = 2025
order by valor desc;
```

Listar valores de `indicador_ruta`:

```sql
select distinct indicador_ruta, nivel
from 'datos/social/salud/indicadores_salud/datos.parquet'
order by 1;
```

## Categorías

### `indicador` y su jerarquía (`indicador_ruta`)

23 categorías.

- Cobertura y calidad en la provisión de servicios
  - Población Asegurada en la Seguridad Social de Corto Plazo
  - Cobertura de partos institucionales (%)
  - Cobertura de 4to. Control prenatal (%)
  - Cobertura de vacunación 3ra. dosis de DPT/Pentavalente en menores de 1 año (%)
  - Número de enfermedades diarreicas agudas (EDAs) en menores de 5 años
  - Número de infecciones respiratorias agudas (IRA's) en menores de 5 años
  - Cobertura de atención de neumonías en menores de 1 año (%)
  - Número de vacunas contra la influenza estacional (dosis única) aplicada a la población de un año
  - Índice Parasitario Anual (IPA) (por 1000 hab.)
  - Número de viviendas rociadas contra Chagas
  - Porcentaje de mujeres en edad fértil con orientación en planificación familiar
- Recursos Físicos
  - Número de Habitantes por Establecimiento de salud
  - Número de Habitantes por Establecimientos de salud de 1er. Nivel
  - Número de Habitantes por Establecimientos de salud de 2do. Nivel
  - Número de Habitantes por Establecimientos de salud de 3er. y 4to. Nivel
  - Número de Habitantes por Cama Hospitalaria
- Recursos Humanos
  - Número de ítems creados en el Subsector Público de Salud
- Recursos Financieros
  - Gasto Público Social per cápita en Salud (En Bs)
  - Gasto de Inversión Pública ejecutada per cápita en Salud (En $us.)

## De dónde viene

Cuadro `c03040101` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03040101.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Ministerio de Salud y Deportes (MSyD).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
