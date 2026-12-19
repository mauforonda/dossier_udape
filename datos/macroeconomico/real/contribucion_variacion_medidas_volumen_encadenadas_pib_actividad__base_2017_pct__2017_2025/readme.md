# Contribución a la variación de las medidas de volumen encadenadas del producto interno bruto por actividad económica

## Qué es

Datos anuales de 2018 a 2025, en base Ref. 2017; En porcentaje. Las categorías del cuadro están en `concepto`.

|  |  |
| --- | --- |
| Periodo | 2018–2025, anual |
| Unidad | Base Ref. 2017; En porcentaje |
| Territorio más detallado | nacional |
| Filas | 320 |
| Tema | macroeconómico / real / producto interno bruto |
| Detalle que declara la fuente | (Base Ref. 2017) (En porcentaje) (2018-2025) |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `concepto` | string | Categoría o concepto de la fila. |
| `concepto_ruta` | string | Ruta completa de `concepto` con los grupos que la contienen, separados por ' > '. Identifica la categoría sin ambigüedad cuando el nombre se repite. |
| `nivel` | integer | Nivel de profundidad en la jerarquía (1 = más general). |
| `valor` | number | Valor publicado (base Ref. 2017; En porcentaje). Nulo si la fuente no da un número. |
| `preliminar` | boolean | Verdadero si la fuente marca el dato como preliminar y puede revisarlo. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |

- Cada fila es un valor del cuadro, identificado por: `anio`, `concepto`, `concepto_ruta`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Use `concepto_ruta` para filtrar sin ambigüedad cuando `concepto` se repite en distintos grupos.
- La unidad es relativa (porcentaje, índice, tasa, precio o promedio): no sume los valores entre filas.

### Definiciones y notas generales

- Nota: La diferencia entre la suma del valor de los componentes y el valor total se explica por la aplicación del método de medidas de volumen encadenadas en el cálculo del valor del PIB en bolivianos encadenados.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «VALOR AGREGADO BRUTO»:

```sql
select anio, valor, preliminar
from 'datos/macroeconomico/real/contribucion_variacion_medidas_volumen_encadenadas_pib_actividad__base_2017_pct__2017_2025/datos.parquet'
where concepto_ruta = 'VALOR AGREGADO BRUTO'
  and es_agregado = true
order by anio;
```

Comparar por `concepto_ruta` en 2025:

```sql
select concepto_ruta, valor
from 'datos/macroeconomico/real/contribucion_variacion_medidas_volumen_encadenadas_pib_actividad__base_2017_pct__2017_2025/datos.parquet'
where not es_agregado
  and concepto_ruta is not null
  and anio = 2025
order by valor desc;
```

Listar valores de `concepto_ruta`:

```sql
select distinct concepto_ruta, nivel
from 'datos/macroeconomico/real/contribucion_variacion_medidas_volumen_encadenadas_pib_actividad__base_2017_pct__2017_2025/datos.parquet'
order by 1;
```

## Categorías

### `concepto` y su jerarquía (`concepto_ruta`)

40 categorías.

- VALOR AGREGADO BRUTO
  - Agricultura y actividades de servicios conexos
  - Agricultura de la coca
  - Ganadería y actividades de servicios conexos
  - Silvicultura, pesca, caza y actividades de servicios conexos
  - Extracción de petróleo crudo y gas natural, actividades de apoyo para la extracción de petróleo y gas natural
  - Extracción minera
  - Elaboración de carnes frescas y elaboradas
  - Elaboración de productos lácteos
  - Elaboración de productos de molinería, panadería y beneficiado
  - Elaboración azúcar y melazas
  - Elaboración de aceites de origen vegetal y animal; grasas no comestibles de origen animal
  - Elaboración de productos alimenticios diversos
  - Elaboración de bebidas y productos de tabaco
  - Fabricación de productos textiles
  - Producción de madera y fabricación de productos de madera y corcho, excepto muebles; fabricación de artículos de paja y de materiales trenzables
  - Fabricación de papel y productos de papel; impresión
  - Fabricación de productos de refinación del petróleo y otros combustibles.
  - Fabricación de sustancias y productos químicos, productos farmacéuticos, productos de caucho y plásticos
  - Fabricación de productos de minerales no metálicos
  - Fabricación de metales comunes
  - Fabricación de maquinaria y equipo
  - Fabricación de productos manufacturados diversos
  - Generación de electricidad y servicios de distribución de electricidad, agua y recolección de desechos sólidos
  - Construcción de edificios y actividades especializadas de construcción
  - Construcción de obras civiles
  - Comercio, reparación de vehículos automotores y motocicletas
  - Transporte y almacenamiento
  - Actividades de alojamiento y de servicio de comidas y bebidas
  - Comunicación e información
  - Actividades financieras y de seguros
  - Actividades inmobiliarias
  - Actividades profesionales, científicas y técnicas, actividades de servicios administrativos y de apoyo
  - Administración pública
  - Educación de mercado
  - Educación de no mercado
  - Salud de mercado
  - Salud de no mercado
  - Actividades comunales, sociales y personales
  - Actividades de los hogares como empleadores de personal doméstico

## De dónde viene

Cuadro `c01010127` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01010127.htm). Actualizado en la fuente el 2026-10-23; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Instituto Nacional de Estadística (INE).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
