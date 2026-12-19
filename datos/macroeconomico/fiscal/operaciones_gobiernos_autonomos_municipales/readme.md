# Operaciones de gobiernos autónomos municipales

## Qué es

Datos de 1990 a 2025, en millones de bolivianos. Cuadro contable en una tabla, con partidas y relaciones comprobadas con los valores publicados.

|  |  |
| --- | --- |
| Periodo | 1990–2025, anual |
| Unidad | En millones de bolivianos |
| Territorio más detallado | nacional |
| Tema | macroeconómico / fiscal / operaciones consolidadas s.p.n.f. y gobierno |

### Tablas

- **Operaciones de gobiernos autónomos municipales** ([`operaciones.parquet`](operaciones.parquet), 1990–2025). Ingresos, egresos y resultado fiscal. Ingresos y egresos se publican en positivo; los resultados restan los egresos de los ingresos.

## Cómo usarlo

- Cuadro contable: sus partidas no forman un árbol de sumas. Hay saldos con signo, resultados en cadena y detalles parciales; use las relaciones declaradas en cada tabla.
- Cada tabla tiene su propio archivo parquet. No combine tablas distintas: usan metodologías o estructuras diferentes.
- Cada fila es un valor identificado por `anio`, `variable` y las demás columnas de `primaryKey`. Fije o agrupe todas esas columnas en cada consulta.
- Para sumar o descomponer, use las relaciones de la tabla (expresiones SQL válidas sobre la tabla pivotada por `variable`, como muestran las consultas de ejemplo).
- Tipo de cada variable: «partida» no se descompone en el cuadro; «total o saldo» se obtiene de otras partidas (el paquete guarda el valor publicado); «detalle parcial» cubre solo parte de su total; «indicador» es un cociente o porcentaje y no se suma.

### Advertencias

- En «Operaciones de gobiernos autónomos municipales», la relación Impuestos Nacionales = Renta Interna + Impto. Directo a los Hidroc. (IDH) no se cumple en 2005 y 2006. Es una diferencia de la fuente; el paquete conserva los valores publicados.
- En «Operaciones de gobiernos autónomos municipales», la relación Transferencias corrientes recibidas = Transferencias corrientes recibidas de el sector privado + Transferencias corrientes recibidas de el TGN no se cumple en 1990. Es una diferencia de la fuente; el paquete conserva los valores publicados.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Ingresos y Donaciones» en la tabla «Operaciones de gobiernos autónomos municipales»:

```sql
select anio, valor, preliminar
from 'datos/macroeconomico/fiscal/operaciones_gobiernos_autonomos_municipales/operaciones.parquet'
where variable = 'ingresos_donaciones'
order by all;
```

Comprobar la relación Ingresos y Donaciones = Ingresos Corrientes + Transferencias de capital recibidas + Ingresos de Capital + Donaciones del Exterior:

```sql
with t as (
  pivot (select anio, variable, valor
         from 'datos/macroeconomico/fiscal/operaciones_gobiernos_autonomos_municipales/operaciones.parquet')
  on variable using first(valor)
)
select anio, ingresos_donaciones as publicado, ingresos_corrientes + ingresos_tk + ingresos_capital + donaciones_exterior as calculado
from t
order by anio;
```

## Contenido de las tablas

### Operaciones de gobiernos autónomos municipales

Archivo [`operaciones.parquet`](operaciones.parquet), con 1732 valores de 1990 a 2025. Los años 2020, 2021, 2022, 2023, 2024 y 2025 son preliminares. Cada valor se identifica por `anio`, `variable`.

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
| Impto. Directo a los Hidroc. (IDH) | `impuesto_directo_hidrocarburos` | partida |  |
| Renta Aduanera | `renta_aduanera` | partida |  |
| Ingresos no-Tributarios | `ingresos_no_tributarios` | partida |  |
| Ingresos de Operación | `ingresos_operacion` | total o saldo |  |
| Ventas Mercado Interno | `ventas_mercado_interno` | partida |  |
| Ventas Mercado Externo | `ventas_mercado_externo` | partida |  |
| Transferencias corrientes recibidas | `ingresos_tc` | total o saldo |  |
| Transferencias corrientes recibidas de el sector privado | `ingresos_tc_sector_privado` | partida |  |
| Transferencias corrientes recibidas de el TGN | `ingresos_tc_tgn` | partida |  |
| Transferencias corrientes recibidas de el resto del gobierno central | `ingresos_tc_resto_gobierno_central` | partida | El total publicado de transferencias corrientes recibidas es la suma del sector privado y el TGN en todos los años; esta fila no forma parte de él. |
| Transferencias corrientes recibidas de el resto del gobierno general | `ingresos_tc_resto_gobierno_general` | partida | El total publicado de transferencias corrientes recibidas es la suma del sector privado y el TGN en todos los años; esta fila no forma parte de él. |
| Transferencias corrientes recibidas de empresas públicas | `ingresos_tc_empresas_publicas` | partida | El total publicado de transferencias corrientes recibidas es la suma del sector privado y el TGN en todos los años; esta fila no forma parte de él. |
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
| Intereses | `intereses` | partida |  |
| Pago de Impuestos y Reg.Hidroc. | `pago_impuestos_regalias` | partida |  |
| Otros Egresos Corrientes | `otros_egresos_corrientes` | partida |  |
| Transferencias corrientes otorgadas | `egresos_tc` | total o saldo |  |
| Transferencias corrientes a el sector privado | `egresos_tc_sector_privado` | partida |  |
| Transferencias corrientes a el TGN | `egresos_tc_tgn` | partida |  |
| Transferencias corrientes a el resto del gobierno central | `egresos_tc_resto_gobierno_central` | partida |  |
| Coparticipación transferida a el resto del gobierno central | `egresos_tc_resto_gobierno_central_coparticipacion` | detalle parcial de «Transferencias corrientes a el resto del gobierno central» |  |
| Transferencias corrientes a el resto del gobierno general | `egresos_tc_resto_gobierno_general` | partida |  |
| Coparticipación transferida a el resto del gobierno general | `egresos_tc_resto_gobierno_general_coparticipacion` | detalle parcial de «Transferencias corrientes a el resto del gobierno general» |  |
| Transferencias corrientes a empresas públicas | `egresos_tc_empresas_publicas` | partida |  |
| Egresos de Capital | `egresos_capital` | total o saldo |  |
| Formación Bruta de Capital | `formacion_bruta_capital` | partida |  |
| Otros Egresos de Capital | `otros_egresos_capital` | partida |  |
| Transferencias de capital otorgadas | `egresos_tk` | partida |  |
| Transferencias de capital a el TGN | `egresos_tk_tgn` | detalle parcial de «Transferencias de capital otorgadas» |  |
| Transferencias de capital a el resto del gobierno central | `egresos_tk_resto_gobierno_central` | detalle parcial de «Transferencias de capital otorgadas» |  |
| Transferencias de capital a el resto del gobierno general | `egresos_tk_resto_gobierno_general` | detalle parcial de «Transferencias de capital otorgadas» |  |
| Transferencias de capital a empresas públicas | `egresos_tk_empresas_publicas` | detalle parcial de «Transferencias de capital otorgadas» |  |
| Concesiones de Préstamo al Sector Privado | `concesion_prestamos` | partida |  |
| Superávit (déficit) corriente | `sup_def_corriente` | total o saldo |  |
| Superávit (déficit) global | `sup_def_global` | total o saldo |  |

#### Relaciones entre partidas

Cada relación se comprobó con los valores publicados.

- Ingresos y Donaciones = Ingresos Corrientes + Transferencias de capital recibidas + Ingresos de Capital + Donaciones del Exterior. Se cumple en los 36 casos con datos.
  Fórmula: `ingresos_donaciones = ingresos_corrientes + ingresos_tk + ingresos_capital + donaciones_exterior`
- Ingresos Corrientes = Recaudación de Impuestos + Ingresos no-Tributarios + Ingresos de Operación + Transferencias corrientes recibidas. Se cumple en los 36 casos con datos.
  Fórmula: `ingresos_corrientes = recaudacion_impuestos + ingresos_no_tributarios + ingresos_operacion + ingresos_tc`
- Recaudación de Impuestos = Impuestos Nacionales + Renta Aduanera. Se cumple en los 36 casos con datos.
  Fórmula: `recaudacion_impuestos = impuestos_nacionales + renta_aduanera`
- Impuestos Nacionales = Renta Interna + Impto. Directo a los Hidroc. (IDH). No se cumple en 2 de 36 casos: 2005: publicado 761,6, calculado 1.028,8; 2006: publicado 848,8, calculado 2.227,8.
  Fórmula: `impuestos_nacionales = renta_interna + impuesto_directo_hidrocarburos`
- Ingresos de Operación = Ventas Mercado Interno + Ventas Mercado Externo. Se cumple en los 36 casos con datos.
  Fórmula: `ingresos_operacion = ventas_mercado_interno + ventas_mercado_externo`
- Transferencias corrientes recibidas = Transferencias corrientes recibidas de el sector privado + Transferencias corrientes recibidas de el TGN. No se cumple en 1 de 36 casos: 1990: publicado 1,8, calculado 0,2.
  Fórmula: `ingresos_tc = ingresos_tc_sector_privado + ingresos_tc_tgn`
- Transferencias de capital recibidas = Transferencias de capital recibidas de el TGN + Transferencias de capital recibidas de el resto del gobierno central + Transferencias de capital recibidas de el resto del gobierno general + Transferencias de capital recibidas de empresas públicas. Se cumple en los 36 casos con datos.
  Fórmula: `ingresos_tk = ingresos_tk_tgn + ingresos_tk_resto_gobierno_central + ingresos_tk_resto_gobierno_general + ingresos_tk_empresas_publicas`
- Egresos Totales = Egresos corrientes + Egresos de Capital + Concesiones de Préstamo al Sector Privado. Se cumple en los 36 casos con datos.
  Fórmula: `egresos_totales = egresos_corrientes + egresos_capital + concesion_prestamos`
- Egresos corrientes = Sueldos y Salarios + Bienes y Servicios + Intereses + Pago de Impuestos y Reg.Hidroc. + Otros Egresos Corrientes + Transferencias corrientes otorgadas. Se cumple en los 36 casos con datos.
  Fórmula: `egresos_corrientes = sueldos_salarios + bienes_servicios + intereses + pago_impuestos_regalias + otros_egresos_corrientes + egresos_tc`
- Transferencias corrientes otorgadas = Transferencias corrientes a el sector privado + Transferencias corrientes a el TGN + Transferencias corrientes a el resto del gobierno central + Transferencias corrientes a el resto del gobierno general + Transferencias corrientes a empresas públicas. Se cumple en los 36 casos con datos.
  Fórmula: `egresos_tc = egresos_tc_sector_privado + egresos_tc_tgn + egresos_tc_resto_gobierno_central + egresos_tc_resto_gobierno_general + egresos_tc_empresas_publicas`
- Egresos de Capital = Formación Bruta de Capital + Otros Egresos de Capital + Transferencias de capital otorgadas. Se cumple en los 36 casos con datos.
  Fórmula: `egresos_capital = formacion_bruta_capital + otros_egresos_capital + egresos_tk`
- Superávit (déficit) corriente = Ingresos Corrientes − Egresos corrientes. Se cumple en los 36 casos con datos.
  Fórmula: `sup_def_corriente = ingresos_corrientes - egresos_corrientes`
- Superávit (déficit) global = Ingresos y Donaciones − Egresos Totales. Se cumple en los 36 casos con datos.
  Fórmula: `sup_def_global = ingresos_donaciones - egresos_totales`

#### Detalles parciales

Estos detalles no cubren todo su total: la diferencia es lo que la fuente no detalla.

- «Transferencias de capital a el TGN» es parte de «Transferencias de capital otorgadas».
- «Transferencias de capital a el resto del gobierno central» es parte de «Transferencias de capital otorgadas».
- «Transferencias de capital a el resto del gobierno general» es parte de «Transferencias de capital otorgadas».
- «Transferencias de capital a empresas públicas» es parte de «Transferencias de capital otorgadas».
- «Coparticipación transferida a el resto del gobierno central» es parte de «Transferencias corrientes a el resto del gobierno central».
- «Coparticipación transferida a el resto del gobierno general» es parte de «Transferencias corrientes a el resto del gobierno general».

#### Ceros que no son datos

En estos años la fuente publica 0 en partidas que no desglosa. El paquete no guarda esos ceros.

- Desde 2009: «Transferencias de capital a el TGN», «Transferencias de capital a el resto del gobierno central», «Transferencias de capital a el resto del gobierno general», «Transferencias de capital a empresas públicas». Desde 2009 la fuente publica «transferencias de capital otorgadas» con su detalle en 0.

## De dónde viene

Es el cuadro `c01030106` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01030106.htm). La fuente lo actualizó el 2026-10-23 y se descargó el 2026-11-29.

El cuadro cita:

- Fuente: Ministerio de Economía y Finanzas Públicas (MEFP).

Las partidas, relaciones y notas están declaradas en `codigo/modelos/c01030106.yaml` y se leen con `codigo/extraccion/modelo.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
