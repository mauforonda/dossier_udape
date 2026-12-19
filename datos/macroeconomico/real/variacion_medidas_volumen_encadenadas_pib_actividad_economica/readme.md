# Variación de las medidas de volumen encadenadas del producto interno bruto por actividad económica

## Qué es

Datos anuales de 2018 a 2025, en base Ref. 2017; En porcentaje. Las categorías del cuadro están en `concepto`.

|  |  |
| --- | --- |
| Periodo | 2018–2025, anual |
| Unidad | Base Ref. 2017; En porcentaje |
| Territorio más detallado | nacional |
| Filas | 144 |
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

Serie de «PRODUCTO INTERNO BRUTO»:

```sql
select anio, valor, preliminar
from 'datos/macroeconomico/real/variacion_medidas_volumen_encadenadas_pib_actividad_economica/datos.parquet'
where concepto_ruta = 'PRODUCTO INTERNO BRUTO'
  and es_agregado = true
order by anio;
```

Comparar por `concepto_ruta` en 2025:

```sql
select concepto_ruta, valor
from 'datos/macroeconomico/real/variacion_medidas_volumen_encadenadas_pib_actividad_economica/datos.parquet'
where not es_agregado
  and concepto_ruta is not null
  and anio = 2025
order by valor desc;
```

Listar valores de `concepto_ruta`:

```sql
select distinct concepto_ruta, nivel
from 'datos/macroeconomico/real/variacion_medidas_volumen_encadenadas_pib_actividad_economica/datos.parquet'
order by 1;
```

## Categorías

### `concepto` y su jerarquía (`concepto_ruta`)

18 categorías.

- PRODUCTO INTERNO BRUTO
  - Impuestos a los productos netos de subvenciones
- VALOR AGREGADO BRUTO
  - Agricultura, ganadería, silvicultura y pesca
  - Actividad extractiva
  - Industrias manufactureras
  - Suministro de electricidad, agua y recolección de desechos sólidos
  - Construcción
  - Comercio; reparación de vehículos automotores y motocicletas
  - Transporte y almacenamiento
  - Actividades de alojamiento y de servicio de comidas y bebidas
  - Comunicación e informaciones
  - Actividades financieras y de seguros
  - Actividades inmobiliarias, empresariales y de alquiler
  - Administración pública
  - Enseñanza
  - Actividades de atención de la salud humana y de asistencia social
  - Actividades artísticas, de entretenimiento, recreativas y otros servicios

## De dónde viene

Cuadro `c01010130` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01010130.htm). Actualizado en la fuente el 2026-10-23; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Instituto Nacional de Estadística (INE).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
