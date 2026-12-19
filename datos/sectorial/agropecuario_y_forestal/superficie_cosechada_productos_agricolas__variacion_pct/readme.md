# Superficie cosechada de productos agrícolas

## Qué es

Datos anuales de 1981 a 2025, en variación porcentual. Las categorías del cuadro están en `concepto`.

|  |  |
| --- | --- |
| Periodo | 1981–2025, anual |
| Unidad | Variación porcentual |
| Territorio más detallado | nacional |
| Filas | 2160 |
| Tema | sectorial / agropecuario y forestal / actividad agropecuario y forestal |
| Detalle que declara la fuente | (Variación porcentual con relación al periodo anterior) (1981 - 2025) |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `concepto` | string | Categoría o concepto de la fila. |
| `concepto_ruta` | string | Ruta completa de `concepto` con los grupos que la contienen, separados por ' > '. Identifica la categoría sin ambigüedad cuando el nombre se repite. |
| `nivel` | integer | Nivel de profundidad en la jerarquía (1 = más general). |
| `valor` | number | Valor publicado (variación porcentual). Nulo si la fuente no da un número. |
| `dato_faltante` | string | Por qué no hay número (según el símbolo de la fuente). Nulo cuando hay valor. |
| `preliminar` | boolean | Verdadero si la fuente marca el dato como preliminar y puede revisarlo. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |
| `notas` | string | Identificadores de las notas al pie que se aplican a la fila, separados por comas. |

- Cada fila es un valor del cuadro, identificado por: `anio`, `concepto`, `concepto_ruta`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Use `concepto_ruta` para filtrar sin ambigüedad cuando `concepto` se repite en distintos grupos.
- La unidad es relativa (porcentaje, índice, tasa, precio o promedio): no sume los valores entre filas.

### Notas al pie

La columna `notas` indica las filas que llevan cada nota marcada; las demás valen para todo el cuadro.

- (1) Se incluye información de la campaña de invierno anterior.
- (2) Se incorpora al tabaco en toda la serie.
- (3) A partir del 2019, se incorpora datos de Chía.

### Definiciones y notas generales

- n.d. : No disponible.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «CEREALES»:

```sql
select anio, valor, preliminar
from 'datos/sectorial/agropecuario_y_forestal/superficie_cosechada_productos_agricolas__variacion_pct/datos.parquet'
where concepto_ruta = 'CEREALES'
  and es_agregado = true
order by anio;
```

Comparar por `concepto_ruta` en 2025:

```sql
select concepto_ruta, valor
from 'datos/sectorial/agropecuario_y_forestal/superficie_cosechada_productos_agricolas__variacion_pct/datos.parquet'
where not es_agregado
  and concepto_ruta is not null
  and anio = 2025
order by valor desc;
```

Listar valores de `concepto_ruta`:

```sql
select distinct concepto_ruta, nivel
from 'datos/sectorial/agropecuario_y_forestal/superficie_cosechada_productos_agricolas__variacion_pct/datos.parquet'
order by 1;
```

## Categorías

### `concepto` y su jerarquía (`concepto_ruta`)

48 categorías.

- CEREALES
  - Arroz
  - Cebada Grano
  - Maiz Grano
  - Quinua
  - Sorgo Grano
  - Trigo
  - Otros Cereales
- ESTIMULANTES
  - Cacao
  - Café Grano
  - Te
- FORRAJES
  - Alfalfa
  - Cebada Berza
  - Otros Forrajes
- FRUTAS
  - Banano y Plátano
  - Durazno
  - Mandarina
  - Naranja
  - Piña
  - Uva
  - Otras Frutas
- HORTALIZAS
  - Ajo
  - Arveja Verde
  - Cebolla
  - Frejol y Poroto
  - Haba Verde
  - Maiz Choclo
  - Tomate
  - Zanahoria
  - Otras Hortalizas
- INDUSTRIALES
  - Algodón Fibra
  - Caña de Azúcar
  - Girasol
  - Mani
  - Soya
  - Sesamo
  - Otros Indust.
- TUBÉRCULOS
  - Oca
  - Papa
  - Yuca
  - Otros Tubérculos
- TOTAL AGRÍCOLA

## De dónde viene

Cuadro `c02040103` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c02040103.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Instituto Nacional de Estadística (INE).
- Fuente: Instituto Nacional de Estadística (INE) - Ministerio de Desarrollo Productivo, Rural y Agua.

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
