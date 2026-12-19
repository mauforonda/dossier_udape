# Entidades financieras de vivienda - indicadores financieros

## Qué es

Datos anuales de 2015 a 2025, en porcentaje. Las categorías del cuadro están en `concepto`.

|  |  |
| --- | --- |
| Periodo | 2015–2025, anual |
| Unidad | En porcentaje |
| Territorio más detallado | nacional |
| Filas | 957 |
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
| `dato_faltante` | string | Por qué no hay número (según el símbolo de la fuente). Nulo cuando hay valor. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |
| `notas` | string | Identificadores de las notas al pie que se aplican a la fila, separados por comas. |

- Cada fila es un valor del cuadro, identificado por: `anio`, `concepto`, `concepto_ruta`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Use `concepto_ruta` para filtrar sin ambigüedad cuando `concepto` se repite en distintos grupos.
- La unidad es relativa (porcentaje, índice, tasa, precio o promedio): no sume los valores entre filas.

### Notas al pie

La columna `notas` indica las filas que llevan cada nota marcada; las demás valen para todo el cuadro.

- (1) La cartera incluye el total de la cartera vigente, vencida, en ejecución, incluyendo la cartera reprogramada o reestructurada. Se excluyen productos y no se deducen previsiones.
- (2) En MN y MNUFV para créditos empresarial, PYME y microcréditos (directos y contingentes): 0% créditos al sector productivo, 0,25% créditos al sector no productivo. Créditos de vivienda: 0,25% (créditos hipotecarios de vivienda, créditos hipotecarios de vivienda de interés social y créditos de vivienda de interés social sin garantía hipotecaria) y 3% (créditos de vivienda sin garantía hipotecaria y créditos de vivienda sin garantía hipotecaria debidamente garantizados). Créditos de consumo: 0,25% (antes del 17.12.2009), 1,5% (entre el 17.12.2009 y 16.12.2010) y 3% (a partir del 17.12.2010). En ME y MNMV para créditos empresarial, PYME y microcréditos: 2,5% (directo) y 1% (contingente). Créditos de vivienda: 2,5% (créditos hipotecarios de vivienda, créditos hipotecarios de vivienda de interés social y créditos de vivienda de interés social sin garantía hipotecaria) y 7% (créditos de vivienda sin garantía hipotecaria y créditos de vivienda sin garantía hipotecaria debidamente garantizados). Créditos de consumo: 2,5% (antes del 17.12.2009), 5% (entre 17.12.2009 y 16.12.2010) y 7% (a partir del 17.12.2010).
- (3) En MN y MNUFV para créditos empresarial, PYME y microcréditos (directos y contingentes): 2,5% créditos al sector productivo, 5% créditos al sector no productivo. Créditos de vivienda: 5% (créditos hipotecarios de vivienda, créditos hipotecarios de vivienda de interés social y créditos de vivienda de interés social sin garantía hipotecaria) y 6,5% (créditos de vivienda sin garantía hipotecaria y créditos de vivienda sin garantía hipotecaria debidamente garantizados). Créditos de consumo: 5% (antes del 17.12.2009) y 6,5% (a partir del 17.12.2009). En ME y MNMV para créditos empresarial, PYME y microcréditos: 5% (directos y contingentes). Créditos de vivienda: 5% (créditos hipotecarios de vivienda, créditos hipotecarios de vivienda de interés social y créditos de vivienda de interés social sin garantía hipotecaria) y 12% (créditos de vivienda sin garantía hipotecaria y créditos de vivienda sin garantía hipotecaria debidamente garantizados). Créditos de consumo: 5% (antes del 17.12.2009), 8% (entre 17.12.2009 y 16.12.2010) y 12% (a partir del 17.12.2010).
- (4) Obligaciones vista, caja de ahorro y DPFs a 30 días.
- (5) De acuerdo con lo establecido en el Anexo 2, Capítulo I, Título III, Libro 3° de la Recopilación de Normas para Servicios Financieros (No Considera el plazo residual de vencimiento).
- (6) Abonos menos cargos por diferencias de cambio y por ajustes por inflación
- (7) Promedio obligaciones vista, caja de ahorros y DPF
- (8) El total de los egresos no incluye las cuentas 420.00 y 490.00 para el cálculo de este indicador
- (9) A partir de 01.2004, para el cálculo del margen financiero no se incluye la cuenta 544.00 ni la cuenta 443.00, las cuales se incorporan en el cálculo del margen operativo
- (10) Ingresos financieros provenientes de activos productivos / activos productivos promedio netos de contingente. A partir de 01.2004 se excluyen del cálculo los ingresos provenientes de cartera vencida (515.00), cartera en ejecución (516.00), cuentas por cobrar (517.00) y disponibilidades (511.00)
- (11) Gastos financieros / Activos Promedio.
- (12) ((Ing. Finan. * Act. Prod. Prom.) - (Ing. Finan. provenientes de Act. Prod. * Act. Prom.))/(Act. Prom. * Act. Prod. Prom.). A partir de 01.2004 se incorpora en el cálculo los ingresos provenientes de cartera vencida (515.00), cuentas por cobrar (517.00) y disponibilidades (511.00)
- (13) A partir de 11.2023, no se incluyen las subcuentas relacionadas con los préstamos cedidos dentro del procedimiento de solución de una entidad de intermediación financiera intervenida (131.41, 133.41, 134.41, 135.41, 136.41, 137.41).
- A partir de 23.11.2015 se transformaron de Mutuales de Ahorro y Préstamo a Entidades Financieras de Vivienda.
- (**) Anualizado

### Definiciones y notas generales

- Nota: La información corresponde al 31 de diciembre de cada año

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «SPREAD EFECTIVO»:

```sql
select anio, valor
from 'datos/macroeconomico/financiero/entidades_financieras_vivienda_indicadores_financieros/datos.parquet'
where concepto_ruta = 'EFICIENCIA ADMINISTRATIVA > CÁLCULO SPREAD EFECTIVO > SPREAD EFECTIVO'
  and es_agregado = true
order by anio;
```

Comparar por `concepto_ruta` en 2025:

```sql
select concepto_ruta, valor
from 'datos/macroeconomico/financiero/entidades_financieras_vivienda_indicadores_financieros/datos.parquet'
where not es_agregado
  and concepto_ruta is not null
  and anio = 2025
order by valor desc;
```

Listar valores de `concepto_ruta`:

```sql
select distinct concepto_ruta, nivel
from 'datos/macroeconomico/financiero/entidades_financieras_vivienda_indicadores_financieros/datos.parquet'
order by 1;
```

## Categorías

### `concepto` y su jerarquía (`concepto_ruta`)

102 categorías.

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
  - Activos líquidos/Depósitos corto plazo
- SOLVENCIA
  - Patrimonio/Activo
  - Patrimonio/Activo+Contingente.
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
  - CÁLCULO SPREAD EFECTIVO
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

Cuadro `c01060309` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01060309.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Autoridad de Supervisión del Sistema Financiero (ASFI).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
