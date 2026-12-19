# Asignación de recursos HIPC ii según departamento

## Qué es

Datos de 2001 a 2013, en millones de bolivianos. Cuadro contable en una tabla, con partidas y relaciones comprobadas con los valores publicados.

|  |  |
| --- | --- |
| Periodo | 2001–2013, anual |
| Unidad | En millones de bolivianos |
| Territorio más detallado | departamento |
| Tema | macroeconómico / externo / deuda externa |

### Tablas

- **Asignación de recursos HIPC II por departamento y sector** ([`hipc_ii.parquet`](hipc_ii.parquet), 2001–2013). Recursos del alivio HIPC II asignados a cada departamento, en millones de bolivianos: saldo inicial, desembolsos, recursos disponibles y gastos en salud, educación e infraestructura, y la proporción gastada. Bolivia es la suma de los departamentos.

### Notas de la fuente

- Nota: Las sumas no igualan debido a las correcciones de tipo de cambio. Se convierte de UFV a Bolivianos al tipo de cambio promedio del mes de UFV y al tipo de cambio contable del dólar.

## Cómo usarlo

- Cuadro contable: sus partidas no forman un árbol de sumas. Hay saldos con signo, resultados en cadena y detalles parciales; use las relaciones declaradas en cada tabla.
- Cada tabla tiene su propio archivo parquet. No combine tablas distintas: usan metodologías o estructuras diferentes.
- Cada fila es un valor identificado por `anio`, `variable` y las demás columnas de `primaryKey`. Fije o agrupe todas esas columnas en cada consulta.
- Para sumar o descomponer, use las relaciones de la tabla (expresiones SQL válidas sobre la tabla pivotada por `variable`, como muestran las consultas de ejemplo).
- Tipo de cada variable: «partida» no se descompone en el cuadro; «total o saldo» se obtiene de otras partidas (el paquete guarda el valor publicado); «detalle parcial» cubre solo parte de su total; «indicador» es un cociente o porcentaje y no se suma.

### Advertencias

- En «Asignación de recursos HIPC II por departamento y sector», la relación Recursos disponibles = Saldo inicial + Desembolsos no se cumple en 2013. Es una diferencia de la fuente; el paquete conserva los valores publicados.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Saldo inicial» en la tabla «Asignación de recursos HIPC II por departamento y sector»:

```sql
select anio, sector, departamento, valor, preliminar
from 'datos/macroeconomico/externo/asignacion_recursos_hipc_ii_departamento/hipc_ii.parquet'
where variable = 'saldo_inicial'
order by all;
```

Comprobar la relación Recursos disponibles = Saldo inicial + Desembolsos:

```sql
with t as (
  pivot (select anio, departamento, variable, valor
         from 'datos/macroeconomico/externo/asignacion_recursos_hipc_ii_departamento/hipc_ii.parquet'
         where sector = 'total')
  on variable using first(valor)
)
select anio, departamento, recursos_disponibles as publicado, saldo_inicial + desembolsos as calculado
from t
order by anio, departamento;
```

## Contenido de las tablas

### Asignación de recursos HIPC II por departamento y sector

Archivo [`hipc_ii.parquet`](hipc_ii.parquet), con 1820 valores de 2001 a 2013. Cada valor se identifica por `anio`, `variable`, `sector`, `departamento`.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año. |
| `variable` | string | Partida del cuadro. Su nombre y tipo están en la lista de partidas (`x-variables`). |
| `sector` | string | Desglose de la partida por `sector`. Sus valores se listan debajo. |
| `departamento` | string | Desglose por `departamento`, que en la hoja va en las columnas. Sus valores se listan debajo. |
| `valor` | number | Valor publicado en la unidad del paquete. |
| `preliminar` | boolean | La fuente marca el año como preliminar. |

Valores de `sector`: `total` (Total), `salud` (Salud), `educacion` (Educación), `infraestructura` (Infraestructura).

Valores de `departamento`: `beni` (Beni), `chuquisaca` (Chuquisaca), `cochabamba` (Cochabamba), `la_paz` (La Paz), `oruro` (Oruro), `pando` (Pando), `potosi` (Potosí), `santa_cruz` (Santa Cruz), `tarija` (Tarija), `total` (Bolivia).

#### Partidas

| Nombre | Variable | Tipo | `sector` | Notas |
| --- | --- | --- | --- | --- |
| Saldo inicial | `saldo_inicial` | partida | Total |  |
| Desembolsos | `desembolsos` | partida | Total |  |
| Recursos disponibles | `recursos_disponibles` | total o saldo | Total, Salud, Educación, Infraestructura |  |
| Gastos | `gastos` | partida | Total, Salud, Educación, Infraestructura |  |
| Gastos como porcentaje de los recursos disponibles | `relacion_gastos_recursos` | indicador | Total, Salud, Educación, Infraestructura |  |

#### Relaciones entre partidas

Cada relación se comprobó con los valores publicados.

- Recursos disponibles = Saldo inicial + Desembolsos. Solo para «Total». No se cumple en 1 de 130 casos: 2013 (Oruro): publicado 39,1, calculado 38,9.
  Fórmula: `recursos_disponibles = saldo_inicial + desembolsos`
- Total = Salud + Educación + Infraestructura. Vale para cada partida, entre sus valores de `sector`. Solo para «Recursos disponibles». Se cumple en los 130 casos con datos.
  Fórmula: `total = salud + educacion + infraestructura`
- Total = Salud + Educación + Infraestructura. Vale para cada partida, entre sus valores de `sector`. Solo para «Gastos». Se cumple en los 130 casos con datos.
  Fórmula: `total = salud + educacion + infraestructura`
- Gastos como porcentaje de los recursos disponibles = 100 × Gastos / Recursos disponibles. Se cumple en los 520 casos con datos.
  Fórmula: `relacion_gastos_recursos = 100 * gastos / recursos_disponibles`
- Bolivia = Chuquisaca + La Paz + Cochabamba + Oruro + Potosí + Tarija + Santa Cruz + Beni + Pando. Vale para cada partida, entre sus valores de `departamento`. Solo para «Gastos», «Total». Se cumple en los 13 casos con datos.
  Fórmula: `total = chuquisaca + la_paz + cochabamba + oruro + potosi + tarija + santa_cruz + beni + pando`
- Bolivia = Chuquisaca + La Paz + Cochabamba + Oruro + Potosí + Tarija + Santa Cruz + Beni + Pando. Vale para cada partida, entre sus valores de `departamento`. Solo para «Desembolsos», «Total». Se cumple en los 13 casos con datos.
  Fórmula: `total = chuquisaca + la_paz + cochabamba + oruro + potosi + tarija + santa_cruz + beni + pando`

## De dónde viene

Es el cuadro `c01020404` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01020404.htm). La fuente lo actualizó el 2025-03-05 y se descargó el 2026-11-29.

El cuadro cita:

- Fuente: Ministerio de Economía y Finanzas Públicas (MEFP).

Las partidas, relaciones y notas están declaradas en `codigo/modelos/c01020404.yaml` y se leen con `codigo/extraccion/modelo.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
