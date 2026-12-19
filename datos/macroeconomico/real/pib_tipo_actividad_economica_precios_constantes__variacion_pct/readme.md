# Producto interno bruto por tipo de actividad económica a precios constantes

## Qué es

Datos anuales de 1981 a 2024, en variación porcentual período anterior. Las categorías del cuadro están en `rama_actividad`.

|  |  |
| --- | --- |
| Periodo | 1981–2024, anual |
| Unidad | Variación porcentual período anterior |
| Territorio más detallado | nacional |
| Filas | 1486 |
| Tema | macroeconómico / real / producto interno bruto |
| Detalle que declara la fuente | (Variación porcentual con relación al período anterior) (1981 - 2024) |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `seccion` | string | Sección de la hoja a la que pertenece la fila. Filtre por una sección en cada consulta. |
| `anio` | integer | Año (gestión). |
| `rama_actividad` | string | Rama actividad de la fila. |
| `rama_actividad_ruta` | string | Ruta completa de `rama_actividad` con los grupos que la contienen, separados por ' > '. Identifica la categoría sin ambigüedad cuando el nombre se repite. |
| `nivel` | integer | Nivel de profundidad en la jerarquía (1 = más general). |
| `valor` | number | Valor publicado (variación porcentual período anterior). Nulo si la fuente no da un número. |
| `dato_faltante` | string | Por qué no hay número (según el símbolo de la fuente). Nulo cuando hay valor. |
| `preliminar` | boolean | Verdadero si la fuente marca el dato como preliminar y puede revisarlo. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |

- Cada fila es un valor del cuadro, identificado por: `seccion`, `anio`, `rama_actividad`, `rama_actividad_ruta`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Use `rama_actividad_ruta` para filtrar sin ambigüedad cuando `rama_actividad` se repite en distintos grupos.
- La unidad es relativa (porcentaje, índice, tasa, precio o promedio): no sume los valores entre filas.

### Definiciones y notas generales

- n.d.: No Disponible.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «A. INDUSTRIAS» (PRODUCTO INTERNO BRUTO POR TIPO DE ACTIVIDAD ECONÓMICA A…):

```sql
select anio, valor, preliminar
from 'datos/macroeconomico/real/pib_tipo_actividad_economica_precios_constantes__variacion_pct/datos.parquet'
where seccion = 'PRODUCTO INTERNO BRUTO POR TIPO DE ACTIVIDAD ECONÓMICA A PRECIOS CONSTANTES'
  and rama_actividad_ruta = 'A. INDUSTRIAS'
  and es_agregado = true
order by anio;
```

Comparar por `rama_actividad_ruta` en 2019:

```sql
select rama_actividad_ruta, valor
from 'datos/macroeconomico/real/pib_tipo_actividad_economica_precios_constantes__variacion_pct/datos.parquet'
where seccion = 'PRODUCTO INTERNO BRUTO POR TIPO DE ACTIVIDAD ECONÓMICA A PRECIOS CONSTANTES'
  and not es_agregado
  and rama_actividad_ruta is not null
  and anio = 2019
order by valor desc;
```

Listar valores de `rama_actividad_ruta`:

```sql
select distinct rama_actividad_ruta, nivel
from 'datos/macroeconomico/real/pib_tipo_actividad_economica_precios_constantes__variacion_pct/datos.parquet'
order by 1;
```

## Categorías

### `seccion`

- PRODUCTO INTERNO BRUTO POR TIPO DE ACTIVIDAD ECONÓMICA A PRECIOS CONSTANTES
- PRODUCTO INTERNO BRUTO POR ACTIVIDAD ECONÓMICA

### `rama_actividad` y su jerarquía (`rama_actividad_ruta`)

40 categorías.

- A. INDUSTRIAS
  - 1. AGRICULTURA, SILVICULTURA, CAZA Y PESCA
    - - Productos Agrícolas No Industriales
    - - Productos Agrícolas Industriales
    - - Coca
    - - Productos Pecuarios
    - - Silvicultura, Caza y Pesca
  - 2. EXTRACCIÓN DE MINAS Y CANTERAS
    - - Petróleo Crudo y Gas Natural
    - - Minerales Metálicos y No Metálicos
  - 3. INDUSTRIAS MANUFACTURERAS
    - - Alimentos, Bebidas y Tabaco
    - - Otras Industrias
    - - Alimentos
    - - Bebidas y Tabaco
    - - Textiles, Prendas de Vestir y Productos del Cuero
    - - Madera y Productos de Madera
    - - Productos de Refinación del Petróleo
    - - Productos de Minerales no Metálicos
    - - Otras Industrias Manufactureras
  - 4. ELECTRICIDAD, GAS Y AGUA
  - 5. CONSTRUCCIÓN Y OBRAS PÚBLICAS
  - 6. COMERCIO
  - 7. TRANSPORTE, ALMACENAMIENTO Y COMUNICACIONES
    - - Transporte y Almacenamiento
    - - Comunicaciones
  - 8. ESTABLECIMIENTOS FINANCIEROS, SEGUROS, BIENES INMUEBLES Y SERV. PRESTADOS A LAS EMPRESAS
    - - Servicios Financieros
    - - Servicios a las Empresas
    - - Propiedad de Vivienda
  - 9. SERVICIOS COMUNALES, SOCIALES, PERSONALES Y DOMÉSTICO
  - 10. RESTAURANTES Y HOTELES
  - SERVICIOS BANCARIOS IMPUTADOS
  - 5. CONSTRUCCIÓN
- B. SERVICIOS DE LA ADMINISTRACIÓN PÚBLICA
- PIB A VALORES BÁSICOS
- Línea Fiscal Homogénea, IVA, Otros Impuestos
- Derechos Sobre Importaciones
- PIB: Precios de Mercado
- Der.s/M.IVAnd.IT y otros Imp.Indirectos

## De dónde viene

Cuadro `c01010102` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01010102.htm). Actualizado en la fuente el 2025-08-28; descargado el 2026-11-29.

El cuadro cita:

- Fuente : Instituto Nacional de Estadística (INE)..
- Fuente: Instituto Nacional de Estadística (INE).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
