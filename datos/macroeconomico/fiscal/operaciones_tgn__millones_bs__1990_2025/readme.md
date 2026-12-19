# Operaciones del tesoro general de la nación

## Qué es

Datos de 1990 a 2025, en millones de bolivianos. Cuadro contable en una tabla, con partidas y relaciones comprobadas con los valores publicados.

|  |  |
| --- | --- |
| Periodo | 1990–2025, anual |
| Unidad | En millones de bolivianos |
| Territorio más detallado | nacional |
| Tema | macroeconómico / fiscal / operaciones consolidadas s.p.n.f. y gobierno |

### Tablas

- **Operaciones del TGN** ([`operaciones.parquet`](operaciones.parquet), 1990–2025). Ingresos, egresos y resultado fiscal del Tesoro General de la Nación. Todos los valores se publican en positivo salvo los resultados; los egresos se restan en los resultados.

## Cómo usarlo

- Cuadro contable: sus partidas no forman un árbol de sumas. Hay saldos con signo, resultados en cadena y detalles parciales; use las relaciones declaradas en cada tabla.
- Cada tabla tiene su propio archivo parquet. No combine tablas distintas: usan metodologías o estructuras diferentes.
- Cada fila es un valor identificado por `anio`, `variable` y las demás columnas de `primaryKey`. Fije o agrupe todas esas columnas en cada consulta.
- Para sumar o descomponer, use las relaciones de la tabla (expresiones SQL válidas sobre la tabla pivotada por `variable`, como muestran las consultas de ejemplo).
- Tipo de cada variable: «partida» no se descompone en el cuadro; «total o saldo» se obtiene de otras partidas (el paquete guarda el valor publicado); «detalle parcial» cubre solo parte de su total; «indicador» es un cociente o porcentaje y no se suma.

### Advertencias

- En «Operaciones del TGN», la relación Recaudación de impuestos = Impuestos nacionales + Renta aduanera no se cumple en 2024 y 2025. Es una diferencia de la fuente; el paquete conserva los valores publicados.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Ingresos y donaciones» en la tabla «Operaciones del TGN»:

```sql
select anio, valor, preliminar
from 'datos/macroeconomico/fiscal/operaciones_tgn__millones_bs__1990_2025/operaciones.parquet'
where variable = 'ingresos_donaciones'
order by all;
```

Comprobar la relación Ingresos y donaciones = Ingresos corrientes + Ingresos de capital:

```sql
with t as (
  pivot (select anio, variable, valor
         from 'datos/macroeconomico/fiscal/operaciones_tgn__millones_bs__1990_2025/operaciones.parquet')
  on variable using first(valor)
)
select anio, ingresos_donaciones as publicado, ingresos_corrientes + ingresos_capital as calculado
from t
order by anio;
```

## Contenido de las tablas

### Operaciones del TGN

Archivo [`operaciones.parquet`](operaciones.parquet), con 1667 valores de 1990 a 2025. Los años 2020, 2021, 2022, 2023, 2024 y 2025 son preliminares. Cada valor se identifica por `anio`, `variable`.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año. |
| `variable` | string | Partida del cuadro. Su nombre y tipo están en la lista de partidas (`x-variables`). |
| `valor` | number | Valor publicado en la unidad del paquete. |
| `preliminar` | boolean | La fuente marca el año como preliminar. |

#### Partidas

| Nombre | Variable | Tipo | Notas |
| --- | --- | --- | --- |
| Ingresos y donaciones | `ingresos_donaciones` | total o saldo |  |
| Ingresos corrientes | `ingresos_corrientes` | total o saldo |  |
| Recaudación de impuestos | `recaudacion_impuestos` | total o saldo |  |
| Impuestos nacionales | `impuestos_nacionales` | total o saldo |  |
| Renta interna | `renta_interna` | partida | A partir de 2013 incluye regalías no hidrocarbíferas. |
| Impuestos sobre hidrocarburos | `impuestos_hidrocarburos` | partida |  |
| Renta aduanera | `renta_aduanera` | partida |  |
| Ingresos no tributarios | `ingresos_no_tributarios` | partida |  |
| Ingresos de operación | `ingresos_operacion` | total o saldo |  |
| Ventas en el mercado interno | `ventas_mercado_interno` | partida |  |
| Ventas en el mercado externo | `ventas_mercado_externo` | partida |  |
| Transferencias corrientes recibidas | `ingresos_tc` | total o saldo |  |
| Transferencias corrientes recibidas del sector privado | `ingresos_tc_sector_privado` | partida |  |
| Transferencias corrientes recibidas del TGN | `ingresos_tc_tgn` | partida |  |
| Transferencias corrientes recibidas del resto del gobierno central | `ingresos_tc_resto_gobierno_central` | partida |  |
| Transferencias corrientes recibidas del resto del gobierno general | `ingresos_tc_resto_gobierno_general` | partida |  |
| Transferencias corrientes recibidas de empresas públicas | `ingresos_tc_empresas_publicas` | partida |  |
| Transferencias de capital recibidas | `ingresos_tk` | total o saldo |  |
| Transferencias de capital recibidas del resto del gobierno central | `ingresos_tk_resto_gobierno_central` | partida |  |
| Transferencias de capital recibidas del resto del gobierno general | `ingresos_tk_resto_gobierno_general` | partida |  |
| Transferencias de capital recibidas de empresas públicas | `ingresos_tk_empresas_publicas` | partida |  |
| Ingresos de capital | `ingresos_capital` | total o saldo |  |
| Donaciones del exterior | `donaciones_exterior` | partida |  |
| Otros ingresos de capital | `otros_ingresos_capital` | partida |  |
| Egresos totales | `egresos_totales` | total o saldo |  |
| Egresos corrientes | `egresos_corrientes` | total o saldo |  |
| Sueldos y salarios | `sueldos_salarios` | partida |  |
| Bienes y servicios | `bienes_servicios` | partida |  |
| Intereses | `intereses` | partida |  |
| Pago de impuestos y regalías hidrocarburíferas | `pago_impuestos_regalias` | partida |  |
| Otros egresos corrientes | `otros_egresos_corrientes` | partida |  |
| Transferencias corrientes otorgadas | `egresos_tc` | total o saldo |  |
| Transferencias corrientes al sector privado | `egresos_tc_sector_privado` | partida |  |
| Transferencias corrientes al TGN | `egresos_tc_tgn` | partida |  |
| Transferencias corrientes al resto del gobierno central | `egresos_tc_resto_gobierno_central` | partida |  |
| Coparticipación transferida al resto del gobierno central | `egresos_tc_resto_gobierno_central_coparticipacion` | detalle parcial de «Transferencias corrientes al resto del gobierno central» |  |
| Transferencias corrientes al resto del gobierno general | `egresos_tc_resto_gobierno_general` | partida |  |
| Coparticipación transferida al resto del gobierno general | `egresos_tc_resto_gobierno_general_coparticipacion` | detalle parcial de «Transferencias corrientes al resto del gobierno general» |  |
| Transferencias corrientes a empresas públicas | `egresos_tc_empresas_publicas` | partida |  |
| Egresos de capital | `egresos_capital` | total o saldo |  |
| Formación bruta de capital | `formacion_bruta_capital` | partida |  |
| Otros egresos de capital | `otros_egresos_capital` | partida |  |
| Transferencias de capital otorgadas | `egresos_tk` | total o saldo |  |
| Transferencias de capital al TGN | `egresos_tk_tgn` | partida |  |
| Transferencias de capital al resto del gobierno central | `egresos_tk_resto_gobierno_central` | partida |  |
| Transferencias de capital al resto del gobierno general | `egresos_tk_resto_gobierno_general` | partida |  |
| Transferencias de capital a empresas públicas | `egresos_tk_empresas_publicas` | partida |  |
| Concesión de préstamos al sector privado | `concesion_prestamos` | partida |  |
| Superávit (déficit) corriente | `sup_def_corriente` | total o saldo |  |
| Superávit (déficit) global | `sup_def_global` | total o saldo |  |

#### Relaciones entre partidas

Cada relación se comprobó con los valores publicados.

- Ingresos y donaciones = Ingresos corrientes + Ingresos de capital. Se cumple en los 36 casos con datos.
  Fórmula: `ingresos_donaciones = ingresos_corrientes + ingresos_capital`
- Ingresos corrientes = Recaudación de impuestos + Ingresos no tributarios + Ingresos de operación + Transferencias corrientes recibidas + Transferencias de capital recibidas. Se cumple en los 36 casos con datos.
  Fórmula: `ingresos_corrientes = recaudacion_impuestos + ingresos_no_tributarios + ingresos_operacion + ingresos_tc + ingresos_tk`
- Recaudación de impuestos = Impuestos nacionales + Renta aduanera. No se cumple en 2 de 35 casos: 2024: publicado 59.357,4, calculado 59.322,2; 2025: publicado 58.803,5, calculado 58.794,3.
  Fórmula: `recaudacion_impuestos = impuestos_nacionales + renta_aduanera`
- Impuestos nacionales = Renta interna + Impuestos sobre hidrocarburos. Se cumple en los 36 casos con datos.
  Fórmula: `impuestos_nacionales = renta_interna + impuestos_hidrocarburos`
- Ingresos de operación = Ventas en el mercado interno + Ventas en el mercado externo. Se cumple en los 36 casos con datos.
  Fórmula: `ingresos_operacion = ventas_mercado_interno + ventas_mercado_externo`
- Transferencias corrientes recibidas = Transferencias corrientes recibidas del sector privado + Transferencias corrientes recibidas del TGN + Transferencias corrientes recibidas del resto del gobierno central + Transferencias corrientes recibidas del resto del gobierno general + Transferencias corrientes recibidas de empresas públicas. Se cumple en los 35 casos con datos.
  Fórmula: `ingresos_tc = ingresos_tc_sector_privado + ingresos_tc_tgn + ingresos_tc_resto_gobierno_central + ingresos_tc_resto_gobierno_general + ingresos_tc_empresas_publicas`
- Transferencias de capital recibidas = Transferencias de capital recibidas del resto del gobierno central + Transferencias de capital recibidas del resto del gobierno general + Transferencias de capital recibidas de empresas públicas. Se cumple en los 36 casos con datos.
  Fórmula: `ingresos_tk = ingresos_tk_resto_gobierno_central + ingresos_tk_resto_gobierno_general + ingresos_tk_empresas_publicas`
- Ingresos de capital = Donaciones del exterior + Otros ingresos de capital. Se cumple en los 36 casos con datos.
  Fórmula: `ingresos_capital = donaciones_exterior + otros_ingresos_capital`
- Egresos totales = Egresos corrientes + Egresos de capital + Concesión de préstamos al sector privado. Se cumple en los 36 casos con datos.
  Fórmula: `egresos_totales = egresos_corrientes + egresos_capital + concesion_prestamos`
- Egresos corrientes = Sueldos y salarios + Bienes y servicios + Intereses + Pago de impuestos y regalías hidrocarburíferas + Otros egresos corrientes + Transferencias corrientes otorgadas. Se cumple en los 36 casos con datos.
  Fórmula: `egresos_corrientes = sueldos_salarios + bienes_servicios + intereses + pago_impuestos_regalias + otros_egresos_corrientes + egresos_tc`
- Transferencias corrientes otorgadas = Transferencias corrientes al sector privado + Transferencias corrientes al TGN + Transferencias corrientes al resto del gobierno central + Transferencias corrientes al resto del gobierno general + Transferencias corrientes a empresas públicas. Se cumple en los 19 casos con datos.
  Fórmula: `egresos_tc = egresos_tc_sector_privado + egresos_tc_tgn + egresos_tc_resto_gobierno_central + egresos_tc_resto_gobierno_general + egresos_tc_empresas_publicas`
- Egresos de capital = Formación bruta de capital + Otros egresos de capital + Transferencias de capital otorgadas. Se cumple en los 36 casos con datos.
  Fórmula: `egresos_capital = formacion_bruta_capital + otros_egresos_capital + egresos_tk`
- Transferencias de capital otorgadas = Transferencias de capital al TGN + Transferencias de capital al resto del gobierno central + Transferencias de capital al resto del gobierno general + Transferencias de capital a empresas públicas. Se cumple en los 34 casos con datos.
  Fórmula: `egresos_tk = egresos_tk_tgn + egresos_tk_resto_gobierno_central + egresos_tk_resto_gobierno_general + egresos_tk_empresas_publicas`
- Superávit (déficit) corriente = Ingresos corrientes − Egresos corrientes. Se cumple en los 36 casos con datos.
  Fórmula: `sup_def_corriente = ingresos_corrientes - egresos_corrientes`
- Superávit (déficit) global = Ingresos y donaciones − Egresos totales. Se cumple en los 36 casos con datos.
  Fórmula: `sup_def_global = ingresos_donaciones - egresos_totales`

#### Detalles parciales

Estos detalles no cubren todo su total: la diferencia es lo que la fuente no detalla.

- «Coparticipación transferida al resto del gobierno central» es parte de «Transferencias corrientes al resto del gobierno central».
- «Coparticipación transferida al resto del gobierno general» es parte de «Transferencias corrientes al resto del gobierno general».

#### Ceros que no son datos

En estos años la fuente publica 0 en partidas que no desglosa. El paquete no guarda esos ceros.

- Desde 2009: «Transferencias corrientes al sector privado», «Transferencias corrientes al TGN», «Transferencias corrientes al resto del gobierno central», «Coparticipación transferida al resto del gobierno central», «Transferencias corrientes al resto del gobierno general», «Coparticipación transferida al resto del gobierno general», «Transferencias corrientes a empresas públicas». Desde 2009 la fuente publica el total de transferencias corrientes otorgadas sin su destino.
- 2009–2010: «Transferencias de capital al TGN», «Transferencias de capital al resto del gobierno central», «Transferencias de capital al resto del gobierno general», «Transferencias de capital a empresas públicas». En 2009 y 2010 la fuente publica el total de transferencias de capital otorgadas sin su destino.
- 2010: «Transferencias corrientes recibidas del sector privado», «Transferencias corrientes recibidas del TGN», «Transferencias corrientes recibidas del resto del gobierno central», «Transferencias corrientes recibidas del resto del gobierno general», «Transferencias corrientes recibidas de empresas públicas». En 2010 la fuente publica el total de transferencias corrientes recibidas sin su origen.
- 2009: «Renta aduanera». La fuente publica 0 en 2009, pero la recaudación total supera a los impuestos nacionales en 2.446,5, un monto del orden de la renta aduanera de años vecinos: es un dato faltante.

## De dónde viene

Es el cuadro `c01030103` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01030103.htm). La fuente lo actualizó el 2026-10-23 y se descargó el 2026-11-29.

El cuadro cita:

- Fuente: Ministerio de Economía y Finanzas Públicas (MEFP).

Las partidas, relaciones y notas están declaradas en `codigo/modelos/c01030103.yaml` y se leen con `codigo/extraccion/modelo.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
