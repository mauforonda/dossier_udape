# Indicadores financieros - mutuales de ahorro y préstamo

## Qué es

Datos de 2014, en porcentaje. Las categorías del cuadro están en `concepto`.

|  |  |
| --- | --- |
| Periodo | 2014, anual |
| Unidad | En porcentaje |
| Territorio más detallado | nacional |
| Filas | 86 |
| Tema | macroeconómico / financiero / sistema no bancario |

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
| `notas` | string | Identificadores de las notas al pie que se aplican a la fila, separados por comas. |

- Cada fila es un valor del cuadro, identificado por: `anio`, `concepto`, `concepto_ruta`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Use `concepto_ruta` para filtrar sin ambigüedad cuando `concepto` se repite en distintos grupos.
- La unidad es relativa (porcentaje, índice, tasa, precio o promedio): no sume los valores entre filas.

### Notas al pie

La columna `notas` indica las filas que llevan cada nota marcada; las demás valen para todo el cuadro.

- (1) La cartera incluye el total de la cartera vigente, vencida, en ejecución, incluyendo la cartera reprogramada o reestructurada. Se excluyen productos y no se deducen previsiones.
- (2) En MN y MNUFV, 0% créditos al sector productivo (directo y contingente) empresariales microcrédito y PYME, 0.25% créditos al sector no productivo (directo y contingente) empresariales microcrédito y PYME, vivienda y consumo (otorgados antes del 17.12.09),1.5% consumo (otorgados a partir del 17.12.2009 hasta el 16.12.2010) y 3% consumo (otorgados a partir del 17.12.2010). En ME y MNMV, 1% créditos (contingente), empresariales microcrédito y PYME, 2.5% créditos (directo) empresarial, microcrédito PYME, vivienda y consumo (otorgados antes del 17.12.09), 5% consumo (otorgados a partir del 17.12.2009 hasta el 16.12.2010) y 7% consumo (otorgados a partir del 17.12.2010).
- (3) En MN y MNUFV, 2.5% créditos al sector productivo (directo y contingente) empresariales microcrédito y PYME, 5% créditos al sector no productivo (directo y contingente) empresariales microcrédito y PYME, vivienda y consumo (otorgados antes del 17.12.09), 6.5% consumo (otorgados a partir del 17.12.2009 hasta el 16.12.2010) y 6.5% (otorgados a partir del 17.12.2010). En ME y MNMV, 5% créditos (directo y contingente), empresariales microcrédito y PYME, vivienda y consumo (otorgados antes del 17.12.09), 8% consumo (otorgados a partir del 17.12.2009 hasta el 16.12.2010) y 12% consumo (otorgados a partir del 17.12.2010).
- (4) Obligaciones vista, caja de ahorro y DPFs a 30 días.
- (5) Abonos menos cargos por diferencias de cambio y por ajustes por inflación
- (6) Promedio obligaciones vista, caja de ahorros y DPF
- (7) El total de los egresos no incluye las cuentas 420.00 y 490.00 para el cálculo de este indicador.
- (8) A partir de 01.2004, para el cálculo del margen financiero no se incluye la cuenta 544.00 ni la cuenta 443.00, las cuales se incorporan en el cálculo del margen operativo
- (9) Ingresos financieros provenientes de activos productivos / activos productivos promedio netos de contingente. A partir de 01.2004 se excluyen del cálculo los ingresos provenientes de cartera vencida (515.00), cartera en ejecución (516.00), cuentas por cobrar (517.00) y disponibilidades (511.00).
- (10) Gastos financieros / Activos Promedio.
- (11) ((Ing. Finan. * Act. Prod. Prom.) - (Ing. Finan. provenientes de Act. Prod. * Act. Prom.))/(Act. Prom. * Act. Prod. Prom.). A partir de 01.2004 se incorporan en el cálculo los ingresos provenientes de cartera vencida (515.00), cuentas por cobrar (517.00) y disponibilidades (511.00)
- (*) Anualizado

### Definiciones y notas generales

- Nota: La información corresponde al 31 de diciembre de cada año
- A partir del 23.11.2015, las Mutuales de Ahorro y Préstamo pasaron a ser Entidades Financieras de Vivienda.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «SPREAD EFECTIVO»:

```sql
select anio, valor
from 'datos/macroeconomico/financiero/indicadores_financieros_mutuales_ahorro_prestamo__pct/datos.parquet'
where concepto_ruta = 'EFICIENCIA ADMINISTRATIVA > CÁLCULO DEL SPREAD EFECTIVO > SPREAD EFECTIVO'
  and es_agregado = true
order by anio;
```

Comparar por `concepto_ruta` en 2014:

```sql
select concepto_ruta, valor
from 'datos/macroeconomico/financiero/indicadores_financieros_mutuales_ahorro_prestamo__pct/datos.parquet'
where not es_agregado
  and concepto_ruta is not null
  and anio = 2014
order by valor desc;
```

Listar valores de `concepto_ruta`:

```sql
select distinct concepto_ruta, nivel
from 'datos/macroeconomico/financiero/indicadores_financieros_mutuales_ahorro_prestamo__pct/datos.parquet'
order by 1;
```

## Categorías

### `concepto` y su jerarquía (`concepto_ruta`)

101 categorías.

- ESTRUCTURA DE ACTIVOS
  - Disponibilidades / Activos
  - Cartera Neta / Activo
- ESTRUCTURA DE PASIVOS
  - Oblig.con el Público/Pasivo+Patrimonio
  - Oblig.con el Público y con Empresas con Particip.Estatal/Pasivo+Patrimonio
  - Oblig.con Bancos y Ent. Fin./Pasivo+Patrimonio
  - Obligaciones Subordinadas/Pasivo+Patrimonio
- ESTRUCTURA OBLIGACIONES CON EL PÚBLICO
  - Oblig. Pers. Jurídicas e Institucionales /Total Oblig. Público
  - Oblig. Personas. Naturales /Total Oblig. Público
  - Días de permanencia de los depósitos a plazo fijo
- CALIDAD DE CARTERA
  - Cartera Vigente Total/Cartera
  - Cartera reprogramada o reestructurada/ Cartera
  - Cartera Vencida Total+Ejecución Total /Cartera
  - Cartera reprogramada o reestructurada vigente/ Cartera vigente total
  - Cartera Reprog. o Reestruct. Vencida y Ejec./ Cartera Reprog. o Reestruct. Total
  - Prod. Financieros Devengados por Cobrar Cartera/Cartera
  - Prev.Cartera Incobrable/Cartera
  - A Cartera con requerimiento de previsión conforme a
  - B Cartera con requerimiento de previsión conforme a
  - C Cartera con requerimiento de previsión del 20%
  - D Cartera con requerimiento de previsión del 50%
  - E Cartera con requerimiento de previsión del 80%
  - F Cartera con requerimiento de previsión del 100%
- LIQUIDEZ
  - Disponibilidades/Oblig.a Corto Plazo
  - Disponib.+Inv.Temp./Oblig.a Corto Plazo
  - Disponib.+Inv.Temp./Pasivo
  - Disponibilidades+Inv.Temporarias/Activo
- SOLVENCIA
  - Patrimonio/Activo
  - Patrimonio/Activo+Contingte.
  - Cartera Vencida Total + Ejecución Total / Patrimonio
  - Cartera Vencida + Ejec. reprog. o reestruct./Patrimonio
  - Cartera Vencida Total + Eje.Total - Prev/Patrimonio
  - Coeficiente de Adecuación Patrimonial
- ESTRUCTURA FINANCIERA
  - Activo Productivo/Activo+Contingente
  - Pasivo con Costo/Pasivo+Contingente
  - Activo Productivo-Pasivo con Costo/Pasivo con Costo
  - Activo improductivo/Patrimonio
- RENTABILIDAD
  - Resultado Financiero Bruto/(Activo + Contingente)
  - Result.de Operación Bruto/(Activo+Contingente)
  - Resultado de operación después de Incobrables /(Activo + Contingente)
  - Result. de Operación Neto/(Activo + Contingente)
  - Result.de Operación Neto Antes de Impuestos/(Activo+Contingente)
  - Result.Neto de la Gestión/(Activo+Contingente) (ROA)
  - Result.Neto de la Gestión/Patrimonio (ROE)
- RESULTADOS
  - Ingresos Financieros/Activo+Contingente
  - Gastos Financieros/Activo+Contingente
  - Gastos Financieros/Pasivos con costo promedio
  - Ajustes netos por inflación y por diferencias de cambio/Activo+Conting.
  - Cargos por Incob.Netos de Recuper./Activo+Conting.
  - Otros Ingresos Operativos Netos/Activo+Contingente.
  - Gastos de Administración/(Activo+Contingente)
  - Ing.Extraord.y de Gest.Ant.Netos/Activo+Conting.
  - Deprec.y Desval.Bienes de Uso/Bienes de Uso-Terrenos.
- INGRESOS Y GASTOS FINANCIEROS
  - Productos por Cartera Vigente/Cartera Vigente.
  - Productos por Cartera Reprog. y Reestruct. Vigente/ Cartera Reprog. y Reestruct. Vigente
  - Productos por CarteraVencida y en Ejecución/Cartera Vencida y en Ejecución
  - Productos por Cartera Reprog. y Reestruct. Vencida y en Ejec. /Cartera Reprog. y Reestruct. Vencida y en Ejec.
  - Int. penales Cartera Vencida Total / Productos cartera vencida total
  - Int. penales Cartera en Ejecución Total / Productos cartera en Ejecución
  - Int. penales Cartera Vencida Total y en Ejecución Total / Productos cartera Vencida Total y en Ejecución Total
  - Int.Oblig.Púb.a la Vista/Oblig.Púb. a la Vista
  - Int.Deptos.Caja de Ahorro/Ob.Púb.Ctas.Ahorro
  - Int.Depósitos Púb.a Plazo/Dptos.Púb.a Plazo
  - Int.Oblig.con Emp.con participación Estatal/Oblig.c/emp.con particip.Estatal
  - Cargos por Oblig.con el B.C.B./Oblig.con el B.C.B.
- EFICIENCIA ADMINISTRATIVA
  - RATIOS DE EFICIENCIA
    - Gastos de Administración/(Activo+Contingente)
    - Gastos de Administración/Activo Productivo Promedio neto de Contingente
    - Gastos de Administración/(Cartera+Contingente)
    - Gastos de Administración/Depósitos
  - ESTRUCTURA DE GASTOS DE ADMINISTRACIÓN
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
        - Impacto Activos Improductivos Promedio Neto de Contingente
      - MARGEN OPERATIVO
  - UTILIZACIÓN DEL SPREAD EFECTIVO
    - SPREAD EFECTIVO
      - Incobrabilidad
      - Gastos administrativos
      - Resultados extraordinarios
      - Resultados gestiones anteriores
      - Ajustes netos por inflación y por diferencia de cambio
  - UTILIDAD NETA

## De dónde viene

Cuadro `c01060307` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01060307.htm). Actualizado en la fuente el 2025-03-05; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Autoridad de Supervisión del Sistema Financiero (ASFI).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
