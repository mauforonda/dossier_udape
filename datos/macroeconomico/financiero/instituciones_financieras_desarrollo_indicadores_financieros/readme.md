# Instituciones financieras de desarrollo - indicadores financieros

## Qué es

Datos anuales de 2014 a 2025, en porcentaje. Las categorías del cuadro están en `concepto`.

|  |  |
| --- | --- |
| Periodo | 2014–2025, anual |
| Unidad | En porcentaje |
| Territorio más detallado | nacional |
| Filas | 956 |
| Tema | macroeconómico / financiero / instituciones financieras de desarrollo (ifd’s) |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `concepto` | string | Categoría o concepto de la fila. |
| `concepto_ruta` | string | Ruta completa de `concepto` con los grupos que la contienen, separados por ' > '. Identifica la categoría sin ambigüedad cuando el nombre se repite. |
| `nivel` | integer | Nivel de profundidad en la jerarquía (1 = más general). |
| `valor` | number | Valor publicado (en porcentaje). Nulo si la fuente no da un número. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |

- Cada fila es un valor del cuadro, identificado por: `anio`, `concepto`, `concepto_ruta`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Use `concepto_ruta` para filtrar sin ambigüedad cuando `concepto` se repite en distintos grupos.
- La unidad es relativa (porcentaje, índice, tasa, precio o promedio): no sume los valores entre filas.

### Definiciones y notas generales

- Nota: La información corresponde al 31 de diciembre de cada año.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «SPREAD EFECTIVO»:

```sql
select anio, valor
from 'datos/macroeconomico/financiero/instituciones_financieras_desarrollo_indicadores_financieros/datos.parquet'
where concepto_ruta = 'EFICIENCIA ADMINISTRATIVA > UTILIZACIÓN DEL SPREAD EFECTIVO > SPREAD EFECTIVO'
  and es_agregado = true
order by anio;
```

Comparar por `concepto_ruta` en 2025:

```sql
select concepto_ruta, valor
from 'datos/macroeconomico/financiero/instituciones_financieras_desarrollo_indicadores_financieros/datos.parquet'
where not es_agregado
  and concepto_ruta is not null
  and anio = 2025
order by valor desc;
```

Listar valores de `concepto_ruta`:

```sql
select distinct concepto_ruta, nivel
from 'datos/macroeconomico/financiero/instituciones_financieras_desarrollo_indicadores_financieros/datos.parquet'
order by 1;
```

## Categorías

### `concepto` y su jerarquía (`concepto_ruta`)

94 categorías.

- ESTRUCTURA DE ACTIVOS
  - Disponibilidades / Total Activo
  - Inversiones Temporarias/Total Activo
  - Cartera / Total Activo
  - Otras Cuentas por cobrar / Total Activo
  - Bienes Realizables / Total Activo
  - Inversiones Permanentes / Total Activo
  - Bienes de Uso / Total Activo
  - Otros Activos / Total Activo
- ESTRUCTURA DE PASIVOS
  - Oblig.con el público/Pasivo+Patrimonio
  - Oblig.con Bancos y Ent. Fin./Pasivo+Patrimonio
  - Obligaciones Subordinadas/Pasivo+Patrimonio
- CALIDAD DE CARTERA
  - Cartera Vigente / Cartera Bruta
  - Cartera reprogramada o reestructurada / Cartera Bruta
  - Cartera Vencida / Cartera Bruta
  - Cartera en Ejecución / Cartera Bruta
  - Cartera Vencida Total + Ejecución Total / Cartera Bruta
  - Cartera Reprog. o Reestructurada Vigente / Cartera Vigente Total
  - Cartera Reprog. o Reestruct. Vencida y Ejec. / Cartera Reprog. o Reestruct. Total
  - Prod. Financieros Devengados por Cobrar Cartera / Cartera Bruta
  - Prev.Cartera Incobrable / Cartera Bruta
  - Previsión cartera incobrable / Cartera en Mora
- LIQUIDEZ
  - Disponibilidades / Pasivo
  - Disponibilidades + Inversiones Temporarias / Pasivo
  - Disponibilidades + Inversiones Temporarias / Activo
- SOLVENCIA
  - Patrimonio/Activo
  - Patrimonio/Activo+Contingente
  - Cartera Vencida+Ejecución/Patrimonio
  - Cartera vencida + Ejec. reprog. o reestruct. / Patrimonio
  - Cartera Vencida+Ejecución-Prev/Patrimonio
  - Coeficiente de Adecuación Patrimonial
- ESTRUCTURA FINANCIERA
  - Coeficiente de Adecuación Patrimonial
  - Activo Productivo / Activo + Contingente
  - Pasivo con Costo / Pasivo + Contingente
  - Activo Productivo - Pasivo con Costo / Pasivo con Costo
  - Activo Improductivo / Patrimonio
- RENTABILIDAD
  - Resultado Financiero Bruto / (Activo+Contingente)
  - Resultado de Operación Bruto / (Activo+Contingente)
  - Result. de Operación después de Incobrables / (Activo+Contingente)
  - Resultado de Operación Neto / (Activo+Contingente)
  - Result. de Operación Neto antes de Impuestos (Activo+Contingente)
  - Resultado Neto de la Gestión / (Activo+Contingente) [ROA]
  - Resultado Neto de la Gestión / Patrimonio [ROE]
- RESULTADOS
  - Ingresos Financieros / Activo+Contingente
  - Ingresos Financieros / Cartera Bruta
  - Resultado Neto / Ingresos Financieros
  - Gastos Financieros / Activo+Contingente
  - Gastos Financieros / Pasivos con costo promedio
  - Ajustes netos por inflación y por diferencias de cambio / Activo+Contingente
  - Cargos por Incob.Netos de Recuper. / Activo+Contingente
  - Otros Ingresos Operativos Netos / Activo+Contingente
  - Gastos de Administración/(Activo+Contingente)
  - Ing.Extraord. Y de Gest.Ant.Netos / Activo+Contingente
  - Deprec.y Desval.Bienes de Uso / Bienes de uso-Terrenos
- INGRESOS Y GASTOS FINANCIEROS
  - Productos por Cartera Vigente / Cartera Vigente
  - Productos por Cartera Reprog. Y Reestruct. Vigente / Cartera Reprog.y Reestruct. Vigente
  - Productos por Cartera Vencida y en Ejecución / Cartera Vencida y en Ejecución
  - Productos por Cartera Reprog. Y Reestruct. Vencida y en Ejec. / Cartera Reprog.y Reestruct. Vencida y en Ejec.
  - Int. Penales Cartera Vencida Total /Productos cartera vencida total
  - Int. Penales Cartera en Ejecución Total /Productos cartera en Ejecución
  - Int. Penales Cartera Vencida Total y en Ejecución Total /Productos cartera vencida total y en ejecución total
  - Int.Oblig.con Emp.con participación Estatal / Oblig.c/emp.con particip. Estatal
  - Cargos por Oblig.con el BCB / Oblig.con el BCB
- EFICIENCIA ADMINISTRATIVA
  - RATIOS DE EFICIENCIA
    - Gastos de Administración/(Activo+Contingente)
    - Gastos de Administración/Activo Productivo Promedio neto de Contingente
    - Gastos de Administración/(Cartera+Contingente)
  - ESTRUCTURA DE GASTOS DE ADMINISTRACION
    - Gastos de Personal/Gastos de Administración
    - Deprec.y Amortizaciones/Gastos de Administración
    - Otros Gastos Administración/Gastos de Administración
    - Gastos de Administración/Total Egresos
  - CÁLCULO DEL SPREAD EFECTIVO
    - SPREAD EFECTIVO
      - MARGEN FINANCIERO
        - Margen Financiero en Activos ProductivosPromedio Neto de Contingente
          - Ingreso Financiero Promedio en Activos Productivos Neto de Contingente
          - Costo Promedio de Fondos
      - MARGEN OPERATIVO
  - UTILIZACIÓN DEL SPREAD EFECTIVO
    - SPREAD EFECTIVO
      - Incobrabilidad
      - Gastos administrativos
      - Resultados extraordinarios
      - Resultados gestiones anteriores

## De dónde viene

Cuadro `c01060406` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01060406.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Asociación de Instituciones Financieras de Desarrollo (FINRURAL).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
