# Número de casos y pensión promedio de jubilación del SIP

## Qué es

Datos anuales de 2003 a 2025, en número (según el título), por departamento y sexo. Las categorías del cuadro están en `concepto`, `medida`.

|  |  |
| --- | --- |
| Periodo | 2003–2025, anual (sin datos: 2008, 2009) |
| Unidad | Número (según el título) |
| Territorio más detallado | departamento |
| Filas | 3125 |
| Tema | macroeconómico / financiero / pensiones - sistema integral de pensiones |
| Detalle que declara la fuente | (En número de personas y bolivianos) (2003 - 2007) (2010 - 2025) |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `seccion` | string | Sección de la hoja a la que pertenece la fila. Filtre por una sección en cada consulta. |
| `anio` | integer | Año (gestión). |
| `departamento` | string | Departamento de Bolivia. |
| `sexo` | string | Sexo: Hombres o Mujeres. |
| `concepto` | string | Categoría o concepto de la fila. |
| `medida` | string | Encabezado de columna del cuadro: qué mide el valor. Los niveles se separan con ' > '. |
| `valor` | integer | Valor publicado (número (según el título)). Nulo si la fuente no da un número. |
| `dato_faltante` | string | Por qué no hay número (según el símbolo de la fuente). Nulo cuando hay valor. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |
| `notas` | string | Identificadores de las notas al pie que se aplican a la fila, separados por comas. |

- Cada fila es un valor del cuadro, identificado por: `seccion`, `anio`, `departamento`, `sexo`, `concepto`, `medida`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Para sumar, filtre `es_agregado = false`.
- `departamento` nulo: con `es_agregado = true` es un total o promedio; con `es_agregado = false` es una partida sin departamento asignado, que forma parte de las sumas.
- `sexo` nulo: la fila no se desglosa por esa dimensión; es total solo si `es_agregado = true`.

### Notas al pie

La columna `notas` indica las filas que llevan cada nota marcada; las demás valen para todo el cuadro.

- No se cuenta con información para las gestiones 2008 y 2009.
- No se cuenta con información para las gestiones 2008, 2009 y 2010.
- En el marco de la Ley N°065 de Pensiones de 10/12/2010, se establece el Sistema Integral de Pensiones.
- (2) Se recibió un nuevo formato con la información correspondiente desde el año 2010.

### Definiciones y notas generales

- n.d.: No disponible.
- Nota: La APS no procesa el monto promedio de jubilación a partir de la gestión 2016.
- A partir de la gestión 2017 se utiliza como monto promedio al monto total de la planilla del mes de diciembre respecto al número de casos del mismo periodo.
- CCM = Compensación de Cotizaciones Mensual
- JUBCC = Jubilación con Compensación de Cotizaciones Mensual
- MVV = Mensualidad Vitalicia Variable
- PM = Pensión Mínima
- PSV = Pensión Solidaria de Vejez
- PV = Pensión de Vejez
- SV = Seguro Vitalicio n.d.: No disponible.
- SV = Seguro Vitalicio

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «CCM» (Total Casos):

```sql
select anio, valor
from 'datos/macroeconomico/financiero/numero_casos_pension_promedio_jubilacion_sip/datos.parquet'
where seccion = 'NÚMERO DE CASOS Y PENSIÓN PROMEDIO DE JUBILACIÓN DEL SISTEMA INTEGRAL DE PENSIONES - SIP'
  and departamento is null
  and sexo is null
  and concepto = 'CCM'
  and medida = 'Total Casos'
  and es_agregado = true
order by anio;
```

Listar valores de `concepto`:

```sql
select distinct concepto
from 'datos/macroeconomico/financiero/numero_casos_pension_promedio_jubilacion_sip/datos.parquet'
order by 1;
```

## Categorías

### `seccion`

- NÚMERO DE CASOS Y PENSIÓN PROMEDIO DE JUBILACIÓN DEL SEGURO SOCIAL OBLIGATORIO - SSO POR DEPARTAMENTO
- NÚMERO DE CASOS Y PENSIÓN PROMEDIO DE JUBILACIÓN DEL SEGURO SOCIAL OBLIGATORIO - SSO
- NÚMERO DE CASOS Y PENSIÓN PROMEDIO DE JUBILACIÓN DEL SISTEMA INTEGRAL DE PENSIONES - SIP

### `concepto`

- Número de casos
- Promedio Mensual(Bs)
- Número de Pensiones
- CC Promedio Mensual(Bs)
- MVV Promedio Mensual(Bs)
- SV Promedio Mensual(Bs)
- CCM
- JUBCC
- MVV
- PM
- SV
- Total
- PSV
- PV

### `medida`

- AFP Futuro de Bolivia
- AFP Previsión BBVA
- Total AFP
- Total AFPs
- La Vitalicia de Seguros y Reaseguros
- Total
- Seguros PROVIDA S.A.
- Futuro de Bolivia S.A. AFP > Casos
- Futuro de Bolivia S.A. AFP > Monto Promedio
- BBVA Previsión AFP S.A. > Casos
- BBVA Previsión AFP S.A. > Monto Promedio
- La Vitalicia Seguros y Reaseguros de Vida S.A. > Casos
- La Vitalicia Seguros y Reaseguros de Vida S.A. > Monto Promedio
- Seguros PROVIDA S.A. > Casos
- Seguros PROVIDA S.A. > Monto Promedio
- Total Casos
- Gestora Pública de la Seguridad Social de Largo Plazo > Casos
- Gestora Pública de la Seguridad Social de Largo Plazo > Monto Promedio

## De dónde viene

Cuadro `c01060912` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01060912.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Intendencia de Pensiones.
- Fuente: Autoridad de Fiscalización y Control Social de Pensiones (AP), ex-Intendencia de Pensiones.
- Fuente: Autoridad de Fiscalización y Control de Pensiones y Seguros (APS).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
