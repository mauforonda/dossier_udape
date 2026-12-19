# Reservas internacionales del sistema bancario consolidado

## Qué es

Datos de 1990 a 2014, en millones de dólares. Cuadro contable en tres tablas, con partidas y relaciones comprobadas con los valores publicados.

|  |  |
| --- | --- |
| Periodo | 1990–2014, mensual |
| Unidad | En millones de dólares |
| Territorio más detallado | nacional |
| Tema | macroeconómico / monetario / reservas internacionales del sistema bancario consolidado |

### Tablas

- **Reservas internacionales del sistema bancario consolidado (1990–2012)** ([`reservas_1990_2012.parquet`](reservas_1990_2012.parquet), 1996–2012). Reservas internacionales del BCB y activos externos de las demás entidades del sistema financiero: netos, brutos y obligaciones externas, en millones de dólares. Hasta 1995 hay un dato por año, a fin de año; después, uno por mes. Las cifras anuales están en la tabla `reservas_1990_2012_anual`.
- **Reservas internacionales del sistema bancario consolidado (1990–2012): cifras anuales** ([`reservas_1990_2012_anual.parquet`](reservas_1990_2012_anual.parquet), 1990–1995). Reservas internacionales del BCB y activos externos de las demás entidades del sistema financiero: netos, brutos y obligaciones externas, en millones de dólares. Hasta 1995 hay un dato por año, a fin de año; después, uno por mes. Una cifra por año: el saldo a fin de año o el promedio del año, según la columna `dato`.
- **Reservas internacionales del sistema bancario consolidado (desde 2013)** ([`reservas_2013.parquet`](reservas_2013.parquet), 2013–2014). Reservas internacionales del BCB y activos externos de las demás entidades del sistema financiero: netos, brutos y obligaciones externas, en millones de dólares. Hasta 1995 hay un dato por año, a fin de año; después, uno por mes.

### Notas de la fuente

- Iniciativa Multilateral de Alivio de Deuda del Grupo de los Ocho. En aplicación de Normas Internacionales, a partir del 31 de enero 2006, los aportes al FLAR no forman parte de las RIN y se incorporan a Otros Activos Externos Internacionales del BCB, que tienen un carácter menos "líquido" que las reservas. En fecha 28 de julio 2006, en base a recomendaciones del FMI, se procedió a la reclasificación de la cuenta "intereses devengados s/asignaciones DEGs", dejando la misma de formar parte de las RIN e incorporándose a la cuenta monetaria patrimonial del BCB "Asignaciones DEG". Esta reclasificación se aplica desde enero 2006.

## Cómo usarlo

- Cuadro contable: sus partidas no forman un árbol de sumas. Hay saldos con signo, resultados en cadena y detalles parciales; use las relaciones declaradas en cada tabla.
- Cada tabla tiene su propio archivo parquet. No combine tablas distintas: usan metodologías o estructuras diferentes.
- Cada fila es un valor identificado por `anio`, `variable` y las demás columnas de `primaryKey`. Fije o agrupe todas esas columnas en cada consulta.
- Para sumar o descomponer, use las relaciones de la tabla (expresiones SQL válidas sobre la tabla pivotada por `variable`, como muestran las consultas de ejemplo).
- Tipo de cada variable: «partida» no se descompone en el cuadro; «total o saldo» se obtiene de otras partidas (el paquete guarda el valor publicado); «detalle parcial» cubre solo parte de su total; «indicador» es un cociente o porcentaje y no se suma.

### Advertencias

- En «Reservas internacionales del sistema bancario consolidado (1990–2012)», la relación Reservas o activos externos netos = Reservas o activos externos brutos − Obligaciones externas no se cumple en 1997. Es una diferencia de la fuente; el paquete conserva los valores publicados.
- En «Reservas internacionales del sistema bancario consolidado (1990–2012)», la relación Total = Banco Central de Bolivia + Bancos comerciales no se cumple en 1996. Es una diferencia de la fuente; el paquete conserva los valores publicados.
- En «Reservas internacionales del sistema bancario consolidado (1990–2012): cifras anuales», la relación Total = Banco Central de Bolivia + Bancos comerciales no se cumple en 1990 y 1991. Es una diferencia de la fuente; el paquete conserva los valores publicados.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Reservas o activos externos netos» en la tabla «Reservas internacionales del sistema bancario consolidado (1990–2012)»:

```sql
select anio, sector, mes, dato, valor, preliminar
from 'datos/macroeconomico/monetario/reservas_internacionales_sistema_bancario_consolidado/reservas_1990_2012.parquet'
where variable = 'netos'
order by all;
```

Comprobar la relación Reservas o activos externos netos = Reservas o activos externos brutos − Obligaciones externas:

```sql
with t as (
  pivot (select anio, sector, mes, dato, variable, valor
         from 'datos/macroeconomico/monetario/reservas_internacionales_sistema_bancario_consolidado/reservas_1990_2012.parquet')
  on variable using first(valor)
)
select anio, sector, mes, dato, netos as publicado, brutos - obligaciones as calculado
from t
order by anio, sector, mes, dato;
```

Serie de «Reservas o activos externos netos» en la tabla «Reservas internacionales del sistema bancario consolidado (1990–2012): cifras anuales»:

```sql
select anio, sector, dato, valor, preliminar
from 'datos/macroeconomico/monetario/reservas_internacionales_sistema_bancario_consolidado/reservas_1990_2012_anual.parquet'
where variable = 'netos'
order by all;
```

Comprobar la relación Reservas o activos externos netos = Reservas o activos externos brutos − Obligaciones externas:

```sql
with t as (
  pivot (select anio, sector, dato, variable, valor
         from 'datos/macroeconomico/monetario/reservas_internacionales_sistema_bancario_consolidado/reservas_1990_2012_anual.parquet')
  on variable using first(valor)
)
select anio, sector, dato, netos as publicado, brutos - obligaciones as calculado
from t
order by anio, sector, dato;
```

Serie de «Reservas o activos externos netos» en la tabla «Reservas internacionales del sistema bancario consolidado (desde 2013)»:

```sql
select anio, sector, mes, dato, valor, preliminar
from 'datos/macroeconomico/monetario/reservas_internacionales_sistema_bancario_consolidado/reservas_2013.parquet'
where variable = 'netos'
order by all;
```

Comprobar la relación Reservas o activos externos netos = Reservas o activos externos brutos − Obligaciones externas:

```sql
with t as (
  pivot (select anio, sector, mes, dato, variable, valor
         from 'datos/macroeconomico/monetario/reservas_internacionales_sistema_bancario_consolidado/reservas_2013.parquet')
  on variable using first(valor)
)
select anio, sector, mes, dato, netos as publicado, brutos - obligaciones as calculado
from t
order by anio, sector, mes, dato;
```

## Contenido de las tablas

### Reservas internacionales del sistema bancario consolidado (1990–2012)

Archivo [`reservas_1990_2012.parquet`](reservas_1990_2012.parquet), con 1836 valores de 1996 a 2012. Cada valor se identifica por `anio`, `mes`, `variable`, `sector`, `dato`.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año. |
| `variable` | string | Partida del cuadro. Su nombre y tipo están en la lista de partidas (`x-variables`). |
| `sector` | string | Desglose de la partida por `sector`. Sus valores se listan debajo. |
| `mes` | integer | Mes (1 = enero, 12 = diciembre). |
| `dato` | string | Desglose por `dato`, que en la hoja va en las columnas. Sus valores se listan debajo. |
| `valor` | number | Valor publicado en la unidad del paquete. |
| `preliminar` | boolean | La fuente marca el año como preliminar. |

Valores de `sector`: `bcb` (Banco Central de Bolivia), `bancos` (Bancos comerciales), `total` (Total).

Valores de `dato`: `saldo` (Saldo a fin de periodo).

Notas de la fuente:

- El total incluye Reservas Netas, Reservas Brutas y Obligaciones de Bancos Especializados
- Por recomendación de una Misión de Salvaguardas del FMI , a partir del 30 de junio 2003 se excluyen los Pesos Andinos de los Activos Internacionales de Reserva, que pasan a formar parte de Otros Activos.
- El incremento de RIN del BCB y la reducción del crédito interno neto (CIN) total y al SPNF en fecha 19 de enero 2006, corresponden al registro de la condonación de la deuda con el FMI en el marco de la

#### Partidas

| Nombre | Variable | Tipo | `sector` | Notas |
| --- | --- | --- | --- | --- |
| Reservas o activos externos netos | `netos` | total o saldo | Banco Central de Bolivia, Bancos comerciales, Total |  |
| Reservas o activos externos brutos | `brutos` | partida | Banco Central de Bolivia, Bancos comerciales, Total |  |
| Obligaciones externas | `obligaciones` | partida | Banco Central de Bolivia, Bancos comerciales, Total |  |

#### Relaciones entre partidas

Cada relación se comprobó con los valores publicados.

- Reservas o activos externos netos = Reservas o activos externos brutos − Obligaciones externas. No se cumple en 1 de 612 casos: 1997 (Total, mes 8, Saldo a fin de periodo): publicado 820,9, calculado 821,1.
  Fórmula: `netos = brutos - obligaciones`
- Total = Banco Central de Bolivia + Bancos comerciales. Vale para cada partida, entre sus valores de `sector`. No se cumple en 9 de 612 casos: 1996 (Reservas o activos externos brutos, mes 7, Saldo a fin de periodo): publicado 751, calculado 1.115,1; 1996 (Reservas o activos externos brutos, mes 8, Saldo a fin de periodo): publicado 765,6, calculado 1.136,1; 1996 (Reservas o activos externos brutos, mes 9, Saldo a fin de periodo): publicado 773,7, calculado 1.147; 1996 (Reservas o activos externos netos, mes 7, Saldo a fin de periodo): publicado 179,7, calculado 591,7; 1996 (Reservas o activos externos netos, mes 8, Saldo a fin de periodo): publicado 207,2, calculado 607,8; y 4 más.
  Fórmula: `total = bcb + bancos`

### Reservas internacionales del sistema bancario consolidado (1990–2012): cifras anuales

Archivo [`reservas_1990_2012_anual.parquet`](reservas_1990_2012_anual.parquet), con 54 valores de 1990 a 1995. Cada valor se identifica por `anio`, `variable`, `sector`, `dato`.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año. |
| `variable` | string | Partida del cuadro. Su nombre y tipo están en la lista de partidas (`x-variables`). |
| `sector` | string | Desglose de la partida por `sector`. Sus valores se listan debajo. |
| `dato` | string | Desglose por `dato`, que en la hoja va en las columnas. Sus valores se listan debajo. |
| `valor` | number | Valor publicado en la unidad del paquete. |
| `preliminar` | boolean | La fuente marca el año como preliminar. |

Valores de `sector`: `bcb` (Banco Central de Bolivia), `bancos` (Bancos comerciales), `total` (Total).

Valores de `dato`: `saldo` (Saldo a fin de periodo).

Notas de la fuente:

- El total incluye Reservas Netas, Reservas Brutas y Obligaciones de Bancos Especializados
- Por recomendación de una Misión de Salvaguardas del FMI , a partir del 30 de junio 2003 se excluyen los Pesos Andinos de los Activos Internacionales de Reserva, que pasan a formar parte de Otros Activos.
- El incremento de RIN del BCB y la reducción del crédito interno neto (CIN) total y al SPNF en fecha 19 de enero 2006, corresponden al registro de la condonación de la deuda con el FMI en el marco de la

#### Partidas

| Nombre | Variable | Tipo | `sector` | Notas |
| --- | --- | --- | --- | --- |
| Reservas o activos externos netos | `netos` | total o saldo | Banco Central de Bolivia, Bancos comerciales, Total |  |
| Reservas o activos externos brutos | `brutos` | partida | Banco Central de Bolivia, Bancos comerciales, Total |  |
| Obligaciones externas | `obligaciones` | partida | Banco Central de Bolivia, Bancos comerciales, Total |  |

#### Relaciones entre partidas

Cada relación se comprobó con los valores publicados.

- Reservas o activos externos netos = Reservas o activos externos brutos − Obligaciones externas. Se cumple en los 18 casos con datos.
  Fórmula: `netos = brutos - obligaciones`
- Total = Banco Central de Bolivia + Bancos comerciales. Vale para cada partida, entre sus valores de `sector`. No se cumple en 4 de 18 casos: 1990 (Reservas o activos externos brutos, Saldo a fin de periodo): publicado 426,6, calculado 424,8; 1990 (Reservas o activos externos netos, Saldo a fin de periodo): publicado 157,1, calculado 156,8; 1990 (Obligaciones externas, Saldo a fin de periodo): publicado 269,6, calculado 268; 1991 (Reservas o activos externos netos, Saldo a fin de periodo): publicado 210,9, calculado 210,7.
  Fórmula: `total = bcb + bancos`

### Reservas internacionales del sistema bancario consolidado (desde 2013)

Archivo [`reservas_2013.parquet`](reservas_2013.parquet), con 250 valores de 2013 a 2014. Cada valor se identifica por `anio`, `mes`, `variable`, `sector`, `dato`.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año. |
| `variable` | string | Partida del cuadro. Su nombre y tipo están en la lista de partidas (`x-variables`). |
| `sector` | string | Desglose de la partida por `sector`. Sus valores se listan debajo. |
| `mes` | integer | Mes (1 = enero, 12 = diciembre). |
| `dato` | string | Desglose por `dato`, que en la hoja va en las columnas. Sus valores se listan debajo. |
| `valor` | number | Valor publicado en la unidad del paquete. |
| `preliminar` | boolean | La fuente marca el año como preliminar. |

Valores de `sector`: `bcb` (Banco Central de Bolivia), `eif_bancaria` (Entidades de intermediación financiera bancarias), `eif_no_bancaria` (Entidades de intermediación financiera no bancarias), `firp` (Fondo para la Revolución Industrial y Productiva (FINPRO)), `total` (Total).

Valores de `dato`: `saldo` (Saldo a fin de periodo).

#### Partidas

| Nombre | Variable | Tipo | `sector` | Notas |
| --- | --- | --- | --- | --- |
| Reservas o activos externos netos | `netos` | total o saldo | Banco Central de Bolivia, Entidades de intermediación financiera bancarias, Entidades de intermediación financiera no bancarias, Fondo para la Revolución Industrial y Productiva (FINPRO), Total |  |
| Reservas o activos externos brutos | `brutos` | partida | Banco Central de Bolivia, Entidades de intermediación financiera bancarias, Entidades de intermediación financiera no bancarias, Fondo para la Revolución Industrial y Productiva (FINPRO), Total |  |
| Obligaciones externas | `obligaciones` | partida | Banco Central de Bolivia, Entidades de intermediación financiera bancarias, Entidades de intermediación financiera no bancarias, Fondo para la Revolución Industrial y Productiva (FINPRO), Total |  |

#### Relaciones entre partidas

Cada relación se comprobó con los valores publicados.

- Reservas o activos externos netos = Reservas o activos externos brutos − Obligaciones externas. Se cumple en los 88 casos con datos.
  Fórmula: `netos = brutos - obligaciones`
- Total = Banco Central de Bolivia + Entidades de intermediación financiera bancarias + Entidades de intermediación financiera no bancarias + Fondo para la Revolución Industrial y Productiva (FINPRO). Vale para cada partida, entre sus valores de `sector`. Se cumple en los 57 casos con datos.
  Fórmula: `total = bcb + eif_bancaria + eif_no_bancaria + firp`

## De dónde viene

Es el cuadro `c01040501` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01040501.htm). La fuente lo actualizó el 2026-09-30 y se descargó el 2026-11-29.

El cuadro cita:

- Fuente: Banco Central de Bolivia (BCB).

Las partidas, relaciones y notas están declaradas en `codigo/modelos/c01040501.yaml` y se leen con `codigo/extraccion/modelo.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
