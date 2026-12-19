# Seguros - siniestros

## Qué es

Datos anuales de 1998 a 2025, en miles de dólares. Las categorías del cuadro están en `ramo`.

|  |  |
| --- | --- |
| Periodo | 1998–2025, anual |
| Unidad | En miles de dólares |
| Territorio más detallado | nacional |
| Filas | 1115 |
| Tema | macroeconómico / financiero / seguros |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `ramo` | string | Ramo de la fila. |
| `ramo_ruta` | string | Ruta completa de `ramo` con los grupos que la contienen, separados por ' > '. Identifica la categoría sin ambigüedad cuando el nombre se repite. |
| `nivel` | integer | Nivel de profundidad en la jerarquía (1 = más general). |
| `valor` | number | Valor publicado (en miles de dólares). Nulo si la fuente no da un número. |
| `dato_faltante` | string | Por qué no hay número (según el símbolo de la fuente). Nulo cuando hay valor. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |
| `notas` | string | Identificadores de las notas al pie que se aplican a la fila, separados por comas. |

- Cada fila es un valor del cuadro, identificado por: `anio`, `ramo`, `ramo_ruta`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Use `ramo_ruta` para filtrar sin ambigüedad cuando `ramo` se repite en distintos grupos.
- Para sumar, filtre `es_agregado = false`.

### Notas al pie

La columna `notas` indica las filas que llevan cada nota marcada; las demás valen para todo el cuadro.

- (1.1) A partir del 1/11/06 los siniestros del Sistema de Reparto son cubiertos con las primas recaudadas por las AFP (Decreto Supremo Nº 28926 de 15/11/2006).
- (1.2) Mediante Ley Nº 1155 de 12/03/2019, se establece el Seguro Obligatorio de Accidentes de la Trabajadora y el Trabajador en el Ámbito de la Construcción (SOATC). LA APS a través de Resolución Administrativa N° 380/2021 de 22/04/2021, habilita a Univida S.A. para su administración y comercialización.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Total»:

```sql
select anio, valor
from 'datos/macroeconomico/financiero/seguros_siniestros/datos.parquet'
where ramo_ruta = 'Total'
  and es_agregado = true
order by anio;
```

Comparar por `ramo_ruta` en 2025:

```sql
select ramo_ruta, valor
from 'datos/macroeconomico/financiero/seguros_siniestros/datos.parquet'
where not es_agregado
  and ramo_ruta is not null
  and anio = 2025
order by valor desc;
```

Listar valores de `ramo_ruta`:

```sql
select distinct ramo_ruta, nivel
from 'datos/macroeconomico/financiero/seguros_siniestros/datos.parquet'
order by 1;
```

## Categorías

### `ramo` y su jerarquía (`ramo_ruta`)

47 categorías.

- Total Seguros Generales
  - Incendio y aliados
  - Robo
  - Transportes
  - Naves o embarcaciones
  - Automotores
  - Aeronavegación
  - Ramos técnicos
  - Responsabilidad civil
  - Riesgos varios misceláneos
  - Naves y embarcaciones
  - Agropecuarios
  - Salud o enfermedad
  - Accidentes personales
- Fidelidad de empleados
- Total Seguros de Fianzas
  - Seriedad de propuesta
  - Cumplimiento de obra
  - Buena ejecución de obra
  - Cumplimiento de servicios
  - Cumplimiento de suministros
  - Inversión de anticipos
  - Fidelidad de empleados
  - Créditos
  - Cump. Oblig. Aduaneras
  - Cump. Oblig. Legales y Derechos Contrac.
- Total Seg. Personas
  - Vida individual
  - Defunción
  - Vida en grupo
  - Salud o enfermedad
  - Desgravamen hipotecario
  - Accidentes personales
  - Vitalicios
  - Invalidez
  - Muerte
  - Gastos funerarios
  - Sistema de reparto
  - Riesgo común
  - Riesgo profesional
  - Rentas
- Total
- SOAT
- Total Seguros Obligatorios SOAT
- Total Seguros Obligatorios
  - SOAT
  - SOATC

## De dónde viene

Cuadro `c01061102` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01061102.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Superintendencia de Pensiones, Valores y Seguros (SPVS).
- Fuente: Datos 2001 a 2007 por la Superintendencia de Pensiones, Valores y Seguros (SPVS); datos 2008 y 2009 por la Autoridad de Supervisión del Sistema Financiero (ASFI) que mediante Decreto Supremo Nº 0071 de 9/04/2009 asumió el control y fiscalización del Mercado de Seguros. Los datos 2010 por la Autoridad de Pensiones y Seguros (APS)mediante Ley Nº 065 de Pensiones de 10/12/2010.
- Fuente: Autoridad de Fiscalización y Control de Pensiones y Seguros (APS).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
