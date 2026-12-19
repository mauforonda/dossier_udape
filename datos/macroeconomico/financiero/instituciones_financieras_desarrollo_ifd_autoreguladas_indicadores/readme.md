# Instituciones financieras de desarrollo (IFD) autoreguladas - indicadores financieros

## Qué es

Datos mensuales de 2000 a 2013, en porcentaje. Las categorías del cuadro están en `concepto`.

|  |  |
| --- | --- |
| Periodo | 2000–2013, mensual |
| Unidad | En porcentaje |
| Territorio más detallado | nacional |
| Filas | 675 |
| Tema | macroeconómico / financiero / instituciones financieras de desarrollo (ifd’s) |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `mes` | integer | Mes (1 = enero, 12 = diciembre). Nulo: la fila no es de un mes en particular. |
| `concepto` | string | Categoría o concepto de la fila. |
| `concepto_ruta` | string | Ruta completa de `concepto` con los grupos que la contienen, separados por ' > '. Identifica la categoría sin ambigüedad cuando el nombre se repite. |
| `nivel` | integer | Nivel de profundidad en la jerarquía (1 = más general). |
| `valor` | number | Valor publicado (en porcentaje). Nulo si la fuente no da un número. |
| `notas` | string | Identificadores de las notas al pie que se aplican a la fila, separados por comas. |

- Cada fila es un valor del cuadro, identificado por: `anio`, `mes`, `concepto`, `concepto_ruta`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Use `concepto_ruta` para filtrar sin ambigüedad cuando `concepto` se repite en distintos grupos.
- La unidad es relativa (porcentaje, índice, tasa, precio o promedio): no sume los valores entre filas.

### Notas al pie

La columna `notas` indica las filas que llevan cada nota marcada; las demás valen para todo el cuadro.

- Los datos corresponden a las IFD u ONG financieras asociadas a FINRURAL, dedicadas fundamentalmente al Microcrédito y Autorreguladas.
- (2) La información a junio no esta anualizada.

### Definiciones y notas generales

- A partir de la aprobacion de la Ley de Servicios Financieros, las IFD se encuentran contempladas como entidades no bancarias en proceso de adecuación.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Cartera Vencida / Cartera Bruta»:

```sql
select anio, mes, valor
from 'datos/macroeconomico/financiero/instituciones_financieras_desarrollo_ifd_autoreguladas_indicadores/datos.parquet'
where concepto_ruta = 'CALIDAD DE CARTERA > Cartera Vencida / Cartera Bruta'
  and mes is not null
order by anio, mes;
```

Comparar por `concepto_ruta` en 2013, mes 12:

```sql
select concepto_ruta, valor
from 'datos/macroeconomico/financiero/instituciones_financieras_desarrollo_ifd_autoreguladas_indicadores/datos.parquet'
where concepto_ruta is not null
  and anio = 2013
  and mes = 12
order by valor desc;
```

Listar valores de `concepto_ruta`:

```sql
select distinct concepto_ruta, nivel
from 'datos/macroeconomico/financiero/instituciones_financieras_desarrollo_ifd_autoreguladas_indicadores/datos.parquet'
order by 1;
```

## Categorías

### `concepto` y su jerarquía (`concepto_ruta`)

31 categorías.

- ESTRUCTURA DE ACTIVOS
  - Disponibilidades/Total Activo
  - Inversiones Temporarias/Total Activo
  - Cartera / Total Activo
  - Otras Cuentas por cobrar / Total Activo
  - Bienes Realizables / Total Activo
  - Inversiones Permanentes / Total Activo
  - Bienes de Uso / Total Activo
  - Otros Activos / Total Activo
- RENTABILIDAD
  - Resultado Neto / Activo ROA
  - Resultado Neto / Patrimonio ROE
  - Resultado Neto / Ingresos Financieros
  - Ingresos Financieros / Activo
  - Ingresos Financieros / Cartera Bruta
- EFICIENCIA ADMINISTRATIVA
  - Gastos Administrativos / Cartera Bruta
  - Gastos Administrativos / Activo
- CALIDAD DE CARTERA
  - Cartera Vigente / Cartera Bruta
  - Cartera Vencida / Cartera Bruta
  - Cartera en Ejecución / Cartera Bruta
  - Previsión cartera incobrable / Cartera en Mora
- LIQUIDEZ
  - Disponibilidades / Pasivo
  - Disponibilidades + Inversiones Temporarias / Pasivo
  - Disponibilidades + Inversiones Temporarias / Activo
- SOLVENCIA
  - Patrimonio/Activo
  - Cartera Vencida+Ejecución/Patrimonio
  - Cartera Vencida+Ejecución-Prev/Patrimonio

## De dónde viene

Cuadro `c01060403` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01060403.htm). Actualizado en la fuente el 2025-03-05; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Asociación de Instituciones Financieras de Desarrollo (FINRURAL).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
