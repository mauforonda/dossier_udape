# Estados financieros por banco

## Qué es

Datos de 1998 a 2013, en miles de dólares. Cuadro contable en 15 tablas, con partidas y relaciones comprobadas con los valores publicados.

|  |  |
| --- | --- |
| Periodo | 1998–2013, anual |
| Unidad | En miles de dólares |
| Territorio más detallado | nacional |
| Tema | macroeconómico / financiero / sistema bancario |

### Tablas

- **Estado de situación patrimonial (1998–1999)** ([`situacion_patrimonial_1998_1999.parquet`](situacion_patrimonial_1998_1999.parquet), 1998–1999). Activo, pasivo y patrimonio al cierre de cada año. La previsión para incobrabilidad se publica con signo negativo y se suma.
- **Cuentas contingentes y de orden (1998–1999)** ([`fuera_de_balance_1998_1999.parquet`](fuera_de_balance_1998_1999.parquet), 1998–1999). Cuentas fuera de balance: compromisos contingentes y valores de terceros que la entidad registra pero que no son activo ni pasivo propios.
- **Estado de resultados (1998–1999)** ([`estado_resultados_1998_1999.parquet`](estado_resultados_1998_1999.parquet), 1998–1999). Resultados de la gestión en cadena: cada resultado es el anterior más los ingresos y menos los gastos. Los gastos se publican con signo negativo, así que las fórmulas suman.
- **Estado de situación patrimonial (2000)** ([`situacion_patrimonial_2000_2000.parquet`](situacion_patrimonial_2000_2000.parquet), 2000–2000). Activo, pasivo y patrimonio al cierre de cada año. La previsión para incobrabilidad se publica con signo negativo y se suma.
- **Cuentas contingentes y de orden (2000–2000)** ([`fuera_de_balance_2000_2000.parquet`](fuera_de_balance_2000_2000.parquet), 2000–2000). Cuentas fuera de balance: compromisos contingentes y valores de terceros que la entidad registra pero que no son activo ni pasivo propios.
- **Estado de resultados (2000–2000)** ([`estado_resultados_2000_2000.parquet`](estado_resultados_2000_2000.parquet), 2000–2000). Resultados de la gestión en cadena: cada resultado es el anterior más los ingresos y menos los gastos. Los gastos se publican con signo negativo, así que las fórmulas suman.
- **Estado de situación patrimonial (2001–2003)** ([`situacion_patrimonial_2001_2003.parquet`](situacion_patrimonial_2001_2003.parquet), 2001–2003). Activo, pasivo y patrimonio al cierre de cada año. La previsión para incobrabilidad se publica con signo negativo y se suma.
- **Cuentas contingentes y de orden (2001–2003)** ([`fuera_de_balance_2001_2003.parquet`](fuera_de_balance_2001_2003.parquet), 2001–2003). Cuentas fuera de balance: compromisos contingentes y valores de terceros que la entidad registra pero que no son activo ni pasivo propios.
- **Estado de resultados (2001–2003)** ([`estado_resultados_2001_2003.parquet`](estado_resultados_2001_2003.parquet), 2001–2003). Resultados de la gestión en cadena: cada resultado es el anterior más los ingresos y menos los gastos. Los gastos se publican con signo negativo, así que las fórmulas suman.
- **Estado de situación patrimonial (2004–2007)** ([`situacion_patrimonial_2004_2007.parquet`](situacion_patrimonial_2004_2007.parquet), 2004–2007). Activo, pasivo y patrimonio al cierre de cada año. La previsión para incobrabilidad se publica con signo negativo y se suma.
- **Cuentas contingentes y de orden (2004–2007)** ([`fuera_de_balance_2004_2007.parquet`](fuera_de_balance_2004_2007.parquet), 2004–2007). Cuentas fuera de balance: compromisos contingentes y valores de terceros que la entidad registra pero que no son activo ni pasivo propios.
- **Estado de resultados (2004–2007)** ([`estado_resultados_2004_2007.parquet`](estado_resultados_2004_2007.parquet), 2004–2007). Resultados de la gestión en cadena: cada resultado es el anterior más los ingresos y menos los gastos. Los gastos se publican con signo negativo, así que las fórmulas suman.
- **Estado de situación patrimonial (desde 2008)** ([`situacion_patrimonial_2008.parquet`](situacion_patrimonial_2008.parquet), 2008–2013). Activo, pasivo y patrimonio al cierre de cada año. La previsión para incobrabilidad se publica con signo negativo y se suma.
- **Cuentas contingentes y de orden (desde 2008)** ([`fuera_de_balance_2008.parquet`](fuera_de_balance_2008.parquet), 2008–2013). Cuentas fuera de balance: compromisos contingentes y valores de terceros que la entidad registra pero que no son activo ni pasivo propios.
- **Estado de resultados (desde 2008)** ([`estado_resultados_2008.parquet`](estado_resultados_2008.parquet), 2008–2013). Resultados de la gestión en cadena: cada resultado es el anterior más los ingresos y menos los gastos. Los gastos se publican con signo negativo, así que las fórmulas suman.

### Notas de la fuente

- Nota: Al final de la gestión 2010 el sistema bancario está compuesto de 12 bancos, debido a que en mayo inicia operaciones el Banco FIE S.A., y en julio entra en liquidación voluntaria el Citibank N.A. Sucursal Bolivia (BCT) que desde hacía varios años solo mantenía una oficina sin operaciones efectivas con el público.

## Cómo usarlo

- Cuadro contable: sus partidas no forman un árbol de sumas. Hay saldos con signo, resultados en cadena y detalles parciales; use las relaciones declaradas en cada tabla.
- Cada tabla tiene su propio archivo parquet. No combine tablas distintas: usan metodologías o estructuras diferentes.
- Cada fila es un valor identificado por `anio`, `variable` y las demás columnas de `primaryKey`. Fije o agrupe todas esas columnas en cada consulta.
- Para sumar o descomponer, use las relaciones de la tabla (expresiones SQL válidas sobre la tabla pivotada por `variable`, como muestran las consultas de ejemplo).
- Tipo de cada variable: «partida» no se descompone en el cuadro; «total o saldo» se obtiene de otras partidas (el paquete guarda el valor publicado); «detalle parcial» cubre solo parte de su total; «indicador» es un cociente o porcentaje y no se suma.

### Advertencias

- En «Estado de situación patrimonial (1998–1999)», la relación Resultados acumulados = Utilidades (pérdidas) acumuladas + Utilidades (pérdidas) de la gestión no se cumple en 1998. Es una diferencia de la fuente; el paquete conserva los valores publicados.
- En «Cuentas contingentes y de orden (1998–1999)»: En 1998 la columna «TOTAL» publica otras contingencias por 20,96, pero los bancos suman 0. Es una diferencia de la fuente.
- En «Cuentas contingentes y de orden (1998–1999)», la relación Cuentas contingentes = Cartas de crédito + Garantías otorgadas + Documentos descontados + Líneas de crédito comprometidas + Otras contingencias no se cumple en 1998 y 1999. Es una diferencia de la fuente; el paquete conserva los valores publicados.
- En «Estado de situación patrimonial (2001–2003)», la relación Activo = Disponibilidades + Inversiones temporarias + Cartera + Otras cuentas por cobrar + Bienes realizables + Inversiones permanentes + Bienes de uso + Otros activos no se cumple en 2003. Es una diferencia de la fuente; el paquete conserva los valores publicados.
- En «Estado de situación patrimonial (2001–2003)», la relación Activo = Pasivo y patrimonio no se cumple en 2003. Es una diferencia de la fuente; el paquete conserva los valores publicados.
- En «Estado de situación patrimonial (2004–2007)»: En 2004 la columna «TOTAL» no es la suma de los bancos en cartera (2.401.445 frente a 2.140.070) ni en cartera vencida total (305.695 frente a 42.896). Es una diferencia de la fuente.
- En «Estado de situación patrimonial (2004–2007)», la relación Activo = Disponibilidades + Inversiones temporarias + Cartera + Otras cuentas por cobrar + Bienes realizables + Inversiones permanentes + Bienes de uso + Otros activos no se cumple en 2004. Es una diferencia de la fuente; el paquete conserva los valores publicados.
- En «Estado de situación patrimonial (2004–2007)», la relación Cartera = Cartera vigente total + Cartera vencida total + Cartera en ejecución total + Productos devengados por cobrar de la cartera + Previsión para incobrabilidad de cartera (negativo) no se cumple en 2004 y 2005. Es una diferencia de la fuente; el paquete conserva los valores publicados.
- En «Estado de situación patrimonial (2004–2007)», la relación Cartera vencida total = Cartera vencida + Cartera reprogramada o reestructurada vencida no se cumple en 2004 y 2005. Es una diferencia de la fuente; el paquete conserva los valores publicados.
- En «Estado de situación patrimonial (2004–2007)», la relación Cartera en ejecución total = Cartera en ejecución + Cartera reprogramada o reestructurada en ejecución no se cumple en 2004. Es una diferencia de la fuente; el paquete conserva los valores publicados.
- En «Estado de situación patrimonial (desde 2008)»: En 2008 la columna «TOTAL» publica obligaciones subordinadas por 69.144, pero los bancos suman 7.636. Es una diferencia de la fuente.
- En «Estado de situación patrimonial (desde 2008)», la relación Pasivo = Obligaciones con el público + Obligaciones con instituciones fiscales + Obligaciones con empresas con participación estatal + Oblig. con bancos y ent. de finan. + Otras cuentas por pagar + Previsiones + Títulos valores en circulación + Obligaciones subordinadas no se cumple en 2008. Es una diferencia de la fuente; el paquete conserva los valores publicados.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Activo» en la tabla «Estado de situación patrimonial (1998–1999)»:

```sql
select anio, banco, valor, preliminar
from 'datos/macroeconomico/financiero/estados_financieros_banco/situacion_patrimonial_1998_1999.parquet'
where variable = 'activo'
order by all;
```

Comprobar la relación Activo = Disponibilidades + Inversiones temporarias + Cartera + Otras cuentas por cobrar + Bienes realizables + Inversiones permanentes + Bienes de uso + Otros activos:

```sql
with t as (
  pivot (select anio, banco, variable, valor
         from 'datos/macroeconomico/financiero/estados_financieros_banco/situacion_patrimonial_1998_1999.parquet')
  on variable using first(valor)
)
select anio, banco, activo as publicado, disponibilidades + inversiones_temporarias + cartera + otras_cuentas_cobrar + bienes_realizables + inversiones_permanentes + bienes_uso + otros_activos as calculado
from t
order by anio, banco;
```

Serie de «Cuentas contingentes» en la tabla «Cuentas contingentes y de orden (1998–1999)»:

```sql
select anio, banco, valor, preliminar
from 'datos/macroeconomico/financiero/estados_financieros_banco/fuera_de_balance_1998_1999.parquet'
where variable = 'cuentas_contingentes'
order by all;
```

Comprobar la relación Cuentas contingentes = Cartas de crédito + Garantías otorgadas + Documentos descontados + Líneas de crédito comprometidas + Otras contingencias:

```sql
with t as (
  pivot (select anio, banco, variable, valor
         from 'datos/macroeconomico/financiero/estados_financieros_banco/fuera_de_balance_1998_1999.parquet')
  on variable using first(valor)
)
select anio, banco, cuentas_contingentes as publicado, cartas_credito + garantias_otorgadas + documentos_descontados + lineas_credito_comprometidas + otras_contingencias as calculado
from t
order by anio, banco;
```

Serie de «Ingresos financieros» en la tabla «Estado de resultados (1998–1999)»:

```sql
select anio, banco, valor, preliminar
from 'datos/macroeconomico/financiero/estados_financieros_banco/estado_resultados_1998_1999.parquet'
where variable = 'ingresos_financieros'
order by all;
```

Comprobar la relación Resultado financiero bruto = Ingresos financieros + Gastos financieros (negativo):

```sql
with t as (
  pivot (select anio, banco, variable, valor
         from 'datos/macroeconomico/financiero/estados_financieros_banco/estado_resultados_1998_1999.parquet')
  on variable using first(valor)
)
select anio, banco, resultado_financiero_bruto as publicado, ingresos_financieros + gastos_financieros as calculado
from t
order by anio, banco;
```

Serie de «Activo» en la tabla «Estado de situación patrimonial (2000)»:

```sql
select anio, banco, valor, preliminar
from 'datos/macroeconomico/financiero/estados_financieros_banco/situacion_patrimonial_2000_2000.parquet'
where variable = 'activo'
order by all;
```

Comprobar la relación Activo = Disponibilidades + Inversiones temporarias + Cartera + Otras cuentas por cobrar + Bienes realizables + Inversiones permanentes + Bienes de uso + Otros activos:

```sql
with t as (
  pivot (select anio, banco, variable, valor
         from 'datos/macroeconomico/financiero/estados_financieros_banco/situacion_patrimonial_2000_2000.parquet')
  on variable using first(valor)
)
select anio, banco, activo as publicado, disponibilidades + inversiones_temporarias + cartera + otras_cuentas_cobrar + bienes_realizables + inversiones_permanentes + bienes_uso + otros_activos as calculado
from t
order by anio, banco;
```

Serie de «Cuentas contingentes» en la tabla «Cuentas contingentes y de orden (2000–2000)»:

```sql
select anio, banco, valor, preliminar
from 'datos/macroeconomico/financiero/estados_financieros_banco/fuera_de_balance_2000_2000.parquet'
where variable = 'cuentas_contingentes'
order by all;
```

Comprobar la relación Cuentas contingentes = Cartas de crédito + Garantías otorgadas + Documentos descontados + Líneas de crédito comprometidas + Otras contingencias:

```sql
with t as (
  pivot (select anio, banco, variable, valor
         from 'datos/macroeconomico/financiero/estados_financieros_banco/fuera_de_balance_2000_2000.parquet')
  on variable using first(valor)
)
select anio, banco, cuentas_contingentes as publicado, cartas_credito + garantias_otorgadas + documentos_descontados + lineas_credito_comprometidas + otras_contingencias as calculado
from t
order by anio, banco;
```

Serie de «Ingresos financieros» en la tabla «Estado de resultados (2000–2000)»:

```sql
select anio, banco, valor, preliminar
from 'datos/macroeconomico/financiero/estados_financieros_banco/estado_resultados_2000_2000.parquet'
where variable = 'ingresos_financieros'
order by all;
```

Comprobar la relación Resultado financiero bruto = Ingresos financieros + Gastos financieros (negativo):

```sql
with t as (
  pivot (select anio, banco, variable, valor
         from 'datos/macroeconomico/financiero/estados_financieros_banco/estado_resultados_2000_2000.parquet')
  on variable using first(valor)
)
select anio, banco, resultado_financiero_bruto as publicado, ingresos_financieros + gastos_financieros as calculado
from t
order by anio, banco;
```

Serie de «Activo» en la tabla «Estado de situación patrimonial (2001–2003)»:

```sql
select anio, banco, valor, preliminar
from 'datos/macroeconomico/financiero/estados_financieros_banco/situacion_patrimonial_2001_2003.parquet'
where variable = 'activo'
order by all;
```

Comprobar la relación Activo = Disponibilidades + Inversiones temporarias + Cartera + Otras cuentas por cobrar + Bienes realizables + Inversiones permanentes + Bienes de uso + Otros activos:

```sql
with t as (
  pivot (select anio, banco, variable, valor
         from 'datos/macroeconomico/financiero/estados_financieros_banco/situacion_patrimonial_2001_2003.parquet')
  on variable using first(valor)
)
select anio, banco, activo as publicado, disponibilidades + inversiones_temporarias + cartera + otras_cuentas_cobrar + bienes_realizables + inversiones_permanentes + bienes_uso + otros_activos as calculado
from t
order by anio, banco;
```

Serie de «Cuentas contingentes» en la tabla «Cuentas contingentes y de orden (2001–2003)»:

```sql
select anio, banco, valor, preliminar
from 'datos/macroeconomico/financiero/estados_financieros_banco/fuera_de_balance_2001_2003.parquet'
where variable = 'cuentas_contingentes'
order by all;
```

Comprobar la relación Cuentas contingentes = Cartas de crédito + Garantías otorgadas + Documentos descontados + Líneas de crédito comprometidas + Otras contingencias:

```sql
with t as (
  pivot (select anio, banco, variable, valor
         from 'datos/macroeconomico/financiero/estados_financieros_banco/fuera_de_balance_2001_2003.parquet')
  on variable using first(valor)
)
select anio, banco, cuentas_contingentes as publicado, cartas_credito + garantias_otorgadas + documentos_descontados + lineas_credito_comprometidas + otras_contingencias as calculado
from t
order by anio, banco;
```

Serie de «Ingresos financieros» en la tabla «Estado de resultados (2001–2003)»:

```sql
select anio, banco, valor, preliminar
from 'datos/macroeconomico/financiero/estados_financieros_banco/estado_resultados_2001_2003.parquet'
where variable = 'ingresos_financieros'
order by all;
```

Comprobar la relación Resultado financiero bruto = Ingresos financieros + Gastos financieros (negativo):

```sql
with t as (
  pivot (select anio, banco, variable, valor
         from 'datos/macroeconomico/financiero/estados_financieros_banco/estado_resultados_2001_2003.parquet')
  on variable using first(valor)
)
select anio, banco, resultado_financiero_bruto as publicado, ingresos_financieros + gastos_financieros as calculado
from t
order by anio, banco;
```

Serie de «Activo» en la tabla «Estado de situación patrimonial (2004–2007)»:

```sql
select anio, banco, valor, preliminar
from 'datos/macroeconomico/financiero/estados_financieros_banco/situacion_patrimonial_2004_2007.parquet'
where variable = 'activo'
order by all;
```

Comprobar la relación Activo = Disponibilidades + Inversiones temporarias + Cartera + Otras cuentas por cobrar + Bienes realizables + Inversiones permanentes + Bienes de uso + Otros activos:

```sql
with t as (
  pivot (select anio, banco, variable, valor
         from 'datos/macroeconomico/financiero/estados_financieros_banco/situacion_patrimonial_2004_2007.parquet')
  on variable using first(valor)
)
select anio, banco, activo as publicado, disponibilidades + inversiones_temporarias + cartera + otras_cuentas_cobrar + bienes_realizables + inversiones_permanentes + bienes_uso + otros_activos as calculado
from t
order by anio, banco;
```

Serie de «Cuentas contingentes» en la tabla «Cuentas contingentes y de orden (2004–2007)»:

```sql
select anio, banco, valor, preliminar
from 'datos/macroeconomico/financiero/estados_financieros_banco/fuera_de_balance_2004_2007.parquet'
where variable = 'cuentas_contingentes'
order by all;
```

Comprobar la relación Cuentas contingentes = Cartas de crédito + Garantías otorgadas + Documentos descontados + Líneas de crédito comprometidas + Otras contingencias:

```sql
with t as (
  pivot (select anio, banco, variable, valor
         from 'datos/macroeconomico/financiero/estados_financieros_banco/fuera_de_balance_2004_2007.parquet')
  on variable using first(valor)
)
select anio, banco, cuentas_contingentes as publicado, cartas_credito + garantias_otorgadas + documentos_descontados + lineas_credito_comprometidas + otras_contingencias as calculado
from t
order by anio, banco;
```

Serie de «Ingresos financieros» en la tabla «Estado de resultados (2004–2007)»:

```sql
select anio, banco, valor, preliminar
from 'datos/macroeconomico/financiero/estados_financieros_banco/estado_resultados_2004_2007.parquet'
where variable = 'ingresos_financieros'
order by all;
```

Comprobar la relación Resultado financiero bruto = Ingresos financieros + Gastos financieros (negativo):

```sql
with t as (
  pivot (select anio, banco, variable, valor
         from 'datos/macroeconomico/financiero/estados_financieros_banco/estado_resultados_2004_2007.parquet')
  on variable using first(valor)
)
select anio, banco, resultado_financiero_bruto as publicado, ingresos_financieros + gastos_financieros as calculado
from t
order by anio, banco;
```

Serie de «Activo» en la tabla «Estado de situación patrimonial (desde 2008)»:

```sql
select anio, banco, valor, preliminar
from 'datos/macroeconomico/financiero/estados_financieros_banco/situacion_patrimonial_2008.parquet'
where variable = 'activo'
order by all;
```

Comprobar la relación Activo = Disponibilidades + Inversiones temporarias + Cartera + Otras cuentas por cobrar + Bienes realizables + Inversiones permanentes + Bienes de uso + Otros activos:

```sql
with t as (
  pivot (select anio, banco, variable, valor
         from 'datos/macroeconomico/financiero/estados_financieros_banco/situacion_patrimonial_2008.parquet')
  on variable using first(valor)
)
select anio, banco, activo as publicado, disponibilidades + inversiones_temporarias + cartera + otras_cuentas_cobrar + bienes_realizables + inversiones_permanentes + bienes_uso + otros_activos as calculado
from t
order by anio, banco;
```

Serie de «Cuentas contingentes» en la tabla «Cuentas contingentes y de orden (desde 2008)»:

```sql
select anio, banco, valor, preliminar
from 'datos/macroeconomico/financiero/estados_financieros_banco/fuera_de_balance_2008.parquet'
where variable = 'cuentas_contingentes'
order by all;
```

Comprobar la relación Cuentas contingentes = Cartas de crédito + Garantías otorgadas + Documentos descontados + Líneas de crédito comprometidas + Otras contingencias:

```sql
with t as (
  pivot (select anio, banco, variable, valor
         from 'datos/macroeconomico/financiero/estados_financieros_banco/fuera_de_balance_2008.parquet')
  on variable using first(valor)
)
select anio, banco, cuentas_contingentes as publicado, cartas_credito + garantias_otorgadas + documentos_descontados + lineas_credito_comprometidas + otras_contingencias as calculado
from t
order by anio, banco;
```

Serie de «Ingresos financieros» en la tabla «Estado de resultados (desde 2008)»:

```sql
select anio, banco, valor, preliminar
from 'datos/macroeconomico/financiero/estados_financieros_banco/estado_resultados_2008.parquet'
where variable = 'ingresos_financieros'
order by all;
```

Comprobar la relación Resultado financiero bruto = Ingresos financieros + Gastos financieros (negativo):

```sql
with t as (
  pivot (select anio, banco, variable, valor
         from 'datos/macroeconomico/financiero/estados_financieros_banco/estado_resultados_2008.parquet')
  on variable using first(valor)
)
select anio, banco, resultado_financiero_bruto as publicado, ingresos_financieros + gastos_financieros as calculado
from t
order by anio, banco;
```

## Contenido de las tablas

### Estado de situación patrimonial (1998–1999)

Archivo [`situacion_patrimonial_1998_1999.parquet`](situacion_patrimonial_1998_1999.parquet), con 1072 valores de 1998 a 1999. Cada valor se identifica por `anio`, `variable`, `banco`.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año. |
| `variable` | string | Partida del cuadro. Su nombre y tipo están en la lista de partidas (`x-variables`). |
| `banco` | string | Desglose por `banco`, que en la hoja va en las columnas. Sus valores se listan debajo. |
| `valor` | number | Valor publicado en la unidad del paquete. |
| `preliminar` | boolean | La fuente marca el año como preliminar. |

Valores de `banco`: `BBA`, `BCR`, `BCT`, `BDB`, `BEC`, `BGA`, `BIS`, `BLP`, `BME`, `BNA`, `BNB`, `BRE`, `BSC`, `BSO`, `BUN`, `TOTAL`.

Notas de la fuente:

- El Banco Mercantil compró las acciones del Banco Santa Cruz, constituyéndolo en sociedad incorporada a partir del 16 de octubre de 2006, creando así el Banco Mercantil Santa Cruz.
- BIE: el Banco FIE S.A. inicia operaciones como Banco en 05.2010, hasta esa fecha figuraba como Fondo Financiero Privado FIE S.A.
- El Banco FIE S.A. inicia operaciones como Banco en 05.2010, hasta esa fecha figuraba como Fondo Financiero Privado FIE S.A.
- El Banco Fortaleza inicia operaciones como Banco en diciembre de 2012, hasta esa fecha figuraba como Fondo Financiero Privado Fortaleza.
- El Banco Fortaleza inicia operaciones como Banco en 12.2012, hasta esa fecha figuraba como Fondo Financiero Privado Fortaleza.

#### Partidas

| Nombre | Variable | Tipo | Notas |
| --- | --- | --- | --- |
| Activo | `activo` | total o saldo |  |
| Disponibilidades | `disponibilidades` | partida |  |
| Inversiones temporarias | `inversiones_temporarias` | partida |  |
| Cartera | `cartera` | total o saldo |  |
| Cartera vigente | `cartera_vigente` | partida |  |
| Cartera vencida | `cartera_vencida` | partida |  |
| Cartera en ejecución | `cartera_ejecucion` | partida |  |
| Productos devengados por cobrar de la cartera | `productos_devengados_cartera` | partida |  |
| Previsión para incobrabilidad de cartera (negativo) | `prevision_incobrabilidad` | partida |  |
| Otras cuentas por cobrar | `otras_cuentas_cobrar` | partida |  |
| Bienes realizables | `bienes_realizables` | partida |  |
| Inversiones permanentes | `inversiones_permanentes` | partida |  |
| Bienes de uso | `bienes_uso` | partida |  |
| Otros activos | `otros_activos` | partida |  |
| Pasivo | `pasivo` | total o saldo |  |
| Obligaciones con el público | `obligaciones_publico` | total o saldo |  |
| Obligaciones con el público a la vista | `obligaciones_publico_vista` | partida |  |
| Obligaciones con el público por cuentas de ahorro | `obligaciones_publico_ahorro` | partida |  |
| Obligaciones con el público a plazo | `obligaciones_publico_plazo` | partida |  |
| Obligaciones con el público restringidas | `obligaciones_publico_restringidas` | partida |  |
| Cargos devengados por pagar de obligaciones con el público | `cargos_devengados_obligaciones_publico` | partida |  |
| Obligaciones con instituciones fiscales | `obligaciones_instituciones_fiscales` | partida |  |
| Oblig. con bancos y entidades de financiamiento | `oblig_bancos_entidades_financiamiento` | partida |  |
| Otras cuentas por pagar | `otras_cuentas_pagar` | partida |  |
| Previsiones | `previsiones` | partida |  |
| Títulos valores en circulación | `titulos_valores_circulacion` | partida |  |
| Obligaciones subordinadas | `obligaciones_subordinadas` | partida |  |
| Patrimonio | `patrimonio` | total o saldo |  |
| Capital social | `capital_social` | partida |  |
| Aportes no capitalizados | `aportes_no_capitalizados` | partida |  |
| Ajustes al patrimonio | `ajustes_patrimonio` | partida |  |
| Reservas | `reservas` | partida |  |
| Resultados acumulados | `resultados_acumulados` | total o saldo |  |
| Utilidades (pérdidas) acumuladas | `utilidades_acumuladas` | partida |  |
| Utilidades (pérdidas) de la gestión | `utilidades_gestion` | partida |  |
| Pasivo y patrimonio | `pasivo_patrimonio` | total o saldo |  |

#### Relaciones entre partidas

Cada relación se comprobó con los valores publicados.

- Activo = Disponibilidades + Inversiones temporarias + Cartera + Otras cuentas por cobrar + Bienes realizables + Inversiones permanentes + Bienes de uso + Otros activos. Se cumple en los 30 casos con datos.
  Fórmula: `activo = disponibilidades + inversiones_temporarias + cartera + otras_cuentas_cobrar + bienes_realizables + inversiones_permanentes + bienes_uso + otros_activos`
- Cartera = Cartera vigente + Cartera vencida + Cartera en ejecución + Productos devengados por cobrar de la cartera + Previsión para incobrabilidad de cartera (negativo). Se cumple en los 30 casos con datos.
  Fórmula: `cartera = cartera_vigente + cartera_vencida + cartera_ejecucion + productos_devengados_cartera + prevision_incobrabilidad`
- Pasivo = Obligaciones con el público + Obligaciones con instituciones fiscales + Oblig. con bancos y entidades de financiamiento + Otras cuentas por pagar + Previsiones + Títulos valores en circulación + Obligaciones subordinadas. Se cumple en los 30 casos con datos.
  Fórmula: `pasivo = obligaciones_publico + obligaciones_instituciones_fiscales + oblig_bancos_entidades_financiamiento + otras_cuentas_pagar + previsiones + titulos_valores_circulacion + obligaciones_subordinadas`
- Obligaciones con el público = Obligaciones con el público a la vista + Obligaciones con el público por cuentas de ahorro + Obligaciones con el público a plazo + Obligaciones con el público restringidas + Cargos devengados por pagar de obligaciones con el público. Se cumple en los 30 casos con datos.
  Fórmula: `obligaciones_publico = obligaciones_publico_vista + obligaciones_publico_ahorro + obligaciones_publico_plazo + obligaciones_publico_restringidas + cargos_devengados_obligaciones_publico`
- Patrimonio = Capital social + Aportes no capitalizados + Ajustes al patrimonio + Reservas + Resultados acumulados. Se cumple en los 26 casos con datos.
  Fórmula: `patrimonio = capital_social + aportes_no_capitalizados + ajustes_patrimonio + reservas + resultados_acumulados`
- Resultados acumulados = Utilidades (pérdidas) acumuladas + Utilidades (pérdidas) de la gestión. No se cumple en 1 de 26 casos: 1998 (BGA): publicado 1.245,54, calculado 1.245,52.
  Fórmula: `resultados_acumulados = utilidades_acumuladas + utilidades_gestion`
- Pasivo y patrimonio = Pasivo + Patrimonio. Se cumple en los 30 casos con datos.
  Fórmula: `pasivo_patrimonio = pasivo + patrimonio`
- Activo = Pasivo y patrimonio. Se cumple en los 30 casos con datos.
  Fórmula: `activo = pasivo_patrimonio`

### Cuentas contingentes y de orden (1998–1999)

Archivo [`fuera_de_balance_1998_1999.parquet`](fuera_de_balance_1998_1999.parquet), con 210 valores de 1998 a 1999. Cada valor se identifica por `anio`, `variable`, `banco`.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año. |
| `variable` | string | Partida del cuadro. Su nombre y tipo están en la lista de partidas (`x-variables`). |
| `banco` | string | Desglose por `banco`, que en la hoja va en las columnas. Sus valores se listan debajo. |
| `valor` | number | Valor publicado en la unidad del paquete. |
| `preliminar` | boolean | La fuente marca el año como preliminar. |

Valores de `banco`: `BBA`, `BCR`, `BCT`, `BDB`, `BEC`, `BGA`, `BIS`, `BLP`, `BME`, `BNA`, `BNB`, `BRE`, `BSC`, `BSO`, `BUN`, `TOTAL`.

#### Partidas

| Nombre | Variable | Tipo | Notas |
| --- | --- | --- | --- |
| Cuentas contingentes | `cuentas_contingentes` | total o saldo |  |
| Cartas de crédito | `cartas_credito` | partida |  |
| Garantías otorgadas | `garantias_otorgadas` | partida |  |
| Documentos descontados | `documentos_descontados` | partida |  |
| Líneas de crédito comprometidas | `lineas_credito_comprometidas` | partida |  |
| Otras contingencias | `otras_contingencias` | partida |  |
| Cuentas de orden deudoras | `orden_deudoras` | partida |  |

#### Relaciones entre partidas

Cada relación se comprobó con los valores publicados.

- Cuentas contingentes = Cartas de crédito + Garantías otorgadas + Documentos descontados + Líneas de crédito comprometidas + Otras contingencias. No se cumple en 4 de 30 casos: 1998 (BCT): publicado 149.874,88, calculado 149.853,92; 1999 (BCR): publicado 76.160, calculado 74.156; 1999 (BCT): publicado 88.746, calculado 88.634; 1999 (TOTAL): publicado 840.374, calculado 838.259.
  Fórmula: `cuentas_contingentes = cartas_credito + garantias_otorgadas + documentos_descontados + lineas_credito_comprometidas + otras_contingencias`

### Estado de resultados (1998–1999)

Archivo [`estado_resultados_1998_1999.parquet`](estado_resultados_1998_1999.parquet), con 659 valores de 1998 a 1999. Cada valor se identifica por `anio`, `variable`, `banco`.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año. |
| `variable` | string | Partida del cuadro. Su nombre y tipo están en la lista de partidas (`x-variables`). |
| `banco` | string | Desglose por `banco`, que en la hoja va en las columnas. Sus valores se listan debajo. |
| `valor` | number | Valor publicado en la unidad del paquete. |
| `preliminar` | boolean | La fuente marca el año como preliminar. |

Valores de `banco`: `BBA`, `BCR`, `BCT`, `BDB`, `BEC`, `BGA`, `BIS`, `BLP`, `BME`, `BNA`, `BNB`, `BRE`, `BSC`, `BSO`, `BUN`, `TOTAL`.

#### Partidas

| Nombre | Variable | Tipo | Notas |
| --- | --- | --- | --- |
| Ingresos financieros | `ingresos_financieros` | partida |  |
| Gastos financieros (negativo) | `gastos_financieros` | partida |  |
| Resultado financiero bruto | `resultado_financiero_bruto` | total o saldo |  |
| Abonos por ajustes por inflación | `abonos_ajustes_inflacion` | partida |  |
| Cargos por ajustes por inflación | `cargos_ajustes_inflacion` | partida |  |
| Resultado financiero antes de incobrables | `resultado_financiero_antes_incobrables` | total o saldo |  |
| Recuperaciones de activos financieros | `recuperaciones_activos_financieros` | partida |  |
| Cargos por incobrabilidad | `cargos_incobrabilidad` | partida |  |
| Resultado financiero después de incobrables | `resultado_financiero_despues_incobrables` | total o saldo |  |
| Otros ingresos operativos | `otros_ingresos_operativos` | partida |  |
| Otros gastos operativos (negativo) | `otros_gastos_operativos` | partida |  |
| Resultado de operación bruto | `resultado_operacion_bruto` | total o saldo |  |
| Gastos de administración (negativo) | `gastos_administracion` | partida |  |
| Resultado de operación neto antes del IUE | `resultado_operacion_neto_antes_iue` | total o saldo |  |
| Impuesto sobre las utilidades (negativo) | `impuesto_utilidades` | partida |  |
| Resultado de operación neto después del IUE | `resultado_operacion_neto_despues_iue` | total o saldo |  |
| Ingresos (gastos) extraordinarios | `extraordinarios` | partida |  |
| Efecto del IUE sobre resultados extraordinarios | `efecto_iue_sobre_resultados_extraordinarios` | partida |  |
| Resultado de la gestión | `resultado_gestion` | total o saldo |  |
| Ingresos (gastos) de gestiones anteriores | `gestiones_anteriores` | partida |  |
| Efecto del IUE sobre resultados de ejercicios anteriores | `efecto_iue_sobre_resultados_ejercicios` | partida |  |
| Resultado neto del ejercicio | `resultado_neto_ejercicio` | total o saldo |  |

#### Relaciones entre partidas

Cada relación se comprobó con los valores publicados.

- Resultado financiero bruto = Ingresos financieros + Gastos financieros (negativo). Se cumple en los 30 casos con datos.
  Fórmula: `resultado_financiero_bruto = ingresos_financieros + gastos_financieros`
- Resultado financiero antes de incobrables = Resultado financiero bruto + Abonos por ajustes por inflación + Cargos por ajustes por inflación. Se cumple en los 30 casos con datos.
  Fórmula: `resultado_financiero_antes_incobrables = resultado_financiero_bruto + abonos_ajustes_inflacion + cargos_ajustes_inflacion`
- Resultado financiero después de incobrables = Resultado financiero antes de incobrables + Recuperaciones de activos financieros + Cargos por incobrabilidad. Se cumple en los 29 casos con datos.
  Fórmula: `resultado_financiero_despues_incobrables = resultado_financiero_antes_incobrables + recuperaciones_activos_financieros + cargos_incobrabilidad`
- Resultado de operación bruto = Resultado financiero después de incobrables + Otros ingresos operativos + Otros gastos operativos (negativo). Se cumple en los 30 casos con datos.
  Fórmula: `resultado_operacion_bruto = resultado_financiero_despues_incobrables + otros_ingresos_operativos + otros_gastos_operativos`
- Resultado de operación neto antes del IUE = Resultado de operación bruto + Gastos de administración (negativo). Se cumple en los 30 casos con datos.
  Fórmula: `resultado_operacion_neto_antes_iue = resultado_operacion_bruto + gastos_administracion`
- Resultado de operación neto después del IUE = Resultado de operación neto antes del IUE + Impuesto sobre las utilidades (negativo). Se cumple en los 30 casos con datos.
  Fórmula: `resultado_operacion_neto_despues_iue = resultado_operacion_neto_antes_iue + impuesto_utilidades`
- Resultado de la gestión = Resultado de operación neto después del IUE + Ingresos (gastos) extraordinarios + Efecto del IUE sobre resultados extraordinarios. Se cumple en los 30 casos con datos.
  Fórmula: `resultado_gestion = resultado_operacion_neto_despues_iue + extraordinarios + efecto_iue_sobre_resultados_extraordinarios`
- Resultado neto del ejercicio = Resultado de la gestión + Ingresos (gastos) de gestiones anteriores + Efecto del IUE sobre resultados de ejercicios anteriores. Se cumple en los 30 casos con datos.
  Fórmula: `resultado_neto_ejercicio = resultado_gestion + gestiones_anteriores + efecto_iue_sobre_resultados_ejercicios`

### Estado de situación patrimonial (2000)

Archivo [`situacion_patrimonial_2000_2000.parquet`](situacion_patrimonial_2000_2000.parquet), con 584 valores de 2000 a 2000. Cada valor se identifica por `anio`, `variable`, `banco`.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año. |
| `variable` | string | Partida del cuadro. Su nombre y tipo están en la lista de partidas (`x-variables`). |
| `banco` | string | Desglose por `banco`, que en la hoja va en las columnas. Sus valores se listan debajo. |
| `valor` | number | Valor publicado en la unidad del paquete. |
| `preliminar` | boolean | La fuente marca el año como preliminar. |

Valores de `banco`: `BCR`, `BCT`, `BDB`, `BEC`, `BGA`, `BIS`, `BME`, `BNA`, `BNB`, `BRE`, `BSC`, `BSO`, `BUN`, `TOTAL`.

#### Partidas

| Nombre | Variable | Tipo | Notas |
| --- | --- | --- | --- |
| Activo | `activo` | total o saldo |  |
| Disponibilidades | `disponibilidades` | partida |  |
| Inversiones temporarias | `inversiones_temporarias` | partida |  |
| Cartera | `cartera` | total o saldo |  |
| Cartera vigente total | `cartera_vigente_total` | total o saldo |  |
| Cartera vigente | `cartera_vigente` | partida |  |
| Cartera reprogramada o reestructurada vigente | `cartera_reprogramada_reestructurada_vigente` | partida |  |
| Cartera vencida total | `cartera_vencida_total` | total o saldo |  |
| Cartera vencida | `cartera_vencida` | partida |  |
| Cartera reprogramada o reestructurada vencida | `cartera_reprogramada_reestructurada_vencida` | partida |  |
| Cartera en ejecución total | `cartera_ejecucion_total` | total o saldo |  |
| Cartera en ejecución | `cartera_ejecucion` | partida |  |
| Cartera reprogramada o reestructurada en ejecución | `cartera_reprogramada_reestructurada_ejecucion` | partida |  |
| Productos devengados por cobrar de la cartera | `productos_devengados_cartera` | partida |  |
| Previsión para incobrabilidad de cartera (negativo) | `prevision_incobrabilidad` | partida |  |
| Otras cuentas por cobrar | `otras_cuentas_cobrar` | partida |  |
| Bienes realizables | `bienes_realizables` | partida |  |
| Inversiones permanentes | `inversiones_permanentes` | partida |  |
| Bienes de uso | `bienes_uso` | partida |  |
| Otros activos | `otros_activos` | partida |  |
| Pasivo | `pasivo` | total o saldo |  |
| Obligaciones con el público | `obligaciones_publico` | total o saldo |  |
| Obligaciones con el público a la vista | `obligaciones_publico_vista` | partida |  |
| Obligaciones con el público por cuentas de ahorro | `obligaciones_publico_ahorro` | partida |  |
| Obligaciones con el público a plazo | `obligaciones_publico_plazo` | partida |  |
| Obligaciones con el público restringidas | `obligaciones_publico_restringidas` | partida |  |
| Cargos devengados por pagar de obligaciones con el público | `cargos_devengados_obligaciones_publico` | partida |  |
| Obligaciones con instituciones fiscales | `obligaciones_instituciones_fiscales` | partida |  |
| Oblig. con bancos y entidades de financiamiento | `oblig_bancos_entidades_financiamiento` | partida |  |
| Otras cuentas por pagar | `otras_cuentas_pagar` | partida |  |
| Previsiones | `previsiones` | partida |  |
| Títulos valores en circulación | `titulos_valores_circulacion` | partida |  |
| Obligaciones subordinadas | `obligaciones_subordinadas` | partida |  |
| Patrimonio | `patrimonio` | total o saldo |  |
| Capital social | `capital_social` | partida |  |
| Aportes no capitalizados | `aportes_no_capitalizados` | partida |  |
| Ajustes al patrimonio | `ajustes_patrimonio` | partida |  |
| Reservas | `reservas` | partida |  |
| Resultados acumulados | `resultados_acumulados` | total o saldo |  |
| Utilidades (pérdidas) acumuladas | `utilidades_acumuladas` | partida |  |
| Utilidades (pérdidas) de la gestión | `utilidades_gestion` | partida |  |
| Pasivo y patrimonio | `pasivo_patrimonio` | total o saldo |  |

#### Relaciones entre partidas

Cada relación se comprobó con los valores publicados.

- Activo = Disponibilidades + Inversiones temporarias + Cartera + Otras cuentas por cobrar + Bienes realizables + Inversiones permanentes + Bienes de uso + Otros activos. Se cumple en los 14 casos con datos.
  Fórmula: `activo = disponibilidades + inversiones_temporarias + cartera + otras_cuentas_cobrar + bienes_realizables + inversiones_permanentes + bienes_uso + otros_activos`
- Cartera = Cartera vigente total + Cartera vencida total + Cartera en ejecución total + Productos devengados por cobrar de la cartera + Previsión para incobrabilidad de cartera (negativo). Se cumple en los 14 casos con datos.
  Fórmula: `cartera = cartera_vigente_total + cartera_vencida_total + cartera_ejecucion_total + productos_devengados_cartera + prevision_incobrabilidad`
- Cartera vigente total = Cartera vigente + Cartera reprogramada o reestructurada vigente. Se cumple en los 14 casos con datos.
  Fórmula: `cartera_vigente_total = cartera_vigente + cartera_reprogramada_reestructurada_vigente`
- Cartera vencida total = Cartera vencida + Cartera reprogramada o reestructurada vencida. Se cumple en los 13 casos con datos.
  Fórmula: `cartera_vencida_total = cartera_vencida + cartera_reprogramada_reestructurada_vencida`
- Cartera en ejecución total = Cartera en ejecución + Cartera reprogramada o reestructurada en ejecución. Se cumple en los 14 casos con datos.
  Fórmula: `cartera_ejecucion_total = cartera_ejecucion + cartera_reprogramada_reestructurada_ejecucion`
- Pasivo = Obligaciones con el público + Obligaciones con instituciones fiscales + Oblig. con bancos y entidades de financiamiento + Otras cuentas por pagar + Previsiones + Títulos valores en circulación + Obligaciones subordinadas. Se cumple en los 13 casos con datos.
  Fórmula: `pasivo = obligaciones_publico + obligaciones_instituciones_fiscales + oblig_bancos_entidades_financiamiento + otras_cuentas_pagar + previsiones + titulos_valores_circulacion + obligaciones_subordinadas`
- Obligaciones con el público = Obligaciones con el público a la vista + Obligaciones con el público por cuentas de ahorro + Obligaciones con el público a plazo + Obligaciones con el público restringidas + Cargos devengados por pagar de obligaciones con el público. Se cumple en los 14 casos con datos.
  Fórmula: `obligaciones_publico = obligaciones_publico_vista + obligaciones_publico_ahorro + obligaciones_publico_plazo + obligaciones_publico_restringidas + cargos_devengados_obligaciones_publico`
- Patrimonio = Capital social + Aportes no capitalizados + Ajustes al patrimonio + Reservas + Resultados acumulados. Se cumple en los 12 casos con datos.
  Fórmula: `patrimonio = capital_social + aportes_no_capitalizados + ajustes_patrimonio + reservas + resultados_acumulados`
- Resultados acumulados = Utilidades (pérdidas) acumuladas + Utilidades (pérdidas) de la gestión. Se cumple en los 14 casos con datos.
  Fórmula: `resultados_acumulados = utilidades_acumuladas + utilidades_gestion`
- Pasivo y patrimonio = Pasivo + Patrimonio. Se cumple en los 14 casos con datos.
  Fórmula: `pasivo_patrimonio = pasivo + patrimonio`
- Activo = Pasivo y patrimonio. Se cumple en los 14 casos con datos.
  Fórmula: `activo = pasivo_patrimonio`

### Cuentas contingentes y de orden (2000–2000)

Archivo [`fuera_de_balance_2000_2000.parquet`](fuera_de_balance_2000_2000.parquet), con 96 valores de 2000 a 2000. Cada valor se identifica por `anio`, `variable`, `banco`.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año. |
| `variable` | string | Partida del cuadro. Su nombre y tipo están en la lista de partidas (`x-variables`). |
| `banco` | string | Desglose por `banco`, que en la hoja va en las columnas. Sus valores se listan debajo. |
| `valor` | number | Valor publicado en la unidad del paquete. |
| `preliminar` | boolean | La fuente marca el año como preliminar. |

Valores de `banco`: `BCR`, `BCT`, `BDB`, `BEC`, `BGA`, `BIS`, `BME`, `BNA`, `BNB`, `BRE`, `BSC`, `BSO`, `BUN`, `TOTAL`.

#### Partidas

| Nombre | Variable | Tipo | Notas |
| --- | --- | --- | --- |
| Cuentas contingentes | `cuentas_contingentes` | total o saldo |  |
| Cartas de crédito | `cartas_credito` | partida |  |
| Garantías otorgadas | `garantias_otorgadas` | partida |  |
| Documentos descontados | `documentos_descontados` | partida |  |
| Líneas de crédito comprometidas | `lineas_credito_comprometidas` | partida |  |
| Otras contingencias | `otras_contingencias` | partida |  |
| Cuentas de orden deudoras | `orden_deudoras` | partida |  |

#### Relaciones entre partidas

Cada relación se comprobó con los valores publicados.

- Cuentas contingentes = Cartas de crédito + Garantías otorgadas + Documentos descontados + Líneas de crédito comprometidas + Otras contingencias. Se cumple en los 12 casos con datos.
  Fórmula: `cuentas_contingentes = cartas_credito + garantias_otorgadas + documentos_descontados + lineas_credito_comprometidas + otras_contingencias`

### Estado de resultados (2000–2000)

Archivo [`estado_resultados_2000_2000.parquet`](estado_resultados_2000_2000.parquet), con 280 valores de 2000 a 2000. Cada valor se identifica por `anio`, `variable`, `banco`.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año. |
| `variable` | string | Partida del cuadro. Su nombre y tipo están en la lista de partidas (`x-variables`). |
| `banco` | string | Desglose por `banco`, que en la hoja va en las columnas. Sus valores se listan debajo. |
| `valor` | number | Valor publicado en la unidad del paquete. |
| `preliminar` | boolean | La fuente marca el año como preliminar. |

Valores de `banco`: `BCR`, `BCT`, `BDB`, `BEC`, `BGA`, `BIS`, `BME`, `BNA`, `BNB`, `BRE`, `BSC`, `BSO`, `BUN`, `TOTAL`.

#### Partidas

| Nombre | Variable | Tipo | Notas |
| --- | --- | --- | --- |
| Ingresos financieros | `ingresos_financieros` | partida |  |
| Gastos financieros (negativo) | `gastos_financieros` | partida |  |
| Resultado financiero bruto | `resultado_financiero_bruto` | total o saldo |  |
| Abonos por ajustes por inflación | `abonos_ajustes_inflacion` | partida |  |
| Cargos por ajustes por inflación | `cargos_ajustes_inflacion` | partida |  |
| Resultado financiero antes de incobrables | `resultado_financiero_antes_incobrables` | total o saldo |  |
| Recuperaciones de activos financieros | `recuperaciones_activos_financieros` | partida |  |
| Cargos por incobrabilidad | `cargos_incobrabilidad` | partida |  |
| Resultado financiero después de incobrables | `resultado_financiero_despues_incobrables` | total o saldo |  |
| Otros ingresos operativos | `otros_ingresos_operativos` | partida |  |
| Otros gastos operativos (negativo) | `otros_gastos_operativos` | partida |  |
| Resultado de operación bruto | `resultado_operacion_bruto` | total o saldo |  |
| Gastos de administración (negativo) | `gastos_administracion` | partida |  |
| Resultado de operación neto antes del IUE | `resultado_operacion_neto_antes_iue` | total o saldo |  |
| Impuesto sobre las utilidades (negativo) | `impuesto_utilidades` | partida |  |
| Resultado de operación neto después del IUE | `resultado_operacion_neto_despues_iue` | total o saldo |  |
| Ingresos (gastos) extraordinarios | `extraordinarios` | partida |  |
| Resultado de la gestión | `resultado_gestion` | total o saldo |  |
| Ingresos (gastos) de gestiones anteriores | `gestiones_anteriores` | partida |  |
| Resultado neto del ejercicio | `resultado_neto_ejercicio` | total o saldo |  |

#### Relaciones entre partidas

Cada relación se comprobó con los valores publicados.

- Resultado financiero bruto = Ingresos financieros + Gastos financieros (negativo). Se cumple en los 14 casos con datos.
  Fórmula: `resultado_financiero_bruto = ingresos_financieros + gastos_financieros`
- Resultado financiero antes de incobrables = Resultado financiero bruto + Abonos por ajustes por inflación + Cargos por ajustes por inflación. Se cumple en los 14 casos con datos.
  Fórmula: `resultado_financiero_antes_incobrables = resultado_financiero_bruto + abonos_ajustes_inflacion + cargos_ajustes_inflacion`
- Resultado financiero después de incobrables = Resultado financiero antes de incobrables + Recuperaciones de activos financieros + Cargos por incobrabilidad. Se cumple en los 14 casos con datos.
  Fórmula: `resultado_financiero_despues_incobrables = resultado_financiero_antes_incobrables + recuperaciones_activos_financieros + cargos_incobrabilidad`
- Resultado de operación bruto = Resultado financiero después de incobrables + Otros ingresos operativos + Otros gastos operativos (negativo). Se cumple en los 14 casos con datos.
  Fórmula: `resultado_operacion_bruto = resultado_financiero_despues_incobrables + otros_ingresos_operativos + otros_gastos_operativos`
- Resultado de operación neto antes del IUE = Resultado de operación bruto + Gastos de administración (negativo). Se cumple en los 14 casos con datos.
  Fórmula: `resultado_operacion_neto_antes_iue = resultado_operacion_bruto + gastos_administracion`
- Resultado de operación neto después del IUE = Resultado de operación neto antes del IUE + Impuesto sobre las utilidades (negativo). Se cumple en los 14 casos con datos.
  Fórmula: `resultado_operacion_neto_despues_iue = resultado_operacion_neto_antes_iue + impuesto_utilidades`
- Resultado de la gestión = Resultado de operación neto después del IUE + Ingresos (gastos) extraordinarios. Se cumple en los 14 casos con datos.
  Fórmula: `resultado_gestion = resultado_operacion_neto_despues_iue + extraordinarios`
- Resultado neto del ejercicio = Resultado de la gestión + Ingresos (gastos) de gestiones anteriores. Se cumple en los 14 casos con datos.
  Fórmula: `resultado_neto_ejercicio = resultado_gestion + gestiones_anteriores`

### Estado de situación patrimonial (2001–2003)

Archivo [`situacion_patrimonial_2001_2003.parquet`](situacion_patrimonial_2001_2003.parquet), con 1671 valores de 2001 a 2003. Cada valor se identifica por `anio`, `variable`, `banco`.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año. |
| `variable` | string | Partida del cuadro. Su nombre y tipo están en la lista de partidas (`x-variables`). |
| `banco` | string | Desglose por `banco`, que en la hoja va en las columnas. Sus valores se listan debajo. |
| `valor` | number | Valor publicado en la unidad del paquete. |
| `preliminar` | boolean | La fuente marca el año como preliminar. |

Valores de `banco`: `BCR`, `BCT`, `BDB`, `BEC`, `BGA`, `BIS`, `BME`, `BNA`, `BNB`, `BSC`, `BSO`, `BUN`, `TOTAL`.

#### Partidas

| Nombre | Variable | Tipo | Notas |
| --- | --- | --- | --- |
| Activo | `activo` | total o saldo |  |
| Disponibilidades | `disponibilidades` | partida |  |
| Inversiones temporarias | `inversiones_temporarias` | partida |  |
| Cartera | `cartera` | total o saldo |  |
| Cartera vigente total | `cartera_vigente_total` | total o saldo |  |
| Cartera vigente | `cartera_vigente` | partida |  |
| Cartera vigente | `cartera_vigente_2` | partida |  |
| Cartera reprogramada o reestructurada vigente | `cartera_reprogramada_reestructurada_vigente` | partida |  |
| Cartera con atraso hasta 30 días | `cartera_atraso_hasta_30_dias` | detalle parcial de «Cartera vigente total» |  |
| Cartera vencida total | `cartera_vencida_total` | total o saldo |  |
| Cartera vencida | `cartera_vencida` | partida |  |
| Cartera reprogramada o reestructurada vencida | `cartera_reprogramada_reestructurada_vencida` | partida |  |
| Cartera en ejecución total | `cartera_ejecucion_total` | total o saldo |  |
| Cartera en ejecución | `cartera_ejecucion` | partida |  |
| Cartera reprogramada o reestructurada en ejecución | `cartera_reprogramada_reestructurada_ejecucion` | partida |  |
| Cartera vencida | `cartera_vencida_2` | partida |  |
| Cartera reprogramada o reestructurada vencida | `cartera_reprogramada_reestructurada_vencida_2` | partida |  |
| Productos devengados por cobrar de la cartera | `productos_devengados_cartera` | partida |  |
| Previsión para incobrabilidad de cartera (negativo) | `prevision_incobrabilidad` | partida |  |
| Otras cuentas por cobrar | `otras_cuentas_cobrar` | partida |  |
| Bienes realizables | `bienes_realizables` | partida |  |
| Inversiones permanentes | `inversiones_permanentes` | partida |  |
| Bienes de uso | `bienes_uso` | partida |  |
| Otros activos | `otros_activos` | partida |  |
| Pasivo | `pasivo` | total o saldo |  |
| Obligaciones con el público | `obligaciones_publico` | total o saldo |  |
| Obligaciones con el público a la vista | `obligaciones_publico_vista` | partida |  |
| Obligaciones con el público por cuentas de ahorro | `obligaciones_publico_ahorro` | partida |  |
| Obligaciones con el público a plazo | `obligaciones_publico_plazo` | partida |  |
| Obligaciones con el público restringidas | `obligaciones_publico_restringidas` | partida |  |
| Cargos devengados por pagar de obligaciones con el público | `cargos_devengados_obligaciones_publico` | partida |  |
| Obligaciones con instituciones fiscales | `obligaciones_instituciones_fiscales` | partida |  |
| Oblig. con bancos y ent. de finan. | `oblig_bancos_ent_finan` | partida |  |
| Oblig. con bancos y entidades de financiamiento | `oblig_bancos_entidades_financiamiento` | partida |  |
| Otras cuentas por pagar | `otras_cuentas_pagar` | partida |  |
| Previsiones | `previsiones` | partida |  |
| Títulos valores en circulación | `titulos_valores_circulacion` | partida |  |
| Obligaciones subordinadas | `obligaciones_subordinadas` | partida |  |
| Patrimonio | `patrimonio` | total o saldo |  |
| Capital social | `capital_social` | partida |  |
| Aportes no capitalizados | `aportes_no_capitalizados` | partida |  |
| Ajustes al patrimonio | `ajustes_patrimonio` | partida |  |
| Reservas | `reservas` | partida |  |
| Resultados acumulados | `resultados_acumulados` | total o saldo |  |
| Utilidades (pérdidas) acumuladas | `utilidades_acumuladas` | partida |  |
| Utilidades (pérdidas) de la gestión | `utilidades_gestion` | partida |  |
| Pasivo y patrimonio | `pasivo_patrimonio` | total o saldo |  |

#### Relaciones entre partidas

Cada relación se comprobó con los valores publicados.

- Activo = Disponibilidades + Inversiones temporarias + Cartera + Otras cuentas por cobrar + Bienes realizables + Inversiones permanentes + Bienes de uso + Otros activos. No se cumple en 1 de 38 casos: 2003 (TOTAL): publicado 3.817.733, calculado 3.817.715.
  Fórmula: `activo = disponibilidades + inversiones_temporarias + cartera + otras_cuentas_cobrar + bienes_realizables + inversiones_permanentes + bienes_uso + otros_activos`
- Cartera = Cartera vigente total + Cartera vencida total + Cartera en ejecución total + Productos devengados por cobrar de la cartera + Previsión para incobrabilidad de cartera (negativo). Se cumple en los 13 casos con datos.
  Fórmula: `cartera = cartera_vigente_total + cartera_vencida_total + cartera_ejecucion_total + productos_devengados_cartera + prevision_incobrabilidad`
- Cartera vigente total = Cartera vigente + Cartera vigente + Cartera reprogramada o reestructurada vigente. Se cumple en los 13 casos con datos.
  Fórmula: `cartera_vigente_total = cartera_vigente + cartera_vigente_2 + cartera_reprogramada_reestructurada_vigente`
- Cartera vencida total = Cartera vencida + Cartera reprogramada o reestructurada vencida. Se cumple en los 39 casos con datos.
  Fórmula: `cartera_vencida_total = cartera_vencida + cartera_reprogramada_reestructurada_vencida`
- Cartera en ejecución total = Cartera en ejecución + Cartera reprogramada o reestructurada en ejecución + Cartera vencida + Cartera reprogramada o reestructurada vencida. Se cumple en los 39 casos con datos.
  Fórmula: `cartera_ejecucion_total = cartera_ejecucion + cartera_reprogramada_reestructurada_ejecucion + cartera_vencida_2 + cartera_reprogramada_reestructurada_vencida_2`
- Pasivo = Obligaciones con el público + Obligaciones con instituciones fiscales + Oblig. con bancos y ent. de finan. + Oblig. con bancos y entidades de financiamiento + Otras cuentas por pagar + Previsiones + Títulos valores en circulación + Obligaciones subordinadas. Se cumple en los 37 casos con datos.
  Fórmula: `pasivo = obligaciones_publico + obligaciones_instituciones_fiscales + oblig_bancos_ent_finan + oblig_bancos_entidades_financiamiento + otras_cuentas_pagar + previsiones + titulos_valores_circulacion + obligaciones_subordinadas`
- Obligaciones con el público = Obligaciones con el público a la vista + Obligaciones con el público por cuentas de ahorro + Obligaciones con el público a plazo + Obligaciones con el público restringidas + Cargos devengados por pagar de obligaciones con el público. Se cumple en los 37 casos con datos.
  Fórmula: `obligaciones_publico = obligaciones_publico_vista + obligaciones_publico_ahorro + obligaciones_publico_plazo + obligaciones_publico_restringidas + cargos_devengados_obligaciones_publico`
- Patrimonio = Capital social + Aportes no capitalizados + Ajustes al patrimonio + Reservas + Resultados acumulados. Se cumple en los 39 casos con datos.
  Fórmula: `patrimonio = capital_social + aportes_no_capitalizados + ajustes_patrimonio + reservas + resultados_acumulados`
- Resultados acumulados = Utilidades (pérdidas) acumuladas + Utilidades (pérdidas) de la gestión. Se cumple en los 38 casos con datos.
  Fórmula: `resultados_acumulados = utilidades_acumuladas + utilidades_gestion`
- Pasivo y patrimonio = Pasivo + Patrimonio. Se cumple en los 39 casos con datos.
  Fórmula: `pasivo_patrimonio = pasivo + patrimonio`
- Activo = Pasivo y patrimonio. No se cumple en 11 de 39 casos: 2003 (BCR): publicado 446.163, calculado 446.158; 2003 (BCT): publicado 220.282, calculado 220.280; 2003 (BEC): publicado 240.723, calculado 240.720; 2003 (BGA): publicado 185.500, calculado 185.498; 2003 (BIS): publicado 609.075, calculado 609.068; y 6 más.
  Fórmula: `activo = pasivo_patrimonio`

#### Detalles parciales

Estos detalles no cubren todo su total: la diferencia es lo que la fuente no detalla.

- «Cartera con atraso hasta 30 días» es parte de «Cartera vigente total».

### Cuentas contingentes y de orden (2001–2003)

Archivo [`fuera_de_balance_2001_2003.parquet`](fuera_de_balance_2001_2003.parquet), con 265 valores de 2001 a 2003. Cada valor se identifica por `anio`, `variable`, `banco`.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año. |
| `variable` | string | Partida del cuadro. Su nombre y tipo están en la lista de partidas (`x-variables`). |
| `banco` | string | Desglose por `banco`, que en la hoja va en las columnas. Sus valores se listan debajo. |
| `valor` | number | Valor publicado en la unidad del paquete. |
| `preliminar` | boolean | La fuente marca el año como preliminar. |

Valores de `banco`: `BCR`, `BCT`, `BDB`, `BEC`, `BGA`, `BIS`, `BME`, `BNA`, `BNB`, `BSC`, `BSO`, `BUN`, `TOTAL`.

#### Partidas

| Nombre | Variable | Tipo | Notas |
| --- | --- | --- | --- |
| Cuentas contingentes | `cuentas_contingentes` | total o saldo |  |
| Cartas de crédito | `cartas_credito` | partida |  |
| Garantías otorgadas | `garantias_otorgadas` | partida |  |
| Documentos descontados | `documentos_descontados` | partida |  |
| Líneas de crédito comprometidas | `lineas_credito_comprometidas` | partida |  |
| Otras contingencias | `otras_contingencias` | partida |  |
| Cuentas de orden | `cuentas_orden` | partida |  |
| Cuentas de orden deudoras | `orden_deudoras` | partida |  |

#### Relaciones entre partidas

Cada relación se comprobó con los valores publicados.

- Cuentas contingentes = Cartas de crédito + Garantías otorgadas + Documentos descontados + Líneas de crédito comprometidas + Otras contingencias. Se cumple en los 31 casos con datos.
  Fórmula: `cuentas_contingentes = cartas_credito + garantias_otorgadas + documentos_descontados + lineas_credito_comprometidas + otras_contingencias`

### Estado de resultados (2001–2003)

Archivo [`estado_resultados_2001_2003.parquet`](estado_resultados_2001_2003.parquet), con 803 valores de 2001 a 2003. Cada valor se identifica por `anio`, `variable`, `banco`.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año. |
| `variable` | string | Partida del cuadro. Su nombre y tipo están en la lista de partidas (`x-variables`). |
| `banco` | string | Desglose por `banco`, que en la hoja va en las columnas. Sus valores se listan debajo. |
| `valor` | number | Valor publicado en la unidad del paquete. |
| `preliminar` | boolean | La fuente marca el año como preliminar. |

Valores de `banco`: `BCR`, `BCT`, `BDB`, `BEC`, `BGA`, `BIS`, `BME`, `BNA`, `BNB`, `BSC`, `BSO`, `BUN`, `TOTAL`.

#### Partidas

| Nombre | Variable | Tipo | Notas |
| --- | --- | --- | --- |
| Ingresos financieros | `ingresos_financieros` | partida |  |
| Gastos financieros (negativo) | `gastos_financieros` | partida |  |
| Resultado financiero bruto | `resultado_financiero_bruto` | total o saldo |  |
| Abonos por ajustes por inflación | `abonos_ajustes_inflacion` | partida |  |
| Cargos por ajustes por inflación | `cargos_ajustes_inflacion` | partida |  |
| Resultado financiero antes de incobrables | `resultado_financiero_antes_incobrables` | total o saldo |  |
| Recuperaciones de activos financieros | `recuperaciones_activos_financieros` | partida |  |
| Cargos por incobrabilidad | `cargos_incobrabilidad` | partida |  |
| Cargos por incobrabilidad | `cargos_incobrabilidad_2` | partida |  |
| Resultado financiero después de incobrables | `resultado_financiero_despues_incobrables` | total o saldo |  |
| Otros ingresos operativos | `otros_ingresos_operativos` | partida |  |
| Otros gastos operativos (negativo) | `otros_gastos_operativos` | partida |  |
| Resultado de operación bruto | `resultado_operacion_bruto` | total o saldo |  |
| Gastos de administración (negativo) | `gastos_administracion` | partida |  |
| Resultado de operación neto antes del IUE | `resultado_operacion_neto_antes_iue` | total o saldo |  |
| Impuesto sobre las utilidades (negativo) | `impuesto_utilidades` | partida |  |
| Resultado de operación neto después del IUE | `resultado_operacion_neto_despues_iue` | total o saldo |  |
| Ingresos (gastos) extraordinarios | `extraordinarios` | partida |  |
| Efecto del IUE sobre resultados extraordinarios | `efecto_iue_sobre_resultados_extraordinarios` | partida |  |
| Resultado de la gestión | `resultado_gestion` | total o saldo |  |
| Ingresos (gastos) de gestiones anteriores | `gestiones_anteriores` | partida |  |
| Efecto del IUE sobre resultados de ejercicios anteriores | `efecto_iue_sobre_resultados_ejercicios` | partida |  |
| Resultado neto del ejercicio | `resultado_neto_ejercicio` | total o saldo |  |

#### Relaciones entre partidas

Cada relación se comprobó con los valores publicados.

- Resultado financiero bruto = Ingresos financieros + Gastos financieros (negativo). Se cumple en los 39 casos con datos.
  Fórmula: `resultado_financiero_bruto = ingresos_financieros + gastos_financieros`
- Resultado financiero antes de incobrables = Resultado financiero bruto + Abonos por ajustes por inflación + Cargos por ajustes por inflación. Se cumple en los 39 casos con datos.
  Fórmula: `resultado_financiero_antes_incobrables = resultado_financiero_bruto + abonos_ajustes_inflacion + cargos_ajustes_inflacion`
- Resultado financiero después de incobrables = Resultado financiero antes de incobrables + Recuperaciones de activos financieros + Cargos por incobrabilidad. Vale solo en 2001. Se cumple en los 13 casos con datos.
  Fórmula: `resultado_financiero_despues_incobrables = resultado_financiero_antes_incobrables + recuperaciones_activos_financieros + cargos_incobrabilidad_2`
- Resultado financiero después de incobrables = Resultado financiero antes de incobrables + Recuperaciones de activos financieros + Cargos por incobrabilidad. Vale solo en 2002–2003. Se cumple en los 26 casos con datos.
  Fórmula: `resultado_financiero_despues_incobrables = resultado_financiero_antes_incobrables + recuperaciones_activos_financieros + cargos_incobrabilidad`
- Resultado de operación bruto = Resultado financiero después de incobrables + Otros ingresos operativos + Otros gastos operativos (negativo). Se cumple en los 39 casos con datos.
  Fórmula: `resultado_operacion_bruto = resultado_financiero_despues_incobrables + otros_ingresos_operativos + otros_gastos_operativos`
- Resultado de operación neto antes del IUE = Resultado de operación bruto + Gastos de administración (negativo). Se cumple en los 39 casos con datos.
  Fórmula: `resultado_operacion_neto_antes_iue = resultado_operacion_bruto + gastos_administracion`
- Resultado de operación neto después del IUE = Resultado de operación neto antes del IUE + Impuesto sobre las utilidades (negativo). Se cumple en los 39 casos con datos.
  Fórmula: `resultado_operacion_neto_despues_iue = resultado_operacion_neto_antes_iue + impuesto_utilidades`
- Resultado de la gestión = Resultado de operación neto después del IUE + Ingresos (gastos) extraordinarios + Efecto del IUE sobre resultados extraordinarios. Vale solo en 2001. Se cumple en los 13 casos con datos.
  Fórmula: `resultado_gestion = resultado_operacion_neto_despues_iue + extraordinarios + efecto_iue_sobre_resultados_extraordinarios`
- Resultado de la gestión = Resultado de operación neto después del IUE + Ingresos (gastos) extraordinarios. Vale solo en 2002–2003. Se cumple en los 23 casos con datos.
  Fórmula: `resultado_gestion = resultado_operacion_neto_despues_iue + extraordinarios`
- Resultado neto del ejercicio = Resultado de la gestión + Ingresos (gastos) de gestiones anteriores + Efecto del IUE sobre resultados de ejercicios anteriores. Vale solo en 2001. Se cumple en los 13 casos con datos.
  Fórmula: `resultado_neto_ejercicio = resultado_gestion + gestiones_anteriores + efecto_iue_sobre_resultados_ejercicios`
- Resultado neto del ejercicio = Resultado de la gestión + Ingresos (gastos) de gestiones anteriores. Vale solo en 2002–2003. Se cumple en los 26 casos con datos.
  Fórmula: `resultado_neto_ejercicio = resultado_gestion + gestiones_anteriores`

### Estado de situación patrimonial (2004–2007)

Archivo [`situacion_patrimonial_2004_2007.parquet`](situacion_patrimonial_2004_2007.parquet), con 2303 valores de 2004 a 2007. Cada valor se identifica por `anio`, `variable`, `banco`.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año. |
| `variable` | string | Partida del cuadro. Su nombre y tipo están en la lista de partidas (`x-variables`). |
| `banco` | string | Desglose por `banco`, que en la hoja va en las columnas. Sus valores se listan debajo. |
| `valor` | number | Valor publicado en la unidad del paquete. |
| `preliminar` | boolean | La fuente marca el año como preliminar. |

Valores de `banco`: `BCR`, `BCT`, `BDB`, `BEC`, `BGA`, `BIS`, `BLA`, `BME`, `BNA`, `BNB`, `BSC`, `BSO`, `BUN`, `TOTAL`.

#### Partidas

| Nombre | Variable | Tipo | Notas |
| --- | --- | --- | --- |
| Activo | `activo` | total o saldo |  |
| Disponibilidades | `disponibilidades` | partida |  |
| Inversiones temporarias | `inversiones_temporarias` | partida |  |
| Cartera | `cartera` | total o saldo |  |
| Cartera vigente total | `cartera_vigente_total` | indicador |  |
| Cartera con atraso hasta 30 días | `cartera_atraso_hasta_30_dias` | partida |  |
| Cartera vigente | `cartera_vigente` | partida |  |
| Cartera reprogramada o reestructurada vigente | `cartera_reprogramada_reestructurada_vigente` | partida |  |
| Cartera vencida total | `cartera_vencida_total` | total o saldo |  |
| Cartera vencida | `cartera_vencida` | partida |  |
| Cartera reprogramada o reestructurada vencida | `cartera_reprogramada_reestructurada_vencida` | partida |  |
| Cartera en ejecución total | `cartera_ejecucion_total` | total o saldo |  |
| Cartera en ejecución | `cartera_ejecucion` | partida |  |
| Cartera reprogramada o reestructurada en ejecución | `cartera_reprogramada_reestructurada_ejecucion` | partida |  |
| Productos devengados por cobrar de la cartera | `productos_devengados_cartera` | partida |  |
| Previsión para incobrabilidad de cartera (negativo) | `prevision_incobrabilidad` | partida |  |
| Otras cuentas por cobrar | `otras_cuentas_cobrar` | partida |  |
| Bienes realizables | `bienes_realizables` | partida |  |
| Inversiones permanentes | `inversiones_permanentes` | partida |  |
| Bienes de uso | `bienes_uso` | partida |  |
| Otros activos | `otros_activos` | partida |  |
| Pasivo | `pasivo` | total o saldo |  |
| Obligaciones con el público | `obligaciones_publico` | total o saldo |  |
| Obligaciones con el público a la vista | `obligaciones_publico_vista` | partida |  |
| Obligaciones con el público por cuentas de ahorro | `obligaciones_publico_ahorro` | partida |  |
| Obligaciones con el público a plazo | `obligaciones_publico_plazo` | partida |  |
| Obligaciones con el público restringidas | `obligaciones_publico_restringidas` | partida |  |
| Obligaciones con el Público a plazo con anotación en cuenta | `obligaciones_publico_plazo_anotacion_cuenta` | partida |  |
| Cargos devengados por pagas obligaciones con el Público | `cargos_devengados_pagas_obligaciones_publico` | partida |  |
| Cargos devengados por pagar de obligaciones con el público | `cargos_devengados_obligaciones_publico` | partida |  |
| Obligaciones con instituciones fiscales | `obligaciones_instituciones_fiscales` | partida |  |
| Oblig. con bancos y ent. de finan. | `oblig_bancos_ent_finan` | partida |  |
| Otras cuentas por pagar | `otras_cuentas_pagar` | partida |  |
| Previsiones | `previsiones` | partida |  |
| Títulos valores en circulación | `titulos_valores_circulacion` | partida |  |
| Obligaciones subordinadas | `obligaciones_subordinadas` | partida |  |
| Patrimonio | `patrimonio` | total o saldo |  |
| Capital social | `capital_social` | partida |  |
| Aportes no capitalizados | `aportes_no_capitalizados` | partida |  |
| Ajustes al patrimonio | `ajustes_patrimonio` | partida |  |
| Reservas | `reservas` | partida |  |
| Resultados acumulados | `resultados_acumulados` | total o saldo |  |
| Utilidades (pérdidas) acumuladas | `utilidades_acumuladas` | partida |  |
| Utilidades (pérdidas) de la gestión | `utilidades_gestion` | partida |  |
| Pasivo y patrimonio | `pasivo_patrimonio` | total o saldo |  |

#### Relaciones entre partidas

Cada relación se comprobó con los valores publicados.

- Activo = Disponibilidades + Inversiones temporarias + Cartera + Otras cuentas por cobrar + Bienes realizables + Inversiones permanentes + Bienes de uso + Otros activos. No se cumple en 2 de 52 casos: 2004 (BNA): publicado 16.891, calculado 3.929; 2004 (TOTAL): publicado 3.613.714, calculado 3.862.128.
  Fórmula: `activo = disponibilidades + inversiones_temporarias + cartera + otras_cuentas_cobrar + bienes_realizables + inversiones_permanentes + bienes_uso + otros_activos`
- Cartera = Cartera vigente total + Cartera vencida total + Cartera en ejecución total + Productos devengados por cobrar de la cartera + Previsión para incobrabilidad de cartera (negativo). No se cumple en 15 de 52 casos: 2004 (BSC): publicado 215.486, calculado 214.063; 2005 (BCR): publicado 323.077, calculado 322.945; 2005 (BCT): publicado 10.524, calculado 7.252; 2005 (BDB): publicado 805, calculado 785; 2005 (BEC): publicado 161.281, calculado 160.123; y 10 más.
  Fórmula: `cartera = cartera_vigente_total + cartera_vencida_total + cartera_ejecucion_total + productos_devengados_cartera + prevision_incobrabilidad`
- Cartera vigente total = Cartera con atraso hasta 30 días + Cartera vigente + Cartera reprogramada o reestructurada vigente. Se cumple en los 51 casos con datos.
  Fórmula: `cartera_vigente_total = cartera_atraso_hasta_30_dias + cartera_vigente + cartera_reprogramada_reestructurada_vigente`
- Cartera vencida total = Cartera vencida + Cartera reprogramada o reestructurada vencida. No se cumple en 16 de 53 casos: 2004 (BSC): publicado 15.239, calculado 1.195; 2004 (TOTAL): publicado 305.695, calculado 28.852; 2005 (BCR): publicado 499, calculado 630; 2005 (BCT): publicado 5.628, calculado 8.901; 2005 (BDB): publicado 0, calculado 20; y 11 más.
  Fórmula: `cartera_vencida_total = cartera_vencida + cartera_reprogramada_reestructurada_vencida`
- Cartera en ejecución total = Cartera en ejecución + Cartera reprogramada o reestructurada en ejecución. No se cumple en 2 de 53 casos: 2004 (BSC): publicado 14.367, calculado 29.834; 2004 (TOTAL): publicado 289.879, calculado 305.345.
  Fórmula: `cartera_ejecucion_total = cartera_ejecucion + cartera_reprogramada_reestructurada_ejecucion`
- Pasivo = Obligaciones con el público + Obligaciones con instituciones fiscales + Oblig. con bancos y ent. de finan. + Otras cuentas por pagar + Previsiones + Títulos valores en circulación + Obligaciones subordinadas. Se cumple en los 50 casos con datos.
  Fórmula: `pasivo = obligaciones_publico + obligaciones_instituciones_fiscales + oblig_bancos_ent_finan + otras_cuentas_pagar + previsiones + titulos_valores_circulacion + obligaciones_subordinadas`
- Obligaciones con el público = Obligaciones con el público a la vista + Obligaciones con el público por cuentas de ahorro + Obligaciones con el público a plazo + Obligaciones con el público restringidas + Obligaciones con el Público a plazo con anotación en cuenta + Cargos devengados por pagas obligaciones con el Público + Cargos devengados por pagar de obligaciones con el público. Se cumple en los 46 casos con datos.
  Fórmula: `obligaciones_publico = obligaciones_publico_vista + obligaciones_publico_ahorro + obligaciones_publico_plazo + obligaciones_publico_restringidas + obligaciones_publico_plazo_anotacion_cuenta + cargos_devengados_pagas_obligaciones_publico + cargos_devengados_obligaciones_publico`
- Patrimonio = Capital social + Aportes no capitalizados + Ajustes al patrimonio + Reservas + Resultados acumulados. Se cumple en los 53 casos con datos.
  Fórmula: `patrimonio = capital_social + aportes_no_capitalizados + ajustes_patrimonio + reservas + resultados_acumulados`
- Resultados acumulados = Utilidades (pérdidas) acumuladas + Utilidades (pérdidas) de la gestión. Se cumple en los 51 casos con datos.
  Fórmula: `resultados_acumulados = utilidades_acumuladas + utilidades_gestion`
- Pasivo y patrimonio = Pasivo + Patrimonio. Se cumple en los 53 casos con datos.
  Fórmula: `pasivo_patrimonio = pasivo + patrimonio`
- Activo = Pasivo y patrimonio. Se cumple en los 53 casos con datos.
  Fórmula: `activo = pasivo_patrimonio`

### Cuentas contingentes y de orden (2004–2007)

Archivo [`fuera_de_balance_2004_2007.parquet`](fuera_de_balance_2004_2007.parquet), con 367 valores de 2004 a 2007. Cada valor se identifica por `anio`, `variable`, `banco`.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año. |
| `variable` | string | Partida del cuadro. Su nombre y tipo están en la lista de partidas (`x-variables`). |
| `banco` | string | Desglose por `banco`, que en la hoja va en las columnas. Sus valores se listan debajo. |
| `valor` | number | Valor publicado en la unidad del paquete. |
| `preliminar` | boolean | La fuente marca el año como preliminar. |

Valores de `banco`: `BCR`, `BCT`, `BDB`, `BEC`, `BGA`, `BIS`, `BLA`, `BME`, `BNA`, `BNB`, `BSC`, `BSO`, `BUN`, `TOTAL`.

#### Partidas

| Nombre | Variable | Tipo | Notas |
| --- | --- | --- | --- |
| Cuentas contingentes | `cuentas_contingentes` | total o saldo |  |
| Cartas de crédito | `cartas_credito` | partida |  |
| Garantías otorgadas | `garantias_otorgadas` | partida |  |
| Documentos descontados | `documentos_descontados` | partida |  |
| Líneas de crédito comprometidas | `lineas_credito_comprometidas` | partida |  |
| Otras contingencias | `otras_contingencias` | partida |  |
| Cuentas de orden | `cuentas_orden` | partida |  |

#### Relaciones entre partidas

Cada relación se comprobó con los valores publicados.

- Cuentas contingentes = Cartas de crédito + Garantías otorgadas + Documentos descontados + Líneas de crédito comprometidas + Otras contingencias. Se cumple en los 49 casos con datos.
  Fórmula: `cuentas_contingentes = cartas_credito + garantias_otorgadas + documentos_descontados + lineas_credito_comprometidas + otras_contingencias`

### Estado de resultados (2004–2007)

Archivo [`estado_resultados_2004_2007.parquet`](estado_resultados_2004_2007.parquet), con 1059 valores de 2004 a 2007. Cada valor se identifica por `anio`, `variable`, `banco`.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año. |
| `variable` | string | Partida del cuadro. Su nombre y tipo están en la lista de partidas (`x-variables`). |
| `banco` | string | Desglose por `banco`, que en la hoja va en las columnas. Sus valores se listan debajo. |
| `valor` | number | Valor publicado en la unidad del paquete. |
| `preliminar` | boolean | La fuente marca el año como preliminar. |

Valores de `banco`: `BCR`, `BCT`, `BDB`, `BEC`, `BGA`, `BIS`, `BLA`, `BME`, `BNA`, `BNB`, `BSC`, `BSO`, `BUN`, `TOTAL`.

#### Partidas

| Nombre | Variable | Tipo | Notas |
| --- | --- | --- | --- |
| Ingresos financieros | `ingresos_financieros` | partida |  |
| Gastos financieros (negativo) | `gastos_financieros` | partida |  |
| Resultado financiero bruto | `resultado_financiero_bruto` | total o saldo |  |
| Abonos por ajustes por inflación | `abonos_ajustes_inflacion` | partida |  |
| Cargos por ajustes por inflación | `cargos_ajustes_inflacion` | partida |  |
| Resultado financiero antes de incobrables | `resultado_financiero_antes_incobrables` | total o saldo |  |
| Recuperaciones de activos financieros | `recuperaciones_activos_financieros` | partida |  |
| Cargos por incobrabilidad | `cargos_incobrabilidad` | partida |  |
| Resultado financiero después de incobrables | `resultado_financiero_despues_incobrables` | total o saldo |  |
| Otros ingresos operativos | `otros_ingresos_operativos` | partida |  |
| Otros gastos operativos (negativo) | `otros_gastos_operativos` | partida |  |
| Resultado de operación bruto | `resultado_operacion_bruto` | total o saldo |  |
| Gastos de administración (negativo) | `gastos_administracion` | partida |  |
| Resultado de operación neto antes del IUE | `resultado_operacion_neto_antes_iue` | total o saldo |  |
| Impuesto sobre las utilidades (negativo) | `impuesto_utilidades` | partida |  |
| Resultado de operación neto después del IUE | `resultado_operacion_neto_despues_iue` | total o saldo |  |
| Ingresos (gastos) extraordinarios | `extraordinarios` | partida |  |
| Resultado de la gestión | `resultado_gestion` | total o saldo |  |
| Ingresos (gastos) de gestiones anteriores | `gestiones_anteriores` | partida |  |
| Resultado neto del ejercicio | `resultado_neto_ejercicio` | total o saldo |  |

#### Relaciones entre partidas

Cada relación se comprobó con los valores publicados.

- Resultado financiero bruto = Ingresos financieros + Gastos financieros (negativo). Se cumple en los 53 casos con datos.
  Fórmula: `resultado_financiero_bruto = ingresos_financieros + gastos_financieros`
- Resultado financiero antes de incobrables = Resultado financiero bruto + Abonos por ajustes por inflación + Cargos por ajustes por inflación. Se cumple en los 53 casos con datos.
  Fórmula: `resultado_financiero_antes_incobrables = resultado_financiero_bruto + abonos_ajustes_inflacion + cargos_ajustes_inflacion`
- Resultado financiero después de incobrables = Resultado financiero antes de incobrables + Recuperaciones de activos financieros + Cargos por incobrabilidad. Se cumple en los 53 casos con datos.
  Fórmula: `resultado_financiero_despues_incobrables = resultado_financiero_antes_incobrables + recuperaciones_activos_financieros + cargos_incobrabilidad`
- Resultado de operación bruto = Resultado financiero después de incobrables + Otros ingresos operativos + Otros gastos operativos (negativo). Se cumple en los 53 casos con datos.
  Fórmula: `resultado_operacion_bruto = resultado_financiero_despues_incobrables + otros_ingresos_operativos + otros_gastos_operativos`
- Resultado de operación neto antes del IUE = Resultado de operación bruto + Gastos de administración (negativo). Se cumple en los 53 casos con datos.
  Fórmula: `resultado_operacion_neto_antes_iue = resultado_operacion_bruto + gastos_administracion`
- Resultado de operación neto después del IUE = Resultado de operación neto antes del IUE + Impuesto sobre las utilidades (negativo). Se cumple en los 53 casos con datos.
  Fórmula: `resultado_operacion_neto_despues_iue = resultado_operacion_neto_antes_iue + impuesto_utilidades`
- Resultado de la gestión = Resultado de operación neto después del IUE + Ingresos (gastos) extraordinarios. Se cumple en los 52 casos con datos.
  Fórmula: `resultado_gestion = resultado_operacion_neto_despues_iue + extraordinarios`
- Resultado neto del ejercicio = Resultado de la gestión + Ingresos (gastos) de gestiones anteriores. Se cumple en los 53 casos con datos.
  Fórmula: `resultado_neto_ejercicio = resultado_gestion + gestiones_anteriores`

### Estado de situación patrimonial (desde 2008)

Archivo [`situacion_patrimonial_2008.parquet`](situacion_patrimonial_2008.parquet), con 3504 valores de 2008 a 2013. Cada valor se identifica por `anio`, `variable`, `banco`.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año. |
| `variable` | string | Partida del cuadro. Su nombre y tipo están en la lista de partidas (`x-variables`). |
| `banco` | string | Desglose por `banco`, que en la hoja va en las columnas. Sus valores se listan debajo. |
| `valor` | number | Valor publicado en la unidad del paquete. |
| `preliminar` | boolean | La fuente marca el año como preliminar. |

Valores de `banco`: `BCR`, `BCT`, `BDB`, `BEC`, `BFO`, `BGA`, `BIE`, `BIS`, `BLA`, `BME`, `BNA`, `BNB`, `BSO`, `BUN`, `TOTAL`.

#### Partidas

| Nombre | Variable | Tipo | Notas |
| --- | --- | --- | --- |
| Activo | `activo` | total o saldo |  |
| Disponibilidades | `disponibilidades` | partida |  |
| Inversiones temporarias | `inversiones_temporarias` | partida |  |
| Cartera | `cartera` | total o saldo |  |
| Cartera vigente total | `cartera_vigente_total` | total o saldo |  |
| Cartera vigente | `cartera_vigente` | partida |  |
| Cartera reprogramada o reestructurada vigente | `cartera_reprogramada_reestructurada_vigente` | partida |  |
| Cartera vencida total | `cartera_vencida_total` | total o saldo |  |
| Cartera vencida | `cartera_vencida` | partida |  |
| Cartera reprogramada o reestructurada vencida | `cartera_reprogramada_reestructurada_vencida` | partida |  |
| Cartera en ejecución total | `cartera_ejecucion_total` | total o saldo |  |
| Cartera en ejecución | `cartera_ejecucion` | partida |  |
| Cartera reprogramada o reestructurada en ejecución | `cartera_reprogramada_reestructurada_ejecucion` | partida |  |
| Productos devengados por cobrar de la cartera | `productos_devengados_cartera` | partida |  |
| Previsión para incobrabilidad de cartera (negativo) | `prevision_incobrabilidad` | partida |  |
| Otras cuentas por cobrar | `otras_cuentas_cobrar` | partida |  |
| Bienes realizables | `bienes_realizables` | partida |  |
| Inversiones permanentes | `inversiones_permanentes` | partida |  |
| Bienes de uso | `bienes_uso` | partida |  |
| Otros activos | `otros_activos` | partida |  |
| Pasivo | `pasivo` | total o saldo |  |
| Obligaciones con el público | `obligaciones_publico` | total o saldo |  |
| Obligaciones con el público a la vista | `obligaciones_publico_vista` | partida |  |
| Obligaciones con el público por cuentas de ahorro | `obligaciones_publico_ahorro` | partida |  |
| Obligaciones con el público a plazo | `obligaciones_publico_plazo` | partida |  |
| Obligaciones con el público restringidas | `obligaciones_publico_restringidas` | partida |  |
| Obligaciones con el Público a plazo con anotación en cuenta | `obligaciones_publico_plazo_anotacion_cuenta` | partida |  |
| Cargos devengados por pagas obligaciones con el Público | `cargos_devengados_pagas_obligaciones_publico` | partida |  |
| Obligaciones con instituciones fiscales | `obligaciones_instituciones_fiscales` | partida |  |
| Obligaciones con empresas con participación estatal | `obligaciones_empresas_estatales` | partida |  |
| Oblig. con bancos y ent. de finan. | `oblig_bancos_ent_finan` | partida |  |
| Otras cuentas por pagar | `otras_cuentas_pagar` | partida |  |
| Previsiones | `previsiones` | partida |  |
| Títulos valores en circulación | `titulos_valores_circulacion` | partida |  |
| Obligaciones subordinadas | `obligaciones_subordinadas` | partida |  |
| Patrimonio | `patrimonio` | total o saldo |  |
| Capital social | `capital_social` | partida |  |
| Aportes no capitalizados | `aportes_no_capitalizados` | partida |  |
| Ajustes al patrimonio | `ajustes_patrimonio` | partida |  |
| Reservas | `reservas` | partida |  |
| Resultados acumulados | `resultados_acumulados` | total o saldo |  |
| Utilidades (pérdidas) acumuladas | `utilidades_acumuladas` | partida |  |
| Utilidades (pérdidas) de la gestión | `utilidades_gestion` | partida |  |
| Pasivo y patrimonio | `pasivo_patrimonio` | total o saldo |  |

#### Relaciones entre partidas

Cada relación se comprobó con los valores publicados.

- Activo = Disponibilidades + Inversiones temporarias + Cartera + Otras cuentas por cobrar + Bienes realizables + Inversiones permanentes + Bienes de uso + Otros activos. Se cumple en los 80 casos con datos.
  Fórmula: `activo = disponibilidades + inversiones_temporarias + cartera + otras_cuentas_cobrar + bienes_realizables + inversiones_permanentes + bienes_uso + otros_activos`
- Cartera = Cartera vigente total + Cartera vencida total + Cartera en ejecución total + Productos devengados por cobrar de la cartera + Previsión para incobrabilidad de cartera (negativo). Se cumple en los 80 casos con datos.
  Fórmula: `cartera = cartera_vigente_total + cartera_vencida_total + cartera_ejecucion_total + productos_devengados_cartera + prevision_incobrabilidad`
- Cartera vigente total = Cartera vigente + Cartera reprogramada o reestructurada vigente. Se cumple en los 80 casos con datos.
  Fórmula: `cartera_vigente_total = cartera_vigente + cartera_reprogramada_reestructurada_vigente`
- Cartera vencida total = Cartera vencida + Cartera reprogramada o reestructurada vencida. Se cumple en los 80 casos con datos.
  Fórmula: `cartera_vencida_total = cartera_vencida + cartera_reprogramada_reestructurada_vencida`
- Cartera en ejecución total = Cartera en ejecución + Cartera reprogramada o reestructurada en ejecución. Se cumple en los 80 casos con datos.
  Fórmula: `cartera_ejecucion_total = cartera_ejecucion + cartera_reprogramada_reestructurada_ejecucion`
- Pasivo = Obligaciones con el público + Obligaciones con instituciones fiscales + Obligaciones con empresas con participación estatal + Oblig. con bancos y ent. de finan. + Otras cuentas por pagar + Previsiones + Títulos valores en circulación + Obligaciones subordinadas. No se cumple en 4 de 80 casos: 2008 (BIS): publicado 895.942, calculado 868.620; 2008 (BME): publicado 1.462.295, calculado 1.452.065; 2008 (BNB): publicado 1.175.755, calculado 1.155.184; 2008 (BUN): publicado 436.918, calculado 433.535.
  Fórmula: `pasivo = obligaciones_publico + obligaciones_instituciones_fiscales + obligaciones_empresas_estatales + oblig_bancos_ent_finan + otras_cuentas_pagar + previsiones + titulos_valores_circulacion + obligaciones_subordinadas`
- Obligaciones con el público = Obligaciones con el público a la vista + Obligaciones con el público por cuentas de ahorro + Obligaciones con el público a plazo + Obligaciones con el público restringidas + Obligaciones con el Público a plazo con anotación en cuenta + Cargos devengados por pagas obligaciones con el Público. Se cumple en los 79 casos con datos.
  Fórmula: `obligaciones_publico = obligaciones_publico_vista + obligaciones_publico_ahorro + obligaciones_publico_plazo + obligaciones_publico_restringidas + obligaciones_publico_plazo_anotacion_cuenta + cargos_devengados_pagas_obligaciones_publico`
- Patrimonio = Capital social + Aportes no capitalizados + Ajustes al patrimonio + Reservas + Resultados acumulados. Se cumple en los 80 casos con datos.
  Fórmula: `patrimonio = capital_social + aportes_no_capitalizados + ajustes_patrimonio + reservas + resultados_acumulados`
- Resultados acumulados = Utilidades (pérdidas) acumuladas + Utilidades (pérdidas) de la gestión. Se cumple en los 78 casos con datos.
  Fórmula: `resultados_acumulados = utilidades_acumuladas + utilidades_gestion`
- Pasivo y patrimonio = Pasivo + Patrimonio. Se cumple en los 80 casos con datos.
  Fórmula: `pasivo_patrimonio = pasivo + patrimonio`
- Activo = Pasivo y patrimonio. Se cumple en los 80 casos con datos.
  Fórmula: `activo = pasivo_patrimonio`

### Cuentas contingentes y de orden (desde 2008)

Archivo [`fuera_de_balance_2008.parquet`](fuera_de_balance_2008.parquet), con 558 valores de 2008 a 2013. Cada valor se identifica por `anio`, `variable`, `banco`.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año. |
| `variable` | string | Partida del cuadro. Su nombre y tipo están en la lista de partidas (`x-variables`). |
| `banco` | string | Desglose por `banco`, que en la hoja va en las columnas. Sus valores se listan debajo. |
| `valor` | number | Valor publicado en la unidad del paquete. |
| `preliminar` | boolean | La fuente marca el año como preliminar. |

Valores de `banco`: `BCR`, `BCT`, `BDB`, `BEC`, `BFO`, `BGA`, `BIE`, `BIS`, `BLA`, `BME`, `BNA`, `BNB`, `BSO`, `BUN`, `TOTAL`.

#### Partidas

| Nombre | Variable | Tipo | Notas |
| --- | --- | --- | --- |
| Cuentas contingentes | `cuentas_contingentes` | total o saldo |  |
| Cartas de crédito | `cartas_credito` | partida |  |
| Garantías otorgadas | `garantias_otorgadas` | partida |  |
| Documentos descontados | `documentos_descontados` | partida |  |
| Líneas de crédito comprometidas | `lineas_credito_comprometidas` | partida |  |
| Otras contingencias | `otras_contingencias` | partida |  |
| Cuentas de orden | `cuentas_orden` | partida |  |

#### Relaciones entre partidas

Cada relación se comprobó con los valores publicados.

- Cuentas contingentes = Cartas de crédito + Garantías otorgadas + Documentos descontados + Líneas de crédito comprometidas + Otras contingencias. Se cumple en los 78 casos con datos.
  Fórmula: `cuentas_contingentes = cartas_credito + garantias_otorgadas + documentos_descontados + lineas_credito_comprometidas + otras_contingencias`

### Estado de resultados (desde 2008)

Archivo [`estado_resultados_2008.parquet`](estado_resultados_2008.parquet), con 1680 valores de 2008 a 2013. Cada valor se identifica por `anio`, `variable`, `banco`.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año. |
| `variable` | string | Partida del cuadro. Su nombre y tipo están en la lista de partidas (`x-variables`). |
| `banco` | string | Desglose por `banco`, que en la hoja va en las columnas. Sus valores se listan debajo. |
| `valor` | number | Valor publicado en la unidad del paquete. |
| `preliminar` | boolean | La fuente marca el año como preliminar. |

Valores de `banco`: `BCR`, `BCT`, `BDB`, `BEC`, `BFO`, `BGA`, `BIE`, `BIS`, `BLA`, `BME`, `BNA`, `BNB`, `BSO`, `BUN`, `TOTAL`.

#### Partidas

| Nombre | Variable | Tipo | Notas |
| --- | --- | --- | --- |
| Ingresos financieros | `ingresos_financieros` | partida |  |
| Gastos financieros (negativo) | `gastos_financieros` | partida |  |
| Resultado financiero bruto | `resultado_financiero_bruto` | total o saldo |  |
| Abonos por diferencia de cambio y mantenimiento de valor | `abonos_diferencia_cambio` | partida |  |
| Cargos por diferencia de cambio y mantenimiento de valor | `cargos_diferencia_cambio` | partida |  |
| Abonos por ajustes por inflación | `abonos_ajustes_inflacion` | partida |  |
| Cargos por ajustes por inflación | `cargos_ajustes_inflacion` | partida |  |
| Resultado financiero antes de incobrables | `resultado_financiero_antes_incobrables` | total o saldo |  |
| Recuperaciones de activos financieros | `recuperaciones_activos_financieros` | partida |  |
| Cargos por incobrabilidad | `cargos_incobrabilidad` | partida |  |
| Resultado financiero después de incobrables | `resultado_financiero_despues_incobrables` | total o saldo |  |
| Otros ingresos operativos | `otros_ingresos_operativos` | partida |  |
| Otros gastos operativos (negativo) | `otros_gastos_operativos` | partida |  |
| Resultado de operación bruto | `resultado_operacion_bruto` | total o saldo |  |
| Gastos de administración (negativo) | `gastos_administracion` | partida |  |
| Resultado de operación neto antes del IUE | `resultado_operacion_neto_antes_iue` | total o saldo |  |
| Impuesto sobre las utilidades (negativo) | `impuesto_utilidades` | partida |  |
| Resultado de operación neto después del IUE | `resultado_operacion_neto_despues_iue` | total o saldo |  |
| Ingresos (gastos) extraordinarios | `extraordinarios` | partida |  |
| Resultado de la gestión | `resultado_gestion` | total o saldo |  |
| Ingresos (gastos) de gestiones anteriores | `gestiones_anteriores` | partida |  |
| Ajuste contable por efecto de la inflación | `ajuste_inflacion` | partida |  |
| Resultado neto del ejercicio | `resultado_neto_ejercicio` | total o saldo |  |

#### Relaciones entre partidas

Cada relación se comprobó con los valores publicados.

- Resultado financiero bruto = Ingresos financieros + Gastos financieros (negativo). Se cumple en los 80 casos con datos.
  Fórmula: `resultado_financiero_bruto = ingresos_financieros + gastos_financieros`
- Resultado financiero antes de incobrables = Resultado financiero bruto + Abonos por ajustes por inflación + Cargos por ajustes por inflación. Vale solo en 2008. Se cumple en los 13 casos con datos.
  Fórmula: `resultado_financiero_antes_incobrables = resultado_financiero_bruto + abonos_ajustes_inflacion + cargos_ajustes_inflacion`
- Resultado financiero antes de incobrables = Resultado financiero bruto + Abonos por diferencia de cambio y mantenimiento de valor + Cargos por diferencia de cambio y mantenimiento de valor. Vale desde 2009. Se cumple en los 67 casos con datos.
  Fórmula: `resultado_financiero_antes_incobrables = resultado_financiero_bruto + abonos_diferencia_cambio + cargos_diferencia_cambio`
- Resultado financiero después de incobrables = Resultado financiero antes de incobrables + Recuperaciones de activos financieros + Cargos por incobrabilidad. Se cumple en los 80 casos con datos.
  Fórmula: `resultado_financiero_despues_incobrables = resultado_financiero_antes_incobrables + recuperaciones_activos_financieros + cargos_incobrabilidad`
- Resultado de operación bruto = Resultado financiero después de incobrables + Otros ingresos operativos + Otros gastos operativos (negativo). Se cumple en los 80 casos con datos.
  Fórmula: `resultado_operacion_bruto = resultado_financiero_despues_incobrables + otros_ingresos_operativos + otros_gastos_operativos`
- Resultado de operación neto antes del IUE = Resultado de operación bruto + Gastos de administración (negativo). Se cumple en los 80 casos con datos.
  Fórmula: `resultado_operacion_neto_antes_iue = resultado_operacion_bruto + gastos_administracion`
- Resultado de operación neto después del IUE = Resultado de operación neto antes del IUE + Impuesto sobre las utilidades (negativo). Se cumple en los 80 casos con datos.
  Fórmula: `resultado_operacion_neto_despues_iue = resultado_operacion_neto_antes_iue + impuesto_utilidades`
- Resultado de la gestión = Resultado de operación neto después del IUE + Ingresos (gastos) extraordinarios. Se cumple en los 80 casos con datos.
  Fórmula: `resultado_gestion = resultado_operacion_neto_despues_iue + extraordinarios`
- Resultado neto del ejercicio = Resultado de la gestión + Ingresos (gastos) de gestiones anteriores + Ajuste contable por efecto de la inflación. Se cumple en los 80 casos con datos.
  Fórmula: `resultado_neto_ejercicio = resultado_gestion + gestiones_anteriores + ajuste_inflacion`

## De dónde viene

Es el cuadro `c01060202` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01060202.htm). La fuente lo actualizó el 2025-03-05 y se descargó el 2026-11-29.

El cuadro cita:

- Fuente: Superintendencia de Bancos y Entidades Financieras (SBEF).
- Fuente: Autoridad de Supervisión del Sistema Financiero (ASFI) ex Superintendencia de Bancos y Entidades Financieras (SBEF).
- Fuente: Autoridad de Supervisión del Sistema Financiero (ASFI).

Las partidas, relaciones y notas están declaradas en `codigo/modelos/c01060202.yaml` y se leen con `codigo/extraccion/modelo.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
