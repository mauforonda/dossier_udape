# Rentas pagadas por las administradoras de fondos de pensiones por riesgo profesional del sistema de reparto

## Qué es

Datos mensuales de 1997 a 2015. Las categorías del cuadro están en `concepto`, `medida`.

|  |  |
| --- | --- |
| Periodo | 1997–2015, mensual |
| Unidad | No declarada por la fuente; vea el título |
| Territorio más detallado | nacional |
| Filas | 2448 |
| Tema | macroeconómico / financiero / pensiones - sistema integral de pensiones |
| Detalle que declara la fuente | (En bolivianos) (1997 - 2015) |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `seccion` | string | Sección de la hoja a la que pertenece la fila. Filtre por una sección en cada consulta. |
| `anio` | integer | Año (gestión). |
| `mes` | integer | Mes (1 = enero, 12 = diciembre). Nulo: la fila no es de un mes en particular. |
| `concepto` | string | Categoría o concepto de la fila. |
| `medida` | string | Encabezado de columna del cuadro: qué mide el valor. Los niveles se separan con ' > '. |
| `valor` | number | Valor publicado. Nulo si la fuente no da un número. |
| `dato_faltante` | string | Por qué no hay número (según el símbolo de la fuente). Nulo cuando hay valor. |
| `preliminar` | boolean | Verdadero si la fuente marca el dato como preliminar y puede revisarlo. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |
| `notas` | string | Identificadores de las notas al pie que se aplican a la fila, separados por comas. |

- Cada fila es un valor del cuadro, identificado por: `seccion`, `anio`, `mes`, `concepto`, `medida`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Para sumar, filtre `es_agregado = false`.
- Una fila con `mes` nulo es el valor del año (total, promedio o cierre, según el cuadro).

### Notas al pie

La columna `notas` indica las filas que llevan cada nota marcada; las demás valen para todo el cuadro.

- Casos Personas
- Pagos Bs.
- (1.1) A partir de noviembre de 2001, el pago de rentas por riesgo profesional es realizado por las aseguradoras La Vitalicia y Provida.
- (1.2) Las entidades aseguradoras pagaron este beneficio hasta Octubre de 2006, a partir de esa fecha la responsabilidad del pago fue transferida a las AFP.

### Definiciones y notas generales

- Por tal motivo, a partir de esta fecha se hizo una modificación en este cuadro.
- (n.d.) No disponible.
- Nota: Los Montos Pagados solo corresponden a la alícuota parte de las Rentas de RP del Sistema de Reparto pagadas con recursos del SSO, no incluye los recursos que el TGN destina para este fin desde 2001 por aplicación del Inversamente Proporcional.
- NOTA: Estos registros no incluyen transferencias por retenciones por pagar a Entes Gestores de Salud, Cuotas Sindicales y Retenciones Judiciales.
- La APS no procesa esta información a partir de la gestión 2016.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Total» (Casos (Personas)):

```sql
select anio, mes, valor, preliminar
from 'datos/macroeconomico/financiero/rentas_pagadas_afp_riesgo_profesional_sistema_reparto/datos.parquet'
where seccion = 'RENTAS PAGADAS POR LAS ENTIDADES ASEGURADORAS POR RIESGO PROFESIONAL'
  and concepto = 'Total'
  and medida = 'Casos (Personas)'
  and es_agregado = true
  and mes is not null
order by anio, mes;
```

Listar valores de `concepto`:

```sql
select distinct concepto
from 'datos/macroeconomico/financiero/rentas_pagadas_afp_riesgo_profesional_sistema_reparto/datos.parquet'
order by 1;
```

## Categorías

### `seccion`

- RENTAS PAGADAS POR LAS ADMINISTRADORAS DE FONDOS DE PENSIONES POR RIESGO PROFESIONAL
- RENTAS PAGADAS POR LAS ENTIDADES ASEGURADORAS POR RIESGO PROFESIONAL
- RENTAS PAGADAS POR LAS ENTIDADES ASEGURADORAS Y ADMINISTRADORAS DE FONDOS DE PENSIONES POR RIESGOS PROFESIONALES DEL SISTEMA DE REPARTO
- RENTAS PAGADAS POR LAS ADMINISTRADORAS DE FONDOS DE PENSIONES POR RIESGO PROFESIONAL DEL SISTEMA DE REPARTO

### `concepto`

- Total
- Aguinaldo
- TOTAL 2011 - 2015

### `medida`

- AFP FUTURO DE BOLIVIA > Casos (Personas)
- AFP FUTURO DE BOLIVIA > Pagos (Bs)
- AFP FUTURO DE BOLIVIA > Promedio (Bs/Persona) (b)/
- AFP PREVISIÓN BBVA > Casos (Personas)
- AFP PREVISIÓN BBVA > Pagos (Bs)
- AFP PREVISIÓN BBVA > Promedio (Bs/Persona) (b)/
- Casos (Personas)
- Pagos (Bs)
- Promedio (Bs/Persona) (b)/
- LA VITALICIA DE SEGUROS Y REASEGUROS DE VIDA S.A. > Casos (Personas)
- LA VITALICIA DE SEGUROS Y REASEGUROS DE VIDA S.A. > Pagos (Bs)
- LA VITALICIA DE SEGUROS Y REASEGUROS DE VIDA S.A. > Promedio (Bs/Persona) (b)/
- SEGUROS PROVIDA S.A. > Casos (Personas)
- SEGUROS PROVIDA S.A. > Pagos (Bs)
- SEGUROS PROVIDA S.A. > Promedio (Bs/Persona) (b)/
- Futuro de Bolivia S.A. AFP > Casos (Personas)
- Futuro de Bolivia S.A. AFP > Pagos (Bs)
- Futuro de Bolivia S.A. AFP > Promedio (Bs/Persona) (b)/
- BBVA Previsión AFP S.A. > Casos (Personas)
- BBVA Previsión AFP S.A. > Pagos (Bs)
- BBVA Previsión AFP S.A. > Promedio (Bs/Persona) (b)/
- Futuro de Bolivia S.A. AFP > INVALIDEZ > IMPORTE (Bs)
- Futuro de Bolivia S.A. AFP > INVALIDEZ > No. DE CASOS (Personas)
- Futuro de Bolivia S.A. AFP > MUERTE > IMPORTE (Bs)
- Futuro de Bolivia S.A. AFP > MUERTE > No. CASOS POR CAUSANTES
- Futuro de Bolivia S.A. AFP > MUERTE > No. DE CASOS POR DERECHO HABIENTES
- BBVA Previsión AFP S.A. > INVALIDEZ > IMPORTE (Bs)
- BBVA Previsión AFP S.A. > INVALIDEZ > No. DE CASOS (Personas)
- BBVA Previsión AFP S.A. > MUERTE > IMPORTE (Bs)
- BBVA Previsión AFP S.A. > MUERTE > No. DE CASOS (Personas)

## De dónde viene

Cuadro `c01060909` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01060909.htm). Actualizado en la fuente el 2025-03-05; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Intendencia de Pensiones.
- Fuente: Autoridad de Fiscalización y Control Social de Pensiones (AP), ex-Intendencia de Pensiones.
- Fuente: Autoridad de Fiscalización y Control de Pensiones y Seguros (APS).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
