# Stock de la deuda pública interna del tesoro general de la nación

## Qué es

Datos de 1993 a 2025, en millones de dólares. Cuadro contable en una tabla, con partidas y relaciones comprobadas con los valores publicados.

|  |  |
| --- | --- |
| Periodo | 1993–2025, anual |
| Unidad | En millones de dólares |
| Territorio más detallado | nacional |
| Tema | macroeconómico / fiscal / stock de la deuda pública |

### Tablas

- **Stock de la deuda pública interna del TGN** ([`stock.parquet`](stock.parquet), 1993–2025). Saldo de la deuda interna del Tesoro al cierre de cada año, por acreedor (sector público y sector privado) e instrumento, más la deuda garantizada por el TGN.

### Notas de la fuente

- n.d.: No disponible.

## Cómo usarlo

- Cuadro contable: sus partidas no forman un árbol de sumas. Hay saldos con signo, resultados en cadena y detalles parciales; use las relaciones declaradas en cada tabla.
- Cada tabla tiene su propio archivo parquet. No combine tablas distintas: usan metodologías o estructuras diferentes.
- Cada fila es un valor identificado por `anio`, `variable` y las demás columnas de `primaryKey`. Fije o agrupe todas esas columnas en cada consulta.
- Para sumar o descomponer, use las relaciones de la tabla (expresiones SQL válidas sobre la tabla pivotada por `variable`, como muestran las consultas de ejemplo).
- Tipo de cada variable: «partida» no se descompone en el cuadro; «total o saldo» se obtiene de otras partidas (el paquete guarda el valor publicado); «detalle parcial» cubre solo parte de su total; «indicador» es un cociente o porcentaje y no se suma.

### Advertencias

- En «Stock de la deuda pública interna del TGN», la relación Deuda pública interna total = Deuda con el sector público + Deuda con el sector privado + Deuda garantizada por el TGN no se cumple en 1998, 1999, 2005, 2006, 2011 y 2012. Es una diferencia de la fuente; el paquete conserva los valores publicados.
- En «Stock de la deuda pública interna del TGN», la relación Deuda con el sector privado = Bonos en poder del sector privado + Letras C + Otra deuda con el sector privado + Deuda con fondos + Bonos del Tesoro extrabursátiles no se cumple en 1998 y 2001. Es una diferencia de la fuente; el paquete conserva los valores publicados.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Deuda con el sector público» en la tabla «Stock de la deuda pública interna del TGN»:

```sql
select anio, valor, preliminar
from 'datos/macroeconomico/fiscal/stock_deuda_publica_interna_tgn/stock.parquet'
where variable = 'sector_publico'
order by all;
```

Comprobar la relación Deuda pública interna total = Deuda con el sector público + Deuda con el sector privado + Deuda garantizada por el TGN:

```sql
with t as (
  pivot (select anio, variable, valor
         from 'datos/macroeconomico/fiscal/stock_deuda_publica_interna_tgn/stock.parquet')
  on variable using first(valor)
)
select anio, total as publicado, sector_publico + sector_privado + deuda_garantizada as calculado
from t
order by anio;
```

## Contenido de las tablas

### Stock de la deuda pública interna del TGN

Archivo [`stock.parquet`](stock.parquet), con 847 valores de 1993 a 2025. Los años 2020, 2021, 2022, 2023, 2024 y 2025 son preliminares. Cada valor se identifica por `anio`, `variable`.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año. |
| `variable` | string | Partida del cuadro. Su nombre y tipo están en la lista de partidas (`x-variables`). |
| `valor` | number | Valor publicado en la unidad del paquete. |
| `preliminar` | boolean | La fuente marca el año como preliminar. |

#### Partidas

| Nombre | Variable | Tipo | Notas |
| --- | --- | --- | --- |
| Deuda con el sector público | `sector_publico` | total o saldo |  |
| Deuda con el Banco Central de Bolivia | `bcb` | total o saldo |  |
| Letras y pagarés del BCB | `bcb_letras_pagares` | total o saldo |  |
| Letra A | `bcb_letra_a` | total o saldo |  |
| Letra A en moneda extranjera | `bcb_letra_a_me` | partida |  |
| Letra A en moneda nacional | `bcb_letra_a_mn` | partida |  |
| Letra A en UFV | `bcb_letra_a_ufv` | partida |  |
| Letra B | `bcb_letra_b` | total o saldo |  |
| Letra B en moneda extranjera | `bcb_letra_b_me` | partida |  |
| Letra B en moneda nacional | `bcb_letra_b_mn` | partida |  |
| Letra B en UFV | `bcb_letra_b_ufv` | partida |  |
| Otras letras y pagarés del BCB | `bcb_letras_otros` | partida |  |
| Créditos de liquidez del BCB | `bcb_creditos_liquidez` | partida |  |
| Bonos en poder del BCB | `bcb_bonos` | partida |  |
| Créditos de emergencia del BCB | `bcb_creditos_emergencia` | partida |  |
| Deuda con otras entidades del sector público | `sector_publico_otros` | partida |  |
| Deuda con el sector privado | `sector_privado` | total o saldo |  |
| Bonos en poder del sector privado | `privado_bonos` | total o saldo |  |
| Bonos en poder de las AFP | `privado_bonos_afp` | partida |  |
| Bonos C | `privado_bonos_c` | partida |  |
| Letras C | `privado_letras_c` | partida |  |
| Otra deuda con el sector privado | `privado_otros` | partida |  |
| Deuda con fondos | `privado_fondos` | partida |  |
| Bonos del Tesoro extrabursátiles | `privado_bonos_tesoro_extrabursatil` | partida |  |
| Deuda garantizada por el TGN | `deuda_garantizada` | partida |  |
| Deuda pública interna total | `total` | total o saldo |  |

#### Relaciones entre partidas

Cada relación se comprobó con los valores publicados.

- Deuda pública interna total = Deuda con el sector público + Deuda con el sector privado + Deuda garantizada por el TGN. No se cumple en 6 de 22 casos: 1998: publicado 1.142,1, calculado 1.147,5; 1999: publicado 1.343,3, calculado 1.358,6; 2005: publicado 2.968,4, calculado 2.968,1; 2006: publicado 3.042,8, calculado 3.043,1; 2011: publicado 4.603, calculado 4.815; y 1 más.
  Fórmula: `total = sector_publico + sector_privado + deuda_garantizada`
- Deuda con el sector público = Deuda con el Banco Central de Bolivia + Deuda con otras entidades del sector público. Se cumple en los 33 casos con datos.
  Fórmula: `sector_publico = bcb + sector_publico_otros`
- Deuda con el Banco Central de Bolivia = Letras y pagarés del BCB + Créditos de liquidez del BCB + Bonos en poder del BCB + Créditos de emergencia del BCB. Se cumple en los 33 casos con datos.
  Fórmula: `bcb = bcb_letras_pagares + bcb_creditos_liquidez + bcb_bonos + bcb_creditos_emergencia`
- Letras y pagarés del BCB = Letra A + Letra B + Otras letras y pagarés del BCB. Se cumple en los 33 casos con datos.
  Fórmula: `bcb_letras_pagares = bcb_letra_a + bcb_letra_b + bcb_letras_otros`
- Letra A = Letra A en moneda extranjera + Letra A en moneda nacional + Letra A en UFV. Se cumple en los 33 casos con datos.
  Fórmula: `bcb_letra_a = bcb_letra_a_me + bcb_letra_a_mn + bcb_letra_a_ufv`
- Letra B = Letra B en moneda extranjera + Letra B en moneda nacional + Letra B en UFV. Se cumple en los 33 casos con datos.
  Fórmula: `bcb_letra_b = bcb_letra_b_me + bcb_letra_b_mn + bcb_letra_b_ufv`
- Deuda con el sector privado = Bonos en poder del sector privado + Letras C + Otra deuda con el sector privado + Deuda con fondos + Bonos del Tesoro extrabursátiles. No se cumple en 2 de 33 casos: 1998: publicado 422,7, calculado 434,5; 2001: publicado 1.192,9, calculado 1.197,9.
  Fórmula: `sector_privado = privado_bonos + privado_letras_c + privado_otros + privado_fondos + privado_bonos_tesoro_extrabursatil`
- Bonos en poder del sector privado = Bonos en poder de las AFP + Bonos C. Se cumple en los 33 casos con datos.
  Fórmula: `privado_bonos = privado_bonos_afp + privado_bonos_c`

## De dónde viene

Es el cuadro `c01030901` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01030901.htm). La fuente lo actualizó el 2026-10-23 y se descargó el 2026-11-29.

El cuadro cita:

- Fuente: Ministerio de Economía y Finanzas Públicas (MEFP).

Las partidas, relaciones y notas están declaradas en `codigo/modelos/c01030901.yaml` y se leen con `codigo/extraccion/modelo.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
