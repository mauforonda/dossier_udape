# Promedio de cotizaciones de minerales en el mercado internacional

## Qué es

Datos mensuales de 1987 a 2025, en dólares por Unidad de Medida. Las categorías del cuadro están en `concepto`, `medida`.

|  |  |
| --- | --- |
| Periodo | 1987–2025, mensual |
| Unidad | Dólares por Unidad de Medida |
| Territorio más detallado | nacional |
| Filas | 5672 |
| Tema | macroeconómico / externo / balanza comercial |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `mes` | integer | Mes (1 = enero, 12 = diciembre). Nulo: la fila no es de un mes en particular. |
| `concepto` | string | Categoría o concepto de la fila. |
| `medida` | string | Encabezado de columna del cuadro: qué mide el valor. Los niveles se separan con ' > '. |
| `valor` | number | Valor publicado (dólares por Unidad de Medida). Nulo si la fuente no da un número. |
| `dato_faltante` | string | Por qué no hay número (según el símbolo de la fuente). Nulo cuando hay valor. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |
| `oculta_en_fuente` | boolean | Verdadero si la fila existe en el archivo pero la web no la muestra; compruébela antes de sumarla. |

- Cada fila es un valor del cuadro, identificado por: `anio`, `mes`, `concepto`, `medida`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Para sumar, filtre `es_agregado = false`.
- Una fila con `mes` nulo es el valor del año (total, promedio o cierre, según el cuadro).

### Definiciones y notas generales

- (L.F.) : Libra Fina. (O.T.) : Onza Troy. (U.L.F.) : Unidades largas finas. (T.M.) : Toneladas Métricas.
- n.d.: No Disponible.
- (L.F.) : Libra Fina. (O.T.) : Onza Troy. (U.L.F.) : Unidades largas finas.
- (L.F.) : Libra Fina. (O.T.) : Onza Troy. (U.L.F.) : Unidades largas finas. (T.M.F.) : Tonelada Métrica Fina. (T.M.): Tonelada Métrica.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «BISMUTO (L.F.)»:

```sql
select anio, mes, valor
from 'datos/macroeconomico/externo/promedio_cotizaciones_minerales_mercado_internacional/datos.parquet'
where concepto is null
  and medida = 'BISMUTO (L.F.)'
  and es_agregado = false
  and oculta_en_fuente = false
  and mes is not null
order by anio, mes;
```

Listar valores de `concepto`:

```sql
select distinct concepto
from 'datos/macroeconomico/externo/promedio_cotizaciones_minerales_mercado_internacional/datos.parquet'
order by 1;
```

## Categorías

### `concepto`

- 1999
- 2000

### `medida`

- ESTAÑO (L.F.)
- COBRE (L.F.)
- PLOMO (L.F.)
- ZINC (L.F.)
- PLATA (O.T.)
- WÓLFRAM (U.L.F.)
- BISMUTO (L.F.)
- ANTIMONIO (U.L.F.)
- ORO (O.T.)
- AZUFRE (T.M.)
- CALICHE (T.M.)
- BARITINA Ley hasta 95% (T.M.)
- MANGANESO (U.L.F.)
- CADMIO (EUROPA) (L.F.)
- CADMIO (L.F.)
- WÓLFRAM (T.M.F.)
- ANTIMONIO (T.M.F.)
- HIERRO (T.M.)

## De dónde viene

Cuadro `c01020215` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01020215.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Ministerio de Minería y Metalurgia (MMM).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
