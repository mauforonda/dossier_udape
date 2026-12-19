# Operaciones consolidadas de empresas públicas

## Qué es

Datos de 1990 a 2025, en millones de bolivianos. Cuadro contable en una tabla, con partidas y relaciones comprobadas con los valores publicados.

|  |  |
| --- | --- |
| Periodo | 1990–2025, anual |
| Unidad | En millones de bolivianos |
| Territorio más detallado | nacional |
| Tema | macroeconómico / fiscal / operaciones consolidadas de empresas |

### Tablas

- **Operaciones consolidadas de empresas públicas** ([`operaciones.parquet`](operaciones.parquet), 1990–2025). Ingresos, egresos y resultado fiscal. Ingresos y egresos se publican en positivo; los resultados restan los egresos de los ingresos.

## Cómo usarlo

- Cuadro contable: sus partidas no forman un árbol de sumas. Hay saldos con signo, resultados en cadena y detalles parciales; use las relaciones declaradas en cada tabla.
- Cada tabla tiene su propio archivo parquet. No combine tablas distintas: usan metodologías o estructuras diferentes.
- Cada fila es un valor identificado por `anio`, `variable` y las demás columnas de `primaryKey`. Fije o agrupe todas esas columnas en cada consulta.
- Para sumar o descomponer, use las relaciones de la tabla (expresiones SQL válidas sobre la tabla pivotada por `variable`, como muestran las consultas de ejemplo).
- Tipo de cada variable: «partida» no se descompone en el cuadro; «total o saldo» se obtiene de otras partidas (el paquete guarda el valor publicado); «detalle parcial» cubre solo parte de su total; «indicador» es un cociente o porcentaje y no se suma.

### Advertencias

- En «Operaciones consolidadas de empresas públicas», la relación Ingresos y Donaciones = Ingresos Corrientes + Transferencias de capital recibidas + Ingresos de Capital + Donaciones del Exterior no se cumple en 2024 y de 1993 a 1996. Es una diferencia de la fuente; el paquete conserva los valores publicados.
- En «Operaciones consolidadas de empresas públicas», la relación Egresos Totales = Egresos corrientes + Egresos de Capital no se cumple de 1993 a 1996. Es una diferencia de la fuente; el paquete conserva los valores publicados.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Ingresos y Donaciones» en la tabla «Operaciones consolidadas de empresas públicas»:

```sql
select anio, valor, preliminar
from 'datos/macroeconomico/fiscal/operaciones_consolidadas_empresas_publicas/operaciones.parquet'
where variable = 'ingresos_donaciones'
order by all;
```

Comprobar la relación Ingresos y Donaciones = Ingresos Corrientes + Transferencias de capital recibidas + Ingresos de Capital + Donaciones del Exterior:

```sql
with t as (
  pivot (select anio, variable, valor
         from 'datos/macroeconomico/fiscal/operaciones_consolidadas_empresas_publicas/operaciones.parquet')
  on variable using first(valor)
)
select anio, ingresos_donaciones as publicado, ingresos_corrientes + ingresos_tk + ingresos_capital + donaciones_exterior as calculado
from t
order by anio;
```

## Contenido de las tablas

### Operaciones consolidadas de empresas públicas

Archivo [`operaciones.parquet`](operaciones.parquet), con 1566 valores de 1990 a 2025. Los años 2020, 2021, 2022, 2023, 2024 y 2025 son preliminares. Cada valor se identifica por `anio`, `variable`.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año. |
| `variable` | string | Partida del cuadro. Su nombre y tipo están en la lista de partidas (`x-variables`). |
| `valor` | number | Valor publicado en la unidad del paquete. |
| `preliminar` | boolean | La fuente marca el año como preliminar. |

#### Partidas

| Nombre | Variable | Tipo | Notas |
| --- | --- | --- | --- |
| Ingresos y Donaciones | `ingresos_donaciones` | total o saldo |  |
| Ingresos Corrientes | `ingresos_corrientes` | total o saldo |  |
| Recaudación de Impuestos | `recaudacion_impuestos` | total o saldo |  |
| Impuestos Nacionales | `impuestos_nacionales` | total o saldo |  |
| Renta Interna | `renta_interna` | partida |  |
| Impuestos sobre Hidrocarburos | `impuestos_hidrocarburos` | partida |  |
| Renta Aduanera | `renta_aduanera` | partida |  |
| Ingresos no-Tributarios | `ingresos_no_tributarios` | partida |  |
| Ingresos de Operación | `ingresos_operacion` | total o saldo |  |
| Ventas Mercado Interno | `ventas_mercado_interno` | partida |  |
| Ventas Mercado Externo | `ventas_mercado_externo` | partida |  |
| Transferencias corrientes recibidas | `ingresos_tc` | total o saldo |  |
| Transferencias corrientes recibidas de el sector privado | `ingresos_tc_sector_privado` | partida |  |
| Transferencias corrientes recibidas de el TGN | `ingresos_tc_tgn` | partida |  |
| Transferencias corrientes recibidas de el resto del gobierno central | `ingresos_tc_resto_gobierno_central` | partida |  |
| Transferencias corrientes recibidas de el resto del gobierno general | `ingresos_tc_resto_gobierno_general` | partida |  |
| Transferencias corrientes recibidas de empresas públicas | `ingresos_tc_empresas_publicas` | partida |  |
| Transferencias de capital recibidas | `ingresos_tk` | total o saldo |  |
| Transferencias de capital recibidas de el TGN | `ingresos_tk_tgn` | partida |  |
| Transferencias de capital recibidas de el resto del gobierno central | `ingresos_tk_resto_gobierno_central` | partida |  |
| Transferencias de capital recibidas de el resto del gobierno general | `ingresos_tk_resto_gobierno_general` | partida |  |
| Transferencias de capital recibidas de empresas públicas | `ingresos_tk_empresas_publicas` | partida |  |
| Ingresos de Capital | `ingresos_capital` | partida |  |
| Donaciones del Exterior | `donaciones_exterior` | partida |  |
| Egresos Totales | `egresos_totales` | total o saldo |  |
| Egresos corrientes | `egresos_corrientes` | total o saldo |  |
| Sueldos y Salarios | `sueldos_salarios` | partida |  |
| Bienes y Servicios | `bienes_servicios` | partida |  |
| Operaciones de mayoreo | `operaciones_mayoreo` | partida |  |
| Intereses | `intereses` | partida |  |
| Pago de Impuestos y Reg. Hidroc. | `pago_impuestos_regalias` | partida |  |
| Otros Egresos Corrientes | `otros_egresos_corrientes` | partida |  |
| Transferencias corrientes otorgadas | `egresos_tc` | total o saldo |  |
| Transferencias corrientes a el sector privado | `egresos_tc_sector_privado` | partida |  |
| Transferencias corrientes a el sector público | `egresos_tc_sector_publico` | partida |  |
| Transferencias corrientes a el resto del gobierno central | `egresos_tc_resto_gobierno_central` | partida |  |
| Coparticipación transferida a el resto del gobierno central | `egresos_tc_resto_gobierno_central_coparticipacion` | detalle parcial de «Transferencias corrientes a el resto del gobierno central» |  |
| Transferencias corrientes a el resto del gobierno general | `egresos_tc_resto_gobierno_general` | partida |  |
| Coparticipación transferida a el resto del gobierno general | `egresos_tc_resto_gobierno_general_coparticipacion` | detalle parcial de «Transferencias corrientes a el resto del gobierno general» |  |
| Transferencias corrientes a empresas públicas | `egresos_tc_empresas_publicas` | partida |  |
| Egresos de Capital | `egresos_capital` | total o saldo |  |
| Formación Bruta de Capital | `formacion_bruta_capital` | partida |  |
| Otros Egresos de Capital | `otros_egresos_capital` | partida |  |
| Transferencias de capital otorgadas | `egresos_tk` | total o saldo |  |
| Transferencias de capital a el TGN | `egresos_tk_tgn` | partida |  |
| Transferencias de capital a el resto del gobierno central | `egresos_tk_resto_gobierno_central` | partida |  |
| Transferencias de capital a el resto del gobierno general | `egresos_tk_resto_gobierno_general` | partida |  |
| Transferencias de capital a empresas públicas | `egresos_tk_empresas_publicas` | partida |  |
| Superávit (déficit) corriente | `sup_def_corriente` | total o saldo |  |
| Superávit (déficit) global | `sup_def_global` | total o saldo |  |

#### Relaciones entre partidas

Cada relación se comprobó con los valores publicados.

- Ingresos y Donaciones = Ingresos Corrientes + Transferencias de capital recibidas + Ingresos de Capital + Donaciones del Exterior. No se cumple en 5 de 36 casos: 1993: publicado 4.703,2, calculado 4.704; 1994: publicado 5.275, calculado 5.275,9; 1995: publicado 5.505,3, calculado 5.506,7; 1996: publicado 5.017,8, calculado 5.018,5; 2024: publicado 65.848,6, calculado 65.903,4.
  Fórmula: `ingresos_donaciones = ingresos_corrientes + ingresos_tk + ingresos_capital + donaciones_exterior`
- Ingresos Corrientes = Recaudación de Impuestos + Ingresos no-Tributarios + Ingresos de Operación + Transferencias corrientes recibidas. Se cumple en los 36 casos con datos.
  Fórmula: `ingresos_corrientes = recaudacion_impuestos + ingresos_no_tributarios + ingresos_operacion + ingresos_tc`
- Recaudación de Impuestos = Impuestos Nacionales + Renta Aduanera. Se cumple en los 36 casos con datos.
  Fórmula: `recaudacion_impuestos = impuestos_nacionales + renta_aduanera`
- Impuestos Nacionales = Renta Interna + Impuestos sobre Hidrocarburos. Se cumple en los 36 casos con datos.
  Fórmula: `impuestos_nacionales = renta_interna + impuestos_hidrocarburos`
- Ingresos de Operación = Ventas Mercado Interno + Ventas Mercado Externo. Se cumple en los 34 casos con datos.
  Fórmula: `ingresos_operacion = ventas_mercado_interno + ventas_mercado_externo`
- Transferencias corrientes recibidas = Transferencias corrientes recibidas de el sector privado + Transferencias corrientes recibidas de el TGN + Transferencias corrientes recibidas de el resto del gobierno central + Transferencias corrientes recibidas de el resto del gobierno general + Transferencias corrientes recibidas de empresas públicas. Se cumple en los 34 casos con datos.
  Fórmula: `ingresos_tc = ingresos_tc_sector_privado + ingresos_tc_tgn + ingresos_tc_resto_gobierno_central + ingresos_tc_resto_gobierno_general + ingresos_tc_empresas_publicas`
- Transferencias de capital recibidas = Transferencias de capital recibidas de el TGN + Transferencias de capital recibidas de el resto del gobierno central + Transferencias de capital recibidas de el resto del gobierno general + Transferencias de capital recibidas de empresas públicas. Se cumple en los 7 casos con datos.
  Fórmula: `ingresos_tk = ingresos_tk_tgn + ingresos_tk_resto_gobierno_central + ingresos_tk_resto_gobierno_general + ingresos_tk_empresas_publicas`
- Egresos Totales = Egresos corrientes + Egresos de Capital. No se cumple en 4 de 36 casos: 1993: publicado 5.016,2, calculado 5.017,6; 1994: publicado 5.386,2, calculado 5.387; 1995: publicado 5.657,5, calculado 5.658,9; 1996: publicado 5.108,3, calculado 5.109.
  Fórmula: `egresos_totales = egresos_corrientes + egresos_capital`
- Egresos corrientes = Sueldos y Salarios + Bienes y Servicios + Operaciones de mayoreo + Intereses + Pago de Impuestos y Reg. Hidroc. + Otros Egresos Corrientes + Transferencias corrientes otorgadas. Se cumple en los 36 casos con datos.
  Fórmula: `egresos_corrientes = sueldos_salarios + bienes_servicios + operaciones_mayoreo + intereses + pago_impuestos_regalias + otros_egresos_corrientes + egresos_tc`
- Transferencias corrientes otorgadas = Transferencias corrientes a el sector privado + Transferencias corrientes a el sector público + Transferencias corrientes a el resto del gobierno central + Transferencias corrientes a el resto del gobierno general + Transferencias corrientes a empresas públicas. Se cumple en los 34 casos con datos.
  Fórmula: `egresos_tc = egresos_tc_sector_privado + egresos_tc_sector_publico + egresos_tc_resto_gobierno_central + egresos_tc_resto_gobierno_general + egresos_tc_empresas_publicas`
- Egresos de Capital = Formación Bruta de Capital + Otros Egresos de Capital + Transferencias de capital otorgadas. Se cumple en los 34 casos con datos.
  Fórmula: `egresos_capital = formacion_bruta_capital + otros_egresos_capital + egresos_tk`
- Transferencias de capital otorgadas = Transferencias de capital a el TGN + Transferencias de capital a el resto del gobierno central + Transferencias de capital a el resto del gobierno general + Transferencias de capital a empresas públicas. Se cumple en los 12 casos con datos.
  Fórmula: `egresos_tk = egresos_tk_tgn + egresos_tk_resto_gobierno_central + egresos_tk_resto_gobierno_general + egresos_tk_empresas_publicas`
- Superávit (déficit) corriente = Ingresos Corrientes − Egresos corrientes. Se cumple en los 36 casos con datos.
  Fórmula: `sup_def_corriente = ingresos_corrientes - egresos_corrientes`
- Superávit (déficit) global = Ingresos y Donaciones − Egresos Totales. Se cumple en los 36 casos con datos.
  Fórmula: `sup_def_global = ingresos_donaciones - egresos_totales`

#### Detalles parciales

Estos detalles no cubren todo su total: la diferencia es lo que la fuente no detalla.

- «Coparticipación transferida a el resto del gobierno central» es parte de «Transferencias corrientes a el resto del gobierno central».
- «Coparticipación transferida a el resto del gobierno general» es parte de «Transferencias corrientes a el resto del gobierno general».

#### Ceros que no son datos

En estos años la fuente publica 0 en partidas que no desglosa. El paquete no guarda esos ceros.

- Desde 2024: «Ventas Mercado Interno», «Ventas Mercado Externo». Desde 2024 la fuente publica «ingresos de operación» con su detalle en 0.
- Desde 2024: «Transferencias corrientes recibidas de el sector privado», «Transferencias corrientes recibidas de el TGN», «Transferencias corrientes recibidas de el resto del gobierno central», «Transferencias corrientes recibidas de el resto del gobierno general», «Transferencias corrientes recibidas de empresas públicas». Desde 2024 la fuente publica «transferencias corrientes recibidas» con su detalle en 0.
- Desde 1997: «Transferencias de capital recibidas de el TGN», «Transferencias de capital recibidas de el resto del gobierno central», «Transferencias de capital recibidas de el resto del gobierno general», «Transferencias de capital recibidas de empresas públicas». Desde 1997 la fuente publica «transferencias de capital recibidas» con su detalle en 0.
- Desde 2024: «Transferencias corrientes a el sector privado», «Transferencias corrientes a el sector público», «Transferencias corrientes a el resto del gobierno central», «Transferencias corrientes a el resto del gobierno general», «Transferencias corrientes a empresas públicas». Desde 2024 la fuente publica «transferencias corrientes otorgadas» con su detalle en 0.
- Desde 2024: «Formación Bruta de Capital», «Otros Egresos de Capital», «Transferencias de capital otorgadas». Desde 2024 la fuente publica «egresos de capital» con su detalle en 0.
- 1997–1998: «Transferencias de capital a el TGN», «Transferencias de capital a el resto del gobierno central», «Transferencias de capital a el resto del gobierno general», «Transferencias de capital a empresas públicas». De 1997 a 1998 la fuente publica «transferencias de capital otorgadas» con su detalle en 0.
- 2000–2006: «Transferencias de capital a el TGN», «Transferencias de capital a el resto del gobierno central», «Transferencias de capital a el resto del gobierno general», «Transferencias de capital a empresas públicas». De 2000 a 2006 la fuente publica «transferencias de capital otorgadas» con su detalle en 0.
- 2009–2010: «Transferencias de capital a el TGN», «Transferencias de capital a el resto del gobierno central», «Transferencias de capital a el resto del gobierno general», «Transferencias de capital a empresas públicas». De 2009 a 2010 la fuente publica «transferencias de capital otorgadas» con su detalle en 0.
- 2012–2019: «Transferencias de capital a el TGN», «Transferencias de capital a el resto del gobierno central», «Transferencias de capital a el resto del gobierno general», «Transferencias de capital a empresas públicas». De 2012 a 2019 la fuente publica «transferencias de capital otorgadas» con su detalle en 0.
- 2021–2023: «Transferencias de capital a el TGN», «Transferencias de capital a el resto del gobierno central», «Transferencias de capital a el resto del gobierno general», «Transferencias de capital a empresas públicas». De 2021 a 2023 la fuente publica «transferencias de capital otorgadas» con su detalle en 0.

## De dónde viene

Es el cuadro `c01030201` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01030201.htm). La fuente lo actualizó el 2026-10-23 y se descargó el 2026-11-29.

El cuadro cita:

- Fuente: Ministerio de Economía y Finanzas Públicas (MEFP).

Las partidas, relaciones y notas están declaradas en `codigo/modelos/c01030201.yaml` y se leen con `codigo/extraccion/modelo.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
