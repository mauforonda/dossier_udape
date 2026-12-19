# Producto interno bruto por actividad económica

## Qué es

Datos de 1980 a 2024, en miles de bolivianos. Cuadro contable en una tabla, con partidas y relaciones comprobadas con los valores publicados.

|  |  |
| --- | --- |
| Periodo | 1980–2024, anual |
| Unidad | En miles de bolivianos |
| Territorio más detallado | nacional |
| Tema | macroeconómico / real / producto interno bruto |

### Tablas

- **PIB por actividad económica a precios corrientes** ([`pib_actividad.parquet`](pib_actividad.parquet), 1980–2024). Producto interno bruto por rama de actividad económica, con base 1990. El PIB a valores básicos es la suma de las industrias y de los servicios de la administración pública; los servicios bancarios imputados se publican en negativo y se suman. El PIB a precios de mercado agrega los impuestos indirectos (hasta 1989 en dos partidas). Hasta 1989 la industria manufacturera se desglosa solo en dos partidas. En miles de bolivianos corrientes.

### Notas de la fuente

- n.d.: No Disponible.

## Cómo usarlo

- Cuadro contable: sus partidas no forman un árbol de sumas. Hay saldos con signo, resultados en cadena y detalles parciales; use las relaciones declaradas en cada tabla.
- Cada tabla tiene su propio archivo parquet. No combine tablas distintas: usan metodologías o estructuras diferentes.
- Cada fila es un valor identificado por `anio`, `variable` y las demás columnas de `primaryKey`. Fije o agrupe todas esas columnas en cada consulta.
- Para sumar o descomponer, use las relaciones de la tabla (expresiones SQL válidas sobre la tabla pivotada por `variable`, como muestran las consultas de ejemplo).
- Tipo de cada variable: «partida» no se descompone en el cuadro; «total o saldo» se obtiene de otras partidas (el paquete guarda el valor publicado); «detalle parcial» cubre solo parte de su total; «indicador» es un cociente o porcentaje y no se suma.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Industrias» en la tabla «PIB por actividad económica a precios corrientes»:

```sql
select anio, valor, preliminar
from 'datos/macroeconomico/real/pib_actividad_economica__miles_bs/pib_actividad.parquet'
where variable = 'industrias'
order by all;
```

Comprobar la relación Industrias = Agricultura, silvicultura, caza y pesca + Extracción de minas y canteras + Industrias manufactureras + Electricidad, gas y agua + Construcción y obras públicas + Comercio + Transporte, almacenamiento y comunicaciones + Establecimientos financieros, seguros, bienes inmuebles y servicios a las empresas + Servicios comunales, sociales, personales y doméstico + Restaurantes y hoteles + Servicios bancarios imputados (se restan):

```sql
with t as (
  pivot (select anio, variable, valor
         from 'datos/macroeconomico/real/pib_actividad_economica__miles_bs/pib_actividad.parquet')
  on variable using first(valor)
)
select anio, industrias as publicado, agropecuario + mineria_hidrocarburos + manufactura + electricidad_gas_agua + construccion + comercio + transporte_comunicaciones + financieros_inmuebles + servicios_comunales + restaurantes_hoteles + servicios_bancarios_imputados as calculado
from t
order by anio;
```

## Contenido de las tablas

### PIB por actividad económica a precios corrientes

Archivo [`pib_actividad.parquet`](pib_actividad.parquet), con 1514 valores de 1980 a 2024. Los años 2017, 2018, 2019, 2020, 2021, 2022, 2023 y 2024 son preliminares. Cada valor se identifica por `anio`, `variable`.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año. |
| `variable` | string | Partida del cuadro. Su nombre y tipo están en la lista de partidas (`x-variables`). |
| `valor` | number | Valor publicado en la unidad del paquete. |
| `preliminar` | boolean | La fuente marca el año como preliminar. |

#### Partidas

| Nombre | Variable | Tipo | Notas |
| --- | --- | --- | --- |
| Industrias | `industrias` | total o saldo |  |
| Agricultura, silvicultura, caza y pesca | `agropecuario` | total o saldo |  |
| Productos Agrícolas No Industriales | `agropecuario_productos_agricolas_no_industriales` | partida |  |
| Productos Agrícolas Industriales | `agropecuario_productos_agricolas_industriales` | partida |  |
| Coca | `agropecuario_coca` | partida |  |
| Productos Pecuarios | `agropecuario_productos_pecuarios` | partida |  |
| Silvicultura, Caza y Pesca | `agropecuario_silvicultura_caza_pesca` | partida |  |
| Extracción de minas y canteras | `mineria_hidrocarburos` | total o saldo |  |
| Petróleo Crudo y Gas Natural | `mineria_hidrocarburos_petroleo_crudo_gas_natural` | partida |  |
| Minerales Metálicos y No Metálicos | `mineria_hidrocarburos_minerales_metalicos_no_metalicos` | partida |  |
| Industrias manufactureras | `manufactura` | total o saldo |  |
| Alimentos, bebidas y tabaco (hasta 1989) | `manufactura_alimentos_bebidas_tabaco` | partida |  |
| Otras industrias (hasta 1989) | `manufactura_otras_industrias` | partida |  |
| Alimentos | `manufactura_alimentos` | partida |  |
| Bebidas y Tabaco | `manufactura_bebidas_tabaco` | partida |  |
| Textiles, Prendas de Vestir y Productos del Cuero | `manufactura_textiles_prendas_vestir_productos` | partida |  |
| Madera y Productos de Madera | `manufactura_madera_productos_madera` | partida |  |
| Productos de Refinación del Petróleo | `manufactura_productos_refinacion_petroleo` | partida |  |
| Productos de Minerales no Metálicos | `manufactura_productos_minerales_no_metalicos` | partida |  |
| Otras Industrias Manufactureras | `manufactura_otras_industrias_manufactureras` | partida |  |
| Electricidad, gas y agua | `electricidad_gas_agua` | partida |  |
| Construcción y obras públicas | `construccion` | partida |  |
| Comercio | `comercio` | partida |  |
| Transporte, almacenamiento y comunicaciones | `transporte_comunicaciones` | total o saldo |  |
| Transporte y Almacenamiento | `transporte_comunicaciones_transporte_almacenamiento` | partida |  |
| Comunicaciones | `transporte_comunicaciones_comunicaciones` | partida |  |
| Establecimientos financieros, seguros, bienes inmuebles y servicios a las empresas | `financieros_inmuebles` | total o saldo |  |
| Servicios Financieros | `financieros_inmuebles_servicios_financieros` | partida |  |
| Servicios a las Empresas | `financieros_inmuebles_servicios_empresas` | partida |  |
| Propiedad de Vivienda | `financieros_inmuebles_propiedad_vivienda` | partida |  |
| Servicios comunales, sociales, personales y doméstico | `servicios_comunales` | partida |  |
| Restaurantes y hoteles | `restaurantes_hoteles` | partida |  |
| Servicios bancarios imputados (se restan) | `servicios_bancarios_imputados` | partida |  |
| Servicios de la administración pública | `administracion_publica` | partida |  |
| PIB a valores básicos | `pib_valores_basicos` | total o saldo |  |
| Línea fiscal homogénea, IVA y otros impuestos (hasta 1989) | `impuestos_linea_fiscal_iva_otros` | partida |  |
| Derechos sobre importaciones (hasta 1989) | `derechos_importaciones` | partida |  |
| Derechos sobre importaciones, IVA no deducible, IT y otros impuestos indirectos | `impuestos_indirectos` | partida |  |
| PIB a precios de mercado | `pib` | total o saldo |  |

#### Relaciones entre partidas

Cada relación se comprobó con los valores publicados.

- Industrias = Agricultura, silvicultura, caza y pesca + Extracción de minas y canteras + Industrias manufactureras + Electricidad, gas y agua + Construcción y obras públicas + Comercio + Transporte, almacenamiento y comunicaciones + Establecimientos financieros, seguros, bienes inmuebles y servicios a las empresas + Servicios comunales, sociales, personales y doméstico + Restaurantes y hoteles + Servicios bancarios imputados (se restan). Se cumple en los 45 casos con datos.
  Fórmula: `industrias = agropecuario + mineria_hidrocarburos + manufactura + electricidad_gas_agua + construccion + comercio + transporte_comunicaciones + financieros_inmuebles + servicios_comunales + restaurantes_hoteles + servicios_bancarios_imputados`
- Agricultura, silvicultura, caza y pesca = Productos Agrícolas No Industriales + Productos Agrícolas Industriales + Coca + Productos Pecuarios + Silvicultura, Caza y Pesca. Se cumple en los 45 casos con datos.
  Fórmula: `agropecuario = agropecuario_productos_agricolas_no_industriales + agropecuario_productos_agricolas_industriales + agropecuario_coca + agropecuario_productos_pecuarios + agropecuario_silvicultura_caza_pesca`
- Extracción de minas y canteras = Petróleo Crudo y Gas Natural + Minerales Metálicos y No Metálicos. Se cumple en los 45 casos con datos.
  Fórmula: `mineria_hidrocarburos = mineria_hidrocarburos_petroleo_crudo_gas_natural + mineria_hidrocarburos_minerales_metalicos_no_metalicos`
- Industrias manufactureras = Alimentos + Bebidas y Tabaco + Textiles, Prendas de Vestir y Productos del Cuero + Madera y Productos de Madera + Productos de Refinación del Petróleo + Productos de Minerales no Metálicos + Otras Industrias Manufactureras. Vale desde 1990. Se cumple en los 35 casos con datos.
  Fórmula: `manufactura = manufactura_alimentos + manufactura_bebidas_tabaco + manufactura_textiles_prendas_vestir_productos + manufactura_madera_productos_madera + manufactura_productos_refinacion_petroleo + manufactura_productos_minerales_no_metalicos + manufactura_otras_industrias_manufactureras`
- Industrias manufactureras = Alimentos, bebidas y tabaco (hasta 1989) + Otras industrias (hasta 1989). Vale solo en 1980–1989. Se cumple en los 10 casos con datos.
  Fórmula: `manufactura = manufactura_alimentos_bebidas_tabaco + manufactura_otras_industrias`
- Transporte, almacenamiento y comunicaciones = Transporte y Almacenamiento + Comunicaciones. Se cumple en los 35 casos con datos.
  Fórmula: `transporte_comunicaciones = transporte_comunicaciones_transporte_almacenamiento + transporte_comunicaciones_comunicaciones`
- Establecimientos financieros, seguros, bienes inmuebles y servicios a las empresas = Servicios Financieros + Servicios a las Empresas + Propiedad de Vivienda. Se cumple en los 45 casos con datos.
  Fórmula: `financieros_inmuebles = financieros_inmuebles_servicios_financieros + financieros_inmuebles_servicios_empresas + financieros_inmuebles_propiedad_vivienda`
- PIB a valores básicos = Industrias + Servicios de la administración pública. Se cumple en los 45 casos con datos.
  Fórmula: `pib_valores_basicos = industrias + administracion_publica`
- PIB a precios de mercado = PIB a valores básicos + Derechos sobre importaciones, IVA no deducible, IT y otros impuestos indirectos. Vale desde 1990. Se cumple en los 35 casos con datos.
  Fórmula: `pib = pib_valores_basicos + impuestos_indirectos`
- PIB a precios de mercado = PIB a valores básicos + Línea fiscal homogénea, IVA y otros impuestos (hasta 1989) + Derechos sobre importaciones (hasta 1989). Vale solo en 1980–1989. Se cumple en los 9 casos con datos.
  Fórmula: `pib = pib_valores_basicos + impuestos_linea_fiscal_iva_otros + derechos_importaciones`

## De dónde viene

Es el cuadro `c01010104` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01010104.htm). La fuente lo actualizó el 2025-08-28 y se descargó el 2026-11-29.

El cuadro cita:

- Fuente: Instituto Nacional de Estadística (INE).

Las partidas, relaciones y notas están declaradas en `codigo/modelos/c01010104.yaml` y se leen con `codigo/extraccion/modelo.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
