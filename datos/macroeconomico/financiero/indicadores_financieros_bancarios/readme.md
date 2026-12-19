# Indicadores financieros bancarios

## Qué es

Datos anuales de 1992 a 2013, en porcentaje. Las categorías del cuadro están en `concepto`.

|  |  |
| --- | --- |
| Periodo | 1992–2013, anual |
| Unidad | En porcentaje |
| Territorio más detallado | nacional |
| Filas | 1713 |
| Tema | macroeconómico / financiero / sistema bancario |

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

- (1.1) Obligaciones vista , caja de ahorros y DPF a 30 días
- (1.2) La cartera incluye el total de la cartera vigente, vencida, en ejecución, incluyendo la cartera reprogramada o reestructurada. Se excluyen productos y no se deducen previsiones.
- (2.1) Anualizado
- (2.2) Obligaciones vista, caja de ahorro y DPFs a 30 días.
- (3.1) Abonos menos cargos por ajustes por inflación.
- (3.2) Anualizado.
- (4.1) Promedio obligaciones vista , caja de ahorros y DPF
- (4.2) Abonos menos cargos por diferencias de cambio y por ajustes por inflación.
- (5.1) A partir de 01.2000 no incluye la cuenta 420.00.
- (5.2) Promedio obligaciones vista, caja de ahorros y DPF
- (6.1) Ingresos provenientes de activos productivos / activos productivos promedio.
- (6.2) A partir de 01.2000, el total de los egresos no incluye la cuenta 420.00 para el cálculo de este indicador
- (7.1) Gastos financieros / activos promedios. A partir de 01.2000 no incluye la cuenta 420.00.
- (7.2) Ingresos financieros provenientes de activos productivos / activos productivos promedio netos de contingente, provenientes de cartera vencida (515.00), cartera en ejecución (516.00), cuentas por cobrar (517.00) y disponibilidades (511.00).
- (8.1) ((Ing. Finan. * Act. Prod. Prom.) - ( Ing. Finan. provenientes de Act. Prod. * Act. Prom.))/ ( Act. Prom. * Act. Prod. Prom.)
- (8.2) Gastos financieros / Activos Promedio. A partir de 01.2000 no incluye la cuenta 420.00
- (9.1) Ingresos Operativos Netos / Activos Promedio.
- (9.2) ((Ing. Finan. * Act. Prod. Prom.) - (Ing. Finan. provenientes de Act. Prod. * Act. Prom.))/(Act. Prom. * Act. Prod. Prom.), los ingresos provenientes de cartera vencida (515.00), cuentas por cobrar (517.00) y disponibilidades (511.00).
- (10) Ingresos Operativos Netos/Activos Promedio.

### Definiciones y notas generales

- Con la aprobación de la Ley de Servicios Financieros, la estructura del sistema financiero cambia, por tanto, a partir del 2014 los datos del Dossier sobre indicadores financieros se presentan desagregados por tipo de entidad (Banco Múltiples, PYME, Entidades Financieras de Vivienda y Cooperativas).

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «SPREAD EFECTIVO»:

```sql
select anio, valor
from 'datos/macroeconomico/financiero/indicadores_financieros_bancarios/datos.parquet'
where concepto_ruta = 'CALCULO DEL SPREAD EFECTIVO > SPREAD EFECTIVO'
  and es_agregado = true
order by anio;
```

Comparar por `concepto_ruta` en 2013:

```sql
select concepto_ruta, valor
from 'datos/macroeconomico/financiero/indicadores_financieros_bancarios/datos.parquet'
where not es_agregado
  and concepto_ruta is not null
  and anio = 2013
order by valor desc;
```

Listar valores de `concepto_ruta`:

```sql
select distinct concepto_ruta, nivel
from 'datos/macroeconomico/financiero/indicadores_financieros_bancarios/datos.parquet'
order by 1;
```

## Categorías

### `concepto` y su jerarquía (`concepto_ruta`)

119 categorías.

- ESTRUCTURA DE ACTIVOS
  - Disponibilidades/Activo
  - Cartera / Activo
- ESTRUCTURA DE PASIVOS
  - Oblig.con el Público/Pasivo+Patrimonio
  - Oblig.con Bancos y Ent. Fin./Pasivo+Patrimonio
  - Títulos Valores en Circulación/Pasivo+Patrimonio
  - Obligaciones Subordinadas/Pasivo+Patrimonio
  - Oblig.con el Público y con Empresas con Particip.Estatal/Pasivo+Patrimonio
- CALIDAD DE CARTERA
  - Cartera Vigente/Cartera
  - Cartera con atraso hasta 30 días/Cartera
  - Cartera Vencida + Cartera Ejecución/Cartera
  - Prod.Dev.por Cobrar Cartera/Cartera
  - Prev.Cartera Incobrable/Cartera
  - Calificación de Riesgo de Cartera 1
  - Calificación de Riesgo de Cartera 2
  - Calificación de Riesgo de Cartera 3
    - Calificación de Riesgo de Cartera 3A
    - Calificación de Riesgo de Cartera 3B
  - Calificación de Riesgo de Cartera 4
  - Calificación de Riesgo de Cartera 5
- LIQUIDEZ
  - Disponibilidades/Oblig.a Corto Plazo
  - Disponib.+Inv.Temp./Oblig.a Corto Plazo
  - Disponib.+Inv.Temp./Pasivo-Titulo Valor Conv.Oblig.en Cap.
  - Disponibilidades+Inv.Temporarias/Activo
  - Disponib.+Inv.Temp./Pasivo
- SOLVENCIA
  - Patrimonio+Tit.Valor Conv.Oblig.en Cap./Activo
  - Patrimonio+Tit. Valor Conv.Oblig.en Cap./Activo+Contingte.
  - Cart.Vencida+Ejecución/Patrim+Tit.Valor Conv.Oblig.en Cap.
  - Cart.Vencida+Ejec-Prev./Patrim+Tit.Valor Conv.Oblig. en Cap.
  - Coeficiente de Adecuación Patrimonial
  - Cart.VencidaT.+Ejecución T/Patrim+Tit.Valor Conv.Oblig.en Cap.
  - Cart.Vencida T+ Ejec T -Prev T./Patrim+Tit.Valor Conv.Oblig. en Cap.
  - Patrimonio/Activo
  - Patrimonio/Activo+Contingte.
  - Cartera Vencida Total + Ejecución Total / Patrimonio
  - Cartera Vencida Total + Eje.Total - Prev/Patrimonio
- ESTRUCTURA FINANCIERA
  - Activo Productivo/Activo+Contingente
  - Pasivo con Costo/Pasivo+Contingente
  - Activo Productivo-Pasivo con Costo/Pasivo con Costo
  - Activo improductivo/patrimonio + Tit Valor Conv. en Cap
  - Activo improductivo/Patrimonio
- RENTABILIDAD
  - Result. Fin antes de Incob./Activo+Contingente
  - Result.Fin.después de Incob./Activo+Contingente
  - Result.de Operación Bruto/Activo+Contingente
  - Result. de Operación Neto Despues del IUE/Activo+Conting.
  - Result.Neto de la Gestión/Activo+Contingente (ROA)
  - Result. Neto de la Gestión/Patrimonio (ROE)
  - Result.de Operación Neto Antes del IUE/Activo+Contingente
  - Resultado Neto de la Gestión/Patrimonio (ROE)
- RESULTADOS
  - Ingresos Financieros/Activo+Contingente
  - Gastos Financieros/Activo+Contingente
  - Ajustes por inflación netos/Activo+Conting.
  - Cargos por Incob.Netos de Recuper./Activo+Conting.
  - Otros Ingresos Operativos Netos/Activo+Contingente
  - Gastos de Administración/Activo+Contingente
  - Ing.Extraord.y de Gest.Ant.Netos/Activo+Conting.
  - Deprec.y Desval.Bienes de Uso/Bienes de Uso-Terrenos
  - Result. Neto de la Gestión/Activo+Conting.
  - Ajustes netos por inflación y por diferencias de cambio/Activo+Conting.
- DEVENGAMIENTO DE INTERESES
  - Productos por Cartera Vigente/Cartera Vigente
  - Prod. Cartera atraso 30 días/Cartera atraso 30 días
  - Productos por Cartera en Mora/Cartera en Mora
  - Int.Oblig.Púb.a la Vista/Oblig.Púb. a la Vista
  - Int.Deptos.Caja de Ahorro/Ob.Púb.Ctas.Ahorro
  - Int.Depósitos Púb.a Plazo/Dptos.Púb.a Plazo
  - Cargos por Oblig.con el B.C.B./Oblig.con el B.C.B.
  - Int.Oblig.con Emp.con Participación Estatal/Oblig.c/emp.con Part.Estatal
- EFICIENCIA ADMINISTRATIVA
  - RATIOS DE EFICIENCIA
    - Gastos de Administración/Activo+Contingente
    - Gastos de Administración/Activo Productivo neto de Conting.
    - Gastos de Administración/Cartera Bruta+Contingente
    - Gastos de Administración/Depósitos
  - ESTRUCTURA DE GASTOS DE ADMINISTRACIÓN
    - Gastos de Personal/Gastos de Administración
    - Deprec.y Amortizaciones/Gastos de Administración
    - Otros Gastos Administración/Gastos de Administración
    - Gastos de Administración/Total Egresos
- CALCULO DEL SPREAD EFECTIVO
  - SPREAD EFECTIVO
    - MARGEN FINANCIERO
      - Margen Financiero en Activos Productivos
        - Ingreso Promedio en Activos Productivos
        - Costo Promedio de Fondos
        - Impacto Activos Improductivos
      - Margen Financiero en Activos Productivos Promedio Neto de Contingente
        - Ingreso Promedio en Activos Productivos Neto de Contingente
        - Costo Promedio de Fondos
        - Impacto Activos Improductivos Promedio Neto de Contingente
    - MARGEN OPERATIVO
- UTILIZACION DEL SPREAD EFECTIVO
  - SPREAD EFECTIVO
    - Incobrabilidad
    - Gastos administrativos
    - Resultados extraordinarios
    - Resultados gestiones anteriores
    - Ajustes netos por inflación y por diferencia de cambio
  - UTILIDAD NETA
- ESTRUCTURA OBLIGACIONES CON EL PÚBLICO
  - Oblig. Pers. Juridicas e Institucionales/Total Oblig. Público
  - Oblig.Personas Naturales /Total Oblig. Público
  - Días de permanencia de los depósitos a plazo fijo
- CALIFICACIÓN DE CARTERA POR NIVEL DE PREVISIÓN
  - A Cartera con requerimiento de previsión del 1%
  - B Cartera con requerimiento de previsión del 5%
  - C Cartera con requerimiento de previsión del 10%
  - D Cartera con requerimiento de previsión del 20%
  - E Cartera con requerimiento de previsión del 30%
  - F Cartera con requerimiento de previsión del 50%
  - G Cartera con requerimiento de previsión del 80%
  - H Cartera con requerimiento de previsión del 100%

## De dónde viene

Cuadro `c01060203` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01060203.htm). Actualizado en la fuente el 2024-10-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Superintendencia de Bancos y Entidades Financieras (SBEF).
- Fuente: Autoridad de Supervisión del Sistema Financiero (ASFI) ex Superintendencia de Bancos y Entidades Financieras (SBEF).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
