# Programa SAFCI-Mi Salud: número de atenciones realizadas por lugar de atención, según departamento

## Qué es

Datos de 2013 a 2025. Cuadro contable en una tabla, con partidas y relaciones comprobadas con los valores publicados.

|  |  |
| --- | --- |
| Periodo | 2013–2025, anual |
| Unidad | No declarada por la fuente |
| Territorio más detallado | departamento |
| Tema | social / salud / servicios en salud |

### Tablas

- **Programa SAFCI-Mi Salud, atenciones por lugar de atención y departamento** ([`atenciones.parquet`](atenciones.parquet), 2013–2025). Número de atenciones del programa SAFCI-Mi Salud por departamento, en consultorio y en domicilio (visita familiar).

## Cómo usarlo

- Cuadro contable: sus partidas no forman un árbol de sumas. Hay saldos con signo, resultados en cadena y detalles parciales; use las relaciones declaradas en cada tabla.
- Cada tabla tiene su propio archivo parquet. No combine tablas distintas: usan metodologías o estructuras diferentes.
- Cada fila es un valor identificado por `anio`, `variable` y las demás columnas de `primaryKey`. Fije o agrupe todas esas columnas en cada consulta.
- Para sumar o descomponer, use las relaciones de la tabla (expresiones SQL válidas sobre la tabla pivotada por `variable`, como muestran las consultas de ejemplo).
- Tipo de cada variable: «partida» no se descompone en el cuadro; «total o saldo» se obtiene de otras partidas (el paquete guarda el valor publicado); «detalle parcial» cubre solo parte de su total; «indicador» es un cociente o porcentaje y no se suma.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Número de atenciones» en la tabla «Programa SAFCI-Mi Salud, atenciones por lugar de atención y departamento»:

```sql
select anio, lugar, departamento, valor, preliminar
from 'datos/social/salud/programa_safci_mi_salud_numero_atenciones_realizadas_lugar_atencion/atenciones.parquet'
where variable = 'atenciones'
order by all;
```

Comprobar la relación Total = Atención en consultorio + Atención en domicilio (visita familiar):

```sql
with t as (
  pivot (select anio, variable, departamento, lugar, valor
         from 'datos/social/salud/programa_safci_mi_salud_numero_atenciones_realizadas_lugar_atencion/atenciones.parquet')
  on lugar using first(valor)
)
select anio, variable, departamento, total as publicado, consultorio + domicilio as calculado
from t
order by anio, variable, departamento;
```

## Contenido de las tablas

### Programa SAFCI-Mi Salud, atenciones por lugar de atención y departamento

Archivo [`atenciones.parquet`](atenciones.parquet), con 380 valores de 2013 a 2025. Cada valor se identifica por `anio`, `variable`, `lugar`, `departamento`.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año. |
| `variable` | string | Partida del cuadro. Su nombre y tipo están en la lista de partidas (`x-variables`). |
| `lugar` | string | Desglose de la partida por `lugar`. Sus valores se listan debajo. |
| `departamento` | string | Desglose de la partida por `departamento`. Sus valores se listan debajo. |
| `valor` | number | Valor publicado en la unidad del paquete. |
| `preliminar` | boolean | La fuente marca el año como preliminar. |

Valores de `lugar`: `consultorio` (Atención en consultorio), `domicilio` (Atención en domicilio (visita familiar)), `total` (Total).

Valores de `departamento`: `chuquisaca` (Chuquisaca), `la_paz` (La Paz), `cochabamba` (Cochabamba), `oruro` (Oruro), `potosi` (Potosí), `tarija` (Tarija), `santa_cruz` (Santa Cruz), `beni` (Beni), `pando` (Pando), `total` (Total).

#### Partidas

| Nombre | Variable | Tipo | `lugar` | `departamento` | Notas |
| --- | --- | --- | --- | --- | --- |
| Número de atenciones | `atenciones` | partida | Atención en consultorio, Atención en domicilio (visita familiar), Total | Chuquisaca, La Paz, Cochabamba, Oruro, Potosí, Tarija, Santa Cruz, Beni, Pando, Total |  |

#### Relaciones entre partidas

Cada relación se comprobó con los valores publicados.

- Total = Atención en consultorio + Atención en domicilio (visita familiar). Vale para cada partida, entre sus valores de `lugar`. Se cumple en los 126 casos con datos.
  Fórmula: `total = consultorio + domicilio`
- Total = Chuquisaca + La Paz + Cochabamba + Oruro + Potosí + Tarija + Santa Cruz + Beni + Pando. Vale para cada partida, entre sus valores de `departamento`. Se cumple en los 35 casos con datos.
  Fórmula: `total = chuquisaca + la_paz + cochabamba + oruro + potosi + tarija + santa_cruz + beni + pando`

## De dónde viene

Es el cuadro `c03040203` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03040203.htm). La fuente lo actualizó el 2026-09-30 y se descargó el 2026-11-29.

El cuadro cita:

- Fuente: Ministerio de Salud y Deportes (MSyD).

Las partidas, relaciones y notas están declaradas en `codigo/modelos/c03040203.yaml` y se leen con `codigo/extraccion/modelo.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
