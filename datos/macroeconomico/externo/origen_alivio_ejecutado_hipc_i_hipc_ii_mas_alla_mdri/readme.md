# Origen del alivio ejecutado HIPC i, HIPC ii, más allá y MDRI

## Qué es

Datos de 1998 a 2025, en miles de dólares. Cuadro contable en una tabla, con partidas y relaciones comprobadas con los valores publicados.

|  |  |
| --- | --- |
| Periodo | 1998–2025, anual |
| Unidad | En miles de dólares |
| Territorio más detallado | nacional |
| Tema | macroeconómico / externo / deuda externa |

### Tablas

- **Alivio de deuda ejecutado por programa y acreedor** ([`alivio.parquet`](alivio.parquet), 1998–2025). Alivio de deuda externa ejecutado en los programas HIPC I, HIPC II, Más allá del HIPC y MDRI, por acreedor, en miles de dólares. Cada valor se publica como capital, interés y total.

### Notas de la fuente

- HIPC: Iniciativa de Alivio de la Deuda Externa para países altamente endeudados (HIPC I y HIPC II); Países Pobres Altamente Endeudados por sus siglas en inglés: Highly Indebted Poor Countries. MÁS ALLÁ: Iniciativas y enfoques que van más allá de la Iniciativa para los Países Pobres Altamente Endeudados (HIPC). MDRI: Iniciativa para la Reducción de la Deuda Multilateral, Multilateral Debt Relief Initiative en inglés.
- HIPC: Iniciativa de Alivio de la Deuda Externa para países altamente endeudados (HIPC I e HIPC II); Países Pobres Altamente Endeudados por sus siglas en inglés: Highly Indebted Poor Countries. MÁS ALLÁ: Iniciativas y enfoques que van más allá de la Iniciativa para los Países Pobres Altamente Endeudados (HIPC). MDRI: Iniciativa para la Reducción de la Deuda Multilateral, Multilateral Debt Relief Initiative en inglés.

## Cómo usarlo

- Cuadro contable: sus partidas no forman un árbol de sumas. Hay saldos con signo, resultados en cadena y detalles parciales; use las relaciones declaradas en cada tabla.
- Cada tabla tiene su propio archivo parquet. No combine tablas distintas: usan metodologías o estructuras diferentes.
- Cada fila es un valor identificado por `anio`, `variable` y las demás columnas de `primaryKey`. Fije o agrupe todas esas columnas en cada consulta.
- Para sumar o descomponer, use las relaciones de la tabla (expresiones SQL válidas sobre la tabla pivotada por `variable`, como muestran las consultas de ejemplo).
- Tipo de cada variable: «partida» no se descompone en el cuadro; «total o saldo» se obtiene de otras partidas (el paquete guarda el valor publicado); «detalle parcial» cubre solo parte de su total; «indicador» es un cociente o porcentaje y no se suma.

### Advertencias

- En «Alivio de deuda ejecutado por programa y acreedor», la relación Total = Capital + Interés no se cumple en 2022, 2024 y 2025. Es una diferencia de la fuente; el paquete conserva los valores publicados.
- En «Alivio de deuda ejecutado por programa y acreedor», la relación Acreedores bilaterales = Club de París + Fuera del Club de París no se cumple en 2012, 2014, 2024 y 2025. Es una diferencia de la fuente; el paquete conserva los valores publicados.
- En «Alivio de deuda ejecutado por programa y acreedor», la relación Club de París = Alemania + Austria + Bélgica + Brasil + Canadá + Dinamarca + España + Estados Unidos + Francia + Holanda + Inglaterra + Italia + Japón + Suecia no se cumple en 2012 y 2022. Es una diferencia de la fuente; el paquete conserva los valores publicados.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Acreedores multilaterales» en la tabla «Alivio de deuda ejecutado por programa y acreedor»:

```sql
select anio, programa, componente, valor, preliminar
from 'datos/macroeconomico/externo/origen_alivio_ejecutado_hipc_i_hipc_ii_mas_alla_mdri/alivio.parquet'
where variable = 'multilaterales'
order by all;
```

Comprobar la relación Acreedores multilaterales = BID + IDA + FMI + CAF + Otros acreedores multilaterales:

```sql
with t as (
  pivot (select anio, programa, componente, variable, valor
         from 'datos/macroeconomico/externo/origen_alivio_ejecutado_hipc_i_hipc_ii_mas_alla_mdri/alivio.parquet')
  on variable using first(valor)
)
select anio, programa, componente, multilaterales as publicado, bid + ida + fmi + caf + multilaterales_otros as calculado
from t
order by anio, programa, componente;
```

## Contenido de las tablas

### Alivio de deuda ejecutado por programa y acreedor

Archivo [`alivio.parquet`](alivio.parquet), con 7304 valores de 1998 a 2025. Los años 2022, 2023, 2024 y 2025 son preliminares. Cada valor se identifica por `anio`, `variable`, `programa`, `componente`.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año. |
| `variable` | string | Partida del cuadro. Su nombre y tipo están en la lista de partidas (`x-variables`). |
| `programa` | string | Desglose de la partida por `programa`. Sus valores se listan debajo. |
| `componente` | string | Desglose por `componente`, que en la hoja va en las columnas. Sus valores se listan debajo. |
| `valor` | number | Valor publicado en la unidad del paquete. |
| `preliminar` | boolean | La fuente marca el año como preliminar. |

Valores de `programa`: `hipc1` (HIPC I), `hipc2` (HIPC II), `mas_alla` (Más allá del HIPC), `mdri` (MDRI), `todos` (Todos los programas).

Valores de `componente`: `Capital`, `Interes` (Interés), `Total`.

Notas de la fuente:

- El BCB no publicó la desagregación por país del Alivio Bilateral, por tanto se actualizó sólo el total Bilaterales.

#### Partidas

| Nombre | Variable | Tipo | `programa` | Notas |
| --- | --- | --- | --- | --- |
| Acreedores multilaterales | `multilaterales` | total o saldo | HIPC I, HIPC II, Más allá del HIPC, MDRI |  |
| BID | `bid` | partida | HIPC I, HIPC II, Más allá del HIPC, MDRI |  |
| IDA | `ida` | partida | HIPC I, HIPC II, Más allá del HIPC, MDRI |  |
| FMI | `fmi` | partida | HIPC I, HIPC II, Más allá del HIPC, MDRI |  |
| CAF | `caf` | partida | HIPC I, HIPC II, Más allá del HIPC |  |
| Otros acreedores multilaterales | `multilaterales_otros` | partida | HIPC I, HIPC II, Más allá del HIPC |  |
| Acreedores bilaterales | `bilaterales` | total o saldo | HIPC I, HIPC II, Más allá del HIPC |  |
| Club de París | `club_paris` | total o saldo | HIPC I, HIPC II, Más allá del HIPC |  |
| Alemania | `alemania` | partida | HIPC I, HIPC II, Más allá del HIPC |  |
| Austria | `austria` | partida | HIPC I, HIPC II, Más allá del HIPC |  |
| Bélgica | `belgica` | partida | HIPC I, HIPC II, Más allá del HIPC |  |
| Brasil | `brasil` | partida | HIPC I, HIPC II, Más allá del HIPC |  |
| Canadá | `canada` | partida | HIPC I, HIPC II, Más allá del HIPC |  |
| Dinamarca | `dinamarca` | partida | HIPC I, HIPC II, Más allá del HIPC |  |
| España | `espana` | partida | HIPC I, HIPC II, Más allá del HIPC |  |
| Estados Unidos | `estados_unidos` | partida | HIPC I, HIPC II, Más allá del HIPC |  |
| Francia | `francia` | partida | HIPC I, HIPC II, Más allá del HIPC |  |
| Holanda | `holanda` | partida | HIPC I, HIPC II, Más allá del HIPC |  |
| Inglaterra | `inglaterra` | partida | HIPC I, HIPC II, Más allá del HIPC |  |
| Italia | `italia` | partida | HIPC I, HIPC II, Más allá del HIPC |  |
| Japón | `japon` | partida | HIPC I, HIPC II, Más allá del HIPC |  |
| Suecia | `suecia` | partida | HIPC I, HIPC II, Más allá del HIPC |  |
| Otros acreedores del Club de París | `club_paris_otros` | partida | HIPC I, HIPC II, Más allá del HIPC | La fuente publica esta fila en negrita bajo el Club de París, pero no entra en su suma: el total del Club de París es la suma de los países listados. |
| Fuera del Club de París | `no_club_paris` | total o saldo | HIPC I, HIPC II, Más allá del HIPC |  |
| China | `china` | partida | HIPC I, HIPC II, Más allá del HIPC |  |
| Taiwán | `taiwan` | partida | HIPC I, HIPC II, Más allá del HIPC |  |
| Total de alivio | `total` | total o saldo | HIPC I, HIPC II, Más allá del HIPC, MDRI, Todos los programas |  |

#### Relaciones entre partidas

Cada relación se comprobó con los valores publicados.

- Total = Capital + Interés. Vale para cada partida, entre sus valores de `componente`. No se cumple en 3 de 2432 casos: 2022 (España, Más allá del HIPC): publicado 0, calculado 1,9; 2024 (BID, HIPC I): publicado 0,2, calculado 0; 2025 (BID, HIPC I): publicado 0,2, calculado 0.
  Fórmula: `Total = Capital + Interes`
- Acreedores multilaterales = BID + IDA + FMI + CAF + Otros acreedores multilaterales. Se cumple en los 334 casos con datos.
  Fórmula: `multilaterales = bid + ida + fmi + caf + multilaterales_otros`
- Acreedores bilaterales = Club de París + Fuera del Club de París. No se cumple en 9 de 252 casos: 2012 (Más allá del HIPC, Capital): publicado 39,5, calculado 44,8; 2012 (Más allá del HIPC, Interés): publicado 7,6, calculado 8,9; 2012 (Más allá del HIPC, Total): publicado 47,1, calculado 53,7; 2014 (Más allá del HIPC, Capital): publicado 44,5, calculado 44,7; 2014 (Más allá del HIPC, Total): publicado 54,1, calculado 54,3; y 4 más.
  Fórmula: `bilaterales = club_paris + no_club_paris`
- Club de París = Alemania + Austria + Bélgica + Brasil + Canadá + Dinamarca + España + Estados Unidos + Francia + Holanda + Inglaterra + Italia + Japón + Suecia. No se cumple en 4 de 252 casos: 2012 (HIPC I, Capital): publicado 21,1, calculado 15,8; 2012 (HIPC I, Interés): publicado 10,7, calculado 9,5; 2012 (HIPC I, Total): publicado 31,8, calculado 25,2; 2022 (Más allá del HIPC, Total): publicado 31,2, calculado 29,3.
  Fórmula: `club_paris = alemania + austria + belgica + brasil + canada + dinamarca + espana + estados_unidos + francia + holanda + inglaterra + italia + japon + suecia`
- Fuera del Club de París = China + Taiwán. Se cumple en los 252 casos con datos.
  Fórmula: `no_club_paris = china + taiwan`
- Total de alivio = Acreedores multilaterales + Acreedores bilaterales. Se cumple en los 252 casos con datos.
  Fórmula: `total = multilaterales + bilaterales`
- Todos los programas = HIPC I + HIPC II + Más allá del HIPC + MDRI. Vale para cada partida, entre sus valores de `programa`. Solo para «Total de alivio». Se cumple en los 84 casos con datos.
  Fórmula: `todos = hipc1 + hipc2 + mas_alla + mdri`

## De dónde viene

Es el cuadro `c01020403` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01020403.htm). La fuente lo actualizó el 2026-09-30 y se descargó el 2026-11-29.

El cuadro cita:

- Fuente: Banco Central de Bolivia (BCB).

Las partidas, relaciones y notas están declaradas en `codigo/modelos/c01020403.yaml` y se leen con `codigo/extraccion/modelo.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
