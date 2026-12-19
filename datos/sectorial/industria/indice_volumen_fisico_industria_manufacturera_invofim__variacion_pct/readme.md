# Índice del volumen físico de la industria manufacturera (INVOFIM)

## Qué es

Datos anuales de 1979 a 2025, en variación porcentual con relación al periodo anterior. Las categorías del cuadro están en `concepto`.

|  |  |
| --- | --- |
| Periodo | 1979–2025, anual (sin datos: 2017) |
| Unidad | Variación porcentual con relación al periodo anterior |
| Territorio más detallado | nacional |
| Filas | 1381 |
| Tema | sectorial / industria / actividad industria |

Todos los valores están bajo el encabezado «PROMEDIOS».

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `concepto` | string | Categoría o concepto de la fila. |
| `concepto_ruta` | string | Ruta completa de `concepto` con los grupos que la contienen, separados por ' > '. Identifica la categoría sin ambigüedad cuando el nombre se repite. |
| `nivel` | integer | Nivel de profundidad en la jerarquía (1 = más general). |
| `valor` | number | Valor publicado (variación porcentual con relación al periodo anterior). Nulo si la fuente no da un número. |
| `dato_faltante` | string | Por qué no hay número (según el símbolo de la fuente). Nulo cuando hay valor. |
| `preliminar` | boolean | Verdadero si la fuente marca el dato como preliminar y puede revisarlo. |

- Cada fila es un valor del cuadro, identificado por: `anio`, `concepto`, `concepto_ruta`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Use `concepto_ruta` para filtrar sin ambigüedad cuando `concepto` se repite en distintos grupos.
- La unidad es relativa (porcentaje, índice, tasa, precio o promedio): no sume los valores entre filas.

### Definiciones y notas generales

- CIIU: Código Industrial Internacional Uniforme.
- n.d.: No disponible.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «ÍNDICE GENERAL»:

```sql
select anio, valor, preliminar
from 'datos/sectorial/industria/indice_volumen_fisico_industria_manufacturera_invofim__variacion_pct/datos.parquet'
where concepto_ruta = 'ÍNDICE GENERAL'
order by anio;
```

Comparar por `concepto_ruta` en 2025:

```sql
select concepto_ruta, valor
from 'datos/sectorial/industria/indice_volumen_fisico_industria_manufacturera_invofim__variacion_pct/datos.parquet'
where concepto_ruta is not null
  and anio = 2025
order by valor desc;
```

Listar valores de `concepto_ruta`:

```sql
select distinct concepto_ruta, nivel
from 'datos/sectorial/industria/indice_volumen_fisico_industria_manufacturera_invofim__variacion_pct/datos.parquet'
order by 1;
```

## Categorías

### `concepto` y su jerarquía (`concepto_ruta`)

81 categorías.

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
  - Destilación, Rectificación y mezcla de Bebidas Espirituosas
  - Destilación, Rectificación, Mezcla de Bebidas Espirituosas
- 3132
  - Industrias Vinícolas y Otras Bebidas Fermentadas
- 3133
  - Bebidas Malteadas y Malta
- 3134
  - Industria de Bebidas no Alcohólicas y Aguas Gaseosas
- 3140
  - Industrias del Tabaco
  - Industria del Tabaco
- 3211
  - Hilado, Tejido y Acabado de Textiles
- 3213
  - Fábricas de Tejidos de Punto
  - Fabricación de Tejidos de Punto
- 3220
  - Fabricación de Prendas de Vestir, excepto Calzados
- 3231
  - Curtiduras y Talleres de Acabado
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
  - Fabricación de Productos Minerales No Metálicos, N.E.P.
  - Fabricación de Productos Minerales no Metálicos, n.c.p.
- 3720
  - Industrias Básicas de Metales no Ferrosos
- 3813
  - Fabricación de Productos Metálicos Estructurales
- 3819
  - Fabricación de Productos Metálicos, N.E.P, Excepto Maquinaria y Equipo
  - Fabricación de Productos Metálicos, excepto Maquinaria y Equipo
- 3901
  - Fabricación de Joyas y Artículos Conexos
- ÍNDICE
  - Industria manufacturera
  - Industria de alimentos y bebidas
  - Otras industrias manufactureras

## De dónde viene

Cuadro `c02030102` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c02030102.htm). Actualizado en la fuente el 2026-10-19; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Instituto Nacional de Estadística (INE).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
