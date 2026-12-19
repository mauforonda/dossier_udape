# Medidas de volumen encadenadas del valor agregado bruto por actividad económica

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

- **Valor agregado bruto por actividad económica en volumen encadenado** ([`vab_actividad.parquet`](vab_actividad.parquet), 2017–2025). Medidas de volumen encadenadas (base 2017) del valor agregado bruto por actividad detallada, en millones de bolivianos encadenados. No son aditivas: las actividades suman el total solo en el año de referencia, 2017.

### Notas de la fuente

- Nota: La diferencia entre el total y la suma de los componentes proviene de aplicar el método de medidas encadenadas de volumen para el calculo del PIB a precios constantes.

## Cómo usarlo

- Cuadro contable: sus partidas no forman un árbol de sumas. Hay saldos con signo, resultados en cadena y detalles parciales; use las relaciones declaradas en cada tabla.
- Cada tabla tiene su propio archivo parquet. No combine tablas distintas: usan metodologías o estructuras diferentes.
- Cada fila es un valor identificado por `anio`, `variable` y las demás columnas de `primaryKey`. Fije o agrupe todas esas columnas en cada consulta.
- Para sumar o descomponer, use las relaciones de la tabla (expresiones SQL válidas sobre la tabla pivotada por `variable`, como muestran las consultas de ejemplo).
- Tipo de cada variable: «partida» no se descompone en el cuadro; «total o saldo» se obtiene de otras partidas (el paquete guarda el valor publicado); «detalle parcial» cubre solo parte de su total; «indicador» es un cociente o porcentaje y no se suma.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Valor agregado bruto» en la tabla «Valor agregado bruto por actividad económica en volumen encadenado»:

```sql
select anio, valor, preliminar
from 'datos/macroeconomico/real/medidas_volumen_encadenadas_vab_actividad_economica/vab_actividad.parquet'
where variable = 'vab'
order by all;
```

Comprobar la relación Valor agregado bruto = Agricultura y actividades de servicios conexos + Agricultura de la coca + Ganadería y actividades de servicios conexos + Silvicultura, pesca, caza y actividades de servicios conexos + Extracción de petróleo crudo y gas natural, actividades de apoyo para la extracción de petróleo y gas natural + Extracción minera + Elaboración de carnes frescas y elaboradas + Elaboración de productos lácteos + Elaboración de productos de molinería, panadería y beneficiado + Elaboración azúcar y melazas + Elaboración de aceites de origen vegetal y animal; grasas no comestibles de origen animal + Elaboración de productos alimenticios diversos + Elaboración de bebidas y productos de tabaco + Fabricación de productos textiles + Producción de madera y fabricación de productos de madera y corcho, excepto muebles; fabricación de artículos de paja y de materiales trenzables + Fabricación de papel y productos de papel; impresión + Fabricación de productos de refinación del petróleo y otros combustibles + Fabricación de sustancias y productos químicos, productos farmacéuticos, productos de caucho y plásticos + Fabricación de productos de minerales no metálicos + Fabricación de metales comunes + Fabricación de maquinaria y equipo + Fabricación de productos manufacturados diversos + Generación de electricidad y servicios de distribución de electricidad, agua y recolección de desechos sólidos + Construcción de edificios y actividades especializadas de construcción + Construcción de obras civiles + Comercio, reparación de vehículos automotores y motocicletas + Transporte y almacenamiento + Actividades de alojamiento y de servicio de comidas y bebidas + Comunicación e información + Actividades financieras y de seguros + Actividades inmobiliarias + Actividades profesionales, científicas y técnicas, actividades de servicios administrativos y de apoyo + Administración pública + Educación de mercado + Educación de no mercado + Salud de mercado + Salud de no mercado + Actividades comunales, sociales y personales + Actividades de los hogares como empleadores de personal doméstico:

```sql
with t as (
  pivot (select anio, variable, valor
         from 'datos/macroeconomico/real/medidas_volumen_encadenadas_vab_actividad_economica/vab_actividad.parquet')
  on variable using first(valor)
)
select anio, vab as publicado, vab_agricultura_actividades_servicios + vab_agricultura_coca + vab_ganaderia_actividades_servicios_conexos + vab_silvicultura_pesca_caza_actividades + vab_extraccion_petroleo_crudo_gas_natural + vab_extraccion_minera + vab_elaboracion_carnes_frescas_elaboradas + vab_elaboracion_productos_lacteos + vab_elaboracion_productos_molineria + vab_elaboracion_azucar_melazas + vab_elaboracion_aceites_origen_vegetal + vab_elaboracion_productos_alimenticios + vab_elaboracion_bebidas_productos_tabaco + vab_fabricacion_productos_textiles + vab_produccion_madera_fabricacion_productos + vab_fabricacion_papel_productos_papel + vab_fabricacion_productos_refinacion + vab_fabricacion_sustancias_productos + vab_fabricacion_productos_minerales_no + vab_fabricacion_metales_comunes + vab_fabricacion_maquinaria_equipo + vab_fabricacion_productos_manufacturados + vab_generacion_electricidad_servicios + vab_construccion_edificios_actividades + vab_construccion_obras_civiles + vab_comercio_reparacion_vehiculos + vab_transporte_almacenamiento + vab_actividades_alojamiento_servicio_comidas + vab_comunicacion_informacion + vab_actividades_financieras_seguros + vab_actividades_inmobiliarias + vab_actividades_profesionales_cientificas + vab_administracion_publica + vab_educacion_mercado + vab_educacion_no_mercado + vab_salud_mercado + vab_salud_no_mercado + vab_actividades_comunales_sociales + vab_actividades_hogares_como_empleadores as calculado
from t
order by anio;
```

## Contenido de las tablas

### Valor agregado bruto por actividad económica en volumen encadenado

Archivo [`vab_actividad.parquet`](vab_actividad.parquet), con 360 valores de 2017 a 2025. Los años 2022, 2023, 2024 y 2025 son preliminares. Cada valor se identifica por `anio`, `variable`.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año. |
| `variable` | string | Partida del cuadro. Su nombre y tipo están en la lista de partidas (`x-variables`). |
| `valor` | number | Valor publicado en la unidad del paquete. |
| `preliminar` | boolean | La fuente marca el año como preliminar. |

#### Partidas

| Nombre | Variable | Tipo | Notas |
| --- | --- | --- | --- |
| Valor agregado bruto | `vab` | total o saldo |  |
| Agricultura y actividades de servicios conexos | `vab_agricultura_actividades_servicios` | partida |  |
| Agricultura de la coca | `vab_agricultura_coca` | partida |  |
| Ganadería y actividades de servicios conexos | `vab_ganaderia_actividades_servicios_conexos` | partida |  |
| Silvicultura, pesca, caza y actividades de servicios conexos | `vab_silvicultura_pesca_caza_actividades` | partida |  |
| Extracción de petróleo crudo y gas natural, actividades de apoyo para la extracción de petróleo y gas natural | `vab_extraccion_petroleo_crudo_gas_natural` | partida |  |
| Extracción minera | `vab_extraccion_minera` | partida |  |
| Elaboración de carnes frescas y elaboradas | `vab_elaboracion_carnes_frescas_elaboradas` | partida |  |
| Elaboración de productos lácteos | `vab_elaboracion_productos_lacteos` | partida |  |
| Elaboración de productos de molinería, panadería y beneficiado | `vab_elaboracion_productos_molineria` | partida |  |
| Elaboración azúcar y melazas | `vab_elaboracion_azucar_melazas` | partida |  |
| Elaboración de aceites de origen vegetal y animal; grasas no comestibles de origen animal | `vab_elaboracion_aceites_origen_vegetal` | partida |  |
| Elaboración de productos alimenticios diversos | `vab_elaboracion_productos_alimenticios` | partida |  |
| Elaboración de bebidas y productos de tabaco | `vab_elaboracion_bebidas_productos_tabaco` | partida |  |
| Fabricación de productos textiles | `vab_fabricacion_productos_textiles` | partida |  |
| Producción de madera y fabricación de productos de madera y corcho, excepto muebles; fabricación de artículos de paja y de materiales trenzables | `vab_produccion_madera_fabricacion_productos` | partida |  |
| Fabricación de papel y productos de papel; impresión | `vab_fabricacion_papel_productos_papel` | partida |  |
| Fabricación de productos de refinación del petróleo y otros combustibles | `vab_fabricacion_productos_refinacion` | partida |  |
| Fabricación de sustancias y productos químicos, productos farmacéuticos, productos de caucho y plásticos | `vab_fabricacion_sustancias_productos` | partida |  |
| Fabricación de productos de minerales no metálicos | `vab_fabricacion_productos_minerales_no` | partida |  |
| Fabricación de metales comunes | `vab_fabricacion_metales_comunes` | partida |  |
| Fabricación de maquinaria y equipo | `vab_fabricacion_maquinaria_equipo` | partida |  |
| Fabricación de productos manufacturados diversos | `vab_fabricacion_productos_manufacturados` | partida |  |
| Generación de electricidad y servicios de distribución de electricidad, agua y recolección de desechos sólidos | `vab_generacion_electricidad_servicios` | partida |  |
| Construcción de edificios y actividades especializadas de construcción | `vab_construccion_edificios_actividades` | partida |  |
| Construcción de obras civiles | `vab_construccion_obras_civiles` | partida |  |
| Comercio, reparación de vehículos automotores y motocicletas | `vab_comercio_reparacion_vehiculos` | partida |  |
| Transporte y almacenamiento | `vab_transporte_almacenamiento` | partida |  |
| Actividades de alojamiento y de servicio de comidas y bebidas | `vab_actividades_alojamiento_servicio_comidas` | partida |  |
| Comunicación e información | `vab_comunicacion_informacion` | partida |  |
| Actividades financieras y de seguros | `vab_actividades_financieras_seguros` | partida |  |
| Actividades inmobiliarias | `vab_actividades_inmobiliarias` | partida |  |
| Actividades profesionales, científicas y técnicas, actividades de servicios administrativos y de apoyo | `vab_actividades_profesionales_cientificas` | partida |  |
| Administración pública | `vab_administracion_publica` | partida |  |
| Educación de mercado | `vab_educacion_mercado` | partida |  |
| Educación de no mercado | `vab_educacion_no_mercado` | partida |  |
| Salud de mercado | `vab_salud_mercado` | partida |  |
| Salud de no mercado | `vab_salud_no_mercado` | partida |  |
| Actividades comunales, sociales y personales | `vab_actividades_comunales_sociales` | partida |  |
| Actividades de los hogares como empleadores de personal doméstico | `vab_actividades_hogares_como_empleadores` | partida |  |

#### Relaciones entre partidas

Cada relación se comprobó con los valores publicados.

- Valor agregado bruto = Agricultura y actividades de servicios conexos + Agricultura de la coca + Ganadería y actividades de servicios conexos + Silvicultura, pesca, caza y actividades de servicios conexos + Extracción de petróleo crudo y gas natural, actividades de apoyo para la extracción de petróleo y gas natural + Extracción minera + Elaboración de carnes frescas y elaboradas + Elaboración de productos lácteos + Elaboración de productos de molinería, panadería y beneficiado + Elaboración azúcar y melazas + Elaboración de aceites de origen vegetal y animal; grasas no comestibles de origen animal + Elaboración de productos alimenticios diversos + Elaboración de bebidas y productos de tabaco + Fabricación de productos textiles + Producción de madera y fabricación de productos de madera y corcho, excepto muebles; fabricación de artículos de paja y de materiales trenzables + Fabricación de papel y productos de papel; impresión + Fabricación de productos de refinación del petróleo y otros combustibles + Fabricación de sustancias y productos químicos, productos farmacéuticos, productos de caucho y plásticos + Fabricación de productos de minerales no metálicos + Fabricación de metales comunes + Fabricación de maquinaria y equipo + Fabricación de productos manufacturados diversos + Generación de electricidad y servicios de distribución de electricidad, agua y recolección de desechos sólidos + Construcción de edificios y actividades especializadas de construcción + Construcción de obras civiles + Comercio, reparación de vehículos automotores y motocicletas + Transporte y almacenamiento + Actividades de alojamiento y de servicio de comidas y bebidas + Comunicación e información + Actividades financieras y de seguros + Actividades inmobiliarias + Actividades profesionales, científicas y técnicas, actividades de servicios administrativos y de apoyo + Administración pública + Educación de mercado + Educación de no mercado + Salud de mercado + Salud de no mercado + Actividades comunales, sociales y personales + Actividades de los hogares como empleadores de personal doméstico. Vale solo en 2017. Se cumple en los 1 casos con datos.
  Fórmula: `vab = vab_agricultura_actividades_servicios + vab_agricultura_coca + vab_ganaderia_actividades_servicios_conexos + vab_silvicultura_pesca_caza_actividades + vab_extraccion_petroleo_crudo_gas_natural + vab_extraccion_minera + vab_elaboracion_carnes_frescas_elaboradas + vab_elaboracion_productos_lacteos + vab_elaboracion_productos_molineria + vab_elaboracion_azucar_melazas + vab_elaboracion_aceites_origen_vegetal + vab_elaboracion_productos_alimenticios + vab_elaboracion_bebidas_productos_tabaco + vab_fabricacion_productos_textiles + vab_produccion_madera_fabricacion_productos + vab_fabricacion_papel_productos_papel + vab_fabricacion_productos_refinacion + vab_fabricacion_sustancias_productos + vab_fabricacion_productos_minerales_no + vab_fabricacion_metales_comunes + vab_fabricacion_maquinaria_equipo + vab_fabricacion_productos_manufacturados + vab_generacion_electricidad_servicios + vab_construccion_edificios_actividades + vab_construccion_obras_civiles + vab_comercio_reparacion_vehiculos + vab_transporte_almacenamiento + vab_actividades_alojamiento_servicio_comidas + vab_comunicacion_informacion + vab_actividades_financieras_seguros + vab_actividades_inmobiliarias + vab_actividades_profesionales_cientificas + vab_administracion_publica + vab_educacion_mercado + vab_educacion_no_mercado + vab_salud_mercado + vab_salud_no_mercado + vab_actividades_comunales_sociales + vab_actividades_hogares_como_empleadores`

## De dónde viene

Es el cuadro `c01010124` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01010124.htm). La fuente lo actualizó el 2026-10-23 y se descargó el 2026-11-29.

El cuadro cita:

- Fuente: Instituto Nacional de Estadística (INE).

Las partidas, relaciones y notas están declaradas en `codigo/modelos/c01010124.yaml` y se leen con `codigo/extraccion/modelo.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
