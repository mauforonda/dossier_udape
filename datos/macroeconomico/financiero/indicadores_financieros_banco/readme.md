# Indicadores financieros por banco

## Qué es

Datos anuales de 1998 a 2013, en porcentaje. Las categorías del cuadro están en `concepto`, `medida`.

|  |  |
| --- | --- |
| Periodo | 1998–2013, anual |
| Unidad | En porcentaje |
| Territorio más detallado | nacional |
| Filas | 16477 |
| Tema | macroeconómico / financiero / sistema bancario |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `concepto` | string | Categoría o concepto de la fila. |
| `concepto_ruta` | string | Ruta completa de `concepto` con los grupos que la contienen, separados por ' > '. Identifica la categoría sin ambigüedad cuando el nombre se repite. |
| `nivel` | integer | Nivel de profundidad en la jerarquía (1 = más general). |
| `medida` | string | Encabezado de columna del cuadro: qué mide el valor. Los niveles se separan con ' > '. |
| `valor` | number | Valor publicado (en porcentaje). Nulo si la fuente no da un número. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |
| `notas` | string | Identificadores de las notas al pie que se aplican a la fila, separados por comas. |

- Cada fila es un valor del cuadro, identificado por: `anio`, `concepto`, `concepto_ruta`, `medida`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Use `concepto_ruta` para filtrar sin ambigüedad cuando `concepto` se repite en distintos grupos.
- La unidad es relativa (porcentaje, índice, tasa, precio o promedio): no sume los valores entre filas.

### Advertencias

- De 2002 a 2004 la fuente rotula «Calificación de Riesgo de Cartera 4» y «5» también a las dos últimas categorías. El paquete las llama 6 y 7: con ellas, las categorías suman 100.

### Notas al pie

La columna `notas` indica las filas que llevan cada nota marcada; las demás valen para todo el cuadro.

- (1.1) La cartera incluye el total de la cartera vigente, vencida, en ejecución, incluyendo la cartera reprogramada o reestructurada. Se excluyen productos y no se deducen previsiones.
- (1.2) Anualizado
- (2.1) Obligaciones vista, caja de ahorro y DPFs a 30 días.
- (2.2) Abonos menos cargos por ajustes por inflación.
- (2.3) Abonos menos cargos por diferencias de cambio y por ajustes por inflación.
- (3.1) Anualizado
- (3.2) Promedio obligaciones vista , caja de ahorros y DPFs.
- (4.1) Abonos menos cargos por ajustes por inflación
- (4.2) A partir de 01.2000, el total de los egresos no incluye la cuenta 420.00 para el cálculo de este indicador.
- (5.1) Promedio obligaciones vista , caja de ahorros y DPFs
- A partir de 01.2004, para el cálculo del margen financiero no se incluye la cuenta 544.00 ni la cuenta 443.00, las cuales se incorporan en el cálculo del margen operativo
- (6.1) A partir de 01.2000, el total de los egresos no incluye la cuenta 420.00 para el cálculo de este indicador
- (6.2) Ingresos financieros provenientes de activos productivos / activos productivos promedio netos de contingente. A partir de 01.2004 se excluyen del cálculo los ingresos provenientes de cartera vencida (515.00), cartera en ejecución (516.00), cuentas por cobrar (517.00) y disponibilidades (511.00)
- (7.1) Ingresos financieros provenientes de activos productivos / activos productivos promedio netos de contingente
- (7.2) Gastos financieros / Activos Promedio. A partir de 01.2000 no incluye la cuenta 420.00
- (8.1) Gastos financieros / Activos Promedio. A partir de 01.2000 no incluye la cuenta 420.00
- (8.2) Gastos financieros / Activos Promedio. A partir de enero de 2000 no incluye la cuenta 420.00.
- (8.3) ((Ing. Finan. * Act. Prod. Prom.) - (Ing. Finan. provenientes de Act. Prod. * Act. Prom.))/(Act. Prom. * Act. Prod. Prom.). A partir de enero de 2004 se incorpora en el cálculo los ingresos provenientes de cartera vencida (515.00), cuentas por cobrar (517.00) y disponibilidades (511.00)
- (8.4) ((Ing. Finan. * Act. Prod. Prom.) - (Ing. Finan. provenientes de Act. Prod. * Act. Prom.))/(Act. Prom. * Act. Prod. Prom.). A partir de 01.2004 se incorpora en el cálculo los ingresos provenientes de cartera vencida (515.00), cuentas por cobrar (517.00) y disponibilidades (511.00)
- (8.5) ((Ing. Finan. * Act. Prod. Prom.) - (Ing. Finan. provenientes de Act. Prod. * Act. Prom.))/(Act. Prom. * Act. Prod. Prom.). A partir de 01.004 se incorpora en el cálculo los ingresos provenientes de cartera vencida (515.00), cuentas por cobrar (517.00) y disponibilidades (511.00)
- (9.1) ((Ing. Finan. * Act. Prod. Prom.) - (Ing. Finan. provenientes de Act. Prod. * Act. Prom.))/(Act. Prom. * Act. Prod. Prom.).
- (9.2) La cartera incluye el total de la cartera vigente, vencida, en ejecución, incluyendo la cartera reprogramada o reestructurada. Se excluyen productos y no se deducen previsiones.

### Definiciones y notas generales

- Nota: La información corresponde a diciembre de cada año.
- Nota: Al final de la gestión 2010 el sistema bancario esta compuesto de 12 bancos, debido a que en mayo inicia operaciones el Banco FIE S.A., y en julio entra en liquidación voluntaria el Citibank N.A. Sucursal Bolivia (BCT) que desde hacía varios años solo mantenía una oficina sin operaciones efectivas con el público. La información corresponde a diciembre de cada año.
- BIE: el Banco FIE S.A. inicia operaciones como Banco en 05.2010, hasta esa fecha figuraba como Fondo Financiero Privado FIE S.A.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «SPREAD EFECTIVO» (BCR):

```sql
select anio, valor
from 'datos/macroeconomico/financiero/indicadores_financieros_banco/datos.parquet'
where concepto_ruta = 'UTILIZACIÓN DEL SPREAD EFECTIVO > SPREAD EFECTIVO'
  and medida = 'BCR'
  and es_agregado = true
order by anio;
```

Comparar por `concepto_ruta` en 2013:

```sql
select concepto_ruta, valor
from 'datos/macroeconomico/financiero/indicadores_financieros_banco/datos.parquet'
where medida = 'BCR'
  and not es_agregado
  and concepto_ruta is not null
  and anio = 2013
order by valor desc;
```

Listar valores de `concepto_ruta`:

```sql
select distinct concepto_ruta, nivel
from 'datos/macroeconomico/financiero/indicadores_financieros_banco/datos.parquet'
order by 1;
```

## Categorías

### `concepto` y su jerarquía (`concepto_ruta`)

124 categorías. Se muestran 120 de 124; consulte los datos para ver el resto.

- ESTRUCTURA DE ACTIVOS
  - Disponibilidades / Activos
  - Cartera Neta / Activo
- ESTRUCTURA DE PASIVOS
  - Oblig.con el Público/Pasivo+Patrimonio
  - Oblig.con Bancos y Ent. Fin./Pasivo+Patrimonio
  - Títulos Valores en Circulación/Pasivo+Patrimonio
  - Obligaciones Subordinadas/Pasivo+Patrimonio
  - Oblig.con el Público y con Empresas con Particip.Estatal/Pasivo+Patrimonio
- ESTRUCTURA OBLIGACIONES CON EL PÚBLICO
  - Oblig. Pers. Jurídicas e Institucionales /Total Oblig. Público
  - Oblig. Personas. Naturales /Total Oblig. Público
  - Días de permanencia de los depósitos a plazo fijo
- CALIDAD DE CARTERA
  - Cartera Vigente Total/Cartera
  - Cartera Reprogramada o Reestructurada/ Cartera
  - Cartera Vencida Total+Ejecución Total /Cartera
  - Cartera Reprogramada o Reestructurada Vigente/ Cartera vigente total
  - Cartera Reprog. o Reestruct. Vencida y Ejec./ Cartera Reprog. o Reestruct. Total
  - Prod. Financieros Devengados por Cobrar Cartera/Cartera
  - Prev.Cartera Incobrable/Cartera
  - Calificación de Riesgo de Cartera 1
  - Calificación de Riesgo de Cartera 2
  - Calificación de Riesgo de Cartera 3
  - Calificación de Riesgo de Cartera 4
  - Calificación de Riesgo de Cartera 5
  - Calificación de Riesgo de Cartera 6
  - Calificación de Riesgo de Cartera 7
- LIQUIDEZ
  - Disponibilidades/Oblig.a Corto Plazo
  - Disponib.+Inv.Temp./Oblig.a Corto Plazo
  - Disponib.+Inv.Temp./Pasivo-Título Valor Conv.Oblig.en Cap.
  - Disponibilidades+Inv.Temporarias/Activo
  - Disponib.+Inv.Temp./Pasivo
- SOLVENCIA
  - Patrimonio+Tit.Valor Conv.Oblig.en Cap./Activo
  - Patrimonio+Tit. Valor Conv.Oblig.en Cap./Activo+Contingente.
  - Cartera Vencida Total + Ejec. Total / Patrimonio+Tit. Valor Conv. Oblig. en Cap
  - Cartera Vencida + Ejec. reprog. o reestruct./Patrimonio+Tit. Valor Conv.Oblig.en Cap
  - Cartera Vencida Total + Ejec.Total - Prev/Patrimonio+Tit. Valor Conv.Oblig.en Cap
  - Coeficiente de Adecuación Patrimonial
  - Patrimonio/Activo
  - Patrimonio/Activo+Contingente.
  - Cartera Vencida Total + Ejecución Total / Patrimonio
  - Cartera Vencida + Ejec. reprog. o reestruct./Patrimonio
  - Cartera Vencida Total + Eje.Total - Prev/Patrimonio
- ESTRUCTURA FINANCIERA
  - Activo Productivo/Activo+Contingente
  - Pasivo con Costo/Pasivo+Contingente
  - Activo Productivo-Pasivo con Costo/Pasivo con Costo
  - Activo improductivo/patrimonio + Tit Valor Conv. en Cap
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
  - Cargos por Incob.Netos de Recuper./Activo+Contingente.
  - Otros Ingresos Operativos Netos/Activo+Contingente.
  - Gastos de Administración/(Activo+Contingente)
  - Ing.Extraord.y de Gest.Ant.Netos/Activo+Contingente.
  - Deprec.y Desval.Bienes de Uso/Bienes de Uso-Terrenos.
  - Ajustes por inflación netos/Activo+Contingente.
  - Ajustes netos por inflación y por diferencias de cambio/Activo+Contingente.
- INGRESOS Y GASTOS FINANCIEROS
  - Int.Oblig.Púb.a la Vista/Oblig.Púb. a la Vista
  - Int.Deptos.Caja de Ahorro/Ob.Púb.Ctas.Ahorro
  - Int.Depósitos Púb.a Plazo/Dptos.Púb.a Plazo
    - Int.Oblig.con Emp.con participación Estatal/Oblig.c/emp.con particip.Estatal
  - Cargos por Oblig.con el B.C.B./Oblig.con el B.C.B.
  - Int.Oblig.con Emp.con participación Estatal/Oblig.c/emp.con particip.Estatal
- EFICIENCIA ADMINISTRATIVA
  - RATIOS DE EFICIENCIA
    - Gastos de Administración/(Activo+Contingente)
    - Gastos de Administración/Activo Productivo Promedio neto de Contingente
    - Gastos de Administración/(Cartera+Contingente)
    - Gastos de Administración/depósitos
  - ESTRUCTURA DE GASTOS DE ADMINISTRACIÓN
    - Gastos de Personal/Gastos de Administración
    - Deprec.y Amortizaciones/Gastos de Administración
    - Otros Gastos Administración/Gastos de Administración
    - Gastos de Administración/Total Egresos
  - CÁLCULO SPREAD EFECTIVO
    - SPREAD EFECTIVO
      - MARGEN FINANCIERO
      - MARGEN OPERATIVO
- UTILIZACIÓN DEL SPREAD EFECTIVO
  - SPREAD EFECTIVO
    - Incobrabilidad
    - Gastos administrativos
    - Resultados extraordinarios
    - Resultados gestiones anteriores
    - Ajustes netos por inflación y por diferencia de cambio
  - UTILIDAD NETA
- CALIDAD DE CARTERA POR TIPO DE PREVISIÓN
  - A Cartera con requerimiento de previsión del 1%
  - B Cartera con requerimiento de previsión del 5%
  - C Cartera con requerimiento de previsión del 10%
  - D Cartera con requerimiento de previsión del 20%
  - E Cartera con requerimiento de previsión del 30%
  - F Cartera con requerimiento de previsión del 50%
  - G Cartera con requerimiento de previsión del 80%
  - H Cartera con requerimiento de previsión del 100%
- CALIFICACIÓN DE CARTERA POR TIPO DE PREVISIÓN
  - A Cartera con requerimiento de previsión del 1%
  - B Cartera con requerimiento de previsión del 5%
  - C Cartera con requerimiento de previsión del 10%
  - D Cartera con requerimiento de previsión del 20%
  - E Cartera con requerimiento de previsión del 30%
  - F Cartera con requerimiento de previsión del 50%
  - G Cartera con requerimiento de previsión del 80%
  - H Cartera con requerimiento de previsión del 100%
  - A Cartera con requerimiento de previsión del 1% y 2,5%

### `medida`

- BSC
- BNB
- BUN
- BME
- BIS
- BCR
- BGA
- BEC
- BSO
- BNA
- BCT
- BDB
- Total
- TOTAL SISTEMA
- BLA
- BIE
- BFO

## De dónde viene

Cuadro `c01060204` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01060204.htm). Actualizado en la fuente el 2024-10-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Superintendencia de Bancos y Entidades Financieras (SBEF).
- Fuente: Autoridad de Supervisión del Sistema Financiero (ASFI) ex Superintendencia de Bancos y Entidades Financieras (SBEF).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
