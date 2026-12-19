# Operaciones consolidadas del sector público no financiero

## Qué es

Datos de 1990 a 2025, en millones de bolivianos. Cuadro contable en una tabla, con partidas y relaciones comprobadas con los valores publicados.

|  |  |
| --- | --- |
| Periodo | 1990–2025, anual |
| Unidad | En millones de bolivianos |
| Territorio más detallado | nacional |
| Tema | macroeconómico / fiscal / operaciones consolidadas s.p.n.f. y gobierno |

### Tablas

- **Operaciones consolidadas del sector público no financiero** ([`operaciones.parquet`](operaciones.parquet), 1990–2025). Ingresos, egresos, resultados y financiamiento del SPNF. Ingresos y egresos se publican en positivo; los resultados restan los egresos de los ingresos.

## Cómo usarlo

- Cuadro contable: sus partidas no forman un árbol de sumas. Hay saldos con signo, resultados en cadena y detalles parciales; use las relaciones declaradas en cada tabla.
- Cada tabla tiene su propio archivo parquet. No combine tablas distintas: usan metodologías o estructuras diferentes.
- Cada fila es un valor identificado por `anio`, `variable` y las demás columnas de `primaryKey`. Fije o agrupe todas esas columnas en cada consulta.
- Para sumar o descomponer, use las relaciones de la tabla (expresiones SQL válidas sobre la tabla pivotada por `variable`, como muestran las consultas de ejemplo).
- Tipo de cada variable: «partida» no se descompone en el cuadro; «total o saldo» se obtiene de otras partidas (el paquete guarda el valor publicado); «detalle parcial» cubre solo parte de su total; «indicador» es un cociente o porcentaje y no se suma.

### Advertencias

- En «Operaciones consolidadas del sector público no financiero», la relación Superávit (déficit) corriente = Ingresos corrientes − Egresos corrientes no se cumple en 2025. Es una diferencia de la fuente; el paquete conserva los valores publicados.
- En «Operaciones consolidadas del sector público no financiero», la relación Financiamiento = Crédito externo neto + Crédito interno neto no se cumple en 2020 y 2021. Es una diferencia de la fuente; el paquete conserva los valores publicados.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Ingresos totales» en la tabla «Operaciones consolidadas del sector público no financiero»:

```sql
select anio, valor, preliminar
from 'datos/macroeconomico/fiscal/operaciones_consolidadas_spnf/operaciones.parquet'
where variable = 'ingresos_totales'
order by all;
```

Comprobar la relación Ingresos totales = Ingresos corrientes + Ingresos de capital:

```sql
with t as (
  pivot (select anio, variable, valor
         from 'datos/macroeconomico/fiscal/operaciones_consolidadas_spnf/operaciones.parquet')
  on variable using first(valor)
)
select anio, ingresos_totales as publicado, ingresos_corrientes + ingresos_capital as calculado
from t
order by anio;
```

## Contenido de las tablas

### Operaciones consolidadas del sector público no financiero

Archivo [`operaciones.parquet`](operaciones.parquet), con 900 valores de 1990 a 2025. Los años 2020, 2021, 2022, 2023, 2024 y 2025 son preliminares. Cada valor se identifica por `anio`, `variable`.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año. |
| `variable` | string | Partida del cuadro. Su nombre y tipo están en la lista de partidas (`x-variables`). |
| `valor` | number | Valor publicado en la unidad del paquete. |
| `preliminar` | boolean | La fuente marca el año como preliminar. |

Notas de la fuente:

- Desde junio de 2005 se recauda el Impuesto Directo a los Hidrocarburos (IDH) según la Nueva Ley de Hidrocarburos.
- Desde mayo de 2006, Yacimientos Petrolíferos Fiscales Bolivianos (YPFB) realiza operaciones de mayorista.
- Desde 2005 no se registran venta mercado externo y contratistas por tratarse de operaciones de empresas capitalizadas. En 2007 se incluye la facturación de la venta de gas y petróleo de YPFB.
- En mayo de 2007, por D.S. Nº 29117, se determinó que la Corporación Minera de Bolivia (COMIBOL) explote la reserva fiscal, que actualmente incluye las operaciones mineras en Huanuni.
- Mediante D.S. Nº 29026, en febrero 2007 se nacionalizó la Empresa Metalúrgica Vinto, asumiendo nuevamente operaciones como entidad estatal desde su transferencia al sector privado en 2004.
- En 1997 se incluye Bs.397 MM. por concepto de "Aportes Privados".
- La reforma del sistema de pensiones en 1997 (Ley Nº 1732, 29/11/1996) establece el Seguro Social Obligatorio (SSO), sistema de capitalización individual y de administración privada. Las pensiones calificadas como los aportes al anterior sistema son reconocidas por el Estado (TGN).
- Desde 2003, el gasto de Universidades se registra por partidas.
- Líneas de Desarrollo: en 2004 se realizó la devolución por parte del Banco Central de Bolivia (BCB) de la línea de crédito IDA 1925-BO del Banco Mundial (BM) al Tesoro General de la Nación (TGN).
- Desde 1998 se registra el Alivio HIPC bajo la modalidad Donación, Reprogramación y Stock. Y en el 2006 bajo la nueva modalidad Donación y Stock.
- Se calcula como la diferencia entre los ingresos y egresos totales sin tomar en cuenta los intereses de deuda interna y externa.

#### Partidas

| Nombre | Variable | Tipo | Notas |
| --- | --- | --- | --- |
| Ingresos totales | `ingresos_totales` | total o saldo |  |
| Ingresos corrientes | `ingresos_corrientes` | total o saldo |  |
| Ingresos tributarios | `ingresos_tributarios` | partida |  |
| Impuestos sobre hidrocarburos | `impuestos_hidrocarburos` | partida |  |
| Venta de hidrocarburos | `venta_hidrocarburos` | partida |  |
| Venta de otras empresas públicas | `venta_otras_empresas` | partida |  |
| Transferencias corrientes recibidas | `ingresos_tc` | partida |  |
| Otros ingresos corrientes | `otros_ingresos_corrientes` | partida |  |
| Ingresos de capital | `ingresos_capital` | partida |  |
| Egresos totales | `egresos_totales` | total o saldo |  |
| Egresos corrientes | `egresos_corrientes` | total o saldo |  |
| Servicios personales | `servicios_personales` | partida |  |
| Bienes y servicios | `bienes_servicios` | partida |  |
| Intereses de la deuda externa | `intereses_deuda_externa` | partida |  |
| Intereses de la deuda interna | `intereses_deuda_interna` | partida |  |
| Transferencias corrientes otorgadas | `egresos_tc` | partida |  |
| Otros egresos corrientes | `otros_egresos_corrientes` | partida |  |
| Gastos no identificados | `gastos_no_identificados` | partida |  |
| Egresos de capital | `egresos_capital` | partida |  |
| Superávit (déficit) corriente | `sup_def_corriente` | total o saldo |  |
| Superávit (déficit) global | `sup_def_global` | total o saldo |  |
| Financiamiento | `financiamiento` | total o saldo |  |
| Crédito externo neto | `credito_externo_neto` | partida |  |
| Crédito interno neto | `credito_interno_neto` | partida |  |
| Superávit (déficit) primario | `sup_def_primario` | total o saldo |  |

#### Relaciones entre partidas

Cada relación se comprobó con los valores publicados.

- Ingresos totales = Ingresos corrientes + Ingresos de capital. Se cumple en los 36 casos con datos.
  Fórmula: `ingresos_totales = ingresos_corrientes + ingresos_capital`
- Ingresos corrientes = Ingresos tributarios + Impuestos sobre hidrocarburos + Venta de hidrocarburos + Venta de otras empresas públicas + Transferencias corrientes recibidas + Otros ingresos corrientes. Se cumple en los 36 casos con datos.
  Fórmula: `ingresos_corrientes = ingresos_tributarios + impuestos_hidrocarburos + venta_hidrocarburos + venta_otras_empresas + ingresos_tc + otros_ingresos_corrientes`
- Egresos totales = Egresos corrientes + Egresos de capital. Se cumple en los 36 casos con datos.
  Fórmula: `egresos_totales = egresos_corrientes + egresos_capital`
- Egresos corrientes = Servicios personales + Bienes y servicios + Intereses de la deuda externa + Intereses de la deuda interna + Transferencias corrientes otorgadas + Otros egresos corrientes + Gastos no identificados. Se cumple en los 36 casos con datos.
  Fórmula: `egresos_corrientes = servicios_personales + bienes_servicios + intereses_deuda_externa + intereses_deuda_interna + egresos_tc + otros_egresos_corrientes + gastos_no_identificados`
- Superávit (déficit) corriente = Ingresos corrientes − Egresos corrientes. No se cumple en 1 de 36 casos: 2025: publicado -29.036,2, calculado -29.036.
  Fórmula: `sup_def_corriente = ingresos_corrientes - egresos_corrientes`
- Superávit (déficit) global = Ingresos totales − Egresos totales. Se cumple en los 36 casos con datos.
  Fórmula: `sup_def_global = ingresos_totales - egresos_totales`
- Financiamiento = − Superávit (déficit) global. Se cumple en los 36 casos con datos.
  Fórmula: `financiamiento = - sup_def_global`
- Financiamiento = Crédito externo neto + Crédito interno neto. No se cumple en 2 de 36 casos: 2020: publicado 32.075,9, calculado 29.849,7; 2021: publicado 25.945,7, calculado 28.339,1.
  Fórmula: `financiamiento = credito_externo_neto + credito_interno_neto`
- Superávit (déficit) primario = Superávit (déficit) global + Intereses de la deuda externa + Intereses de la deuda interna. Se cumple en los 36 casos con datos.
  Fórmula: `sup_def_primario = sup_def_global + intereses_deuda_externa + intereses_deuda_interna`

## De dónde viene

Es el cuadro `c01030101` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01030101.htm). La fuente lo actualizó el 2026-10-23 y se descargó el 2026-11-29.

El cuadro cita:

- Fuente: Ministerio de Economía y Finanzas Públicas (MEFP).

Las partidas, relaciones y notas están declaradas en `codigo/modelos/c01030101.yaml` y se leen con `codigo/extraccion/modelo.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
