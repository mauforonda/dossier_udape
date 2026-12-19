# Medidas de volumen encadenadas del producto interno bruto por actividad económica

## Qué es

Datos de 2017 a 2025, en base Ref. 2017; En millones de bolivianos encadenados. Cuadro contable en una tabla, con partidas y relaciones comprobadas con los valores publicados.

|  |  |
| --- | --- |
| Periodo | 2017–2025, anual |
| Unidad | Base Ref. 2017; En millones de bolivianos encadenados |
| Territorio más detallado | nacional |
| Tema | macroeconómico / real / producto interno bruto |
| Detalle que declara la fuente | (Base Ref. 2017) (En millones de bolivianos encadenados) (2017-2025) |

### Tablas

- **PIB por actividad económica en volumen encadenado** ([`pib_actividad.parquet`](pib_actividad.parquet), 2017–2025). Medidas de volumen encadenadas (base 2017) del PIB, el valor agregado bruto por actividad y los impuestos netos sobre los productos. No son aditivas: los componentes suman su total solo en el año de referencia, 2017.

### Notas de la fuente

- Nota: La diferencia entre la suma del valor de los componentes y el valor total se explica por la aplicación del método de medidas de volumen encadenadas en el cálculo del valor del PIB en bolivianos encadenados.

## Cómo usarlo

- Cuadro contable: sus partidas no forman un árbol de sumas. Hay saldos con signo, resultados en cadena y detalles parciales; use las relaciones declaradas en cada tabla.
- Cada tabla tiene su propio archivo parquet. No combine tablas distintas: usan metodologías o estructuras diferentes.
- Cada fila es un valor identificado por `anio`, `variable` y las demás columnas de `primaryKey`. Fije o agrupe todas esas columnas en cada consulta.
- Para sumar o descomponer, use las relaciones de la tabla (expresiones SQL válidas sobre la tabla pivotada por `variable`, como muestran las consultas de ejemplo).
- Tipo de cada variable: «partida» no se descompone en el cuadro; «total o saldo» se obtiene de otras partidas (el paquete guarda el valor publicado); «detalle parcial» cubre solo parte de su total; «indicador» es un cociente o porcentaje y no se suma.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Producto interno bruto» en la tabla «PIB por actividad económica en volumen encadenado»:

```sql
select anio, valor, preliminar
from 'datos/macroeconomico/real/medidas_volumen_encadenadas_pib_actividad_economica/pib_actividad.parquet'
where variable = 'pib'
order by all;
```

Comprobar la relación Producto interno bruto = Valor agregado bruto + Impuestos sobre los productos netos de subvenciones:

```sql
with t as (
  pivot (select anio, variable, valor
         from 'datos/macroeconomico/real/medidas_volumen_encadenadas_pib_actividad_economica/pib_actividad.parquet')
  on variable using first(valor)
)
select anio, pib as publicado, vab + impuestos_netos_productos as calculado
from t
order by anio;
```

## Contenido de las tablas

### PIB por actividad económica en volumen encadenado

Archivo [`pib_actividad.parquet`](pib_actividad.parquet), con 162 valores de 2017 a 2025. Los años 2022, 2023, 2024 y 2025 son preliminares. Cada valor se identifica por `anio`, `variable`.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año. |
| `variable` | string | Partida del cuadro. Su nombre y tipo están en la lista de partidas (`x-variables`). |
| `valor` | number | Valor publicado en la unidad del paquete. |
| `preliminar` | boolean | La fuente marca el año como preliminar. |

#### Partidas

| Nombre | Variable | Tipo | Notas |
| --- | --- | --- | --- |
| Producto interno bruto | `pib` | total o saldo |  |
| Impuestos sobre los productos netos de subvenciones | `impuestos_netos_productos` | partida |  |
| Valor agregado bruto | `vab` | total o saldo |  |
| Agricultura, ganadería, silvicultura y pesca | `vab_agropecuario` | partida |  |
| Actividad extractiva | `vab_extractiva` | partida |  |
| Industrias manufactureras | `vab_manufactura` | partida |  |
| Suministro de electricidad, agua y recolección de desechos sólidos | `vab_electricidad_agua` | partida |  |
| Construcción | `vab_construccion` | partida |  |
| Comercio; reparación de vehículos automotores y motocicletas | `vab_comercio` | partida |  |
| Transporte y almacenamiento | `vab_transporte` | partida |  |
| Actividades de alojamiento y de servicio de comidas y bebidas | `vab_alojamiento_comidas` | partida |  |
| Comunicación e informaciones | `vab_comunicacion` | partida |  |
| Actividades financieras y de seguros | `vab_financieras` | partida |  |
| Actividades inmobiliarias, empresariales y de alquiler | `vab_inmobiliarias` | partida |  |
| Administración pública | `vab_administracion_publica` | partida |  |
| Enseñanza | `vab_ensenanza` | partida |  |
| Actividades de atención de la salud humana y de asistencia social | `vab_salud` | partida |  |
| Actividades artísticas, de entretenimiento, recreativas y otros servicios | `vab_otros_servicios` | partida |  |

#### Relaciones entre partidas

Cada relación se comprobó con los valores publicados.

- Producto interno bruto = Valor agregado bruto + Impuestos sobre los productos netos de subvenciones. Vale solo en 2017. Se cumple en los 1 casos con datos.
  Fórmula: `pib = vab + impuestos_netos_productos`
- Valor agregado bruto = Agricultura, ganadería, silvicultura y pesca + Actividad extractiva + Industrias manufactureras + Suministro de electricidad, agua y recolección de desechos sólidos + Construcción + Comercio; reparación de vehículos automotores y motocicletas + Transporte y almacenamiento + Actividades de alojamiento y de servicio de comidas y bebidas + Comunicación e informaciones + Actividades financieras y de seguros + Actividades inmobiliarias, empresariales y de alquiler + Administración pública + Enseñanza + Actividades de atención de la salud humana y de asistencia social + Actividades artísticas, de entretenimiento, recreativas y otros servicios. Vale solo en 2017. Se cumple en los 1 casos con datos.
  Fórmula: `vab = vab_agropecuario + vab_extractiva + vab_manufactura + vab_electricidad_agua + vab_construccion + vab_comercio + vab_transporte + vab_alojamiento_comidas + vab_comunicacion + vab_financieras + vab_inmobiliarias + vab_administracion_publica + vab_ensenanza + vab_salud + vab_otros_servicios`

## De dónde viene

Es el cuadro `c01010128` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01010128.htm). La fuente lo actualizó el 2026-10-23 y se descargó el 2026-11-29.

El cuadro cita:

- Fuente: Instituto Nacional de Estadística (INE).

Las partidas, relaciones y notas están declaradas en `codigo/modelos/c01010128.yaml` y se leen con `codigo/extraccion/modelo.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
