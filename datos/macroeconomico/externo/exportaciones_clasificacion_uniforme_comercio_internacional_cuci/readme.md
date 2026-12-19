# Exportaciones según la clasificación uniforme de comercio internacional (cuci)

## Qué es

Datos anuales de 1992 a 2025, en millones de dólares. Las categorías del cuadro están en `concepto`.

|  |  |
| --- | --- |
| Periodo | 1992–2025, anual |
| Unidad | En millones de dólares |
| Territorio más detallado | nacional |
| Filas | 2273 |
| Tema | macroeconómico / externo / balanza comercial |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `concepto` | string | Categoría o concepto de la fila. |
| `concepto_ruta` | string | Ruta completa de `concepto` con los grupos que la contienen, separados por ' > '. Identifica la categoría sin ambigüedad cuando el nombre se repite. |
| `nivel` | integer | Nivel de profundidad en la jerarquía (1 = más general). |
| `valor` | number | Valor publicado (en millones de dólares). Nulo si la fuente no da un número. |
| `preliminar` | boolean | Verdadero si la fuente marca el dato como preliminar y puede revisarlo. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |
| `notas` | string | Identificadores de las notas al pie que se aplican a la fila, separados por comas. |

- Cada fila es un valor del cuadro, identificado por: `anio`, `concepto`, `concepto_ruta`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Use `concepto_ruta` para filtrar sin ambigüedad cuando `concepto` se repite en distintos grupos.
- Para sumar, filtre `es_agregado = false`.

### Notas al pie

La columna `notas` indica las filas que llevan cada nota marcada; las demás valen para todo el cuadro.

- (1) n.e.p: No especificado ni incluido en otra parte.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Aceites, Grasas de Origen Animal y Vegetal»:

```sql
select anio, valor, preliminar
from 'datos/macroeconomico/externo/exportaciones_clasificacion_uniforme_comercio_internacional_cuci/datos.parquet'
where concepto_ruta = 'Aceites, Grasas de Origen Animal y Vegetal'
  and es_agregado = true
order by anio;
```

Comparar por `concepto_ruta` en 2025:

```sql
select concepto_ruta, valor
from 'datos/macroeconomico/externo/exportaciones_clasificacion_uniforme_comercio_internacional_cuci/datos.parquet'
where not es_agregado
  and concepto_ruta is not null
  and anio = 2025
order by valor desc;
```

Listar valores de `concepto_ruta`:

```sql
select distinct concepto_ruta, nivel
from 'datos/macroeconomico/externo/exportaciones_clasificacion_uniforme_comercio_internacional_cuci/datos.parquet'
order by 1;
```

## Categorías

### `concepto` y su jerarquía (`concepto_ruta`)

67 categorías.

- Animales Vivos y Productos Alimenticios
  - Animales vivos
  - Carne y preparados de carne
  - Productos lácteos y huevos de ave
  - Cereales y preparados de cereales
  - Legumbres y frutas
  - Azúcares, preparados de azúcar y miel
  - Café, té, cacao, especias y sus preparados
  - Torta de soya, torta de girasol y cereales
  - Productos y preparados comestibles diversos
- Bebidas y Tabaco
  - Bebidas
  - Tabaco y sus productos
- Materiales Crudos no Comestibles
  - Cueros, pieles y pieles finas sin curtir
  - Semillas y frutos oleaginosos
  - Corcho y madera
  - Pasta y desperdicio de papel
  - Fibras textiles y desperdicios
  - Abonos en bruto y minerales en bruto
  - Minas y desechos de metales
  - Productos animales y vegetales en bruto
- Combustibles y Lubricantes Minerales
  - Petróleo, productos derivados del petróleo y productos conexos
  - Gas natural y manufacturado
  - Corriente eléctrica
- Aceites, Grasas de Origen Animal y Vegetal
  - Aceites y grasas de origen animal y vegetal
  - Aceites y grasas fijos de origen vegetal, en bruto, refinados o fraccionados
  - Aceites y grasas de origen animal y vegetal, elaborados
- Productos Químicos y Productos Conexos
  - Productos químicos
  - Productos químicos inorgánicos
  - Materias tintóreas, curtientes y colorantes
  - Productos medicinales y farmacéuticos
  - Aceites esenciales
  - Abonos (excepto los del grupo 272)
  - Plásticos en formas primarias
  - Plásticos en formas no primarias
  - Materias y productos químicos
- Artículos Manufacturados
  - Cueros y manufacturas de cuero
  - Manufacturas de caucho, n.e.p.
  - Manufacturas de corcho y de madera
  - Papel, cartón y artículos de pasta de papel
  - Hilados, tejidos, artículos confeccionados de fibras textiles
  - Manufacturas de minerales no metálicos
  - Hierro y acero
  - Metales no ferrosos
  - Manufacturas de metales
- Maquinaria y Equipo de Transporte
  - Maquinaria y equipo generadores de fuerza
  - Maquinarias especiales para determinadas industrias
  - Maquinaria y equipo industrial en general, n.e.p., y partes y piezas de máquinas
  - Maquinaria, aparatos y artefactos eléctricos
- Artículos manufacturados diversos
  - Edificios prefabricados; artefactos y accesorios sanitarios
  - Muebles y sus partes
  - Artículos de viaje, bolsos de mano y artículos análogos
  - Prendas y accesorios de vestir
  - Calzado
  - Instrumentos y aparatos profesionales, científicos y de control n.e.p
  - Artículos manufacturados diversos
- Oro
- REEXPORTACIÓN
- EFECTOS PERSONALES
- Total

## De dónde viene

Cuadro `c01020206` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01020206.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Instituto Nacional de Estadística (INE).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
