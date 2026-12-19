# Padrón de contribuyentes por régimen y departamento

## Qué es

Datos de 1990 a 2024, en número de contribuyentes. Cuadro contable en una tabla, con partidas y relaciones comprobadas con los valores publicados.

|  |  |
| --- | --- |
| Periodo | 1990–2024, anual |
| Unidad | En número de contribuyentes |
| Territorio más detallado | departamento |
| Tema | macroeconómico / fiscal / recaudaciones renta interna |

### Tablas

- **Padrón de contribuyentes por régimen y departamento** ([`padron.parquet`](padron.parquet), 1990–2024). Contribuyentes registrados en el Servicio de Impuestos Nacionales por departamento y régimen tributario (Graco, general, simplificado, integrado, agropecuario), con la tasa de crecimiento anual de cada departamento.

### Notas de la fuente

- Nota: Detalle del total de contribuyentes vigentes con movimiento inscritos en el padrón. El crecimiento 2005 no es posible medirlo en relación con la gestión 2004 debido al cambio del RUC al NIT, por lo que el crecimiento es calculado en relación con los contribuyentes con NIT al 31 de enero de 2005, el mismo que alcanzó a 146,159 contribuyentes.

## Cómo usarlo

- Cuadro contable: sus partidas no forman un árbol de sumas. Hay saldos con signo, resultados en cadena y detalles parciales; use las relaciones declaradas en cada tabla.
- Cada tabla tiene su propio archivo parquet. No combine tablas distintas: usan metodologías o estructuras diferentes.
- Cada fila es un valor identificado por `anio`, `variable` y las demás columnas de `primaryKey`. Fije o agrupe todas esas columnas en cada consulta.
- Para sumar o descomponer, use las relaciones de la tabla (expresiones SQL válidas sobre la tabla pivotada por `variable`, como muestran las consultas de ejemplo).
- Tipo de cada variable: «partida» no se descompone en el cuadro; «total o saldo» se obtiene de otras partidas (el paquete guarda el valor publicado); «detalle parcial» cubre solo parte de su total; «indicador» es un cociente o porcentaje y no se suma.

### Advertencias

- En «Padrón de contribuyentes por régimen y departamento», la relación Todos los regímenes = Grandes contribuyentes (Graco) + Régimen general (en el total nacional, «Resto») + Régimen simplificado + Sistema tributario integrado + Régimen agropecuario unificado + Sectorial hidrocarburos no se cumple de 2006 a 2009. Es una diferencia de la fuente; el paquete conserva los valores publicados.
- En «Padrón de contribuyentes por régimen y departamento», la relación Total nacional = La Paz + Cochabamba + Santa Cruz + Chuquisaca + Oruro + Tarija + Potosí + Beni + Pando no se cumple en 2010 y 2011. Es una diferencia de la fuente; el paquete conserva los valores publicados.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Número de contribuyentes» en la tabla «Padrón de contribuyentes por régimen y departamento»:

```sql
select anio, departamento, regimen, valor, preliminar
from 'datos/macroeconomico/fiscal/padron_contribuyentes_regimen_departamento/padron.parquet'
where variable = 'contribuyentes'
order by all;
```

Comprobar la relación Todos los regímenes = Grandes contribuyentes (Graco) + Régimen general (en el total nacional, «Resto») + Régimen simplificado + Sistema tributario integrado + Régimen agropecuario unificado + Sectorial hidrocarburos:

```sql
with t as (
  pivot (select anio, departamento, regimen, valor
         from 'datos/macroeconomico/fiscal/padron_contribuyentes_regimen_departamento/padron.parquet'
         where variable = 'contribuyentes')
  on regimen using first(valor)
)
select anio, departamento, total as publicado, graco + general + simplificado + integrado + agropecuario + sectorial_hidrocarburos as calculado
from t
order by anio, departamento;
```

## Contenido de las tablas

### Padrón de contribuyentes por régimen y departamento

Archivo [`padron.parquet`](padron.parquet), con 2495 valores de 1990 a 2024. Los años 2021, 2022, 2023 y 2024 son preliminares. Cada valor se identifica por `anio`, `variable`, `departamento`, `regimen`.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año. |
| `variable` | string | Partida del cuadro. Su nombre y tipo están en la lista de partidas (`x-variables`). |
| `departamento` | string | Desglose de la partida por `departamento`. Sus valores se listan debajo. |
| `regimen` | string | Desglose de la partida por `regimen`. Sus valores se listan debajo. |
| `valor` | number | Valor publicado en la unidad del paquete. |
| `preliminar` | boolean | La fuente marca el año como preliminar. |

Valores de `departamento`: `la_paz` (La Paz), `cochabamba` (Cochabamba), `santa_cruz` (Santa Cruz), `chuquisaca` (Chuquisaca), `oruro` (Oruro), `tarija` (Tarija), `potosi` (Potosí), `beni` (Beni), `pando` (Pando), `nacional` (Total nacional).

Valores de `regimen`: `total` (Todos los regímenes), `graco` (Grandes contribuyentes (Graco)), `general` (Régimen general (en el total nacional, «Resto»)), `simplificado` (Régimen simplificado), `integrado` (Sistema tributario integrado), `agropecuario` (Régimen agropecuario unificado), `sectorial_hidrocarburos` (Sectorial hidrocarburos).

Notas de la fuente:

- En las gestiones 2006-2011 se incluye la Sectorial Hidrocarburos

#### Partidas

| Nombre | Variable | Tipo | `departamento` | `regimen` | Notas |
| --- | --- | --- | --- | --- | --- |
| Número de contribuyentes | `contribuyentes` | partida | La Paz, Cochabamba, Santa Cruz, Chuquisaca, Oruro, Tarija, Potosí, Beni, Pando, Total nacional | Todos los regímenes, Grandes contribuyentes (Graco), Régimen general (en el total nacional, «Resto»), Régimen simplificado, Sistema tributario integrado, Régimen agropecuario unificado, Sectorial hidrocarburos |  |
| Tasa de crecimiento anual (%) | `tasa_crecimiento` | indicador | La Paz, Cochabamba, Santa Cruz, Chuquisaca, Oruro, Tarija, Potosí, Beni, Pando, Total nacional | Todos los regímenes |  |
| Total de contribuyentes según la suma por régimen | `contribuyentes_por_regimen` | partida | Total nacional | Todos los regímenes |  |

#### Relaciones entre partidas

Cada relación se comprobó con los valores publicados.

- Todos los regímenes = Grandes contribuyentes (Graco) + Régimen general (en el total nacional, «Resto») + Régimen simplificado + Sistema tributario integrado + Régimen agropecuario unificado + Sectorial hidrocarburos. Vale para cada partida, entre sus valores de `regimen`. Solo para «Número de contribuyentes». No se cumple en 4 de 334 casos: 2006 (Total nacional): publicado 246.629, calculado 246.518; 2007 (Total nacional): publicado 275.264, calculado 275.160; 2008 (Total nacional): publicado 252.093, calculado 252.003; 2009 (Total nacional): publicado 274.876, calculado 274.791.
  Fórmula: `total = graco + general + simplificado + integrado + agropecuario + sectorial_hidrocarburos`
- Total nacional = La Paz + Cochabamba + Santa Cruz + Chuquisaca + Oruro + Tarija + Potosí + Beni + Pando. Vale para cada partida, entre sus valores de `departamento`. Solo para «Número de contribuyentes». No se cumple en 2 de 210 casos: 2010 (Régimen general (en el total nacional, «Resto»)): publicado 219.383, calculado 219.302; 2011 (Régimen general (en el total nacional, «Resto»)): publicado 255.133, calculado 255.040.
  Fórmula: `nacional = la_paz + cochabamba + santa_cruz + chuquisaca + oruro + tarija + potosi + beni + pando`

## De dónde viene

Es el cuadro `c01030405` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01030405.htm). La fuente lo actualizó el 2025-08-25 y se descargó el 2026-11-29.

El cuadro cita:

- Fuente: Elaborado por UDAPE con datos del Servicio de Impuestos Nacionales (SIN).

Las partidas, relaciones y notas están declaradas en `codigo/modelos/c01030405.yaml` y se leen con `codigo/extraccion/modelo.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
