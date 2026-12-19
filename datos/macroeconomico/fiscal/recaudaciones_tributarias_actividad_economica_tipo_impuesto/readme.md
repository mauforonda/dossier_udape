# Recaudaciones tributarias por actividad económica y tipo de impuesto

## Qué es

Datos de 2006 a 2025, en miles de bolivianos. Cuadro contable en una tabla, con partidas y relaciones comprobadas con los valores publicados.

|  |  |
| --- | --- |
| Periodo | 2006–2025, anual |
| Unidad | En miles de bolivianos |
| Territorio más detallado | nacional |
| Tema | macroeconómico / fiscal / recaudaciones renta interna |

### Tablas

- **Recaudaciones tributarias por actividad económica y tipo de impuesto** ([`recaudaciones.parquet`](recaudaciones.parquet), 2006–2025). Recaudación tributaria en miles de bolivianos, por actividad económica del contribuyente y por impuesto. La recaudación total suma la recaudación en efectivo del mercado interno (el detalle por actividad), los tributos aduaneros en efectivo, la recaudación en valores y el programa transitorio.

### Notas de la fuente

- Nota: La clasificación por Actividad Económica no es comparable con la Clasificación Internacional Industrial Uniforme (CIIU).

## Cómo usarlo

- Cuadro contable: sus partidas no forman un árbol de sumas. Hay saldos con signo, resultados en cadena y detalles parciales; use las relaciones declaradas en cada tabla.
- Cada tabla tiene su propio archivo parquet. No combine tablas distintas: usan metodologías o estructuras diferentes.
- Cada fila es un valor identificado por `anio`, `variable` y las demás columnas de `primaryKey`. Fije o agrupe todas esas columnas en cada consulta.
- Para sumar o descomponer, use las relaciones de la tabla (expresiones SQL válidas sobre la tabla pivotada por `variable`, como muestran las consultas de ejemplo).
- Tipo de cada variable: «partida» no se descompone en el cuadro; «total o saldo» se obtiene de otras partidas (el paquete guarda el valor publicado); «detalle parcial» cubre solo parte de su total; «indicador» es un cociente o porcentaje y no se suma.

### Advertencias

- En «Recaudaciones tributarias por actividad económica y tipo de impuesto»: Hasta 2020 las columnas de IVA, ICE e IEHD son del mercado interno y los tributos de importación van en su propia columna. Desde 2021 no hay esa columna: los tributos aduaneros son una fila, repartida entre los impuestos.
- En «Recaudaciones tributarias por actividad económica y tipo de impuesto»: En 2011 la fuente no publica la columna del total.
- En «Recaudaciones tributarias por actividad económica y tipo de impuesto», la relación Recaudación total = Recaudación en efectivo del mercado interno + Tributos aduaneros en efectivo + Recaudación en valores + Programa transitorio no se cumple en 2008 y 2020. Es una diferencia de la fuente; el paquete conserva los valores publicados.
- En «Recaudaciones tributarias por actividad económica y tipo de impuesto», la relación Total = Impuesto al Valor Agregado (IVA) + Impuesto a los Consumos Específicos (ICE) + Impuesto a las Transacciones (IT) + Régimen Complementario al IVA (RC-IVA) + Impuesto sobre las Utilidades de las Empresas (IUE) + Impuesto a las Transacciones Financieras (ITF) + Impuesto a la Venta de Moneda Extranjera (IVME) + Impuesto Especial a los Hidrocarburos y sus Derivados (IEHD) + Impuesto Directo a los Hidrocarburos (IDH) + Impuesto a los Juegos y a la Participación en Juegos (IJ/IPJ) + Otros impuestos + Tributos de importación o aduaneros + Programa transitorio no se cumple en 2008 y 2020. Es una diferencia de la fuente; el paquete conserva los valores publicados.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Productos agrícolas no industriales» en la tabla «Recaudaciones tributarias por actividad económica y tipo de impuesto»:

```sql
select anio, impuesto, valor, preliminar
from 'datos/macroeconomico/fiscal/recaudaciones_tributarias_actividad_economica_tipo_impuesto/recaudaciones.parquet'
where variable = 'agricolas_no_industriales'
order by all;
```

Comprobar la relación Recaudación en efectivo del mercado interno = Productos agrícolas no industriales + Productos agrícolas industriales + Productos pecuarios + Silvicultura caza y pesca + Petróleo crudo y gas natural + Minerales metálicos y no metálicos + Carnes frescas elaboradas + Productos lácteos + Productos de molinería y panadería + Azúcar y confitería + Productos alimenticios diversos + Bebidas + Tabaco elaborado + Textiles, prendas de vestir y productos del cuero + Madera y productos de madera + Papel y productos de papel + Substancias y productos químicos + Productos de refinación del petróleo + Productos de minerales no metálicos + Productos básicos de metales + Productos metálicos, maquinaria y equipo + Productos manufacturados diversos + Electricidad, gas y agua + Construcción y obras públicas + Comercio + Transporte y almacenamiento + Comunicaciones + Servicios financieros + Servicios a las empresas + Servicios comunales, sociales y personales + Restaurantes y hoteles + Servicios de la administración pública:

```sql
with t as (
  pivot (select anio, impuesto, variable, valor
         from 'datos/macroeconomico/fiscal/recaudaciones_tributarias_actividad_economica_tipo_impuesto/recaudaciones.parquet')
  on variable using first(valor)
)
select anio, impuesto, efectivo_mercado_interno as publicado, agricolas_no_industriales + agricolas_industriales + pecuarios + silvicultura_caza_pesca + petroleo_gas + minerales + carnes + lacteos + molineria_panaderia + azucar_confiteria + alimenticios_diversos + bebidas + tabaco + textiles_cuero + madera + papel + quimicos + refinacion_petroleo + minerales_no_metalicos + metales_basicos + metalicos_maquinaria + manufacturados_diversos + electricidad_gas_agua + construccion + comercio + transporte + comunicaciones + servicios_financieros + servicios_empresas + servicios_comunales + restaurantes_hoteles + administracion_publica as calculado
from t
order by anio, impuesto;
```

## Contenido de las tablas

### Recaudaciones tributarias por actividad económica y tipo de impuesto

Archivo [`recaudaciones.parquet`](recaudaciones.parquet), con 8185 valores de 2006 a 2025. Cada valor se identifica por `anio`, `variable`, `impuesto`.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año. |
| `variable` | string | Partida del cuadro. Su nombre y tipo están en la lista de partidas (`x-variables`). |
| `impuesto` | string | Desglose por `impuesto`, que en la hoja va en las columnas. Sus valores se listan debajo. |
| `valor` | number | Valor publicado en la unidad del paquete. |
| `preliminar` | boolean | La fuente marca el año como preliminar. |

Valores de `impuesto`: `ice` (Impuesto a los Consumos Específicos (ICE)), `idh` (Impuesto Directo a los Hidrocarburos (IDH)), `iehd` (Impuesto Especial a los Hidrocarburos y sus Derivados (IEHD)), `ij_ipj` (Impuesto a los Juegos y a la Participación en Juegos (IJ/IPJ)), `it` (Impuesto a las Transacciones (IT)), `itf` (Impuesto a las Transacciones Financieras (ITF)), `iue` (Impuesto sobre las Utilidades de las Empresas (IUE)), `iva` (Impuesto al Valor Agregado (IVA)), `ivme` (Impuesto a la Venta de Moneda Extranjera (IVME)), `otros` (Otros impuestos), `programa_transitorio` (Programa transitorio), `rc_iva` (Régimen Complementario al IVA (RC-IVA)), `total` (Total), `tributos_aduaneros` (Tributos de importación o aduaneros).

Notas de la fuente:

- Otros incluyen los Conceptos Varios, ISAE, TGB, Otros Ingresos en Efectivo y Regímenes Especiales.
- Otros incluye los Conceptos Varios, ISAE, TGB, Otros Ingresos en Efectivo y Regímenes Especiales.
- Otros incluye los Conceptos Varios, ISAE, TGB, IJ/IPJ yOtros Ingresos en Efectivo y Regímenes Especiales.
- Otros incluyen los Conceptos Varios, ISAE, TGB, IJ/IPJ yOtros Ingresos en Efectivo y Regímenes Especiales.
- Incluye IVA, ICE e IEHD importaciones en efectivo.
- El cobro por concepto de IDH se inicia en la gestión 2005.
- Incluye IUE, IUE RE, IUM.
- En la gestión 2009 se efectúa una acción de repetición en el pago por concepto de IUE de YPFB, por la cual, el SIN emitió valores CENOCREF-I (Pago Indebido) por Bs1.041,3 millones a la empresa. Posteriormente YPFB realiza el pago concepto de IEHD por Bs436,6 millones de octubre a diciembre de 2009 y Bs605,0 millones de enero a mayo de 2010 con los mismos valores. Esta corrección estadística no se contempla en la Memoria de la Economía Boliviana 2012.
- El cobro por concepto de IJ/IPJ se inicia en la gestión 2011 mediante Ley Nº060.

#### Partidas

| Nombre | Variable | Tipo | Notas |
| --- | --- | --- | --- |
| Productos agrícolas no industriales | `agricolas_no_industriales` | partida |  |
| Productos agrícolas industriales | `agricolas_industriales` | partida |  |
| Productos pecuarios | `pecuarios` | partida |  |
| Silvicultura caza y pesca | `silvicultura_caza_pesca` | partida |  |
| Petróleo crudo y gas natural | `petroleo_gas` | partida |  |
| Minerales metálicos y no metálicos | `minerales` | partida |  |
| Carnes frescas elaboradas | `carnes` | partida |  |
| Productos lácteos | `lacteos` | partida |  |
| Productos de molinería y panadería | `molineria_panaderia` | partida |  |
| Azúcar y confitería | `azucar_confiteria` | partida |  |
| Productos alimenticios diversos | `alimenticios_diversos` | partida |  |
| Bebidas | `bebidas` | partida |  |
| Tabaco elaborado | `tabaco` | partida |  |
| Textiles, prendas de vestir y productos del cuero | `textiles_cuero` | partida |  |
| Madera y productos de madera | `madera` | partida |  |
| Papel y productos de papel | `papel` | partida |  |
| Substancias y productos químicos | `quimicos` | partida |  |
| Productos de refinación del petróleo | `refinacion_petroleo` | partida |  |
| Productos de minerales no metálicos | `minerales_no_metalicos` | partida |  |
| Productos básicos de metales | `metales_basicos` | partida |  |
| Productos metálicos, maquinaria y equipo | `metalicos_maquinaria` | partida |  |
| Productos manufacturados diversos | `manufacturados_diversos` | partida |  |
| Electricidad, gas y agua | `electricidad_gas_agua` | partida |  |
| Construcción y obras públicas | `construccion` | partida |  |
| Comercio | `comercio` | partida |  |
| Transporte y almacenamiento | `transporte` | partida |  |
| Comunicaciones | `comunicaciones` | partida |  |
| Servicios financieros | `servicios_financieros` | partida |  |
| Servicios a las empresas | `servicios_empresas` | partida |  |
| Servicios comunales, sociales y personales | `servicios_comunales` | partida |  |
| Restaurantes y hoteles | `restaurantes_hoteles` | partida |  |
| Servicios de la administración pública | `administracion_publica` | partida |  |
| Recaudación en efectivo del mercado interno | `efectivo_mercado_interno` | total o saldo |  |
| Tributos aduaneros en efectivo | `tributos_aduaneros_efectivo` | partida |  |
| Recaudación en valores | `valores` | partida |  |
| Programa transitorio | `programa_transitorio` | partida |  |
| Recaudación total | `recaudacion_total` | total o saldo |  |

#### Relaciones entre partidas

Cada relación se comprobó con los valores publicados.

- Recaudación en efectivo del mercado interno = Productos agrícolas no industriales + Productos agrícolas industriales + Productos pecuarios + Silvicultura caza y pesca + Petróleo crudo y gas natural + Minerales metálicos y no metálicos + Carnes frescas elaboradas + Productos lácteos + Productos de molinería y panadería + Azúcar y confitería + Productos alimenticios diversos + Bebidas + Tabaco elaborado + Textiles, prendas de vestir y productos del cuero + Madera y productos de madera + Papel y productos de papel + Substancias y productos químicos + Productos de refinación del petróleo + Productos de minerales no metálicos + Productos básicos de metales + Productos metálicos, maquinaria y equipo + Productos manufacturados diversos + Electricidad, gas y agua + Construcción y obras públicas + Comercio + Transporte y almacenamiento + Comunicaciones + Servicios financieros + Servicios a las empresas + Servicios comunales, sociales y personales + Restaurantes y hoteles + Servicios de la administración pública. Se cumple en los 223 casos con datos.
  Fórmula: `efectivo_mercado_interno = agricolas_no_industriales + agricolas_industriales + pecuarios + silvicultura_caza_pesca + petroleo_gas + minerales + carnes + lacteos + molineria_panaderia + azucar_confiteria + alimenticios_diversos + bebidas + tabaco + textiles_cuero + madera + papel + quimicos + refinacion_petroleo + minerales_no_metalicos + metales_basicos + metalicos_maquinaria + manufacturados_diversos + electricidad_gas_agua + construccion + comercio + transporte + comunicaciones + servicios_financieros + servicios_empresas + servicios_comunales + restaurantes_hoteles + administracion_publica`
- Recaudación total = Recaudación en efectivo del mercado interno + Tributos aduaneros en efectivo + Recaudación en valores + Programa transitorio. No se cumple en 5 de 188 casos: 2008 (Impuesto a las Transacciones (IT)): publicado 2.560.332, calculado 2.572.276; 2008 (Impuesto sobre las Utilidades de las Empresas (IUE)): publicado 4.614.788, calculado 4.681.334; 2008 (Impuesto al Valor Agregado (IVA)): publicado 4.190.504, calculado 4.230.539; 2008 (Régimen Complementario al IVA (RC-IVA)): publicado 258.421, calculado 258.709; 2020 (Total): publicado 40.539.347, calculado 39.943.062.
  Fórmula: `recaudacion_total = efectivo_mercado_interno + tributos_aduaneros_efectivo + valores + programa_transitorio`
- Total = Impuesto al Valor Agregado (IVA) + Impuesto a los Consumos Específicos (ICE) + Impuesto a las Transacciones (IT) + Régimen Complementario al IVA (RC-IVA) + Impuesto sobre las Utilidades de las Empresas (IUE) + Impuesto a las Transacciones Financieras (ITF) + Impuesto a la Venta de Moneda Extranjera (IVME) + Impuesto Especial a los Hidrocarburos y sus Derivados (IEHD) + Impuesto Directo a los Hidrocarburos (IDH) + Impuesto a los Juegos y a la Participación en Juegos (IJ/IPJ) + Otros impuestos + Tributos de importación o aduaneros + Programa transitorio. Vale para cada partida, entre sus valores de `impuesto`. No se cumple en 2 de 613 casos: 2008 (Recaudación total): publicado 28.349.626, calculado 28.230.815; 2020 (Recaudación en valores): publicado 2.489.248, calculado 3.085.532.
  Fórmula: `total = iva + ice + it + rc_iva + iue + itf + ivme + iehd + idh + ij_ipj + otros + tributos_aduaneros + programa_transitorio`

## De dónde viene

Es el cuadro `c01030406` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01030406.htm). La fuente lo actualizó el 2026-10-23 y se descargó el 2026-11-29.

El cuadro cita:

- Fuente: Elaborado por UDAPE con datos del Servicio de Impuestos Nacionales (SIN).
- Fuente: Elaborado por UDAPE con datos del Ministerio de Economía y Finanzas Públicas (MEFP).

Las partidas, relaciones y notas están declaradas en `codigo/modelos/c01030406.yaml` y se leen con `codigo/extraccion/modelo.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
