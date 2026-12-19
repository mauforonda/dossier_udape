# Índice del volumen físico de la industria manufacturera (INVOFIM)

## Qué es

Datos anuales de 1978 a 2025, en base 1988; base 1990; base 2017. Las categorías del cuadro están en `concepto`.

|  |  |
| --- | --- |
| Periodo | 1978–2025, anual |
| Unidad | Base 1988; Base 1990; Base 2017 |
| Territorio más detallado | nacional |
| Filas | 1456 |
| Tema | sectorial / industria / actividad industria |
| Detalle que declara la fuente | (Base 1988) (1978 - 1988) y (Base 1990 = 100) (1988 - 2025) |

Todos los valores están bajo el encabezado «PROMEDIOS».

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `concepto` | string | Categoría o concepto de la fila. |
| `concepto_ruta` | string | Ruta completa de `concepto` con los grupos que la contienen, separados por ' > '. Identifica la categoría sin ambigüedad cuando el nombre se repite. |
| `nivel` | integer | Nivel de profundidad en la jerarquía (1 = más general). |
| `unidad` | string | Unidad del valor de la fila. |
| `valor` | number | Valor publicado. Nulo si la fuente no da un número. |
| `dato_faltante` | string | Por qué no hay número (según el símbolo de la fuente). Nulo cuando hay valor. |
| `preliminar` | boolean | Verdadero si la fuente marca el dato como preliminar y puede revisarlo. |

- Cada fila es un valor del cuadro, identificado por: `anio`, `concepto`, `concepto_ruta`, `unidad`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Use `concepto_ruta` para filtrar sin ambigüedad cuando `concepto` se repite en distintos grupos.
- La unidad es relativa (porcentaje, índice, tasa, precio o promedio): no sume los valores entre filas.
- El cuadro mezcla unidades: filtre por `unidad` antes de comparar o sumar.

### Definiciones y notas generales

- CIIU: Código Industrial Internacional Uniforme.
- n.d.: No disponible.
- Nota: Considera los productos a los cuales se hace el seguimiento, a través de la Encuesta Trimestral a la Industria Manufacturera (ETIM), la misma que se basa en una muestra de empresas que responde a la estructura del año base 1990. Esta información está sujeta a modificación, debido a que se está trabajando en el cambio de año base de estos indicadores para contar con una muestra actualizada de empresas y productos más representativos.
- Nota: La muestra utilizada para los índices, corresponde principalmente a empresas grandes y medianas.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «ÍNDICE GENERAL»:

```sql
select anio, valor, preliminar
from 'datos/sectorial/industria/indice_volumen_fisico_industria_manufacturera_invofim__base_1988_base_1990_100/datos.parquet'
where concepto_ruta = 'ÍNDICE GENERAL'
  and unidad = 'Base 1990'
order by anio;
```

Comparar por `concepto_ruta` en 2016:

```sql
select concepto_ruta, valor
from 'datos/sectorial/industria/indice_volumen_fisico_industria_manufacturera_invofim__base_1988_base_1990_100/datos.parquet'
where unidad = 'Base 1990'
  and concepto_ruta is not null
  and anio = 2016
order by valor desc;
```

Listar valores de `concepto_ruta`:

```sql
select distinct concepto_ruta, nivel
from 'datos/sectorial/industria/indice_volumen_fisico_industria_manufacturera_invofim__base_1988_base_1990_100/datos.parquet'
order by 1;
```

## Categorías

### `concepto` y su jerarquía (`concepto_ruta`)

75 categorías.

- ÍNDICE GENERAL
- 3111
  - Matanza de Ganado y Preparación y Conservación de Carne
- 3112
  - Fabricación de Productos Lácteos
- 3113
  - Envasado y Conservación de Frutas y Legumbres
- 3115
  - Fabricación de Aceites y Grasas Vegetales y Animales
- 3116
  - Productos de Molinería
- 3117
  - Fabricación de Productos de Panadería
- 3118
  - Fábricas y Refinerías de Azúcar
- 3119
  - Fabricación de Cacao, Chocolate y Artículos de Confitería
- 3121
  - Elaboración de Productos Alimenticios Diversos
- 3122
  - Elaboración de Alimentos Preparados para Animales
- 3131
  - Destilación, Rectificación, Mezcla de Bebidas Espirituosas
- 3132
  - Industrias Vinícolas y Otras Bebidas Fermentadas
- 3133
  - Bebidas Malteadas y Malta
- 3134
  - Industria de Bebidas no Alcohólicas y Aguas Gaseosas
- 3140
  - Industria del Tabaco
- 3211
  - Hilado, Tejido y Acabado de Textiles
- 3213
  - Fabricación de Tejidos de Punto
- 3220
  - Fabricación de Prendas de Vestir, excepto Calzados
- 3231
  - Curtidurías y Talleres de Acabado
- 3240
  - Fabricación de Calzados, excepto de Caucho Vulcanizado
- 3311
  - Aserraderos, Talleres de Acepilladura
- 3320
  - Fabricación de Muebles y Accesorios
- 3420
  - Imprentas, Editoriales e Industrias Conexas
- 3511
  - Fabricación de Sustancias Químicas Industriales Básicas
- 3523
  - Fabricación de Jabones y Preparados de Limpieza y Tocador
- 3530
  - Refinerías de Petróleo
- 3560
  - Fabricación de Productos de Plástico
- 3620
  - Fabricación de Vidrio y Productos de Vidrio
- 3691
  - Fabricación de Productos de Arcilla para Construcción
- 3692
  - Fabricación de Cemento, Cal y Yeso
- 3699
  - Fabricación de Productos Minerales no Metálicos, n.c.p.
- 3720
  - Industrias Básicas de Metales no Ferrosos
- 3813
  - Fabricación de Productos Metálicos Estructurales
- 3819
  - Fabricación de Productos Metálicos, excepto Maquinaria y Equipo
- 3901
  - Fabricación de Joyas y Artículos Conexos
- ÍNDICE
  - Industria manufacturera
  - Industria de alimentos y bebidas
  - Otras industrias manufactureras

### `unidad`

- Base 1988
- Base 1990
- Base 2017

## De dónde viene

Cuadro `c02030101` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c02030101.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Instituto Nacional de Estadística (INE).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
