# Número de casos e importe de pensiones por muerte e invalidez, por riesgo profesional, del SIP

## Qué es

Datos mensuales de 2002 a 2025, en número (según el título). Las categorías del cuadro están en `concepto`, `medida`.

|  |  |
| --- | --- |
| Periodo | 2002–2025, mensual |
| Unidad | Número (según el título) |
| Territorio más detallado | nacional |
| Filas | 8316 |
| Tema | macroeconómico / financiero / pensiones - sistema integral de pensiones |
| Detalle que declara la fuente | (En número de personas y bolivianos) (2002 - 2025) |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `seccion` | string | Sección de la hoja a la que pertenece la fila. Filtre por una sección en cada consulta. |
| `anio` | integer | Año (gestión). |
| `mes` | integer | Mes (1 = enero, 12 = diciembre). Nulo: la fila no es de un mes en particular. |
| `concepto` | string | Categoría o concepto de la fila. |
| `medida` | string | Encabezado de columna del cuadro: qué mide el valor. Los niveles se separan con ' > '. |
| `valor` | integer | Valor publicado (número (según el título)). Nulo si la fuente no da un número. |
| `dato_faltante` | string | Por qué no hay número (según el símbolo de la fuente). Nulo cuando hay valor. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |
| `notas` | string | Identificadores de las notas al pie que se aplican a la fila, separados por comas. |

- Cada fila es un valor del cuadro, identificado por: `seccion`, `anio`, `mes`, `concepto`, `medida`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Para sumar, filtre `es_agregado = false`.
- Una fila con `mes` nulo es el valor del año (total, promedio o cierre, según el cuadro).

### Notas al pie

La columna `notas` indica las filas que llevan cada nota marcada; las demás valen para todo el cuadro.

- En el marco de la Ley N°065 de Pensiones de 10/12/2010, se establece el Sistema Integral de Pensiones - SIP (ex-Seguro Social Obligatorio SSO).
- En el marco de la Ley N°065 de Pensiones de 10/12/2010, se establece el Sistema Integral de Pensiones.
- (1.3) En el marco del Decreto Supremo N° 4585, de 15/09/2021, a partir de mayo 2023, las Administradoras de Fondos de Pensiones dejan de administrar el Sistema Integral de Pensiones. La administración del Sistema Integral de Pensiones está a cargo de la Gestora Pública de la Seguridad Social de Largo Plazo.
- (2) En el marco del Decreto Supremo N° 4585, de 15/09/2021, a partir de mayo 2023, las Administradoras de Fondos de Pensiones dejan de administrar el Sistema Integral de Pensiones.

### Definiciones y notas generales

- Nota: Número de casos se considera a la cantidad de cheques pagados.
- Los importes reflejan los pagos totales trimestrales y mensuales, según corresponda.
- n.d.: No disponible.
- En el marco del Decreto Supremo N° 4585, de 15/09/2021, a partir de mayo 2023, las Administradoras de Fondos de Pensiones dejan de administrar el Sistema Integral de Pensiones.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Total» (Casos (Personas)):

```sql
select anio, mes, valor
from 'datos/macroeconomico/financiero/numero_casos_e_importe_pensiones_muerte_e_invalidez_riesgo_profesional/datos.parquet'
where seccion = 'NÚMERO DE CASOS E IMPORTE DE PENSIONES DE INVALIDEZ, POR RIESGO PROFESIONAL, DEL SISTEMA INTEGRAL DE PENSIONES - SIP'
  and concepto = 'Total'
  and medida = 'Casos (Personas)'
  and es_agregado = true
  and mes is not null
order by anio, mes;
```

Listar valores de `concepto`:

```sql
select distinct concepto
from 'datos/macroeconomico/financiero/numero_casos_e_importe_pensiones_muerte_e_invalidez_riesgo_profesional/datos.parquet'
order by 1;
```

## Categorías

### `seccion`

- NÚMERO DE CASOS E IMPORTE DE PENSIONES POR MUERTE POR RIESGO PROFESIONAL DEL SEGURO SOCIAL OBLIGATORIO - SSO
- NÚMERO DE CASOS E IMPORTE DE PENSIONES POR MUERTE POR RIESGO PROFESIONAL DEL SISTEMA INTEGRAL DE PENSIONES - SIP
- NÚMERO DE CASOS E IMPORTE DE PENSIONES DE INVALIDEZ POR RIESGO PROFESIONAL DEL SEGURO SOCIAL OBLIGATORIO - SSO
- NÚMERO DE CASOS E IMPORTE DE PENSIONES DE INVALIDEZ, POR RIESGO PROFESIONAL, DEL SISTEMA INTEGRAL DE PENSIONES - SIP
- NÚMERO DE CASOS E IMPORTE DE PENSIONES POR MUERTE E INVALIDEZ, POR RIESGO PROFESIONAL, DEL SISTEMA INTEGRAL DE PENSIONES - SIP

### `concepto`

- Total
- Aguinaldo

### `medida`

- RIESGO PROFESIONAL MUERTE > LA VITALICIA DE SEGUROS Y REASEGUROS DE VIDA S.A. > Casos (Personas)
- RIESGO PROFESIONAL MUERTE > LA VITALICIA DE SEGUROS Y REASEGUROS DE VIDA S.A. > Importe (Bs)
- RIESGO PROFESIONAL MUERTE > LA VITALICIA DE SEGUROS Y REASEGUROS DE VIDA S.A. > Promedio (Bs/Persona)
- RIESGO PROFESIONAL MUERTE > SEGUROS PROVIDA S.A. > Casos (Personas)
- RIESGO PROFESIONAL MUERTE > SEGUROS PROVIDA S.A. > Importe (Bs)
- RIESGO PROFESIONAL MUERTE > SEGUROS PROVIDA S.A. > Promedio (Bs/Persona)
- RIESGO PROFESIONAL MUERTE > AFP FUTURO DE BOLIVIA S.A. > Casos (Personas)
- RIESGO PROFESIONAL MUERTE > AFP FUTURO DE BOLIVIA S.A. > Importe (Bs)
- RIESGO PROFESIONAL MUERTE > AFP FUTURO DE BOLIVIA S.A. > Promedio (Bs/Persona)
- RIESGO PROFESIONAL MUERTE > AFP PREVISIÓN S.A. > Casos (Personas)
- RIESGO PROFESIONAL MUERTE > AFP PREVISIÓN S.A. > Importe (Bs)
- RIESGO PROFESIONAL MUERTE > AFP PREVISIÓN S.A. > Promedio (Bs/Persona)
- Casos (Personas)
- Importe (Bs)
- Promedio (Bs/Persona)
- RIESGO PROFESIONAL INVALIDEZ > LA VITALICIA DE SEGUROS Y REASEGUROS DE VIDA S.A. > Casos (Personas)
- RIESGO PROFESIONAL INVALIDEZ > LA VITALICIA DE SEGUROS Y REASEGUROS DE VIDA S.A. > Importe (Bs)
- RIESGO PROFESIONAL INVALIDEZ > LA VITALICIA DE SEGUROS Y REASEGUROS DE VIDA S.A. > Promedio (Bs/Persona)
- RIESGO PROFESIONAL INVALIDEZ > SEGUROS PROVIDA S.A. > Casos (Personas)
- RIESGO PROFESIONAL INVALIDEZ > SEGUROS PROVIDA S.A. > Importe (Bs)
- RIESGO PROFESIONAL INVALIDEZ > SEGUROS PROVIDA S.A. > Promedio (Bs/Persona)
- RIESGO PROFESIONAL INVALIDEZ > AFP FUTURO DE BOLIVIA S.A. > Casos (Personas)
- RIESGO PROFESIONAL INVALIDEZ > AFP FUTURO DE BOLIVIA S.A. > Importe (Bs)
- RIESGO PROFESIONAL INVALIDEZ > AFP FUTURO DE BOLIVIA S.A. > Promedio (Bs/Persona)
- RIESGO PROFESIONAL INVALIDEZ > AFP PREVISIÓN S.A. > Casos (Personas)
- RIESGO PROFESIONAL INVALIDEZ > AFP PREVISIÓN S.A. > Importe (Bs)
- RIESGO PROFESIONAL INVALIDEZ > AFP PREVISIÓN S.A. > Promedio (Bs/Persona)
- RIESGO PROFESIONAL MUERTE > GESTORA PÚBLICA DE LA SEGURIDAD SOCIAL DE LARGO PLAZO > Casos (Personas)
- RIESGO PROFESIONAL MUERTE > GESTORA PÚBLICA DE LA SEGURIDAD SOCIAL DE LARGO PLAZO > Importe (Bs)
- RIESGO PROFESIONAL MUERTE > GESTORA PÚBLICA DE LA SEGURIDAD SOCIAL DE LARGO PLAZO > Promedio (Bs/Persona)
- RIESGO PROFESIONAL INVALIDEZ > GESTORA PÚBLICA DE LA SEGURIDAD SOCIAL DE LARGO PLAZO > Casos (Personas)
- RIESGO PROFESIONAL INVALIDEZ > GESTORA PÚBLICA DE LA SEGURIDAD SOCIAL DE LARGO PLAZO > Importe (Bs)
- RIESGO PROFESIONAL INVALIDEZ > GESTORA PÚBLICA DE LA SEGURIDAD SOCIAL DE LARGO PLAZO > Promedio (Bs/Persona)

## De dónde viene

Cuadro `c01060910` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01060910.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Autoridad de Fiscalización y Control de Pensiones y Seguros (APS).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
