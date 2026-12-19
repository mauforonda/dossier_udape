# Indicadores financieros - fondos financieros privados

## Qué es

Datos anuales de 1998 a 2013, en número de días y porcentaje. Las categorías del cuadro están en `concepto`, `medida`.

|  |  |
| --- | --- |
| Periodo | 1998–2013, anual |
| Unidad | En número de días y porcentaje |
| Territorio más detallado | nacional |
| Filas | 1381 |
| Tema | macroeconómico / financiero / sistema no bancario |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `concepto` | string | Categoría o concepto de la fila. |
| `concepto_ruta` | string | Ruta completa de `concepto` con los grupos que la contienen, separados por ' > '. Identifica la categoría sin ambigüedad cuando el nombre se repite. |
| `nivel` | integer | Nivel de profundidad en la jerarquía (1 = más general). |
| `medida` | string | Encabezado de columna del cuadro: qué mide el valor. Los niveles se separan con ' > '. |
| `valor` | number | Valor publicado (en número de días y porcentaje). Nulo si la fuente no da un número. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |
| `notas` | string | Identificadores de las notas al pie que se aplican a la fila, separados por comas. |

- Cada fila es un valor del cuadro, identificado por: `anio`, `concepto`, `concepto_ruta`, `medida`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Use `concepto_ruta` para filtrar sin ambigüedad cuando `concepto` se repite en distintos grupos.
- La unidad es relativa (porcentaje, índice, tasa, precio o promedio): no sume los valores entre filas.

### Notas al pie

La columna `notas` indica las filas que llevan cada nota marcada; las demás valen para todo el cuadro.

- (1) A partir de 31.12.02 excluye Cartera con atraso hasta 30 días, de acuerdo al D.S. 26838.
- (2) Obligaciones vista, caja de ahorros y DPFs a 30 Días
- (3) Anualizado
- (4) Abonos menos cargos por ajustes por inflación
- (5) Promedio obligaciones vista , caja de ahorros y DPFs
- (6) A partir de 01.2000 no incluye la cuenta 420.00
- (7) Ingresos provenientes de activos productivos / activos productivos promedio
- (8) Gastos financieros / activos promedios. A partir de 01.2000 no incluye la cuenta 420.00
- (9) ((Ing. Finan. * Act. Prod. Prom.) - ( Ing. Finan. provenientes de Act. Prod. * Act. Prom.))/ ( Act. Prom. * Act. Prod. Prom.)
- (10) Ingresos Operativos Netos / Activos Promedio
- (11.1) A partir de 12.08; operaciones crediticias en MN y MNUFV: 1%; ME y MNMV: 2.5%
- (11.2) En MN y MNUFV, 0% créditos al sector productivo (directo y contingente) empresariales microcrédito y PYME, 0.25% créditos al sector no productivo (directo y contingente) empresariales microcrédito y PYME, vivienda y consumo (otorgados antes del 17.12.09),1.5% consumo (otorgados a partir del 17.12.2009 hasta el 16.12.2010) y 3% consumo (otorgados a partir del 17.12.2010). En ME y MNMV, 1% créditos (contingente), empresariales microcrédito y PYME, 2.5% créditos (directo) empresarial, microcrédito PYME, vivienda y consumo (otorgados antes del 17.12.09), 5% consumo (otorgados a partir del 17.12.2009 hasta el 16.12.2010) y 7% consumo (otorgados a partir del 17.12.2010).
- El Fondo Financiero Privado FIE S.A., empezó a operar el 01.05.2010 como Banco FIE S.A.
- (12.2) En MN y MNUFV, 2.5% créditos al sector productivo (directo y contingente) empresariales microcrédito y PYME, 5% créditos al sector no productivo (directo y contingente) empresariales microcrédito y PYME, vivienda y consumo (otorgados antes del 17.12.09), 6.5% consumo (otorgados a partir del 17.12.2009 hasta el 16.12.2010) y 6.5% (otorgados a partir del 17.12.2010). En ME y MNMV, 5% créditos (directo y contingente), empresariales microcrédito y PYME, vivienda y consumo (otorgados antes del 17.12.09), 8% consumo (otorgados a partir del 17.12.2009 hasta el 16.12.2010) y 12% consumo (otorgados a partir del 17.12.2010).
- (13) El Fondo Financiero Privado FIE S.A., empezó a operar el 01.05.2010 como Banco FIE S.A.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «SPREAD EFECTIVO»:

```sql
select anio, valor
from 'datos/macroeconomico/financiero/indicadores_financieros_fondos_financieros_privados/datos.parquet'
where concepto_ruta = 'CÁLCULO DEL SPREAD EFECTIVO > SPREAD EFECTIVO'
  and medida is null
  and es_agregado = true
order by anio;
```

Comparar por `concepto_ruta` en 2013:

```sql
select concepto_ruta, valor
from 'datos/macroeconomico/financiero/indicadores_financieros_fondos_financieros_privados/datos.parquet'
where medida is null
  and not es_agregado
  and concepto_ruta is not null
  and anio = 2013
order by valor desc;
```

Listar valores de `concepto_ruta`:

```sql
select distinct concepto_ruta, nivel
from 'datos/macroeconomico/financiero/indicadores_financieros_fondos_financieros_privados/datos.parquet'
order by 1;
```

## Categorías

### `concepto` y su jerarquía (`concepto_ruta`)

113 categorías.

- ESTRUCTURA DE ACTIVOS
  - Disponibilidades/Activo
  - Cartera / Activo
- ESTRUCTURA DE PASIVOS
  - Oblig.con el Público/Pasivo+Patrimonio
  - Oblig.con Bancos y Ent. Fin./Pasivo+Patrimonio
  - Títulos Valores en Circulación/Pasivo+Patrimonio
  - Obligaciones Subordinadas/Pasivo+Patrimonio
  - Oblig.con el Público y con Empresas con Particip.Estatal/Pasivo+Patrimonio
- ESTRUCTURA OBLIGACIONES CON EL PÚBLICO
  - Oblig. Pers. Jurídicas e Institucionales/Total Oblig. Público
  - Oblig.Personas Naturales /Total Oblig. Público
  - Días de permanencia de los depósitos a plazo fijo
- CALIDAD DE CARTERA
  - Cartera Vigente T./Cartera
  - Cartera con atraso hasta 30 días/Cartera
  - Cartera Vencida T. + Cartera Ejecución T./Cartera
  - Prod.Dev.por Cobrar Cartera/Cartera
  - Prev.Cartera Incobrable/Cartera
  - Calificación de Riesgo de Cartera 1
  - Calificación de Riesgo de Cartera 2
  - Calificación de Riesgo de Cartera 3
  - Calificación de Riesgo de Cartera 3A
  - Calificación de Riesgo de Cartera 3B
  - Calificación de Riesgo de Cartera 4
  - Calificación de Riesgo de Cartera 5
- CALIDAD DE CARTERA POR TIPO DE PREVISIÓN
  - A Cartera con requerimiento de previsión del 1% a 2,5%
  - B Cartera con requerimiento de previsión del 5%
  - C Cartera con requerimiento de previsión del 10%
  - D Cartera con requerimiento de previsión del 20%
  - E Cartera con requerimiento de previsión del 30%
  - F Cartera con requerimiento de previsión del 50%
  - G Cartera con requerimiento de previsión del 80%
  - H Cartera con requerimiento de previsión del 100%
  - A Cartera con requerimiento de previsión conforme a
  - B Cartera con requerimiento de previsión conforme a
- LIQUIDEZ
  - Disponibilidades/Oblig.a Corto Plazo
  - Disponib.+Inv.Temp./Oblig.a Corto Plazo
  - Disponib.+Inv.Temp./Pasivo-Título Valor Conv.Oblig.en Cap.
  - Disponibilidades+Inv.Temporarias/Activo
  - Disponib.+Inv.Temp./Pasivo
- SOLVENCIA
  - Patrimonio+Tit.Valor Conv.Oblig.en Cap./Activo
  - Patrimonio+Tit. Valor Conv.Oblig.en Cap./Activo+Contingente.
  - Cart.Vencida T.+Ejecución T./Patrim+Tit.Valor Conv.Oblig.en Cap.
  - Cart.Vencida T.+Ejec T.-Prev T./Patrim+Tit.Valor Conv.Oblig. en Cap.
  - Coeficiente de Adecuación Patrimonial
  - Patrimonio/Activo
  - Patrimonio/Activo+Contingente.
  - Cartera Vencida Total + Ejecución Total / Patrimonio
  - Cartera Vencida Total + Eje.Total - Prev/Patrimonio
- ESTRUCTURA FINANCIERA
  - Activo Productivo/Activo+Contingente
  - Pasivo con Costo/Pasivo+Contingente
  - Activo Productivo-Pasivo con Costo/Pasivo con Costo
  - Activo improductivo/patrimonio + Tit Valor Conv. en Cap
  - Activo improductivo/Patrimonio
- RENTABILIDAD
  - Result.Fin antes de Incob./Activo+Contingente
  - Result.Fin.Después de Incob./Activo+Contingente
  - Result.de Operación Bruto/Activo+Contingente
  - Result.de Operación Neto antes del IUE/Activo+Contingente
  - Result.de Operación Neto Después del IUE/Activo+Conting.
  - Result.Neto de la Gestión/Activo+Contingente (ROA)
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
  - Ajustes netos por inflación y por diferencias de cambio/Activo+Conting.
- INGRESOS Y GASTOS FINANCIEROS
  - Productos por Cartera Vigente/Cartera Vigente
  - Prod. Cartera atraso 30 días/Cartera atraso 30 días
  - Productos por Cartera en Mora (Ven+Ejec)/Cartera en Mora (Ven+Ejec)
  - Int.Oblig.Púb.a la Vista/Oblig.Púb. a la Vista
  - Int.Deptos.Caja de Ahorro/Ob.Púb.Ctas.Ahorro
  - Int.Depósitos Púb.a Plazo/Dptos.Púb.a Plazo
  - Cargos por Oblig.con el B.C.B./Oblig.con el B.C.B.
  - Int.Oblig.con Emp.con participación Estatal/Oblig.c/emp.con particip.Estatal
- EFICIENCIA ADMINISTRATIVA
  - RATIOS DE EFICIENCIA
    - Gastos de Administración/Activo+Contingente
    - Gastos de Administración/Activo Productivo Prom Neto de Conting.
    - Gastos de Administración/Cartera Bruta+Contingente
    - Gastos de Administración/Depósitos
  - ESTRUCTURA DE GASTOS DE ADMINISTRACIÓN
    - Gastos de Personal/Gastos de Administración
    - Deprec.y Amortizaciones/Gastos de Administración
    - Otros Gastos Administración/Gastos de Administración
    - Gastos de Administración/Total Egresos
- CÁLCULO DEL SPREAD EFECTIVO
  - SPREAD EFECTIVO
    - MARGEN FINANCIERO
      - Margen Financiero en Activos Productivos
        - Ingreso Promedio en Activos Productivos
        - Costo Promedio de Fondos
        - Impacto Activos Improductivos
    - MARGEN OPERATIVO
- UTILIZACIÓN DEL SPREAD EFECTIVO
  - SPREAD EFECTIVO
    - Incobrabilidad
    - Gastos administrativos
    - Resultados extraordinarios
    - Resultados gestiones anteriores
    - Ajustes netos por inflación y por diferencia de cambio
  - UTILIDAD NETA

### `medida`

- FFP

## De dónde viene

Cuadro `c01060304` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01060304.htm). Actualizado en la fuente el 2025-03-05; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Autoridad de Supervisión del Sistema Financiero (ASFI) ex Superintendencia de Bancos y Entidades Financieras (SBEF).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
