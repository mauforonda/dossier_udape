# Activos del sistema bancario

## Qué es

Datos de 1980 a 2025, en miles de bolivianos. Cuadro contable en cuatro tablas, con partidas y relaciones comprobadas con los valores publicados.

|  |  |
| --- | --- |
| Periodo | 1980–2025, mensual |
| Unidad | En miles de bolivianos |
| Territorio más detallado | nacional |
| Tema | macroeconómico / monetario / base y variables monetarias |

### Tablas

- **Activos del sistema bancario (1980–2011)** ([`activos_1980_2011.parquet`](activos_1980_2011.parquet), 1989–2011). Activos del sistema bancario consolidado (BCB, bancos comerciales y especializados), en miles de bolivianos: activos externos netos, crédito al sector público y financiamiento al sector privado. Hasta 1988 o 1989 hay un dato por año, a fin de año; después, uno por mes y el promedio del año. Las cifras anuales están en la tabla `activos_1980_2011_anual`.
- **Activos del sistema bancario (1980–2011): cifras anuales** ([`activos_1980_2011_anual.parquet`](activos_1980_2011_anual.parquet), 1980–2011). Activos del sistema bancario consolidado (BCB, bancos comerciales y especializados), en miles de bolivianos: activos externos netos, crédito al sector público y financiamiento al sector privado. Hasta 1988 o 1989 hay un dato por año, a fin de año; después, uno por mes y el promedio del año. Una cifra por año: el saldo a fin de año o el promedio del año, según la columna `dato`.
- **Activos del sistema bancario (desde 2012)** ([`activos_2012.parquet`](activos_2012.parquet), 2012–2025). Activos del sistema bancario consolidado (BCB, bancos comerciales y especializados), en miles de bolivianos: activos externos netos, crédito al sector público y financiamiento al sector privado. Hasta 1988 o 1989 hay un dato por año, a fin de año; después, uno por mes y el promedio del año. Las cifras anuales están en la tabla `activos_2012_anual`.
- **Activos del sistema bancario (desde 2012): cifras anuales** ([`activos_2012_anual.parquet`](activos_2012_anual.parquet), 2012–2025). Activos del sistema bancario consolidado (BCB, bancos comerciales y especializados), en miles de bolivianos: activos externos netos, crédito al sector público y financiamiento al sector privado. Hasta 1988 o 1989 hay un dato por año, a fin de año; después, uno por mes y el promedio del año. Una cifra por año: el saldo a fin de año o el promedio del año, según la columna `dato`.

### Notas de la fuente

- Nota : Hasta diciembre de 1984 las cifras están expresadas en millones de Pesos Bolivianos .
- b) Cuentas del Balance Consolidado de Bancos Comerciales (- caja - obligaciones con bancos especializados).
- c) Cuentas del Balance del Banco Central (- depósitos de bancos especializados).
- d) Cuentas del Balance Consolidado del Sistema Monetario (otras cuentas de activo + financiamiento a bancos especializados).
- e) Cuentas del Balance Consolidado del FONDESIF (disponible + otras cuentas de activo - obligaciones con el BCB).
- f) Cuentas del Balance Consolidado de la NAFIBO (disponible + otras cuentas de activo - obligaciones con el BCB).
- AEN: Activos Externos Netos..
- AEN: Activos Externos Netos.

## Cómo usarlo

- Cuadro contable: sus partidas no forman un árbol de sumas. Hay saldos con signo, resultados en cadena y detalles parciales; use las relaciones declaradas en cada tabla.
- Cada tabla tiene su propio archivo parquet. No combine tablas distintas: usan metodologías o estructuras diferentes.
- Cada fila es un valor identificado por `anio`, `variable` y las demás columnas de `primaryKey`. Fije o agrupe todas esas columnas en cada consulta.
- Para sumar o descomponer, use las relaciones de la tabla (expresiones SQL válidas sobre la tabla pivotada por `variable`, como muestran las consultas de ejemplo).
- Tipo de cada variable: «partida» no se descompone en el cuadro; «total o saldo» se obtiene de otras partidas (el paquete guarda el valor publicado); «detalle parcial» cubre solo parte de su total; «indicador» es un cociente o porcentaje y no se suma.

### Advertencias

- En «Activos del sistema bancario (desde 2012)»: En 2013 y 2014 la fuente publica algunas columnas en otro orden bajo el mismo encabezado: activos externos netos, brutos y obligaciones; y el crédito al sector público y el financiamiento al sector privado antes de su detalle. El paquete asigna cada valor a su partida.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Activos externos brutos» en la tabla «Activos del sistema bancario (1980–2011)»:

```sql
select anio, mes, dato, valor, preliminar
from 'datos/macroeconomico/monetario/activos_sistema_bancario/activos_1980_2011.parquet'
where variable = 'activos_externos_brutos'
order by all;
```

Comprobar la relación Activos externos netos = Activos externos brutos − Obligaciones externas de corto plazo:

```sql
with t as (
  pivot (select anio, mes, dato, variable, valor
         from 'datos/macroeconomico/monetario/activos_sistema_bancario/activos_1980_2011.parquet')
  on variable using first(valor)
)
select anio, mes, dato, activos_externos_netos as publicado, activos_externos_brutos - obligaciones_externas_corto_plazo as calculado
from t
order by anio, mes, dato;
```

Serie de «Activos externos brutos» en la tabla «Activos del sistema bancario (1980–2011): cifras anuales»:

```sql
select anio, dato, valor, preliminar
from 'datos/macroeconomico/monetario/activos_sistema_bancario/activos_1980_2011_anual.parquet'
where variable = 'activos_externos_brutos'
order by all;
```

Comprobar la relación Activos externos netos = Activos externos brutos − Obligaciones externas de corto plazo:

```sql
with t as (
  pivot (select anio, dato, variable, valor
         from 'datos/macroeconomico/monetario/activos_sistema_bancario/activos_1980_2011_anual.parquet')
  on variable using first(valor)
)
select anio, dato, activos_externos_netos as publicado, activos_externos_brutos - obligaciones_externas_corto_plazo as calculado
from t
order by anio, dato;
```

Serie de «Activos externos brutos» en la tabla «Activos del sistema bancario (desde 2012)»:

```sql
select anio, mes, dato, valor, preliminar
from 'datos/macroeconomico/monetario/activos_sistema_bancario/activos_2012.parquet'
where variable = 'activos_externos_brutos'
order by all;
```

Comprobar la relación Activos externos netos = Activos externos brutos − Obligaciones externas de corto plazo:

```sql
with t as (
  pivot (select anio, mes, dato, variable, valor
         from 'datos/macroeconomico/monetario/activos_sistema_bancario/activos_2012.parquet')
  on variable using first(valor)
)
select anio, mes, dato, activos_externos_netos as publicado, activos_externos_brutos - obligaciones_externas_corto_plazo as calculado
from t
order by anio, mes, dato;
```

Serie de «Activos externos brutos» en la tabla «Activos del sistema bancario (desde 2012): cifras anuales»:

```sql
select anio, dato, valor, preliminar
from 'datos/macroeconomico/monetario/activos_sistema_bancario/activos_2012_anual.parquet'
where variable = 'activos_externos_brutos'
order by all;
```

Comprobar la relación Activos externos netos = Activos externos brutos − Obligaciones externas de corto plazo:

```sql
with t as (
  pivot (select anio, dato, variable, valor
         from 'datos/macroeconomico/monetario/activos_sistema_bancario/activos_2012_anual.parquet')
  on variable using first(valor)
)
select anio, dato, activos_externos_netos as publicado, activos_externos_brutos - obligaciones_externas_corto_plazo as calculado
from t
order by anio, dato;
```

## Contenido de las tablas

### Activos del sistema bancario (1980–2011)

Archivo [`activos_1980_2011.parquet`](activos_1980_2011.parquet), con 3710 valores de 1989 a 2011. Cada valor se identifica por `anio`, `mes`, `variable`, `dato`.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año. |
| `variable` | string | Partida del cuadro. Su nombre y tipo están en la lista de partidas (`x-variables`). |
| `mes` | integer | Mes (1 = enero, 12 = diciembre). |
| `dato` | string | Desglose por `dato`, que en la hoja va en las columnas. Sus valores se listan debajo. |
| `valor` | number | Valor publicado en la unidad del paquete. |
| `preliminar` | boolean | La fuente marca el año como preliminar. |

Valores de `dato`: `saldo` (Saldo a fin de periodo).

Notas de la fuente:

- Monetario, especializado y FONDESIF.
- Suma de a) Cuentas del Balance Consolidado de Bancos Especializados (disponible + otras cuentas de activo + buffer stock - caja - obligaciones con el BCB) .

#### Partidas

| Nombre | Variable | Tipo | Notas |
| --- | --- | --- | --- |
| Activos externos brutos | `activos_externos_brutos` | partida |  |
| Obligaciones externas de corto plazo | `obligaciones_externas_corto_plazo` | partida |  |
| Activos externos netos | `activos_externos_netos` | total o saldo |  |
| Aportes a organismos internacionales | `aportes_organismos_internacionales` | partida |  |
| Otros activos de mediano y largo plazo | `otros_activos_mediano_largo_plazo` | partida |  |
| Crédito al gobierno central | `credito_gobierno_central` | partida |  |
| Crédito a la seguridad social | `credito_seguridad_social` | partida |  |
| Crédito a gobiernos locales y regionales | `credito_gobiernos_locales` | partida |  |
| Crédito a empresas públicas | `credito_empresas_publicas` | partida |  |
| Crédito al sector público | `credito_sector_publico` | total o saldo |  |
| Préstamos de bancos comerciales | `prestamos_bancos_comerciales` | partida |  |
| Préstamos de bancos especializados | `prestamos_bancos_especializados` | partida |  |
| Inversiones y valores mobiliarios | `inversiones_valores` | partida |  |
| Financiamiento al sector privado | `financiamiento_sector_privado` | total o saldo |  |
| Existencia de minerales | `existencia_minerales` | partida |  |
| Otras cuentas de activo | `otras_cuentas_activo` | partida |  |
| Total activo (igual al total pasivo) | `total_activo` | total o saldo |  |

#### Relaciones entre partidas

Cada relación se comprobó con los valores publicados.

- Activos externos netos = Activos externos brutos − Obligaciones externas de corto plazo. Se cumple en los 276 casos con datos.
  Fórmula: `activos_externos_netos = activos_externos_brutos - obligaciones_externas_corto_plazo`
- Crédito al sector público = Crédito al gobierno central + Crédito a la seguridad social + Crédito a gobiernos locales y regionales + Crédito a empresas públicas. Se cumple en los 276 casos con datos.
  Fórmula: `credito_sector_publico = credito_gobierno_central + credito_seguridad_social + credito_gobiernos_locales + credito_empresas_publicas`
- Total activo (igual al total pasivo) = Activos externos netos + Aportes a organismos internacionales + Otros activos de mediano y largo plazo + Crédito al sector público + Financiamiento al sector privado + Existencia de minerales + Otras cuentas de activo. Se cumple en los 276 casos con datos.
  Fórmula: `total_activo = activos_externos_netos + aportes_organismos_internacionales + otros_activos_mediano_largo_plazo + credito_sector_publico + financiamiento_sector_privado + existencia_minerales + otras_cuentas_activo`
- Financiamiento al sector privado = Préstamos de bancos comerciales + Préstamos de bancos especializados + Inversiones y valores mobiliarios. Se cumple en los 276 casos con datos.
  Fórmula: `financiamiento_sector_privado = prestamos_bancos_comerciales + prestamos_bancos_especializados + inversiones_valores`

### Activos del sistema bancario (1980–2011): cifras anuales

Archivo [`activos_1980_2011_anual.parquet`](activos_1980_2011_anual.parquet), con 462 valores de 1980 a 2011. Cada valor se identifica por `anio`, `variable`, `dato`.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año. |
| `variable` | string | Partida del cuadro. Su nombre y tipo están en la lista de partidas (`x-variables`). |
| `dato` | string | Desglose por `dato`, que en la hoja va en las columnas. Sus valores se listan debajo. |
| `valor` | number | Valor publicado en la unidad del paquete. |
| `preliminar` | boolean | La fuente marca el año como preliminar. |

Valores de `dato`: `promedio` (Promedio del año), `saldo` (Saldo a fin de periodo).

Notas de la fuente:

- Monetario, especializado y FONDESIF.
- Suma de a) Cuentas del Balance Consolidado de Bancos Especializados (disponible + otras cuentas de activo + buffer stock - caja - obligaciones con el BCB) .

#### Partidas

| Nombre | Variable | Tipo | Notas |
| --- | --- | --- | --- |
| Activos externos brutos | `activos_externos_brutos` | partida |  |
| Obligaciones externas de corto plazo | `obligaciones_externas_corto_plazo` | partida |  |
| Activos externos netos | `activos_externos_netos` | total o saldo |  |
| Aportes a organismos internacionales | `aportes_organismos_internacionales` | partida |  |
| Otros activos de mediano y largo plazo | `otros_activos_mediano_largo_plazo` | partida |  |
| Crédito al gobierno central | `credito_gobierno_central` | partida |  |
| Crédito a la seguridad social | `credito_seguridad_social` | partida |  |
| Crédito a gobiernos locales y regionales | `credito_gobiernos_locales` | partida |  |
| Crédito a empresas públicas | `credito_empresas_publicas` | partida |  |
| Crédito al sector público | `credito_sector_publico` | total o saldo |  |
| Préstamos de bancos comerciales | `prestamos_bancos_comerciales` | partida |  |
| Préstamos de bancos especializados | `prestamos_bancos_especializados` | partida |  |
| Inversiones y valores mobiliarios | `inversiones_valores` | partida |  |
| Financiamiento al sector privado | `financiamiento_sector_privado` | total o saldo |  |
| Existencia de minerales | `existencia_minerales` | partida |  |
| Otras cuentas de activo | `otras_cuentas_activo` | partida |  |
| Total activo (igual al total pasivo) | `total_activo` | total o saldo |  |

#### Relaciones entre partidas

Cada relación se comprobó con los valores publicados.

- Activos externos netos = Activos externos brutos − Obligaciones externas de corto plazo. Se cumple en los 33 casos con datos.
  Fórmula: `activos_externos_netos = activos_externos_brutos - obligaciones_externas_corto_plazo`
- Crédito al sector público = Crédito al gobierno central + Crédito a la seguridad social + Crédito a gobiernos locales y regionales + Crédito a empresas públicas. Se cumple en los 33 casos con datos.
  Fórmula: `credito_sector_publico = credito_gobierno_central + credito_seguridad_social + credito_gobiernos_locales + credito_empresas_publicas`
- Total activo (igual al total pasivo) = Activos externos netos + Aportes a organismos internacionales + Otros activos de mediano y largo plazo + Crédito al sector público + Financiamiento al sector privado + Existencia de minerales + Otras cuentas de activo. Se cumple en los 33 casos con datos.
  Fórmula: `total_activo = activos_externos_netos + aportes_organismos_internacionales + otros_activos_mediano_largo_plazo + credito_sector_publico + financiamiento_sector_privado + existencia_minerales + otras_cuentas_activo`
- Financiamiento al sector privado = Préstamos de bancos comerciales + Préstamos de bancos especializados + Inversiones y valores mobiliarios. Se cumple en los 33 casos con datos.
  Fórmula: `financiamiento_sector_privado = prestamos_bancos_comerciales + prestamos_bancos_especializados + inversiones_valores`

### Activos del sistema bancario (desde 2012)

Archivo [`activos_2012.parquet`](activos_2012.parquet), con 2473 valores de 2012 a 2025. Cada valor se identifica por `anio`, `mes`, `variable`, `dato`.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año. |
| `variable` | string | Partida del cuadro. Su nombre y tipo están en la lista de partidas (`x-variables`). |
| `mes` | integer | Mes (1 = enero, 12 = diciembre). |
| `dato` | string | Desglose por `dato`, que en la hoja va en las columnas. Sus valores se listan debajo. |
| `valor` | number | Valor publicado en la unidad del paquete. |
| `preliminar` | boolean | La fuente marca el año como preliminar. |

Valores de `dato`: `saldo` (Saldo a fin de periodo).

Notas de la fuente:

- Monetario, especializado y FONDESIF.
- Suma de a) Cuentas del Balance Consolidado de Bancos Especializados (disponible + otras cuentas de activo + buffer stock - caja - obligaciones con el BCB) .

#### Partidas

| Nombre | Variable | Tipo | Notas |
| --- | --- | --- | --- |
| Activos externos brutos | `activos_externos_brutos` | partida |  |
| Obligaciones externas de corto plazo | `obligaciones_externas_corto_plazo` | partida |  |
| Activos externos netos | `activos_externos_netos` | total o saldo |  |
| Aportes a organismos internacionales | `aportes_organismos_internacionales` | partida |  |
| Otros activos de mediano y largo plazo | `otros_activos_mediano_largo_plazo` | partida |  |
| Crédito al gobierno central | `credito_gobierno_central` | partida |  |
| Crédito a empresas públicas | `credito_empresas_publicas` | partida |  |
| Crédito al sector público | `credito_sector_publico` | total o saldo |  |
| Préstamos de bancos comerciales | `prestamos_bancos_comerciales` | partida |  |
| Préstamos del Banco de Desarrollo Productivo | `prestamos_bdp` | partida |  |
| Préstamos de bancos especializados | `prestamos_bancos_especializados` | partida |  |
| Inversiones y valores mobiliarios | `inversiones_valores` | partida |  |
| Financiamiento al sector privado | `financiamiento_sector_privado` | total o saldo |  |
| Otras cuentas de activo | `otras_cuentas_activo` | partida |  |
| Total activo (igual al total pasivo) | `total_activo` | total o saldo |  |

#### Relaciones entre partidas

Cada relación se comprobó con los valores publicados.

- Activos externos netos = Activos externos brutos − Obligaciones externas de corto plazo. Se cumple en los 168 casos con datos.
  Fórmula: `activos_externos_netos = activos_externos_brutos - obligaciones_externas_corto_plazo`
- Crédito al sector público = Crédito al gobierno central + credito_seguridad_social + credito_gobiernos_locales + Crédito a empresas públicas. Se cumple en los 168 casos con datos.
  Fórmula: `credito_sector_publico = credito_gobierno_central + credito_seguridad_social + credito_gobiernos_locales + credito_empresas_publicas`
- Total activo (igual al total pasivo) = Activos externos netos + Aportes a organismos internacionales + Otros activos de mediano y largo plazo + Crédito al sector público + Financiamiento al sector privado + existencia_minerales + Otras cuentas de activo. Se cumple en los 168 casos con datos.
  Fórmula: `total_activo = activos_externos_netos + aportes_organismos_internacionales + otros_activos_mediano_largo_plazo + credito_sector_publico + financiamiento_sector_privado + existencia_minerales + otras_cuentas_activo`
- Financiamiento al sector privado = Préstamos de bancos comerciales + Préstamos del Banco de Desarrollo Productivo + Préstamos de bancos especializados + Inversiones y valores mobiliarios. Se cumple en los 168 casos con datos.
  Fórmula: `financiamiento_sector_privado = prestamos_bancos_comerciales + prestamos_bdp + prestamos_bancos_especializados + inversiones_valores`

### Activos del sistema bancario (desde 2012): cifras anuales

Archivo [`activos_2012_anual.parquet`](activos_2012_anual.parquet), con 192 valores de 2012 a 2025. Cada valor se identifica por `anio`, `variable`, `dato`.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año. |
| `variable` | string | Partida del cuadro. Su nombre y tipo están en la lista de partidas (`x-variables`). |
| `dato` | string | Desglose por `dato`, que en la hoja va en las columnas. Sus valores se listan debajo. |
| `valor` | number | Valor publicado en la unidad del paquete. |
| `preliminar` | boolean | La fuente marca el año como preliminar. |

Valores de `dato`: `promedio` (Promedio del año).

Notas de la fuente:

- Monetario, especializado y FONDESIF.
- Suma de a) Cuentas del Balance Consolidado de Bancos Especializados (disponible + otras cuentas de activo + buffer stock - caja - obligaciones con el BCB) .

#### Partidas

| Nombre | Variable | Tipo | Notas |
| --- | --- | --- | --- |
| Activos externos brutos | `activos_externos_brutos` | partida |  |
| Obligaciones externas de corto plazo | `obligaciones_externas_corto_plazo` | partida |  |
| Activos externos netos | `activos_externos_netos` | total o saldo |  |
| Aportes a organismos internacionales | `aportes_organismos_internacionales` | partida |  |
| Otros activos de mediano y largo plazo | `otros_activos_mediano_largo_plazo` | partida |  |
| Crédito al gobierno central | `credito_gobierno_central` | partida |  |
| Crédito a empresas públicas | `credito_empresas_publicas` | partida |  |
| Crédito al sector público | `credito_sector_publico` | total o saldo |  |
| Préstamos de bancos comerciales | `prestamos_bancos_comerciales` | partida |  |
| Préstamos del Banco de Desarrollo Productivo | `prestamos_bdp` | partida |  |
| Préstamos de bancos especializados | `prestamos_bancos_especializados` | partida |  |
| Inversiones y valores mobiliarios | `inversiones_valores` | partida |  |
| Financiamiento al sector privado | `financiamiento_sector_privado` | total o saldo |  |
| Otras cuentas de activo | `otras_cuentas_activo` | partida |  |
| Total activo (igual al total pasivo) | `total_activo` | total o saldo |  |

#### Relaciones entre partidas

Cada relación se comprobó con los valores publicados.

- Activos externos netos = Activos externos brutos − Obligaciones externas de corto plazo. Se cumple en los 13 casos con datos.
  Fórmula: `activos_externos_netos = activos_externos_brutos - obligaciones_externas_corto_plazo`
- Crédito al sector público = Crédito al gobierno central + credito_seguridad_social + credito_gobiernos_locales + Crédito a empresas públicas. Se cumple en los 13 casos con datos.
  Fórmula: `credito_sector_publico = credito_gobierno_central + credito_seguridad_social + credito_gobiernos_locales + credito_empresas_publicas`
- Total activo (igual al total pasivo) = Activos externos netos + Aportes a organismos internacionales + Otros activos de mediano y largo plazo + Crédito al sector público + Financiamiento al sector privado + existencia_minerales + Otras cuentas de activo. Se cumple en los 13 casos con datos.
  Fórmula: `total_activo = activos_externos_netos + aportes_organismos_internacionales + otros_activos_mediano_largo_plazo + credito_sector_publico + financiamiento_sector_privado + existencia_minerales + otras_cuentas_activo`
- Financiamiento al sector privado = Préstamos de bancos comerciales + Préstamos del Banco de Desarrollo Productivo + Préstamos de bancos especializados + Inversiones y valores mobiliarios. Se cumple en los 13 casos con datos.
  Fórmula: `financiamiento_sector_privado = prestamos_bancos_comerciales + prestamos_bdp + prestamos_bancos_especializados + inversiones_valores`

## De dónde viene

Es el cuadro `c01040107` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01040107.htm). La fuente lo actualizó el 2026-09-30 y se descargó el 2026-11-29.

El cuadro cita:

- Fuente: Banco Central de Bolivia (BCB).

Las partidas, relaciones y notas están declaradas en `codigo/modelos/c01040107.yaml` y se leen con `codigo/extraccion/modelo.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
